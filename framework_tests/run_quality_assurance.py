"""
NEO Framework - Quality Assurance Runner
Main script to run comprehensive quality assurance tests
"""

import os
import sys
import subprocess
import time
import json
import argparse
from pathlib import Path
from typing import Dict, Any, List
import docker
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich import print as rprint


class QualityAssuranceRunner:
    """Main Quality Assurance test runner"""
    
    def __init__(self):
        self.console = Console()
        self.test_results = {}
        self.start_time = None
        self.docker_client = None
        
        try:
            self.docker_client = docker.from_env()
        except:
            self.console.print("[WARNING] Docker not available - some tests may be skipped", style="yellow")
    
    def setup_test_environment(self):
        """Set up test environment"""
        
        self.console.print("\n[SETUP] Setting up test environment...", style="blue bold")
        
        # Install test dependencies
        self.console.print("[INSTALL] Installing test dependencies...")
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], capture_output=True, text=True)
        
        if result.returncode != 0:
            self.console.print(f"[FAIL] Failed to install dependencies: {result.stderr}", style="red")
            return False
        
        # Check if NEO services are running
        self.console.print("[CHECK] Checking NEO services...")
        services_status = self.check_services_status()
        
        if not any(services_status.values()):
            self.console.print("[WARN] No NEO services are running. Starting services...", style="yellow")
            
            if self.docker_client:
                try:
                    # Try to start services using docker-compose
                    result = subprocess.run([
                        "docker-compose", "up", "-d"
                    ], cwd="..", capture_output=True, text=True)
                    
                    if result.returncode == 0:
                        self.console.print("[OK] Services started successfully", style="green")
                        
                        # Wait for services to be ready
                        self.console.print("⏳ Waiting for services to be ready...")
                        time.sleep(30)
                    else:
                        self.console.print("[WARN] Failed to start services with docker-compose", style="yellow")
                        
                except Exception as e:
                    self.console.print(f"[WARN] Could not start services: {e}", style="yellow")
        
        return True
    
    def check_services_status(self) -> Dict[str, bool]:
        """Check status of all NEO services"""
        
        import requests
        
        services = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001",
            "neo-generator": "http://localhost:8002",
            "neo-runner": "http://localhost:8003",
            "neo-ci": "http://localhost:8004"
        }
        
        status = {}
        
        for service, url in services.items():
            try:
                response = requests.get(f"{url}/health", timeout=5)
                status[service] = response.status_code == 200
            except:
                status[service] = False
        
        return status
    
    def run_integration_tests(self) -> Dict[str, Any]:
        """Run integration tests"""
        
        self.console.print("\n[INTEGRATION] Running Integration Tests...", style="blue bold")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console,
        ) as progress:
            task = progress.add_task("Running integration tests...", total=None)
            
            result = subprocess.run([
                sys.executable, "-m", "pytest", "test_integration.py", 
                "-v", "--tb=short", "--json-report", "--json-report-file=integration_results.json"
            ], capture_output=True, text=True)
            
            progress.update(task, completed=True)
        
        # Parse results
        try:
            with open("integration_results.json") as f:
                integration_data = json.load(f)
            
            return {
                "passed": result.returncode == 0,
                "summary": integration_data.get("summary", {}),
                "duration": integration_data.get("duration", 0),
                "details": integration_data
            }
        except:
            return {
                "passed": result.returncode == 0,
                "error": result.stderr,
                "stdout": result.stdout
            }
    
    def run_security_tests(self) -> Dict[str, Any]:
        """Run security tests"""
        
        self.console.print("\n🔒 Running Security Tests...", style="blue bold")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console,
        ) as progress:
            task = progress.add_task("Running security tests...", total=None)
            
            result = subprocess.run([
                sys.executable, "-m", "pytest", "test_security.py",
                "-v", "--tb=short", "-m", "security", 
                "--json-report", "--json-report-file=security_results.json"
            ], capture_output=True, text=True)
            
            progress.update(task, completed=True)
        
        try:
            with open("security_results.json") as f:
                security_data = json.load(f)
            
            return {
                "passed": result.returncode == 0,
                "summary": security_data.get("summary", {}),
                "duration": security_data.get("duration", 0),
                "details": security_data
            }
        except:
            return {
                "passed": result.returncode == 0,
                "error": result.stderr,
                "stdout": result.stdout
            }
    
    def run_performance_tests(self) -> Dict[str, Any]:
        """Run performance tests"""
        
        self.console.print("\n⚡ Running Performance Tests...", style="blue bold")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console,
        ) as progress:
            task = progress.add_task("Running performance tests...", total=None)
            
            result = subprocess.run([
                sys.executable, "-m", "pytest", "test_performance.py",
                "-v", "--tb=short", "-m", "performance",
                "--json-report", "--json-report-file=performance_results.json"
            ], capture_output=True, text=True)
            
            progress.update(task, completed=True)
        
        try:
            with open("performance_results.json") as f:
                performance_data = json.load(f)
            
            return {
                "passed": result.returncode == 0,
                "summary": performance_data.get("summary", {}),
                "duration": performance_data.get("duration", 0),
                "details": performance_data
            }
        except:
            return {
                "passed": result.returncode == 0,
                "error": result.stderr,
                "stdout": result.stdout
            }
    
    def run_quality_gates(self) -> Dict[str, Any]:
        """Run quality gates validation"""
        
        self.console.print("\n🚪 Running Quality Gates...", style="blue bold")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console,
        ) as progress:
            task = progress.add_task("Running quality gates...", total=None)
            
            result = subprocess.run([
                sys.executable, "quality_gates.py"
            ], capture_output=True, text=True)
            
            progress.update(task, completed=True)
        
        try:
            with open("quality_gates_results.json") as f:
                quality_data = json.load(f)
            
            return quality_data
        except:
            return {
                "gates_passed": result.returncode == 0,
                "error": result.stderr,
                "stdout": result.stdout
            }
    
    def generate_comprehensive_report(self) -> Dict[str, Any]:
        """Generate comprehensive QA report"""
        
        total_duration = time.time() - self.start_time
        
        # Calculate overall scores
        test_suites = ["integration", "security", "performance", "quality_gates"]
        passed_suites = sum(1 for suite in test_suites if self.test_results.get(suite, {}).get("passed", False))
        overall_pass_rate = passed_suites / len(test_suites)
        
        # Collect test counts
        total_tests = 0
        passed_tests = 0
        
        for suite in ["integration", "security", "performance"]:
            if suite in self.test_results:
                summary = self.test_results[suite].get("summary", {})
                total_tests += summary.get("total", 0)
                passed_tests += summary.get("passed", 0)
        
        # Quality gates score
        quality_score = self.test_results.get("quality_gates", {}).get("overall_quality_score", 0)
        
        report = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "framework_version": "v2.1.0",
            "qa_suite_version": "1.0.0",
            "execution_time": total_duration,
            "overall_results": {
                "pass_rate": overall_pass_rate,
                "quality_score": quality_score,
                "total_tests": total_tests,
                "passed_tests": passed_tests,
                "test_suites_passed": passed_suites,
                "total_test_suites": len(test_suites)
            },
            "test_results": self.test_results,
            "grade": (
                "EXCELLENT" if overall_pass_rate >= 0.9 and quality_score >= 0.9 else
                "GOOD" if overall_pass_rate >= 0.8 and quality_score >= 0.8 else
                "ACCEPTABLE" if overall_pass_rate >= 0.7 and quality_score >= 0.7 else
                "NEEDS_IMPROVEMENT"
            ),
            "recommendations": self.generate_recommendations()
        }
        
        return report
    
    def generate_recommendations(self) -> List[str]:
        """Generate improvement recommendations"""
        
        recommendations = []
        
        # Check integration tests
        if not self.test_results.get("integration", {}).get("passed", False):
            recommendations.append("Fix integration test failures - services may not be communicating properly")
        
        # Check security tests
        if not self.test_results.get("security", {}).get("passed", False):
            recommendations.append("Address security vulnerabilities identified in security tests")
        
        # Check performance tests
        if not self.test_results.get("performance", {}).get("passed", False):
            recommendations.append("Optimize performance - response times or throughput below thresholds")
        
        # Check quality gates
        quality_gates = self.test_results.get("quality_gates", {})
        if not quality_gates.get("gates_passed", False):
            recommendations.append("Improve code quality metrics - coverage, maintainability, or security scores low")
        
        # Quality-specific recommendations
        if quality_gates.get("overall_quality_score", 0) < 0.8:
            recommendations.append("Focus on code quality improvements - documentation, testing, and maintainability")
        
        if not recommendations:
            recommendations.append("Excellent work! All quality gates passed. Consider advanced optimizations.")
        
        return recommendations
    
    def display_results(self, report: Dict[str, Any]):
        """Display results in a nice format"""
        
        # Overall results panel
        overall = report["overall_results"]
        
        overall_panel = Panel(
            f"""
[TARGET] Overall Pass Rate: {overall['pass_rate']:.1%}
[STATS] Quality Score: {overall['quality_score']:.1%}
🧪 Tests: {overall['passed_tests']}/{overall['total_tests']} passed
📦 Test Suites: {overall['test_suites_passed']}/{overall['total_test_suites']} passed
⏱️ Execution Time: {report['execution_time']:.1f}s
🏆 Grade: {report['grade']}
            """.strip(),
            title="NEO Framework QA Results",
            style="green" if report['grade'] in ["EXCELLENT", "GOOD"] else "yellow"
        )
        
        self.console.print(overall_panel)
        
        # Detailed results table
        table = Table(title="Test Suite Results")
        table.add_column("Test Suite", style="cyan")
        table.add_column("Status", style="magenta")
        table.add_column("Tests", style="green")
        table.add_column("Duration", style="blue")
        table.add_column("Details", style="white")
        
        test_suites = {
            "integration": "Integration Tests",
            "security": "Security Tests", 
            "performance": "Performance Tests",
            "quality_gates": "Quality Gates"
        }
        
        for suite_key, suite_name in test_suites.items():
            if suite_key in self.test_results:
                result = self.test_results[suite_key]
                
                status = "[OK] PASSED" if result.get("passed", False) else "[FAIL] FAILED"
                
                if suite_key == "quality_gates":
                    tests = f"Score: {result.get('overall_quality_score', 0):.1%}"
                    duration = f"{result.get('execution_time', 0):.1f}s"
                else:
                    summary = result.get("summary", {})
                    tests = f"{summary.get('passed', 0)}/{summary.get('total', 0)}"
                    duration = f"{result.get('duration', 0):.1f}s"
                
                details = "OK" if result.get("passed", False) else "Check logs"
                
                table.add_row(suite_name, status, tests, duration, details)
        
        self.console.print(table)
        
        # Recommendations
        if report["recommendations"]:
            rprint("\n[INFO] [bold blue]Recommendations:[/bold blue]")
            for i, rec in enumerate(report["recommendations"], 1):
                rprint(f"  {i}. {rec}")
    
    def run_full_qa_suite(self, skip_setup: bool = False) -> Dict[str, Any]:
        """Run complete Quality Assurance suite"""
        
        self.start_time = time.time()
        
        self.console.print(Panel(
            "NEO Framework - Quality Assurance Suite v1.0.0\n"
            "Comprehensive testing for enterprise-grade validation",
            title="🧪 Quality Assurance",
            style="blue bold"
        ))
        
        # Setup environment
        if not skip_setup:
            if not self.setup_test_environment():
                self.console.print("[FAIL] Environment setup failed", style="red")
                return {"error": "Environment setup failed"}
        
        # Run test suites
        self.console.print("\n[START] Starting comprehensive test execution...\n")
        
        # Integration tests
        self.test_results["integration"] = self.run_integration_tests()
        
        # Security tests
        self.test_results["security"] = self.run_security_tests()
        
        # Performance tests
        self.test_results["performance"] = self.run_performance_tests()
        
        # Quality gates
        self.test_results["quality_gates"] = self.run_quality_gates()
        
        # Generate comprehensive report
        report = self.generate_comprehensive_report()
        
        # Display results
        self.display_results(report)
        
        # Save detailed report
        with open("qa_comprehensive_report.json", "w") as f:
            json.dump(report, f, indent=2)
        
        self.console.print(f"\n📄 Detailed report saved to qa_comprehensive_report.json")
        
        return report


