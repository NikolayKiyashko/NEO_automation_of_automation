#!/usr/bin/env python3
"""
NEO Framework v2.0 - Master Test Runner
Purpose: Run all testing scenarios with a single command
"""

import subprocess
import sys
import os
import time
import json
import argparse
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List

class Colors:
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    PURPLE = '\033[0;35m'
    CYAN = '\033[0;36m'
    WHITE = '\033[1;37m'
    BOLD = '\033[1m'
    NC = '\033[0m'

class NEOMasterTestRunner:
    """Master test runner for all NEO Framework tests"""
    
    def __init__(self):
        self.test_results = {}
        self.start_time = None
        
    def run_command(self, command: List[str], description: str, timeout: int = 300) -> Dict[str, Any]:
        """Run a command and return results"""
        
        print(f"\n{Colors.BLUE}[START] {description}{Colors.NC}")
        print(f"Command: {' '.join(command)}")
        print("-" * 50)
        
        start_time = time.time()
        
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=os.getcwd()
            )
            
            duration = time.time() - start_time
            success = result.returncode == 0
            
            print(f"Duration: {duration:.1f}s")
            print(f"Exit Code: {result.returncode}")
            
            if success:
                print(f"{Colors.GREEN}[OK] SUCCESS{Colors.NC}")
            else:
                print(f"{Colors.RED}[FAIL] FAILED{Colors.NC}")
                if result.stderr:
                    print(f"{Colors.RED}Error Output:{Colors.NC}")
                    print(result.stderr[:1000])  # Limit error output
            
            return {
                "command": ' '.join(command),
                "description": description,
                "success": success,
                "duration": duration,
                "exit_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr
            }
            
        except subprocess.TimeoutExpired:
            duration = time.time() - start_time
            print(f"{Colors.RED}⏰ TIMEOUT after {timeout}s{Colors.NC}")
            
            return {
                "command": ' '.join(command),
                "description": description,
                "success": False,
                "duration": duration,
                "exit_code": -1,
                "error": "Command timeout"
            }
            
        except Exception as e:
            duration = time.time() - start_time
            print(f"{Colors.RED}💥 ERROR: {str(e)}{Colors.NC}")
            
            return {
                "command": ' '.join(command),
                "description": description,
                "success": False,
                "duration": duration,
                "exit_code": -1,
                "error": str(e)
            }
    
    def run_quick_test(self) -> Dict[str, Any]:
        """Run quick smoke test"""
        
        # Make script executable
        quick_test_script = Path("testing_scripts/quick_test.sh")
        if quick_test_script.exists():
            os.chmod(quick_test_script, 0o755)
            return self.run_command(
                ["bash", str(quick_test_script)],
                "Quick Smoke Test (30 minutes)",
                timeout=1800
            )
        else:
            return {
                "description": "Quick Smoke Test",
                "success": False,
                "error": "quick_test.sh not found"
            }
    
    def run_comprehensive_test(self) -> Dict[str, Any]:
        """Run comprehensive test suite"""
        
        comprehensive_test_script = Path("testing_scripts/comprehensive_test.py")
        if comprehensive_test_script.exists():
            return self.run_command(
                [sys.executable, str(comprehensive_test_script)],
                "Comprehensive Test Suite (2 hours)",
                timeout=7200
            )
        else:
            return {
                "description": "Comprehensive Test Suite",
                "success": False,
                "error": "comprehensive_test.py not found"
            }
    
    def run_load_test(self, test_type: str = "both", concurrent_users: int = 50) -> Dict[str, Any]:
        """Run load testing"""
        
        load_test_script = Path("testing_scripts/load_test.py")
        if load_test_script.exists():
            return self.run_command(
                [sys.executable, str(load_test_script), 
                 "--test-type", test_type,
                 "--concurrent-users", str(concurrent_users),
                 "--duration", "300"],
                f"Load Test ({test_type}, {concurrent_users} users)",
                timeout=1800
            )
        else:
            return {
                "description": "Load Test",
                "success": False,
                "error": "load_test.py not found"
            }
    
    def run_qa_suite(self) -> Dict[str, Any]:
        """Run QA test suite"""
        
        qa_runner_path = Path("framework_tests/run_quality_assurance.py")
        if qa_runner_path.exists():
            return self.run_command(
                [sys.executable, str(qa_runner_path)],
                "Quality Assurance Suite",
                timeout=3600
            )
        else:
            return {
                "description": "Quality Assurance Suite",
                "success": False,
                "error": "QA runner not found"
            }
    
    def run_performance_analysis(self) -> Dict[str, Any]:
        """Run performance analysis"""
        
        perf_manager_path = Path("performance_optimization/performance_manager.py")
        if perf_manager_path.exists():
            return self.run_command(
                [sys.executable, str(perf_manager_path), "benchmark", "--iterations", "3"],
                "Performance Benchmark Analysis",
                timeout=1800
            )
        else:
            return {
                "description": "Performance Analysis",
                "success": False,
                "error": "Performance manager not found"
            }
    
    def run_framework_validation(self) -> Dict[str, Any]:
        """Run framework orchestrator validation"""
        
        orchestrator_path = Path("neo_framework_orchestrator.py")
        if orchestrator_path.exists():
            return self.run_command(
                [sys.executable, str(orchestrator_path), "validate"],
                "Framework Orchestrator Validation",
                timeout=1800
            )
        else:
            return {
                "description": "Framework Validation",
                "success": False,
                "error": "Framework orchestrator not found"
            }
    
    def generate_master_report(self) -> Dict[str, Any]:
        """Generate comprehensive master test report"""
        
        total_tests = len(self.test_results)
        successful_tests = len([r for r in self.test_results.values() if r.get("success", False)])
        failed_tests = total_tests - successful_tests
        
        total_duration = sum([r.get("duration", 0) for r in self.test_results.values()])
        
        # Calculate overall grade
        success_rate = successful_tests / total_tests if total_tests > 0 else 0
        
        if success_rate >= 0.9:
            overall_grade = "EXCELLENT"
        elif success_rate >= 0.8:
            overall_grade = "GOOD"
        elif success_rate >= 0.6:
            overall_grade = "ACCEPTABLE"
        else:
            overall_grade = "NEEDS_IMPROVEMENT"
        
        # Generate recommendations
        recommendations = []
        
        failed_test_names = [name for name, result in self.test_results.items() if not result.get("success", False)]
        
        if "Quick Smoke Test" in failed_test_names:
            recommendations.append("Fix basic service health issues - framework may not be running properly")
        
        if "Comprehensive Test Suite" in failed_test_names:
            recommendations.append("Address comprehensive test failures - core functionality issues detected")
        
        if "Load Test" in failed_test_names:
            recommendations.append("Optimize system performance - load testing revealed scalability issues")
        
        if "Quality Assurance Suite" in failed_test_names:
            recommendations.append("Improve code quality - QA tests detected quality issues")
        
        if not recommendations:
            recommendations.append("All tests passed! Framework is production-ready and performing excellently!")
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "framework_version": "2.0.0",
            "master_test_summary": {
                "total_test_suites": total_tests,
                "successful_test_suites": successful_tests,
                "failed_test_suites": failed_tests,
                "success_rate": success_rate,
                "overall_grade": overall_grade,
                "total_execution_time": total_duration
            },
            "test_suite_results": self.test_results,
            "recommendations": recommendations,
            "next_steps": self._generate_next_steps(overall_grade, failed_test_names)
        }
        
        return report
    
    def _generate_next_steps(self, grade: str, failed_tests: List[str]) -> List[str]:
        """Generate next steps based on test results"""
        
        if grade == "EXCELLENT":
            return [
                "Framework is ready for production deployment",
                "Consider setting up continuous monitoring",
                "Schedule regular performance reviews",
                "Plan for scaling if needed"
            ]
        elif grade == "GOOD":
            return [
                "Address minor issues identified in failed tests",
                "Framework is mostly ready for production",
                "Monitor performance in staging environment",
                "Plan fixes for non-critical issues"
            ]
        elif grade == "ACCEPTABLE":
            return [
                "Fix critical issues before production deployment",
                "Re-run failed test suites after fixes",
                "Consider additional testing in staging",
                "Review system resources and scaling"
            ]
        else:
            return [
                "Do not deploy to production - significant issues detected",
                "Fix all failed test suites",
                "Review system architecture and configuration",
                "Re-run complete test suite after fixes"
            ]
    
    def display_summary(self, report: Dict[str, Any]):
        """Display test summary"""
        
        print(f"\n{Colors.WHITE}{Colors.BOLD}[TARGET] NEO Framework v2.0 - Master Test Results{Colors.NC}")
        print("=" * 60)
        
        summary = report["master_test_summary"]
        
        print(f"Test Suites Executed: {summary['total_test_suites']}")
        print(f"{Colors.GREEN}Successful: {summary['successful_test_suites']}{Colors.NC}")
        print(f"{Colors.RED}Failed: {summary['failed_test_suites']}{Colors.NC}")
        print(f"Success Rate: {summary['success_rate']:.1%}")
        print(f"Total Execution Time: {summary['total_execution_time']:.1f} seconds ({summary['total_execution_time']/60:.1f} minutes)")
        
        # Grade with color
        grade_color = {
            "EXCELLENT": Colors.GREEN,
            "GOOD": Colors.CYAN,
            "ACCEPTABLE": Colors.YELLOW,
            "NEEDS_IMPROVEMENT": Colors.RED
        }.get(summary['overall_grade'], Colors.WHITE)
        
        print(f"Overall Grade: {grade_color}{summary['overall_grade']}{Colors.NC}")
        
        # Test suite breakdown
        print(f"\n{Colors.WHITE}{Colors.BOLD}[STATS] Test Suite Breakdown{Colors.NC}")
        print("-" * 40)
        
        for test_name, result in self.test_results.items():
            status_color = Colors.GREEN if result.get("success", False) else Colors.RED
            status_icon = "[OK]" if result.get("success", False) else "[FAIL]"
            duration = result.get("duration", 0)
            
            print(f"{status_icon} {status_color}{test_name}{Colors.NC} ({duration:.1f}s)")
        
        # Recommendations
        if report["recommendations"]:
            print(f"\n{Colors.WHITE}{Colors.BOLD}💡 Recommendations{Colors.NC}")
            print("-" * 20)
            for i, rec in enumerate(report["recommendations"], 1):
                print(f"{i}. {rec}")
        
        # Next steps
        if report["next_steps"]:
            print(f"\n{Colors.WHITE}{Colors.BOLD}[START] Next Steps{Colors.NC}")
            print("-" * 15)
            for i, step in enumerate(report["next_steps"], 1):
                print(f"{i}. {step}")

