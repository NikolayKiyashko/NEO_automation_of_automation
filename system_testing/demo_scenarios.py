#!/usr/bin/env python3
"""
NEO Framework - System Testing Demo
Demonstration of NEO Framework infrastructure testing capabilities
"""

import time
from datetime import datetime
from scenario_manager import ScenarioManager, ScenarioType, ScenarioStatus


def print_header(title: str):
    """Print a formatted header"""
    print(f"\n{'='*80}")
    print(f" {title}")
    print(f"{'='*80}")


def print_section(title: str):
    """Print a formatted section"""
    print(f"\n[SCENARIO] {title}")
    print("-" * 60)


def demo_basic_scenarios():
    """Demonstrate basic scenario testing"""
    print_header("BASIC BUSINESS SCENARIO TESTING DEMO")

    # Initialize scenario manager
    scenario_manager = ScenarioManager()

    # List available scenarios
    print_section("Available Business Scenarios")
    scenarios = scenario_manager.list_scenarios()

    for scenario in scenarios:
        print(f"  • {scenario['name']}")
        print(f"    Type: {scenario['scenario_type']}")
        print(f"    Steps: {len(scenario['steps'])}")
        print(f"    Duration: {scenario['expected_duration']}s")
        print()

    # Run a simple scenario (dry run)
    print_section("Running User Registration Flow (Dry Run)")
    try:
        result = scenario_manager.run_scenario(
            "user_registration_login_flow", dry_run=True
        )

        print(f"  Success: {'[PASS]' if result.success else '[FAIL]'}")
        print(f"  Status: {result.status.value}")
        print(f"  Duration: {result.duration:.2f}s")
        print(f"  Business Value Score: {result.business_value_score:.1f}/100")
        print(f"  Steps Completed: {result.steps_completed}/{result.total_steps}")

        if result.step_results:
            print("  Step Execution:")
            for step in result.step_results:
                status_icon = (
                    "[PASS]"
                    if step["status"] == "completed"
                    else "[FAIL]" if step["status"] == "failed" else "[SKIP]"
                )
                print(
                    f"    {status_icon} {step['step_name']} ({step['execution_time']:.2f}s)"
                )

        if result.recommendations:
            print("  Recommendations:")
            for rec in result.recommendations:
                print(f"    - {rec}")

    except Exception as e:
        print(f"  Error: {e}")


def demo_scenario_suites():
    """Demonstrate scenario suites"""
    print_header("BUSINESS SCENARIO SUITES DEMO")

    scenario_manager = ScenarioManager()

    # Define demo suites
    suites = {
        "Basic Business Flow": [
            "user_registration_login_flow",
            "ecommerce_purchase_flow",
        ],
        "Comprehensive Testing": [
            "user_registration_login_flow",
            "ecommerce_purchase_flow",
            "data_analysis_flow",
            "error_recovery_flow",
        ],
        "Extreme Testing": [
            "user_registration_login_flow",
            "ecommerce_purchase_flow",
            "data_analysis_flow",
            "error_recovery_flow",
            "performance_under_load_flow",
        ],
    }

    for suite_name, scenario_ids in suites.items():
        print_section(f"Suite: {suite_name}")
        print(f"  Scenarios: {len(scenario_ids)}")

        # Run suite (dry run)
        results = []
        for scenario_id in scenario_ids:
            try:
                result = scenario_manager.run_scenario(scenario_id, dry_run=True)
                results.append(result)
                status_icon = "[PASS]" if result.success else "[FAIL]"
                print(
                    f"    {status_icon} {result.scenario_name} (Score: {result.business_value_score:.1f})"
                )
            except Exception as e:
                print(f"    [ERROR] {scenario_id}: {e}")

        # Suite summary
        if results:
            successful = len([r for r in results if r.success])
            avg_score = sum(r.business_value_score for r in results) / len(results)
            print(
                f"  Suite Result: {successful}/{len(results)} ({successful/len(results):.1%})"
            )
            print(f"  Average Business Value Score: {avg_score:.1f}/100")


