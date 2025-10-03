"""
NEO Runner - Test Execution Module
"""

import subprocess
import asyncio
import json
import os
import time
from pathlib import Path
from typing import Dict, Any, List, Optional
import tempfile
import shutil


class TestRunner:
    """Advanced test runner for multiple frameworks"""

    def __init__(self):
        """Initialize test runner"""
        self.supported_frameworks = {
            "python_selenium": {
                "name": "Python + Selenium",
                "command": "pytest",
                "file_pattern": "test_*.py",
                "requirements_file": "requirements.txt",
                "setup_command": "pip install -r requirements.txt",
            },
            "javascript_playwright": {
                "name": "JavaScript + Playwright",
                "command": "npx playwright test",
                "file_pattern": "*.spec.js",
                "requirements_file": "package.json",
                "setup_command": "npm install",
            },
            "python_pytest": {
                "name": "Python + Pytest",
                "command": "pytest",
                "file_pattern": "test_*.py",
                "requirements_file": "requirements.txt",
                "setup_command": "pip install -r requirements.txt",
            },
            "javascript_jest": {
                "name": "JavaScript + Jest",
                "command": "npm test",
                "file_pattern": "*.test.js",
                "requirements_file": "package.json",
                "setup_command": "npm install",
            },
        }

        # Track running processes
        self.running_processes = {}

    def get_supported_frameworks(self) -> Dict[str, Any]:
        """Get list of supported frameworks"""
        return self.supported_frameworks

    def validate_test_directory(
        self, test_directory: str, framework: str
    ) -> Dict[str, Any]:
        """Validate test directory and framework compatibility"""
        try:
            test_dir = Path(test_directory)

            if not test_dir.exists():
                return {
                    "valid": False,
                    "error": f"Directory does not exist: {test_directory}",
                }

            if framework not in self.supported_frameworks:
                return {
                    "valid": False,
                    "error": f"Unsupported framework: {framework}",
                    "supported_frameworks": list(self.supported_frameworks.keys()),
                }

            framework_info = self.supported_frameworks[framework]

            # Check for requirements file
            req_file = test_dir / framework_info["requirements_file"]
            has_requirements = req_file.exists()

            # Find test files
            if framework.startswith("python"):
                test_files = list(test_dir.glob("test_*.py"))
            else:  # JavaScript
                test_files = list(test_dir.glob("*.test.js")) + list(
                    test_dir.glob("*.spec.js")
                )

            return {
                "valid": True,
                "framework": framework_info["name"],
                "test_directory": str(test_dir),
                "test_files_found": len(test_files),
                "test_files": [str(f) for f in test_files[:10]],  # First 10 files
                "has_requirements": has_requirements,
                "requirements_file": str(req_file) if has_requirements else None,
            }

        except Exception as e:
            return {"valid": False, "error": str(e)}

    async def execute_tests(
        self,
        test_directory: str,
        framework: str,
        test_files: Optional[List[str]] = None,
        environment: Optional[Dict[str, str]] = None,
        parallel: bool = False,
        timeout: int = 300,
        run_id: str = None,
    ) -> Dict[str, Any]:
        """Execute tests asynchronously"""

        try:
            test_dir = Path(test_directory)
            framework_info = self.supported_frameworks[framework]

            # Prepare environment
            env = os.environ.copy()
            if environment:
                env.update(environment)

            # Change to test directory
            original_cwd = os.getcwd()
            os.chdir(test_dir)

            results = {
                "success": False,
                "framework": framework,
                "test_directory": str(test_dir),
                "start_time": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "setup_output": "",
                "test_output": "",
                "error": None,
                "stats": {},
            }

            try:
                # Step 1: Setup dependencies
                setup_result = await self._setup_dependencies(framework_info, env)
                results["setup_output"] = setup_result["output"]

                if not setup_result["success"]:
                    results["error"] = f"Setup failed: {setup_result['error']}"
                    return results

                # Step 2: Run tests
                test_result = await self._run_tests(
                    framework_info, test_files, parallel, timeout, env, run_id
                )

                results["test_output"] = test_result["output"]
                results["success"] = test_result["success"]
                results["stats"] = test_result["stats"]

                if not test_result["success"]:
                    results["error"] = test_result.get("error", "Tests failed")

            finally:
                # Restore original directory
                os.chdir(original_cwd)
                results["end_time"] = time.strftime("%Y-%m-%dT%H:%M:%SZ")

            return results

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "framework": framework,
                "test_directory": test_directory,
            }

    async def _setup_dependencies(
        self, framework_info: Dict[str, Any], env: Dict[str, str]
    ) -> Dict[str, Any]:
        """Setup test dependencies"""
        try:
            # First, update pip to latest version
            pip_update_process = await asyncio.create_subprocess_shell(
                "pip install --upgrade pip",
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                env=env,
            )
            
            pip_stdout, _ = await asyncio.wait_for(
                pip_update_process.communicate(), timeout=60
            )
            
            pip_output = pip_stdout.decode("utf-8") if pip_stdout else ""
            
            # Then run the main setup command
            setup_command = framework_info["setup_command"]
            process = await asyncio.create_subprocess_shell(
                setup_command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                env=env,
            )

            stdout, _ = await asyncio.wait_for(
                process.communicate(), timeout=120
            )  # 2 minutes for setup

            # Combine outputs
            combined_output = f"Pip update:\n{pip_output}\n\nSetup:\n{stdout.decode('utf-8') if stdout else ''}"

            return {
                "success": process.returncode == 0,
                "output": combined_output,
                "return_code": process.returncode,
                "error": (
                    None
                    if process.returncode == 0
                    else f"Setup command failed with code {process.returncode}"
                ),
            }

        except asyncio.TimeoutError:
            return {
                "success": False,
                "output": "",
                "error": "Setup timeout (2 minutes)",
            }
        except Exception as e:
            return {"success": False, "output": "", "error": str(e)}

    async def _run_tests(
        self,
        framework_info: Dict[str, Any],
        test_files: Optional[List[str]],
        parallel: bool,
        timeout: int,
        env: Dict[str, str],
        run_id: str = None,
    ) -> Dict[str, Any]:
        """Run the actual tests"""
        try:
            # Build test command
            base_command = framework_info["command"]

            if test_files:
                # Run specific files
                command = f"{base_command} {' '.join(test_files)}"
            else:
                # Run all tests
                command = base_command

            # Add parallel execution if supported and requested
            if parallel:
                if framework_info["command"] == "pytest":
                    command += " -n auto"  # pytest-xdist
                elif "playwright" in framework_info["command"]:
                    command += " --workers=4"

            # Add verbose output
            if framework_info["command"] == "pytest":
                command += " -v --tb=short"

            # Add JSON output for better parsing
            if framework_info["command"] == "pytest":
                command += " --json-report --json-report-file=test_results.json"

            print(f"Executing: {command}")

            # Run tests
            process = await asyncio.create_subprocess_shell(
                command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
                env=env,
            )

            # Track process for cancellation
            if run_id:
                self.running_processes[run_id] = process

            try:
                stdout, _ = await asyncio.wait_for(
                    process.communicate(), timeout=timeout
                )
                output = stdout.decode("utf-8", errors="ignore")

                # Parse results
                stats = self._parse_test_output(output, framework_info)

                return {
                    "success": process.returncode == 0,
                    "output": output,
                    "return_code": process.returncode,
                    "stats": stats,
                    "error": (
                        None
                        if process.returncode == 0
                        else f"Tests failed with code {process.returncode}"
                    ),
                }

            finally:
                # Remove from tracking
                if run_id and run_id in self.running_processes:
                    del self.running_processes[run_id]

        except asyncio.TimeoutError:
            # Kill process on timeout
            if run_id and run_id in self.running_processes:
                process = self.running_processes[run_id]
                process.kill()
                del self.running_processes[run_id]

            return {
                "success": False,
                "output": "",
                "stats": {},
                "error": f"Test execution timeout ({timeout} seconds)",
            }
        except Exception as e:
            return {"success": False, "output": "", "stats": {}, "error": str(e)}

    def _parse_test_output(
        self, output: str, framework_info: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Parse test output to extract statistics"""
        stats = {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "skipped": 0,
            "errors": 0,
            "duration": 0.0,
        }

        try:
            # Try to parse JSON report first (pytest)
            if Path("test_results.json").exists():
                with open("test_results.json", "r") as f:
                    json_data = json.load(f)
                    summary = json_data.get("summary", {})
                    stats.update(
                        {
                            "total": summary.get("total", 0),
                            "passed": summary.get("passed", 0),
                            "failed": summary.get("failed", 0),
                            "skipped": summary.get("skipped", 0),
                            "errors": summary.get("error", 0),
                            "duration": json_data.get("duration", 0.0),
                        }
                    )
                return stats

            # Fallback to text parsing
            lines = output.split("\n")

            for line in lines:
                line = line.strip()

                # Pytest output parsing
                if "passed" in line and "failed" in line:
                    # Example: "5 passed, 2 failed in 10.5s"
                    import re

                    match = re.search(
                        r"(\d+)\s+passed.*?(\d+)\s+failed.*?in\s+([\d.]+)s", line
                    )
                    if match:
                        stats["passed"] = int(match.group(1))
                        stats["failed"] = int(match.group(2))
                        stats["duration"] = float(match.group(3))
                        stats["total"] = stats["passed"] + stats["failed"]

                # Jest output parsing
                elif "Tests:" in line:
                    # Example: "Tests: 2 failed, 3 passed, 5 total"
                    import re

                    numbers = re.findall(r"(\d+)\s+(\w+)", line)
                    for count, status in numbers:
                        if status == "passed":
                            stats["passed"] = int(count)
                        elif status == "failed":
                            stats["failed"] = int(count)
                        elif status == "total":
                            stats["total"] = int(count)

        except Exception as e:
            print(f"Error parsing test output: {e}")

        return stats

    def cancel_run(self, run_id: str):
        """Cancel a running test"""
        if run_id in self.running_processes:
            process = self.running_processes[run_id]
            try:
                process.kill()
                del self.running_processes[run_id]
                return True
            except Exception as e:
                print(f"Error cancelling run {run_id}: {e}")
                return False
        return False