def main():
    """Main entry point"""
    
    parser = argparse.ArgumentParser(description="NEO Framework Master Test Runner")
    parser.add_argument("--test-suite", choices=["quick", "comprehensive", "load", "qa", "performance", "validation", "all"], 
                       default="all", help="Test suite to run")
    parser.add_argument("--load-test-users", type=int, default=50, help="Concurrent users for load test")
    parser.add_argument("--skip-long-tests", action="store_true", help="Skip long-running tests")
    parser.add_argument("--output", default="master_test_report.json", help="Output report filename")
    
    args = parser.parse_args()
    
    runner = NEOMasterTestRunner()
    runner.start_time = time.time()
    
    print(f"{Colors.WHITE}{Colors.BOLD}[START] NEO Framework v2.0 - Master Test Runner{Colors.NC}")
    print(f"Starting comprehensive testing suite...")
    print(f"Test Suite: {args.test_suite}")
    print("=" * 60)
    
    try:
        # Run selected test suites
        if args.test_suite in ["quick", "all"]:
            runner.test_results["Quick Smoke Test"] = runner.run_quick_test()
        
        if args.test_suite in ["comprehensive", "all"] and not args.skip_long_tests:
            runner.test_results["Comprehensive Test Suite"] = runner.run_comprehensive_test()
        
        if args.test_suite in ["load", "all"]:
            runner.test_results["Load Test"] = runner.run_load_test(
                test_type="health",  # Use health test for faster execution
                concurrent_users=args.load_test_users
            )
        
        if args.test_suite in ["qa", "all"] and not args.skip_long_tests:
            runner.test_results["Quality Assurance Suite"] = runner.run_qa_suite()
        
        if args.test_suite in ["performance", "all"]:
            runner.test_results["Performance Analysis"] = runner.run_performance_analysis()
        
        if args.test_suite in ["validation", "all"]:
            runner.test_results["Framework Validation"] = runner.run_framework_validation()
        
        # Generate and display report
        report = runner.generate_master_report()
        runner.display_summary(report)
        
        # Save report
        with open(args.output, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n📄 Detailed report saved to: {args.output}")
        
        # Determine exit code
        success_rate = report["master_test_summary"]["success_rate"]
        
        if success_rate >= 0.8:
            print(f"\n[SUCCESS] {Colors.GREEN}MASTER TEST SUITE PASSED{Colors.NC} - Framework ready for production!")
            return 0
        elif success_rate >= 0.6:
            print(f"\n[WARN]  {Colors.YELLOW}MASTER TEST SUITE PARTIAL{Colors.NC} - Some issues detected")
            return 1
        else:
            print(f"\n[FAIL] {Colors.RED}MASTER TEST SUITE FAILED{Colors.NC} - Significant issues require attention")
            return 2
    
    except KeyboardInterrupt:
        print(f"\n⏹️ Master test suite interrupted by user")
        return 130
    except Exception as e:
        print(f"\n💥 Master test suite failed with error: {e}")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
