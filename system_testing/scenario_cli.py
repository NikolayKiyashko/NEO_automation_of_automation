#!/usr/bin/env python3
"""
NEO Framework - System Testing CLI
Command-line interface for NEO Framework infrastructure testing
"""

import argparse
import json
import sys
import time
from datetime import datetime
from typing import List, Dict, Any

from scenario_manager import ScenarioManager, ScenarioType, ScenarioStatus


class ScenarioCLI:
    """Command-line interface for business scenario testing"""

    def __init__(self):
        self.scenario_manager = ScenarioManager()

    def list_scenarios(self, args):
        """List available scenarios"""
        scenarios = self.scenario_manager.list_scenarios()

        if not scenarios:
            print("No scenarios available")
            return

        print(f"\n{'='*80}")
        print("AVAILABLE BUSINESS SCENARIOS")
        print(f"{'='*80}")

        for scenario in scenarios:
            print(f"\n[SCENARIO] {scenario['name']}")
            print(f"   ID: {scenario['id']}")
            print(f"   Type: {scenario['scenario_type']}")
            print(f"   Description: {scenario['description']}")
            print(f"   Steps: {len(scenario['steps'])}")
            print(f"   Expected Duration: {scenario['expected_duration']}s")
            print(
                f"   Parallel Execution: {'Yes' if scenario['parallel_execution'] else 'No'}"
            )

    def run_scenario(self, args):
        """Run a business scenario"""
        scenario_id = args.scenario_id
        dry_run = args.dry_run

        try:
            print(f"\n{'='*80}")
            print(f"RUNNING BUSINESS SCENARIO: {scenario_id}")
            print(f"{'='*80}")

            if dry_run:
                print("[DRY] DRY RUN MODE - No actual requests will be made")

            result = self.scenario_manager.run_scenario(scenario_id, dry_run=dry_run)

            print(f"\n[STATS] SCENARIO RESULTS:")
            print(f"   Success: {'[PASS]' if result.success else '[FAIL]'}")
            print(f"   Status: {result.status.value}")
            print(f"   Duration: {result.duration:.2f}s")
            print(f"   Business Value Score: {result.business_value_score:.1f}/100")
            print(f"   Steps Completed: {result.steps_completed}/{result.total_steps}")
            print(f"   Steps Failed: {result.steps_failed}")
            print(f"   Steps Skipped: {result.steps_skipped}")

            # Step details
            if result.step_results:
                print(f"\n[STEPS] STEP EXECUTION DETAILS:")
                for step in result.step_results:
                    status_icon = (
                        "[PASS]"
                        if step["status"] == "completed"
                        else "[FAIL]" if step["status"] == "failed" else "[SKIP]"
                    )
                    print(
                        f"   {status_icon} {step['step_name']} ({step['execution_time']:.2f}s)"
                    )
                    if step.get("error_message"):
                        print(f"      Error: {step['error_message']}")

            # Performance metrics
            if result.performance_metrics:
                print(f"\n[PERF] PERFORMANCE METRICS:")
                for key, value in result.performance_metrics.items():
                    if isinstance(value, float):
                        print(f"   {key}: {value:.2f}")
                    else:
                        print(f"   {key}: {value}")

            # Extracted data
            if result.extracted_data:
                print(f"\n[DATA] EXTRACTED DATA:")
                for key, value in result.extracted_data.items():
                    print(f"   {key}: {value}")

            # Errors
            if result.errors:
                print(f"\n[ERROR] ERRORS:")
                for error in result.errors:
                    print(f"   - {error}")

            # Recommendations
            if result.recommendations:
                print(f"\n[TIP] RECOMMENDATIONS:")
                for rec in result.recommendations:
                    print(f"   - {rec}")

            # Save result to file
            if args.save:
                filename = f"scenario_result_{scenario_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, "w") as f:
                    json.dump(result.__dict__, f, indent=2, default=str)
                print(f"\n[SAVE] Result saved to: {filename}")

        except Exception as e:
            print(f"[ERROR] Error running scenario: {e}")
            sys.exit(1)

    def show_results(self, args):
        """Show scenario results"""
        scenario_id = args.scenario_id
        results = self.scenario_manager.get_scenario_results(scenario_id)

        if not results:
            print("No results found")
            return

        print(f"\n{'='*80}")
        print("BUSINESS SCENARIO RESULTS")
        print(f"{'='*80}")

        for result in results:
            print(f"\n[SCENARIO] {result['scenario_name']}")
            print(f"   ID: {result['scenario_id']}")
            print(f"   Success: {'[PASS]' if result['success'] else '[FAIL]'}")
            print(f"   Status: {result['status']}")
            print(f"   Duration: {result['duration']:.2f}s")
            print(f"   Business Value Score: {result['business_value_score']:.1f}/100")
            print(f"   Steps: {result['steps_completed']}/{result['total_steps']}")
            print(f"   Start Time: {result['start_time']}")
            print(f"   End Time: {result['end_time']}")

            if result["errors"]:
                print(f"   Errors: {len(result['errors'])}")
                for error in result["errors"][:3]:  # Show first 3 errors
                    print(f"     - {error}")

    def generate_report(self, args):
        """Generate scenario report"""
        report = self.scenario_manager.generate_scenario_report()

        if "error" in report:
            print(f"[ERROR] {report['error']}")
            return

        print(f"\n{'='*80}")
        print("BUSINESS SCENARIO TESTING REPORT")
        print(f"{'='*80}")

        print(f"\n[STATS] SUMMARY:")
        print(f"   Total Scenarios: {report['total_scenarios']}")
        print(f"   Successful: {report['successful_scenarios']}")
        print(f"   Success Rate: {report['success_rate']:.1%}")
        print(
            f"   Average Business Value Score: {report['average_business_value_score']:.1f}/100"
        )

        if report["scenarios_by_type"]:
            print(f"\n[SCENARIO] BY SCENARIO TYPE:")
            for scenario_type, count in report["scenarios_by_type"].items():
                print(f"   {scenario_type}: {count}")

        if report["top_recommendations"]:
            print(f"\n[TIP] TOP RECOMMENDATIONS:")
            for rec, count in report["top_recommendations"][:5]:
                print(f"   - {rec} (mentioned {count} times)")

        if report["performance_trends"]:
            trends = report["performance_trends"]
            print(f"\n[TREND] BUSINESS VALUE TRENDS:")
            print(f"   Trend: {trends['trend']}")
            print(f"   Latest Score: {trends['latest_score']:.1f}")
            print(f"   Score Variance: {trends['score_variance']:.1f}")

        # Save report
        if args.save:
            filename = (
                f"scenario_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            )
            with open(filename, "w") as f:
                json.dump(report, f, indent=2)
            print(f"\n[SAVE] Report saved to: {filename}")

    def run_suite(self, args):
        """Run a suite of scenarios"""
        suite_name = args.suite_name

        # Define scenario suites
        suites = {
            "basic": ["user_registration_login_flow", "ecommerce_purchase_flow"],
            "comprehensive": [
                "user_registration_login_flow",
                "ecommerce_purchase_flow",
                "data_analysis_flow",
                "error_recovery_flow",
            ],
            "extreme": [
                "user_registration_login_flow",
                "ecommerce_purchase_flow",
                "data_analysis_flow",
                "error_recovery_flow",
                "performance_under_load_flow",
            ],
        }

        if suite_name not in suites:
            print(f"Unknown suite: {suite_name}")
            print(f"Available suites: {', '.join(suites.keys())}")
            return

        scenarios = suites[suite_name]
        dry_run = args.dry_run

        print(f"\n{'='*80}")
        print(f"RUNNING SCENARIO SUITE: {suite_name.upper()}")
        print(f"Scenarios: {len(scenarios)}")
        print(f"{'='*80}")

        if dry_run:
            print("[DRY] DRY RUN MODE - No actual requests will be made")

        results = []
        for i, scenario_id in enumerate(scenarios, 1):
            print(f"\n[SCENARIO {i}/{len(scenarios)}] Running: {scenario_id}")
            try:
                result = self.scenario_manager.run_scenario(
                    scenario_id, dry_run=dry_run
                )
                results.append(result)
                status_icon = "[PASS]" if result.success else "[FAIL]"
                print(
                    f"   {status_icon} {result.scenario_name} (Score: {result.business_value_score:.1f})"
                )
            except Exception as e:
                print(f"   [ERROR] Error: {e}")

        # Summary
        successful = len([r for r in results if r.success])
        avg_score = (
            sum(r.business_value_score for r in results) / len(results)
            if results
            else 0
        )

        print(f"\n[STATS] SUITE SUMMARY:")
        print(f"   Total: {len(results)}")
        print(f"   Successful: {successful}")
        print(
            f"   Success Rate: {successful/len(results):.1%}"
            if results
            else "   Success Rate: N/A"
        )
        print(f"   Average Business Value Score: {avg_score:.1f}/100")

    def monitor_scenarios(self, args):
        """Monitor running scenarios"""
        duration = args.duration
        interval = args.interval

        print(f"\n{'='*80}")
        print("SCENARIO MONITORING")
        print(f"Duration: {duration}s, Interval: {interval}s")
        print(f"{'='*80}")

        start_time = time.time()

        try:
            while time.time() - start_time < duration:
                # Get current scenario status
                running_scenarios = [
                    s
                    for s in self.scenario_manager.scenarios.values()
                    if s.status == ScenarioStatus.RUNNING
                ]

                timestamp = datetime.now().strftime("%H:%M:%S")
                print(f"[{timestamp}] Running Scenarios: {len(running_scenarios)}")

                for scenario in running_scenarios:
                    print(f"   - {scenario.name} ({scenario.status.value})")

                time.sleep(interval)

        except KeyboardInterrupt:
            print("\n\n[STOP] Monitoring stopped by user")

    def compare_scenarios(self, args):
        """Compare scenario results"""
        scenario_ids = args.scenario_ids.split(",")

        print(f"\n{'='*80}")
        print("SCENARIO COMPARISON")
        print(f"{'='*80}")

        comparison_data = []

        for scenario_id in scenario_ids:
            results = self.scenario_manager.get_scenario_results(scenario_id)
            if results:
                latest_result = results[-1]  # Get most recent result
                comparison_data.append(
                    {
                        "id": scenario_id,
                        "name": latest_result["scenario_name"],
                        "success": latest_result["success"],
                        "score": latest_result["business_value_score"],
                        "duration": latest_result["duration"],
                        "steps_completed": latest_result["steps_completed"],
                        "total_steps": latest_result["total_steps"],
                    }
                )

        if not comparison_data:
            print("No results found for comparison")
            return

        # Display comparison table
        print(
            f"\n{'Scenario':<30} {'Success':<8} {'Score':<8} {'Duration':<10} {'Steps':<12}"
        )
        print("-" * 80)

        for data in comparison_data:
            success_str = "[PASS]" if data["success"] else "[FAIL]"
            steps_str = f"{data['steps_completed']}/{data['total_steps']}"
            print(
                f"{data['name']:<30} {success_str:<8} {data['score']:<8.1f} "
                f"{data['duration']:<10.1f} {steps_str:<12}"
            )

        # Find best performer
        if comparison_data:
            best = max(comparison_data, key=lambda x: x["score"])
            print(
                f"\n[WINNER] Best Business Value: {best['name']} (Score: {best['score']:.1f})"
            )

    def create_scenario(self, args):
        """Create a new scenario"""
        print(f"\n{'='*80}")
        print("CREATE NEW BUSINESS SCENARIO")
        print(f"{'='*80}")

        print("This feature will be implemented in future versions.")
        print(
            "For now, you can modify the scenario_manager.py file to add new scenarios."
        )

    def validate_scenario(self, args):
        """Validate scenario configuration"""
        scenario_id = args.scenario_id

        if scenario_id not in self.scenario_manager.scenarios:
            print(f"Scenario {scenario_id} not found")
            return

        scenario = self.scenario_manager.scenarios[scenario_id]

        print(f"\n{'='*80}")
        print(f"VALIDATING SCENARIO: {scenario.name}")
        print(f"{'='*80}")

        # Validate scenario structure
        issues = []

        # Check steps
        if not scenario.steps:
            issues.append("No steps defined")

        # Check step dependencies
        step_ids = {step.id for step in scenario.steps}
        for step in scenario.steps:
            for dep in step.dependencies:
                if dep not in step_ids:
                    issues.append(f"Step {step.id} depends on non-existent step {dep}")

        # Check service URLs
        for step in scenario.steps:
            if step.service not in self.scenario_manager.service_urls:
                issues.append(
                    f"Step {step.id} references unknown service {step.service}"
                )

        # Check for circular dependencies
        def has_circular_dependency(step_id, visited=None, rec_stack=None):
            if visited is None:
                visited = set()
            if rec_stack is None:
                rec_stack = set()

            visited.add(step_id)
            rec_stack.add(step_id)

            step = next((s for s in scenario.steps if s.id == step_id), None)
            if step:
                for dep in step.dependencies:
                    if dep not in visited:
                        if has_circular_dependency(dep, visited, rec_stack):
                            return True
                    elif dep in rec_stack:
                        return True

            rec_stack.remove(step_id)
            return False

        for step in scenario.steps:
            if has_circular_dependency(step.id):
                issues.append(f"Circular dependency detected involving step {step.id}")

        # Display results
        if not issues:
            print("[PASS] Scenario validation successful!")
            print(f"   Steps: {len(scenario.steps)}")
            print(f"   Expected Duration: {scenario.expected_duration}s")
            print(
                f"   Parallel Execution: {'Yes' if scenario.parallel_execution else 'No'}"
            )
        else:
            print("[FAIL] Scenario validation failed!")
            print("Issues found:")
            for issue in issues:
                print(f"   - {issue}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="NEO Framework - Business Scenario Testing CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scenario_cli.py list
  python scenario_cli.py run user_registration_login_flow --dry-run
  python scenario_cli.py run ecommerce_purchase_flow --save
  python scenario_cli.py suite basic --dry-run
  python scenario_cli.py report --save
  python scenario_cli.py monitor --duration 60 --interval 5
  python scenario_cli.py compare user_registration_login_flow,ecommerce_purchase_flow
  python scenario_cli.py validate user_registration_login_flow
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # List scenarios
    list_parser = subparsers.add_parser("list", help="List available scenarios")

    # Run scenario
    run_parser = subparsers.add_parser("run", help="Run a business scenario")
    run_parser.add_argument("scenario_id", help="Scenario ID to run")
    run_parser.add_argument(
        "--dry-run", action="store_true", help="Simulate without actual requests"
    )
    run_parser.add_argument("--save", action="store_true", help="Save results to file")

    # Show results
    results_parser = subparsers.add_parser("results", help="Show scenario results")
    results_parser.add_argument("--scenario-id", help="Filter by scenario ID")

    # Generate report
    report_parser = subparsers.add_parser("report", help="Generate scenario report")
    report_parser.add_argument(
        "--save", action="store_true", help="Save report to file"
    )

    # Run suite
    suite_parser = subparsers.add_parser("suite", help="Run a suite of scenarios")
    suite_parser.add_argument("suite_name", help="Suite name to run")
    suite_parser.add_argument(
        "--dry-run", action="store_true", help="Simulate without actual requests"
    )

    # Monitor scenarios
    monitor_parser = subparsers.add_parser("monitor", help="Monitor running scenarios")
    monitor_parser.add_argument(
        "--duration", type=int, default=60, help="Monitor duration in seconds"
    )
    monitor_parser.add_argument(
        "--interval", type=int, default=5, help="Check interval in seconds"
    )

    # Compare scenarios
    compare_parser = subparsers.add_parser("compare", help="Compare scenario results")
    compare_parser.add_argument(
        "scenario_ids", help="Comma-separated list of scenario IDs to compare"
    )

    # Create scenario
    create_parser = subparsers.add_parser("create", help="Create a new scenario")

    # Validate scenario
    validate_parser = subparsers.add_parser(
        "validate", help="Validate scenario configuration"
    )
    validate_parser.add_argument("scenario_id", help="Scenario ID to validate")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    cli = ScenarioCLI()

    try:
        if args.command == "list":
            cli.list_scenarios(args)
        elif args.command == "run":
            cli.run_scenario(args)
        elif args.command == "results":
            cli.show_results(args)
        elif args.command == "report":
            cli.generate_report(args)
        elif args.command == "suite":
            cli.run_suite(args)
        elif args.command == "monitor":
            cli.monitor_scenarios(args)
        elif args.command == "compare":
            cli.compare_scenarios(args)
        elif args.command == "create":
            cli.create_scenario(args)
        elif args.command == "validate":
            cli.validate_scenario(args)

    except KeyboardInterrupt:
        print("\n\n[STOP] Operation cancelled by user")


if __name__ == "__main__":
    main()