def demo_scenario_monitoring():
    """Demonstrate scenario monitoring"""
    print_header("SCENARIO MONITORING DEMO")

    scenario_manager = ScenarioManager()

    # Monitor scenario execution
    print_section("Scenario Execution Monitoring")
    print("Monitoring scenario execution for 5 seconds...")

    try:
        for i in range(5):
            # Get current scenario status
            running_scenarios = [
                s
                for s in scenario_manager.scenarios.values()
                if s.status == ScenarioStatus.RUNNING
            ]

            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"  [{timestamp}] Running Scenarios: {len(running_scenarios)}")

            for scenario in running_scenarios:
                print(f"    - {scenario.name} ({scenario.status.value})")

            time.sleep(1)
    except Exception as e:
        print(f"  Error: {e}")

    # Show baseline metrics
    print_section("Baseline Scenario Metrics")
    print(f"  Total Scenarios: {len(scenario_manager.scenarios)}")
    print(
        f"  Scenario Types: {len(set(s.scenario_type for s in scenario_manager.scenarios.values()))}"
    )
    print(
        f"  Total Steps: {sum(len(s.steps) for s in scenario_manager.scenarios.values())}"
    )


def demo_scenario_analysis():
    """Demonstrate scenario analysis"""
    print_header("SCENARIO ANALYSIS DEMO")

    scenario_manager = ScenarioManager()

    # Generate scenario report
    print_section("Generating Scenario Report")
    report = scenario_manager.generate_scenario_report()

    if "error" in report:
        print(f"  Error: {report['error']}")
    else:
        print(f"  Total Scenarios: {report['total_scenarios']}")
        print(f"  Successful: {report['successful_scenarios']}")
        print(f"  Success Rate: {report['success_rate']:.1%}")
        print(
            f"  Average Business Value Score: {report['average_business_value_score']:.1f}/100"
        )

        if report["scenarios_by_type"]:
            print("  By Scenario Type:")
            for scenario_type, count in report["scenarios_by_type"].items():
                print(f"    {scenario_type}: {count}")

        if report["top_recommendations"]:
            print("  Top Recommendations:")
            for rec, count in report["top_recommendations"][:3]:
                print(f"    - {rec} (mentioned {count} times)")

        if report["performance_trends"]:
            trends = report["performance_trends"]
            print(f"  Business Value Trends:")
            print(f"    Trend: {trends['trend']}")
            print(f"    Latest Score: {trends['latest_score']:.1f}")
            print(f"    Score Variance: {trends['score_variance']:.1f}")


def demo_advanced_scenarios():
    """Demonstrate advanced scenario features"""
    print_header("ADVANCED SCENARIO FEATURES DEMO")

    scenario_manager = ScenarioManager()

    # Show all scenario types
    print_section("Available Scenario Types")
    scenario_types = set()
    for scenario in scenario_manager.scenarios.values():
        scenario_types.add(scenario.scenario_type)

    for scenario_type in sorted(scenario_types, key=lambda x: x.value):
        print(f"  • {scenario_type.value}")

    # Demonstrate different scenario types
    print_section("Scenario Type Demonstrations")

    scenario_demos = [
        ("User Registration", "user_registration_login_flow"),
        ("E-commerce Purchase", "ecommerce_purchase_flow"),
        ("Data Analysis", "data_analysis_flow"),
        ("Error Recovery", "error_recovery_flow"),
        ("Performance Under Load", "performance_under_load_flow"),
    ]

    for demo_name, scenario_id in scenario_demos:
        print(f"  {demo_name}:")
        try:
            result = scenario_manager.run_scenario(scenario_id, dry_run=True)
            status_icon = "[PASS]" if result.success else "[FAIL]"
            print(
                f"    {status_icon} {result.scenario_name} (Score: {result.business_value_score:.1f})"
            )
            print(
                f"    Duration: {result.duration:.2f}s, Steps: {result.steps_completed}/{result.total_steps}"
            )
        except Exception as e:
            print(f"    [ERROR] {e}")