def main():
    """Main entry point"""
    
    parser = argparse.ArgumentParser(description="NEO Framework Quality Assurance Suite")
    parser.add_argument("--skip-setup", action="store_true", help="Skip environment setup")
    parser.add_argument("--integration-only", action="store_true", help="Run only integration tests")
    parser.add_argument("--security-only", action="store_true", help="Run only security tests")
    parser.add_argument("--performance-only", action="store_true", help="Run only performance tests")
    parser.add_argument("--quality-gates-only", action="store_true", help="Run only quality gates")
    
    args = parser.parse_args()
    
    runner = QualityAssuranceRunner()
    
    if args.integration_only:
        result = runner.run_integration_tests()
        print(json.dumps(result, indent=2))
    elif args.security_only:
        result = runner.run_security_tests()
        print(json.dumps(result, indent=2))
    elif args.performance_only:
        result = runner.run_performance_tests()
        print(json.dumps(result, indent=2))
    elif args.quality_gates_only:
        result = runner.run_quality_gates()
        print(json.dumps(result, indent=2))
    else:
        # Run full suite
        report = runner.run_full_qa_suite(skip_setup=args.skip_setup)
        
        # Exit with appropriate code
        if report.get("grade") in ["EXCELLENT", "GOOD"]:
            exit(0)
        else:
            exit(1)


if __name__ == "__main__":
    main()
