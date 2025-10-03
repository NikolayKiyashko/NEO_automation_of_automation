#!/usr/bin/env python3
"""
NEO Framework v2.0 - Comprehensive Test Suite
Purpose: Full system validation with detailed reporting (2 hours)
"""

import asyncio
import aiohttp
import requests
import json
import time
import subprocess
import sys
import os
from datetime import datetime
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
import concurrent.futures
from pathlib import Path


# Color constants for console output
class Colors:
    RED = "\033[0;31m"
    GREEN = "\033[0;32m"
    YELLOW = "\033[1;33m"
    BLUE = "\033[0;34m"
    PURPLE = "\033[0;35m"
    CYAN = "\033[0;36m"
    WHITE = "\033[1;37m"
    BOLD = "\033[1m"
    NC = "\033[0m"  # No Color


@dataclass
class TestResult:
    """Test result data structure"""

    name: str
    category: str
    status: str  # PASS, FAIL, SKIP, ERROR
    duration: float
    details: Optional[str] = None
    error_message: Optional[str] = None
    metrics: Optional[Dict[str, Any]] = None


class NEOFrameworkTester:
    """Comprehensive NEO Framework testing suite"""

    def __init__(self):
        self.services = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001",
            "neo-generator": "http://localhost:8002",
            "neo-runner": "http://localhost:8003",
            "neo-ci": "http://localhost:8004",
        }

        self.test_results: List[TestResult] = []
        self.start_time = None

    def log_test(
        self,
        name: str,
        category: str,
        status: str,
        duration: float,
        details: str = None,
        error_message: str = None,
        metrics: Dict[str, Any] = None,
    ):
        """Log test result"""
        result = TestResult(
            name=name,
            category=category,
            status=status,
            duration=duration,
            details=details,
            error_message=error_message,
            metrics=metrics,
        )
        self.test_results.append(result)

        # Print result
        status_color = {
            "PASS": Colors.GREEN,
            "FAIL": Colors.RED,
            "SKIP": Colors.YELLOW,
            "ERROR": Colors.PURPLE,
        }.get(status, Colors.WHITE)

        status_symbol = {
            "PASS": "[PASS]",
            "FAIL": "[FAIL]",
            "SKIP": "[SKIP]",
            "ERROR": "[ERROR]",
        }.get(status, "[?]")
        print(
            f"{status_color}{status_symbol} {status}{Colors.NC} - {name} ({duration:.2f}s)"
        )

        if error_message:
            print(f"   {Colors.RED}Error: {error_message}{Colors.NC}")
        if details:
            print(f"   {Colors.CYAN}Details: {details}{Colors.NC}")

    async def test_service_health(self) -> Dict[str, TestResult]:
        """Test all service health endpoints"""
        print(f"\n{Colors.BLUE}=== Service Health Tests ==={Colors.NC}")

        health_results = {}

        async with aiohttp.ClientSession() as session:
            for service_name, base_url in self.services.items():
                start_time = time.time()

                try:
                    async with session.get(
                        f"{base_url}/health", timeout=10
                    ) as response:
                        duration = time.time() - start_time

                        if response.status == 200:
                            response_data = await response.json()
                            self.log_test(
                                f"{service_name} Health",
                                "health",
                                "PASS",
                                duration,
                                f"HTTP {response.status}",
                                metrics={
                                    "response_time": duration,
                                    "status_code": response.status,
                                },
                            )
                        else:
                            self.log_test(
                                f"{service_name} Health",
                                "health",
                                "FAIL",
                                duration,
                                f"HTTP {response.status}",
                                error_message=f"Unexpected status code: {response.status}",
                            )

                except asyncio.TimeoutError:
                    duration = time.time() - start_time
                    self.log_test(
                        f"{service_name} Health",
                        "health",
                        "FAIL",
                        duration,
                        error_message="Request timeout",
                    )
                except Exception as e:
                    duration = time.time() - start_time
                    self.log_test(
                        f"{service_name} Health",
                        "health",
                        "ERROR",
                        duration,
                        error_message=str(e),
                    )

        return health_results

    def test_api_functionality(self):
        """Test core API functionality"""
        print(f"\n{Colors.BLUE}=== API Functionality Tests ==={Colors.NC}")

        # Test NEO-Core AI Analysis
        start_time = time.time()
        try:
            response = requests.post(
                f"{self.services['neo-core']}/analyze-project",
                json={
                    "url": "https://httpbin.org",
                    "name": "Comprehensive test project",
                    "credentials": {"test_user": "demo", "test_password": "demo"},
                    "documentation": {"api_docs": "https://httpbin.org"},
                    "settings": {
                        "parsing_level": "basic",
                        "test_types": ["e2e", "api"],
                    },
                },
                timeout=30,
            )
            duration = time.time() - start_time

            if response.status_code == 200:
                data = response.json()
                self.log_test(
                    "NEO-Core AI Analysis",
                    "api",
                    "PASS",
                    duration,
                    f"Analysis completed with {len(data.get('recommendations', []))} recommendations",
                    metrics={
                        "response_time": duration,
                        "recommendations_count": len(data.get("recommendations", [])),
                    },
                )
            else:
                self.log_test(
                    "NEO-Core AI Analysis",
                    "api",
                    "FAIL",
                    duration,
                    error_message=f"HTTP {response.status_code}: {response.text[:200]}",
                )
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "NEO-Core AI Analysis", "api", "ERROR", duration, error_message=str(e)
            )

        # Test NEO-Parser Web Parsing
        start_time = time.time()
        try:
            response = requests.post(
                f"{self.services['neo-parser']}/parse-web",
                json={
                    "url": "https://httpbin.org/forms/post",
                    "parse_level": "comprehensive",
                    "extract_forms": True,
                    "extract_links": True,
                },
                timeout=30,
            )
            duration = time.time() - start_time

            if response.status_code == 200:
                data = response.json()
                forms_count = len(data.get("forms", []))
                links_count = len(data.get("links", []))
                self.log_test(
                    "NEO-Parser Web Parsing",
                    "api",
                    "PASS",
                    duration,
                    f"Parsed {forms_count} forms and {links_count} links",
                    metrics={
                        "response_time": duration,
                        "forms_count": forms_count,
                        "links_count": links_count,
                    },
                )
            else:
                self.log_test(
                    "NEO-Parser Web Parsing",
                    "api",
                    "FAIL",
                    duration,
                    error_message=f"HTTP {response.status_code}: {response.text[:200]}",
                )
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "NEO-Parser Web Parsing", "api", "ERROR", duration, error_message=str(e)
            )

        # Test NEO-Generator Test Generation
        start_time = time.time()
        try:
            response = requests.post(
                f"{self.services['neo-generator']}/generate-tests",
                json={
                    "stack": "python",
                    "test_type": "e2e",
                    "data": {
                        "name": "comprehensive_test_project",
                        "type": "web_application",
                        "pages": [
                            {
                                "name": "login",
                                "url": "/login",
                                "elements": ["username", "password", "submit"],
                            },
                            {
                                "name": "dashboard",
                                "url": "/dashboard",
                                "elements": ["menu", "content", "logout"],
                            },
                        ],
                        "test_plan": {
                            "scenarios": ["login_flow", "navigation", "logout"],
                            "coverage_level": "comprehensive",
                        },
                    },
                },
                timeout=60,
            )
            duration = time.time() - start_time

            if response.status_code == 200:
                data = response.json()
                test_files = data.get("generated_files", [])
                self.log_test(
                    "NEO-Generator Test Generation",
                    "api",
                    "PASS",
                    duration,
                    f"Generated {len(test_files)} test files",
                    metrics={
                        "response_time": duration,
                        "generated_files": len(test_files),
                    },
                )
            else:
                self.log_test(
                    "NEO-Generator Test Generation",
                    "api",
                    "FAIL",
                    duration,
                    error_message=f"HTTP {response.status_code}: {response.text[:200]}",
                )
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "NEO-Generator Test Generation",
                "api",
                "ERROR",
                duration,
                error_message=str(e),
            )

    def test_performance_benchmarks(self):
        """Test performance benchmarks"""
        print(f"\n{Colors.BLUE}=== Performance Benchmark Tests ==={Colors.NC}")

        # Test concurrent requests
        start_time = time.time()
        try:

            def make_request(service_url):
                try:
                    response = requests.get(f"{service_url}/health", timeout=5)
                    return response.status_code == 200
                except:
                    return False

            # Test with 20 concurrent requests
            with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
                futures = []
                for _ in range(100):  # 100 total requests
                    for service_url in self.services.values():
                        future = executor.submit(make_request, service_url)
                        futures.append(future)

                results = [
                    future.result()
                    for future in concurrent.futures.as_completed(futures)
                ]

            duration = time.time() - start_time
            success_rate = sum(results) / len(results)
            throughput = len(results) / duration

            if success_rate >= 0.95:  # 95% success rate
                self.log_test(
                    "Concurrent Request Handling",
                    "performance",
                    "PASS",
                    duration,
                    f"Success rate: {success_rate:.1%}, Throughput: {throughput:.1f} req/s",
                    metrics={
                        "success_rate": success_rate,
                        "throughput": throughput,
                        "total_requests": len(results),
                    },
                )
            else:
                self.log_test(
                    "Concurrent Request Handling",
                    "performance",
                    "FAIL",
                    duration,
                    f"Success rate: {success_rate:.1%} (below 95% threshold)",
                    error_message=f"Low success rate: {success_rate:.1%}",
                )
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Concurrent Request Handling",
                "performance",
                "ERROR",
                duration,
                error_message=str(e),
            )

    def test_integration_workflows(self):
        """Test end-to-end integration workflows"""
        print(f"\n{Colors.BLUE}=== Integration Workflow Tests ==={Colors.NC}")

        # Test Core -> Parser integration
        start_time = time.time()
        try:
            # First, get project analysis from Core
            core_response = requests.post(
                f"{self.services['neo-core']}/analyze-project",
                json={
                    "url": "https://httpbin.org/get",
                    "name": "Integration test project",
                    "settings": {"parsing_level": "basic", "test_types": ["e2e"]},
                },
                timeout=30,
            )

            if core_response.status_code == 200:
                # Then use the analysis to trigger parsing
                parser_response = requests.post(
                    f"{self.services['neo-parser']}/parse-web",
                    json={"url": "https://httpbin.org/get", "parse_level": "basic"},
                    timeout=30,
                )

                duration = time.time() - start_time

                if parser_response.status_code == 200:
                    self.log_test(
                        "Core -> Parser Integration",
                        "integration",
                        "PASS",
                        duration,
                        "Successfully chained Core analysis with Parser execution",
                    )
                else:
                    self.log_test(
                        "Core -> Parser Integration",
                        "integration",
                        "FAIL",
                        duration,
                        error_message=f"Parser request failed: HTTP {parser_response.status_code}",
                    )
            else:
                duration = time.time() - start_time
                self.log_test(
                    "Core -> Parser Integration",
                    "integration",
                    "FAIL",
                    duration,
                    error_message=f"Core request failed: HTTP {core_response.status_code}",
                )
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Core -> Parser Integration",
                "integration",
                "ERROR",
                duration,
                error_message=str(e),
            )

    def test_framework_orchestrator(self):
        """Test framework orchestrator functionality"""
        print(f"\n{Colors.BLUE}=== Framework Orchestrator Tests ==={Colors.NC}")

        # Test orchestrator health command
        start_time = time.time()
        try:
            result = subprocess.run(
                [sys.executable, "neo_framework_orchestrator.py", "health"],
                capture_output=True,
                text=True,
                timeout=30,
            )
            duration = time.time() - start_time

            if result.returncode == 0:
                self.log_test(
                    "Orchestrator Health Command",
                    "orchestrator",
                    "PASS",
                    duration,
                    "Health command executed successfully",
                )
            else:
                self.log_test(
                    "Orchestrator Health Command",
                    "orchestrator",
                    "FAIL",
                    duration,
                    error_message=f"Exit code {result.returncode}: {result.stderr}",
                )
        except subprocess.TimeoutExpired:
            duration = time.time() - start_time
            self.log_test(
                "Orchestrator Health Command",
                "orchestrator",
                "FAIL",
                duration,
                error_message="Command timeout",
            )
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Orchestrator Health Command",
                "orchestrator",
                "ERROR",
                duration,
                error_message=str(e),
            )

    def test_qa_system(self):
        """Test QA system functionality"""
        print(f"\n{Colors.BLUE}=== QA System Tests ==={Colors.NC}")

        # Check if simple QA runner exists
        qa_runner_path = Path("framework_tests/simple_qa_runner.py")
        if qa_runner_path.exists():
            start_time = time.time()
            try:
                result = subprocess.run(
                    [sys.executable, "simple_qa_runner.py", "--integration-only"],
                    capture_output=True,
                    text=True,
                    timeout=60,
                    cwd="framework_tests",
                )
                duration = time.time() - start_time

                if result.returncode == 0:
                    self.log_test(
                        "QA Integration Tests",
                        "qa",
                        "PASS",
                        duration,
                        "QA integration tests completed successfully",
                    )
                else:
                    self.log_test(
                        "QA Integration Tests",
                        "qa",
                        "FAIL",
                        duration,
                        error_message=f"QA tests failed: {result.stderr[:200]}",
                    )
            except subprocess.TimeoutExpired:
                duration = time.time() - start_time
                self.log_test(
                    "QA Integration Tests",
                    "qa",
                    "FAIL",
                    duration,
                    error_message="QA tests timeout",
                )
            except Exception as e:
                duration = time.time() - start_time
                self.log_test(
                    "QA Integration Tests",
                    "qa",
                    "ERROR",
                    duration,
                    error_message=str(e),
                )
        else:
            self.log_test(
                "QA Integration Tests", "qa", "SKIP", 0, "QA runner not found"
            )

    def generate_comprehensive_report(self) -> Dict[str, Any]:
        """Generate comprehensive test report"""

        # Calculate statistics
        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results if r.status == "PASS"])
        failed_tests = len([r for r in self.test_results if r.status == "FAIL"])
        error_tests = len([r for r in self.test_results if r.status == "ERROR"])
        skipped_tests = len([r for r in self.test_results if r.status == "SKIP"])

        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0

        # Group results by category
        results_by_category = {}
        for result in self.test_results:
            category = result.category
            if category not in results_by_category:
                results_by_category[category] = []
            results_by_category[category].append(result)

        # Calculate category statistics
        category_stats = {}
        for category, results in results_by_category.items():
            category_passed = len([r for r in results if r.status == "PASS"])
            category_total = len(results)
            category_success_rate = (
                (category_passed / category_total * 100) if category_total > 0 else 0
            )

            category_stats[category] = {
                "total": category_total,
                "passed": category_passed,
                "failed": len([r for r in results if r.status == "FAIL"]),
                "error": len([r for r in results if r.status == "ERROR"]),
                "skipped": len([r for r in results if r.status == "SKIP"]),
                "success_rate": category_success_rate,
            }

        # Determine overall grade
        if success_rate >= 95:
            grade = "EXCELLENT"
        elif success_rate >= 85:
            grade = "GOOD"
        elif success_rate >= 70:
            grade = "ACCEPTABLE"
        else:
            grade = "NEEDS_IMPROVEMENT"

        report = {
            "timestamp": datetime.now().isoformat(),
            "framework_version": "2.0.0",
            "test_suite_version": "1.0.0",
            "execution_time": time.time() - self.start_time if self.start_time else 0,
            "summary": {
                "total_tests": total_tests,
                "passed": passed_tests,
                "failed": failed_tests,
                "error": error_tests,
                "skipped": skipped_tests,
                "success_rate": success_rate,
                "grade": grade,
            },
            "category_statistics": category_stats,
            "detailed_results": [asdict(result) for result in self.test_results],
            "recommendations": self._generate_recommendations(),
        }

        return report

    def _generate_recommendations(self) -> List[str]:
        """Generate recommendations based on test results"""
        recommendations = []

        failed_results = [r for r in self.test_results if r.status in ["FAIL", "ERROR"]]

        if not failed_results:
            recommendations.append(
                "All tests passed! Framework is ready for production use."
            )
            return recommendations

        # Analyze failure patterns
        health_failures = [r for r in failed_results if r.category == "health"]
        api_failures = [r for r in failed_results if r.category == "api"]
        performance_failures = [
            r for r in failed_results if r.category == "performance"
        ]
        integration_failures = [
            r for r in failed_results if r.category == "integration"
        ]

        if health_failures:
            recommendations.append(
                f"Fix service health issues: {len(health_failures)} services not responding properly"
            )

        if api_failures:
            recommendations.append(
                f"Resolve API functionality issues: {len(api_failures)} API endpoints failing"
            )

        if performance_failures:
            recommendations.append(
                "Optimize system performance: concurrent request handling below threshold"
            )

        if integration_failures:
            recommendations.append(
                "Fix service integration issues: services not communicating properly"
            )

        # General recommendations
        if len(failed_results) > len(self.test_results) * 0.3:  # More than 30% failures
            recommendations.append("Consider system restart or configuration review")

        return recommendations

    async def run_comprehensive_test_suite(self):
        """Run the complete comprehensive test suite"""
        print(
            f"{Colors.WHITE}{Colors.BOLD}[START] NEO Framework v2.0 - Comprehensive Test Suite{Colors.NC}"
        )
        print(f"{Colors.WHITE}{'='*60}{Colors.NC}")

        self.start_time = time.time()

        # Run all test categories
        await self.test_service_health()
        self.test_api_functionality()
        self.test_performance_benchmarks()
        self.test_integration_workflows()
        self.test_framework_orchestrator()
        self.test_qa_system()

        # Generate and display report
        report = self.generate_comprehensive_report()

        # Display summary
        print(f"\n{Colors.WHITE}{Colors.BOLD}=== Test Summary ==={Colors.NC}")
        summary = report["summary"]

        print(f"Total Tests: {summary['total_tests']}")
        print(f"{Colors.GREEN}Passed: {summary['passed']}{Colors.NC}")
        print(f"{Colors.RED}Failed: {summary['failed']}{Colors.NC}")
        print(f"{Colors.PURPLE}Error: {summary['error']}{Colors.NC}")
        print(f"{Colors.YELLOW}Skipped: {summary['skipped']}{Colors.NC}")
        print(
            f"Success Rate: {Colors.GREEN if summary['success_rate'] >= 90 else Colors.YELLOW if summary['success_rate'] >= 70 else Colors.RED}{summary['success_rate']:.1f}%{Colors.NC}"
        )
        print(
            f"Grade: {Colors.GREEN if summary['grade'] in ['EXCELLENT', 'GOOD'] else Colors.YELLOW if summary['grade'] == 'ACCEPTABLE' else Colors.RED}{summary['grade']}{Colors.NC}"
        )

        # Display category breakdown
        print(f"\n{Colors.WHITE}{Colors.BOLD}=== Category Breakdown ==={Colors.NC}")
        for category, stats in report["category_statistics"].items():
            print(
                f"{category.title()}: {stats['passed']}/{stats['total']} ({stats['success_rate']:.1f}%)"
            )

        # Display recommendations
        if report["recommendations"]:
            print(f"\n{Colors.WHITE}{Colors.BOLD}=== Recommendations ==={Colors.NC}")
            for i, rec in enumerate(report["recommendations"], 1):
                print(f"{i}. {rec}")

        # Save detailed report
        # Ensure results directory exists
        results_dir = Path("testing_scripts/results/comprehensive")
        results_dir.mkdir(parents=True, exist_ok=True)

        report_filename = (
            results_dir
            / f"comprehensive_test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        with open(report_filename, "w") as f:
            json.dump(report, f, indent=2)

        print(f"\n[REPORT] Detailed report saved to: {report_filename}")

        # Return appropriate exit code
        if summary["success_rate"] >= 90:
            print(
                f"\n[SUCCESS] {Colors.GREEN}COMPREHENSIVE TEST PASSED{Colors.NC} - Framework is ready for production!"
            )
            return 0
        elif summary["success_rate"] >= 70:
            print(
                f"\n[WARNING] {Colors.YELLOW}COMPREHENSIVE TEST PARTIAL{Colors.NC} - Some issues detected"
            )
            return 1
        else:
            print(
                f"\n[FAILED] {Colors.RED}COMPREHENSIVE TEST FAILED{Colors.NC} - Significant issues require attention"
            )
            return 2


async def main():
    """Main entry point"""
    tester = NEOFrameworkTester()
    exit_code = await tester.run_comprehensive_test_suite()
    sys.exit(exit_code)


if __name__ == "__main__":
    asyncio.run(main())