def demo_scenario_validation():
    """Demonstrate scenario validation"""
    print_header("SCENARIO VALIDATION DEMO")

    scenario_manager = ScenarioManager()

    # Validate scenarios
    print_section("Scenario Configuration Validation")

    for scenario_id, scenario in scenario_manager.scenarios.items():
        print(f"  Validating: {scenario.name}")

        # Basic validation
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
            if step.service not in scenario_manager.service_urls:
                issues.append(
                    f"Step {step.id} references unknown service {step.service}"
                )

        if not issues:
            print(f"    [PASS] Configuration valid")
        else:
            print(f"    [FAIL] Issues found:")
            for issue in issues:
                print(f"      - {issue}")


def demo_scenario_comparison():
    """Demonstrate scenario comparison"""
    print_header("SCENARIO COMPARISON DEMO")

    scenario_manager = ScenarioManager()

    # Compare scenarios
    print_section("Scenario Performance Comparison")

    scenario_ids = [
        "user_registration_login_flow",
        "ecommerce_purchase_flow",
        "data_analysis_flow",
    ]

    comparison_data = []

    for scenario_id in scenario_ids:
        try:
            result = scenario_manager.run_scenario(scenario_id, dry_run=True)
            comparison_data.append(
                {
                    "name": result.scenario_name,
                    "success": result.success,
                    "score": result.business_value_score,
                    "duration": result.duration,
                    "steps": f"{result.steps_completed}/{result.total_steps}",
                }
            )
        except Exception as e:
            print(f"  Error running {scenario_id}: {e}")

    if comparison_data:
        print("  Comparison Results:")
        print(
            f"  {'Scenario':<30} {'Success':<8} {'Score':<8} {'Duration':<10} {'Steps':<12}"
        )
        print("  " + "-" * 70)

        for data in comparison_data:
            success_str = "[PASS]" if data["success"] else "[FAIL]"
            print(
                f"  {data['name']:<30} {success_str:<8} {data['score']:<8.1f} "
                f"{data['duration']:<10.1f} {data['steps']:<12}"
            )

        # Find best performer
        if comparison_data:
            best = max(comparison_data, key=lambda x: x["score"])
            print(
                f"\n  [WINNER] Best Business Value: {best['name']} (Score: {best['score']:.1f})"
            )


def demo_scenario_optimization():
    """Demonstrate scenario optimization features"""
    print_header("SCENARIO OPTIMIZATION DEMO")

    scenario_manager = ScenarioManager()

    # Show optimization recommendations
    print_section("Optimization Recommendations")

    # Run a scenario to get recommendations
    try:
        result = scenario_manager.run_scenario(
            "performance_under_load_flow", dry_run=True
        )

        if result.recommendations:
            print("  Optimization Recommendations:")
            for rec in result.recommendations:
                print(f"    - {rec}")

        # Business value score analysis
        print(f"  Business Value Score: {result.business_value_score:.1f}/100")

        if result.business_value_score >= 90:
            print("    [EXCELLENT] Business value is excellent")
        elif result.business_value_score >= 70:
            print("    [GOOD] Business value is good")
        elif result.business_value_score >= 50:
            print("    [FAIR] Business value needs improvement")
        else:
            print("    [POOR] Business value requires immediate attention")

    except Exception as e:
        print(f"  Error: {e}")


def main():
    """Main demo function"""
    print("NEO Framework - End-to-End Business Scenarios Demo")
    print("This demo showcases business scenario testing capabilities")
    print("All scenarios run in DRY RUN mode for safety")

    try:
        # Run all demos
        demo_basic_scenarios()
        demo_scenario_suites()
        demo_scenario_monitoring()
        demo_scenario_analysis()
        demo_advanced_scenarios()
        demo_scenario_validation()
        demo_scenario_comparison()
        demo_scenario_optimization()

        print_header("DEMO COMPLETED")
        print("[PASS] All business scenario demos completed successfully!")
        print(
            "[TIP] Try running actual scenarios with: python scenario_cli.py run <scenario_id>"
        )
        print("[STATS] Generate reports with: python scenario_cli.py report")
        print("[MONITOR] Monitor scenarios with: python scenario_cli.py monitor")

    except KeyboardInterrupt:
        print("\n[STOP] Demo stopped by user")


if __name__ == "__main__":
    main()
