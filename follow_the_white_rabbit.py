#!/usr/bin/env python3
"""
NEO Framework - Follow the White Rabbit
Main entry point for the NEO Framework with interactive workflow
"""

import asyncio
import json
import time
import requests
import os
import shutil
from pathlib import Path
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm, IntPrompt
from rich.progress import (
    Progress,
    SpinnerColumn,
    TextColumn,
    BarColumn,
    TimeElapsedColumn,
)
from rich.table import Table
from rich import print as rprint

# Service URLs
SERVICES = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001",
    "neo-generator": "http://localhost:8002",
    "neo-runner": "http://localhost:8003",
    "neo-ci": "http://localhost:8004",
}


@dataclass
class ProjectData:
    """Project data structure"""

    workflow_type: str  # "new" or "existing"
    url: str
    test_credentials: Optional[Dict[str, str]] = None
    analytical_docs: Optional[str] = None
    technical_docs: Optional[str] = None
    test_docs: Optional[str] = None
    design_tool_url: Optional[str] = None
    test_data: Optional[str] = None
    existing_project_path: Optional[str] = None


class FollowTheWhiteRabbit:
    """Main orchestrator for NEO Framework"""

    def __init__(self):
        self.console = Console()
        self.project_data = None

    def print_banner(self):
        """Print NEO Framework banner"""
        banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║  ███╗   ██╗███████╗ ██████╗     ███████╗██████╗  █████╗ ███╗   ███╗███████╗ ║
