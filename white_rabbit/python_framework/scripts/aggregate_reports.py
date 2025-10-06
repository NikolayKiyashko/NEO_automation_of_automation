"""
Report Aggregator - Ultimate Test Framework
Aggregates test results from all test types and generates comprehensive reports
"""

import os
import json
import shutil
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import xml.etree.ElementTree as ET
import pandas as pd
import allure
from jinja2 import Template


class ReportAggregator:
    """
    Aggregates test results from multiple sources and generates comprehensive reports
    """

    def __init__(self, reports_dir: str = "reports"):
        """
        Initialize report aggregator

        Args:
            reports_dir: Base reports directory
        """
        self.reports_dir = Path(reports_dir)
        self.allure_dir = self.reports_dir / "allure"
        self.combined_dir = self.reports_dir / "combined"
        self.screenshots_dir = self.reports_dir / "screenshots"
        self.logs_dir = self.reports_dir / "logs"

        # Create directories
        self.combined_dir.mkdir(parents=True, exist_ok=True)

        # Test type directories
        self.test_types = ["unit", "integration", "e2e", "performance", "security"]

    def aggregate_all_reports(self) -> Dict[str, Any]:
        """
        Aggregate all test reports

        Returns:
            Dict: Aggregated report data
        """
        print("Starting report aggregation...")

        aggregated_data = {
            "timestamp": datetime.now().isoformat(),
            "test_types": {},
            "summary": {},
            "trends": {},
            "issues": [],
            "recommendations": [],
        }

        # Aggregate each test type
        for test_type in self.test_types:
            print(f"Aggregating {test_type} test reports...")
            test_data = self._aggregate_test_type(test_type)
            aggregated_data["test_types"][test_type] = test_data

        # Generate summary
        aggregated_data["summary"] = self._generate_summary(
            aggregated_data["test_types"]
        )

        # Analyze trends
        aggregated_data["trends"] = self._analyze_trends()

        # Identify issues
        aggregated_data["issues"] = self._identify_issues(aggregated_data)

        # Generate recommendations
        aggregated_data["recommendations"] = self._generate_recommendations(
            aggregated_data
        )

        # Save aggregated report
        self._save_aggregated_report(aggregated_data)

        # Generate HTML report
        self._generate_html_report(aggregated_data)

        print("Report aggregation completed!")
        return aggregated_data

    def _aggregate_test_type(self, test_type: str) -> Dict[str, Any]:
        """
        Aggregate reports for specific test type

        Args:
            test_type: Test type (unit, integration, e2e, performance, security)

        Returns:
            Dict: Aggregated test type data
        """
        test_data = {
            "test_type": test_type,
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "skipped": 0,
            "error_rate": 0,
            "execution_time": 0,
            "coverage": 0,
            "performance_metrics": {},
            "security_findings": [],
            "issues": [],
        }

        # Parse JUnit XML reports
        junit_dir = self.reports_dir / "junit"
        if junit_dir.exists():
            junit_files = list(junit_dir.glob(f"*{test_type}*"))
            for junit_file in junit_files:
                self._parse_junit_report(junit_file, test_data)

        # Parse Allure results
        allure_test_dir = self.allure_dir / test_type
        if allure_test_dir.exists():
            self._parse_allure_results(allure_test_dir, test_data)

        # Parse performance metrics
        if test_type == "performance":
            perf_dir = self.reports_dir / "performance"
            if perf_dir.exists():
                self._parse_performance_metrics(perf_dir, test_data)

        # Parse security findings
        if test_type == "security":
            security_dir = self.reports_dir / "security"
            if security_dir.exists():
                self._parse_security_findings(security_dir, test_data)

        # Calculate metrics
        if test_data["total_tests"] > 0:
            test_data["error_rate"] = (
                test_data["failed"] / test_data["total_tests"]
            ) * 100

        return test_data

    def _parse_junit_report(self, junit_file: Path, test_data: Dict[str, Any]):
        """Parse JUnit XML report"""
        try:
            tree = ET.parse(junit_file)
            root = tree.getroot()

            # Count tests
            tests = int(root.get("tests", 0))
            failures = int(root.get("failures", 0))
            errors = int(root.get("errors", 0))
            skipped = int(root.get("skipped", 0))
            time = float(root.get("time", 0))

            test_data["total_tests"] += tests
            test_data["failed"] += failures + errors
            test_data["skipped"] += skipped
            test_data["passed"] += tests - failures - errors - skipped
            test_data["execution_time"] += time

            # Parse individual test cases
            for testcase in root.findall(".//testcase"):
                test_name = testcase.get("name")
                class_name = testcase.get("classname")
                execution_time = float(testcase.get("time", 0))

                # Check for failures or errors
                failure = testcase.find("failure")
                error = testcase.find("error")

                if failure is not None or error is not None:
                    test_data["issues"].append(
                        {
                            "test_name": test_name,
                            "class_name": class_name,
                            "type": "failure" if failure is not None else "error",
                            "message": (
                                failure.text if failure is not None else error.text
                            ),
                        }
                    )

        except Exception as e:
            print(f"Error parsing JUnit report {junit_file}: {e}")

    def _parse_allure_results(self, allure_dir: Path, test_data: Dict[str, Any]):
        """Parse Allure results"""
        try:
            # Parse test result files
            result_files = list(allure_dir.glob("*.json"))

            for result_file in result_files:
                with open(result_file, "r", encoding="utf-8") as f:
                    result_data = json.load(f)

                # Extract test information
                test_name = result_data.get("name", "Unknown")
                status = result_data.get("status", "unknown")
                start_time = result_data.get("start", 0)
                stop_time = result_data.get("stop", 0)
                duration = (
                    (stop_time - start_time) / 1000 if stop_time > start_time else 0
                )

                # Update counters based on status
                if status == "passed":
                    test_data["passed"] += 1
                elif status == "failed":
                    test_data["failed"] += 1
                    test_data["issues"].append(
                        {
                            "test_name": test_name,
                            "type": "failure",
                            "message": "Test failed",
                            "duration": duration,
                        }
                    )
                elif status == "skipped":
                    test_data["skipped"] += 1

                test_data["total_tests"] += 1
                test_data["execution_time"] += duration

        except Exception as e:
            print(f"Error parsing Allure results {allure_dir}: {e}")

    def _parse_performance_metrics(self, perf_dir: Path, test_data: Dict[str, Any]):
        """Parse performance metrics"""
        try:
            metrics_files = list(perf_dir.glob("*.json"))

            for metrics_file in metrics_files:
                with open(metrics_file, "r", encoding="utf-8") as f:
                    metrics_data = json.load(f)

                test_data["performance_metrics"].update(metrics_data)

        except Exception as e:
            print(f"Error parsing performance metrics {perf_dir}: {e}")

    def _parse_security_findings(self, security_dir: Path, test_data: Dict[str, Any]):
        """Parse security findings"""
        try:
            findings_files = list(security_dir.glob("*.json"))

            for findings_file in findings_files:
                with open(findings_file, "r", encoding="utf-8") as f:
                    findings_data = json.load(f)

                if isinstance(findings_data, list):
                    test_data["security_findings"].extend(findings_data)
                elif isinstance(findings_data, dict):
                    test_data["security_findings"].append(findings_data)

        except Exception as e:
            print(f"Error parsing security findings {security_dir}: {e}")

    def _generate_summary(self, test_types_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate overall summary"""
        summary = {
            "total_tests": 0,
            "total_passed": 0,
            "total_failed": 0,
            "total_skipped": 0,
            "total_execution_time": 0,
            "overall_error_rate": 0,
            "test_types_executed": 0,
            "critical_issues": 0,
            "high_priority_issues": 0,
        }

        for test_type, data in test_types_data.items():
            summary["total_tests"] += data["total_tests"]
            summary["total_passed"] += data["passed"]
            summary["total_failed"] += data["failed"]
            summary["total_skipped"] += data["skipped"]
            summary["total_execution_time"] += data["execution_time"]

            if data["total_tests"] > 0:
                summary["test_types_executed"] += 1

            # Count critical issues
            for issue in data["issues"]:
                if "critical" in issue.get("type", "").lower():
                    summary["critical_issues"] += 1
                elif "high" in issue.get("severity", "").lower():
                    summary["high_priority_issues"] += 1

        if summary["total_tests"] > 0:
            summary["overall_error_rate"] = (
                summary["total_failed"] / summary["total_tests"]
            ) * 100

        return summary

    def _analyze_trends(self) -> Dict[str, Any]:
        """Analyze trends from historical data"""
        trends = {
            "test_execution_trend": "stable",
            "error_rate_trend": "stable",
            "performance_trend": "stable",
            "coverage_trend": "stable",
        }

        # This would analyze historical data from previous runs
        # For now, return static data
        return trends

    def _identify_issues(self, aggregated_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify critical issues across all test types"""
        issues = []

        # Check overall error rate
        summary = aggregated_data["summary"]
        if summary["overall_error_rate"] > 10:
            issues.append(
                {
                    "type": "high_error_rate",
                    "severity": "high",
                    "description": f"Overall error rate is {summary['overall_error_rate']:.1f}%, above acceptable threshold",
                    "recommendation": "Review failed tests and fix underlying issues",
                }
            )

        # Check critical issues
        if summary["critical_issues"] > 0:
            issues.append(
                {
                    "type": "critical_issues",
                    "severity": "critical",
                    "description": f"{summary['critical_issues']} critical issues found",
                    "recommendation": "Address critical issues immediately",
                }
            )

        # Check performance issues
        perf_data = aggregated_data["test_types"].get("performance", {})
        if perf_data.get("performance_metrics"):
            avg_response_time = perf_data["performance_metrics"].get(
                "avg_response_time", 0
            )
            if avg_response_time > 2000:  # 2 seconds
                issues.append(
                    {
                        "type": "performance_degradation",
                        "severity": "medium",
                        "description": f"Average response time is {avg_response_time:.0f}ms, above acceptable threshold",
                        "recommendation": "Optimize application performance",
                    }
                )

        # Check security issues
        security_data = aggregated_data["test_types"].get("security", {})
        security_findings = security_data.get("security_findings", [])
        high_severity_findings = [
            f for f in security_findings if f.get("severity") == "high"
        ]

        if high_severity_findings:
            issues.append(
                {
                    "type": "security_vulnerabilities",
                    "severity": "high",
                    "description": f"{len(high_severity_findings)} high-severity security vulnerabilities found",
                    "recommendation": "Address security vulnerabilities before deployment",
                }
            )

        return issues

    def _generate_recommendations(
        self, aggregated_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Generate recommendations based on test results"""
        recommendations = []

        summary = aggregated_data["summary"]

        # Test coverage recommendations
        if summary["total_tests"] < 100:
            recommendations.append(
                {
                    "category": "test_coverage",
                    "priority": "medium",
                    "recommendation": "Increase test coverage by adding more unit and integration tests",
                }
            )

        # Performance recommendations
        perf_data = aggregated_data["test_types"].get("performance", {})
        if perf_data.get("total_tests", 0) == 0:
            recommendations.append(
                {
                    "category": "performance_testing",
                    "priority": "high",
                    "recommendation": "Implement performance testing to ensure application scalability",
                }
            )

        # Security recommendations
        security_data = aggregated_data["test_types"].get("security", {})
        if security_data.get("total_tests", 0) == 0:
            recommendations.append(
                {
                    "category": "security_testing",
                    "priority": "high",
                    "recommendation": "Implement security testing to identify vulnerabilities",
                }
            )

        # Automation recommendations
        if summary["test_types_executed"] < 3:
            recommendations.append(
                {
                    "category": "test_automation",
                    "priority": "medium",
                    "recommendation": "Expand test automation to cover more test types",
                }
            )

        return recommendations

    def _save_aggregated_report(self, aggregated_data: Dict[str, Any]):
        """Save aggregated report to JSON file"""
        report_file = self.combined_dir / "aggregated_report.json"

        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(aggregated_data, f, indent=2, ensure_ascii=False)

        print(f"Aggregated report saved to {report_file}")

    def _generate_html_report(self, aggregated_data: Dict[str, Any]):
        """Generate HTML report"""
        html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ultimate Test Framework - Test Report</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .header { text-align: center; margin-bottom: 30px; padding-bottom: 20px; border-bottom: 2px solid #007acc; }
        .summary { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-bottom: 30px; }
        .metric-card { background: #f8f9fa; padding: 20px; border-radius: 6px; text-align: center; border-left: 4px solid #007acc; }
        .metric-value { font-size: 2em; font-weight: bold; color: #007acc; }
        .metric-label { color: #666; margin-top: 5px; }
        .test-type { margin-bottom: 30px; }
        .test-type h3 { background: #007acc; color: white; padding: 10px; margin: 0; border-radius: 4px 4px 0 0; }
        .test-type-content { border: 1px solid #ddd; border-top: none; padding: 15px; }
        .status-passed { color: #28a745; font-weight: bold; }
        .status-failed { color: #dc3545; font-weight: bold; }
        .status-skipped { color: #ffc107; font-weight: bold; }
        .issues { background: #f8d7da; border: 1px solid #f5c6cb; padding: 15px; margin: 20px 0; border-radius: 4px; }
        .recommendations { background: #d4edda; border: 1px solid #c3e6cb; padding: 15px; margin: 20px 0; border-radius: 4px; }
        .timestamp { text-align: center; color: #666; margin-top: 30px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Ultimate Test Framework</h1>
            <h2>Comprehensive Test Report</h2>
        </div>
        
        <div class="summary">
            <div class="metric-card">
                <div class="metric-value">{{ summary.total_tests }}</div>
                <div class="metric-label">Total Tests</div>
            </div>
            <div class="metric-card">
                <div class="metric-value status-passed">{{ summary.total_passed }}</div>
                <div class="metric-label">Passed</div>
            </div>
            <div class="metric-card">
                <div class="metric-value status-failed">{{ summary.total_failed }}</div>
                <div class="metric-label">Failed</div>
            </div>
            <div class="metric-card">
                <div class="metric-value status-skipped">{{ summary.total_skipped }}</div>
                <div class="metric-label">Skipped</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{{ "%.1f"|format(summary.overall_error_rate) }}%</div>
                <div class="metric-label">Error Rate</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{{ "%.1f"|format(summary.total_execution_time) }}s</div>
                <div class="metric-label">Total Time</div>
            </div>
        </div>
        
        {% for test_type, data in test_types.items() %}
        <div class="test-type">
            <h3>{{ test_type.title() }} Tests</h3>
            <div class="test-type-content">
                <p><strong>Total Tests:</strong> {{ data.total_tests }}</p>
                <p><strong>Passed:</strong> <span class="status-passed">{{ data.passed }}</span></p>
                <p><strong>Failed:</strong> <span class="status-failed">{{ data.failed }}</span></p>
                <p><strong>Skipped:</strong> <span class="status-skipped">{{ data.skipped }}</span></p>
                <p><strong>Error Rate:</strong> {{ "%.1f"|format(data.error_rate) }}%</p>
                <p><strong>Execution Time:</strong> {{ "%.2f"|format(data.execution_time) }}s</p>
                
                {% if data.issues %}
                <h4>Issues Found:</h4>
                <ul>
                    {% for issue in data.issues %}
                    <li><strong>{{ issue.test_name }}:</strong> {{ issue.message }}</li>
                    {% endfor %}
                </ul>
                {% endif %}
            </div>
        </div>
        {% endfor %}
        
        {% if issues %}
        <div class="issues">
            <h3>Critical Issues</h3>
            {% for issue in issues %}
            <p><strong>{{ issue.type }}:</strong> {{ issue.description }}</p>
            <p><em>Recommendation:</em> {{ issue.recommendation }}</p>
            {% endfor %}
        </div>
        {% endif %}
        
        {% if recommendations %}
        <div class="recommendations">
            <h3>Recommendations</h3>
            {% for rec in recommendations %}
            <p><strong>{{ rec.category }}:</strong> {{ rec.recommendation }}</p>
            {% endfor %}
        </div>
        {% endif %}
        
        <div class="timestamp">
            Report generated on {{ timestamp }}
        </div>
    </div>
</body>
</html>
        """

        template = Template(html_template)
        html_content = template.render(
            summary=aggregated_data["summary"],
            test_types=aggregated_data["test_types"],
            issues=aggregated_data["issues"],
            recommendations=aggregated_data["recommendations"],
            timestamp=aggregated_data["timestamp"],
        )

        html_file = self.combined_dir / "test_report.html"
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        print(f"HTML report generated at {html_file}")


def main():
    """Main function to run report aggregation"""
    import argparse

    parser = argparse.ArgumentParser(description="Aggregate test reports")
    parser.add_argument(
        "--reports-dir", default="reports", help="Reports directory path"
    )

    args = parser.parse_args()

    aggregator = ReportAggregator(args.reports_dir)
    aggregated_data = aggregator.aggregate_all_reports()

    print("\nReport aggregation summary:")
    summary = aggregated_data["summary"]
    print(f"Total tests: {summary['total_tests']}")
    print(f"Passed: {summary['total_passed']}")
    print(f"Failed: {summary['total_failed']}")
    print(f"Skipped: {summary['total_skipped']}")
    print(f"Error rate: {summary['overall_error_rate']:.1f}%")
    print(f"Critical issues: {summary['critical_issues']}")


if __name__ == "__main__":
    main()