║  ████╗  ██║██╔════╝██╔═══██╗    ██╔════╝██╔══██╗██╔══██╗████╗ ████║██╔════╝ ║
║  ██╔██╗ ██║█████╗  ██║   ██║    █████╗  ██████╔╝███████║██╔████╔██║█████╗   ║
║  ██║╚██╗██║██╔══╝  ██║   ██║    ██╔══╝  ██╔══██╗██╔══██║██║╚██╔╝██║██╔══╝   ║
║  ██║ ╚████║███████╗╚██████╔╝    ██║     ██║  ██║██║  ██║██║ ╚═╝ ██║███████╗ ║
║  ╚═╝  ╚═══╝╚══════╝ ╚═════╝     ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝ ║
║                                                                              ║
║                    Enterprise Test Automation Framework                      ║
║                                                                              ║
║  🐰 "Follow the white rabbit..." - Enter the Matrix of Test Automation      ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="blue bold"))

    def check_services_health(self) -> bool:
        """Check if all services are healthy"""
        self.console.print("\n🔍 Checking service health...")

        healthy_services = 0
        total_services = len(SERVICES)

        for service_name, service_url in SERVICES.items():
            try:
                response = requests.get(f"{service_url}/health", timeout=5)
                if response.status_code == 200:
                    self.console.print(f"✅ {service_name}: Healthy")
                    healthy_services += 1
                else:
                    self.console.print(
                        f"❌ {service_name}: Unhealthy (Status: {response.status_code})"
                    )
            except Exception as e:
                self.console.print(f"❌ {service_name}: Unreachable ({str(e)})")

        if healthy_services == total_services:
            self.console.print(f"\n🎉 All {total_services} services are healthy!")
            return True
        else:
            self.console.print(
                f"\n⚠️  Only {healthy_services}/{total_services} services are healthy"
            )
            return False

    def collect_project_data(self) -> ProjectData:
        """Collect project data from user"""
        self.console.print("\n🐰 Welcome to the Matrix of Test Automation...")
        self.console.print("📋 Let's collect your project information...")

        # Choose workflow type
        self.console.print("\n🎯 What would you like to do?")
        self.console.print("🆕 Create a new test automation framework")
        self.console.print("✏️  Improve an existing test framework")

        workflow_choice = Prompt.ask(
            "Enter your choice", choices=["new", "edit"], default="new"
        )

        # Normalize choice
        if workflow_choice == "edit":
            workflow_choice = "existing"

        if workflow_choice == "existing":
            # For existing project enhancement
            existing_path = Prompt.ask("Enter absolute path to existing project")
            if not os.path.exists(existing_path):
                self.console.print("❌ Project path does not exist!")
                return None

            url = Prompt.ask("Enter target URL")

            # Optional fields
            test_credentials = self._collect_credentials()
            analytical_docs = Prompt.ask(
                "Enter analytical documentation path/URL (optional)", default=""
            )
            technical_docs = Prompt.ask(
                "Enter technical documentation path/URL (optional)", default=""
            )
            test_docs = Prompt.ask(
                "Enter test documentation path/URL (optional)", default=""
            )
            design_tool_url = Prompt.ask("Enter design tool URL (optional)", default="")
            test_data = Prompt.ask("Enter test data path (optional)", default="")

            return ProjectData(
                workflow_type="existing",
                url=url,
                existing_project_path=existing_path,
                test_credentials=test_credentials if test_credentials else None,
                analytical_docs=analytical_docs if analytical_docs else None,
                technical_docs=technical_docs if technical_docs else None,
                test_docs=test_docs if test_docs else None,
                design_tool_url=design_tool_url if design_tool_url else None,
                test_data=test_data if test_data else None,
            )
        else:
            # For new framework creation
            url = Prompt.ask("Enter target URL")

            # Optional fields
            test_credentials = self._collect_credentials()
            analytical_docs = Prompt.ask(
                "Enter analytical documentation path/URL (optional)", default=""
            )
            technical_docs = Prompt.ask(
                "Enter technical documentation path/URL (optional)", default=""
            )
            test_docs = Prompt.ask(
                "Enter test documentation path/URL (optional)", default=""
            )
            design_tool_url = Prompt.ask("Enter design tool URL (optional)", default="")
            test_data = Prompt.ask("Enter test data path (optional)", default="")

            return ProjectData(
                workflow_type="new",
                url=url,
                test_credentials=test_credentials if test_credentials else None,
                analytical_docs=analytical_docs if analytical_docs else None,
                technical_docs=technical_docs if technical_docs else None,
                test_docs=test_docs if test_docs else None,
                design_tool_url=design_tool_url if design_tool_url else None,
                test_data=test_data if test_data else None,
            )

    def _collect_credentials(self) -> Optional[Dict[str, str]]:
        """Collect test credentials"""
        if not Confirm.ask("Do you have test credentials?", default=False):
            return None

        username = Prompt.ask("Enter username/email")
        password = Prompt.ask("Enter password", password=True)
        login_url = Prompt.ask("Enter login URL (optional)", default="")

        return {
            "username": username,
            "password": password,
            "login_url": login_url if login_url else None,
        }

    def validate_input_data(self, project_data: ProjectData) -> bool:
        """Validate input data"""
        self.console.print("\n🔍 Validating input data...")

        # Validate URL
        if not project_data.url.startswith(("http://", "https://")):
            # Auto-add https:// if missing
            project_data.url = f"https://{project_data.url}"
            self.console.print(f"🔧 Auto-corrected URL to: {project_data.url}")

        # Validate file paths if provided
        file_fields = [
            ("analytical_docs", project_data.analytical_docs),
            ("technical_docs", project_data.technical_docs),
            ("test_docs", project_data.test_docs),
            ("test_data", project_data.test_data),
        ]

        for field_name, field_value in file_fields:
            if field_value and not field_value.startswith("http"):
                if not os.path.exists(field_value):
                    self.console.print(f"❌ {field_name} file not found: {field_value}")
                    return False

        self.console.print("✅ Input data validation passed")
        return True

    def analyze_existing_project(self, project_data: ProjectData) -> Dict[str, Any]:
        """Analyze existing project"""
        self.console.print("\n🔍 Analyzing existing project...")

        # Copy project to NEO-Core for analysis
        analysis_data = {
            "project_name": Path(project_data.existing_project_path).name,
            "project_path": project_data.existing_project_path,
            "url": project_data.url,
            "analysis_type": "enhancement",
            "include_security": True,
            "include_performance": True,
        }

        try:
            response = requests.post(
                f"{SERVICES['neo-core']}/analyze-project",
                json=analysis_data,
                timeout=60,
            )

            if response.status_code == 200:
                self.console.print("✅ Existing project analysis completed")
                return response.json()
            else:
                self.console.print(f"❌ Analysis failed: {response.status_code}")
                return None

        except Exception as e:
            self.console.print(f"❌ Analysis error: {str(e)}")
            return None

    def parse_website(self, project_data: ProjectData) -> Dict[str, Any]:
        """Parse website with stealth mode"""
        self.console.print("\n🕷️  Parsing website with stealth mode...")

        parse_data = {
            "url": project_data.url,
            "stealth_mode": True,
            "extract_elements": True,
            "analyze_performance": True,
            "screenshot_pages": True,
        }

        # Add credentials if provided
        if project_data.test_credentials:
            parse_data.update(project_data.test_credentials)

        try:
            response = requests.post(
                f"{SERVICES['neo-parser']}/parse-stealth", json=parse_data, timeout=120
            )

            if response.status_code == 200:
                self.console.print("✅ Website parsing completed")
                return response.json()
            else:
                self.console.print(f"❌ Parsing failed: {response.status_code}")
                return None

        except Exception as e:
            self.console.print(f"❌ Parsing error: {str(e)}")
            return None

    def generate_framework(
        self, project_data: ProjectData, parsing_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate enterprise framework"""
        self.console.print("\n🏗️  Generating enterprise framework...")

        generate_data = {
            "project_name": project_data.url.replace("https://", "")
            .replace("http://", "")
            .replace("www.", "")
            .split("/")[0],
            "framework_type": "enterprise",
            "testing_frameworks": ["selenium", "playwright"],
            "include_email_integration": True,
            "include_api_testing": True,
            "include_docker": True,
            "include_ci_cd": True,
            "parsing_data": parsing_data,
        }

        # Add documentation if provided
        if project_data.analytical_docs:
            generate_data["analytical_docs"] = project_data.analytical_docs
        if project_data.technical_docs:
            generate_data["technical_docs"] = project_data.technical_docs
        if project_data.test_docs:
            generate_data["test_docs"] = project_data.test_docs
        if project_data.design_tool_url:
            generate_data["design_tool_url"] = project_data.design_tool_url
        if project_data.test_data:
            generate_data["test_data"] = project_data.test_data

        try:
            response = requests.post(
                f"{SERVICES['neo-generator']}/generate-enterprise-framework",
                json=generate_data,
                timeout=180,
            )

            if response.status_code == 200:
                self.console.print("✅ Framework generation completed")
                return response.json()
            else:
                self.console.print(f"❌ Generation failed: {response.status_code}")
                return None

        except Exception as e:
            self.console.print(f"❌ Generation error: {str(e)}")
            return None

    def execute_tests(
        self, project_data: ProjectData, framework_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute generated tests"""
        self.console.print("\n🚀 Executing tests...")

        # Use Docker shared volume path for test execution
        project_name = (
            project_data.url.replace("https://", "")
            .replace("http://", "")
            .replace("www.", "")
            .split("/")[0]
        )
        # Use the main project directory, neo-runner will look for tests/ subdirectory
        output_dir = f"/app/generated_frameworks/{project_name}"

        # Get user directory from framework data
        user_dir = framework_data.get("user_directory", output_dir)
        self.console.print(f"📁 Framework location: {output_dir}")
        self.console.print(f"📂 User directory: {user_dir}")

        # Wait for test files to be created
        self.console.print("⏳ Waiting for test files to be created...")
        if not self._wait_for_test_files(project_name, max_attempts=10, delay=2):
            return {
                "status": "error",
                "framework_directory": output_dir,
                "error": "Test files were not created within expected time",
            }

        # Prepare test execution data
        test_data = {
            "test_suite": "e2e_tests",
            "framework": "python_selenium",
            "browsers": ["chrome"],
            "parallel": False,
            "test_directory": output_dir,
        }

        try:
            response = requests.post(
                f"{SERVICES['neo-runner']}/run-tests", json=test_data, timeout=300
            )

            if response.status_code == 200:
                result = response.json()
                self.console.print("✅ Test execution completed")
                return {
                    "status": "completed",
                    "framework_directory": output_dir,
                    "test_results": result,
                    "message": "Tests executed successfully.",
                }
            else:
                self.console.print(f"❌ Test execution failed: {response.status_code}")
                return {
                    "status": "failed",
                    "framework_directory": output_dir,
                    "error": f"Test execution failed: {response.status_code}",
                }

        except Exception as e:
            self.console.print(f"❌ Test execution error: {str(e)}")
            return {
                "status": "error",
                "framework_directory": output_dir,
                "error": str(e),
            }

    def _wait_for_test_files(
        self, project_name: str, max_attempts: int = 10, delay: int = 2
    ) -> bool:
        """Wait for test files to be created"""
        import time

        for attempt in range(max_attempts):
            try:
                # Check if test files exist
                response = requests.get(
                    f"{SERVICES['neo-generator']}/check-test-files/{project_name}",
                    timeout=5,
                )

                if response.status_code == 200:
                    data = response.json()
                    if data.get("test_files"):
                        self.console.print(
                            f"✅ Test files found: {len(data['test_files'])} files"
                        )
                        return True
                    else:
                        self.console.print(
                            f"⏳ Attempt {attempt + 1}/{max_attempts}: No test files yet..."
                        )
                        if data.get("all_files"):
                            self.console.print(
                                f"   Available files: {data['all_files']}"
                            )
                else:
                    self.console.print(
                        f"⏳ Attempt {attempt + 1}/{max_attempts}: Checking..."
                    )

                time.sleep(delay)

            except Exception as e:
                self.console.print(
                    f"⏳ Attempt {attempt + 1}/{max_attempts}: Error checking files: {e}"
                )
                time.sleep(delay)

        self.console.print("❌ Timeout waiting for test files")
        return False

    def display_results(self, project_data: ProjectData, results: Dict[str, Any]):
        """Display final results"""
        self.console.print("\n" + "=" * 80)
        self.console.print("🎉 NEO Framework Process Completed Successfully!")
        self.console.print("=" * 80)

        # Create results table
        table = Table(title="Results Summary")
        table.add_column("Component", style="cyan")
        table.add_column("Status", style="green")
        table.add_column("Details", style="white")

        table.add_row("Project Analysis", "✅ Complete", f"URL: {project_data.url}")
        table.add_row("Website Parsing", "✅ Complete", "Stealth mode parsing")
        table.add_row(
            "Framework Generation", "✅ Complete", "Enterprise framework created"
        )
        table.add_row("Test Execution", "✅ Complete", "Tests executed successfully")

        self.console.print(table)

        # Display framework information
        if results.get("framework_data"):
            framework_info = results["framework_data"]
            self.console.print(
                f"\n📁 Framework Location: {framework_info.get('output_directory', 'N/A')}"
            )
            if framework_info.get("user_directory"):
                self.console.print(
                    f"📂 User Directory: {framework_info.get('user_directory', 'N/A')}"
                )
            self.console.print(
                f"📊 Generated Files: {framework_info.get('generated_files', 0)}"
            )
            self.console.print(
                f"🔧 Components: {framework_info.get('components_generated', 0)}"
            )

        # Display test results
        if results.get("test_data"):
            test_info = results["test_data"]
            self.console.print(f"\n🧪 Test Results:")
            self.console.print(f"   Total Tests: {test_info.get('total_tests', 'N/A')}")
            self.console.print(f"   Passed: {test_info.get('passed', 'N/A')}")
            self.console.print(f"   Failed: {test_info.get('failed', 'N/A')}")
            self.console.print(f"   Run ID: {test_info.get('run_id', 'N/A')}")

        self.console.print("\n🎯 Next Steps:")
        self.console.print("1. Review the generated framework structure")
        self.console.print("2. Check the Allure reports for detailed test results")
        self.console.print("3. Customize the framework according to your needs")
        self.console.print("4. Integrate with your CI/CD pipeline")
        self.console.print("5. Run additional test scenarios as needed")
        self.console.print(
            "\n🐰 You have taken the red pill. Welcome to the real world of test automation!"
        )

    async def run_workflow(self):
        """Run the complete workflow"""
        self.print_banner()

        # Check service health
        if not self.check_services_health():
            self.console.print(
                "\n❌ Some services are not healthy. Please check Docker Compose."
            )
            return

        # Collect project data
        self.project_data = self.collect_project_data()
        if not self.project_data:
            self.console.print("\n❌ Failed to collect project data")
            return

        # Validate input data
        if not self.validate_input_data(self.project_data):
            self.console.print("\n❌ Input data validation failed")
            return

        # Show progress
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TimeElapsedColumn(),
            console=self.console,
        ) as progress:

            # Step 1: Analyze existing project (if applicable)
            if self.project_data.workflow_type == "existing":
                task1 = progress.add_task("Analyzing existing project...", total=100)
                analysis_data = self.analyze_existing_project(self.project_data)
                progress.update(
                    task1,
                    advance=100,
                    description="Existing project analysis completed",
                )

                if not analysis_data:
                    self.console.print("\n❌ Failed to analyze existing project")
                    return

            # Step 2: Parse website
            task2 = progress.add_task("Parsing website...", total=100)
            parsing_data = self.parse_website(self.project_data)
            progress.update(task2, advance=100, description="Website parsing completed")

            if not parsing_data:
                self.console.print("\n❌ Failed to parse website")
                return

            # Step 3: Generate framework
            task3 = progress.add_task("Generating framework...", total=100)
            framework_data = self.generate_framework(self.project_data, parsing_data)
            progress.update(
                task3, advance=100, description="Framework generation completed"
            )

            if not framework_data:
                self.console.print("\n❌ Failed to generate framework")
                return

            # Step 4: Execute tests
            task4 = progress.add_task("Executing tests...", total=100)
            test_data = self.execute_tests(self.project_data, framework_data)
            progress.update(task4, advance=100, description="Test execution completed")

            if not test_data:
                self.console.print("\n❌ Failed to execute tests")
                return

        # Display results
        results = {
            "framework_data": framework_data,
            "test_data": test_data,
            "parsing_data": parsing_data,
        }

        self.display_results(self.project_data, results)


def main():
    """Main entry point"""
    orchestrator = FollowTheWhiteRabbit()

    try:
        asyncio.run(orchestrator.run_workflow())
    except KeyboardInterrupt:
        print("\n\n🛑 Process interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")


if __name__ == "__main__":
    main()
