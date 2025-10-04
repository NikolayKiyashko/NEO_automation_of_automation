#!/usr/bin/env python3
"""
NEO Framework - Chaos Engineering Demo
Demonstration of chaos engineering capabilities
"""

import time
import json
from datetime import datetime
from pathlib import Path

from chaos_manager import ChaosManager
from chaos_integration import ChaosIntegration


def print_header(title: str):
    """Print a formatted header"""
    print(f"\n{'='*60}")
    print(f"[CHAOS] {title}")
    print(f"{'='*60}")


def print_section(title: str):
    """Print a formatted section"""
    print(f"\n[INFO] {title}")
    print("-" * 40)


def demo_basic_chaos():
    """Demonstrate basic chaos engineering"""
    print_header("BASIC CHAOS ENGINEERING DEMO")
    
    # Initialize chaos manager
    chaos_manager = ChaosManager()
    
    # List available experiments
    print_section("Available Experiments")
    experiments = chaos_manager.list_experiments()
    for exp in experiments[:3]:  # Show first 3
        print(f"  • {exp['name']}")
        print(f"    Type: {exp['chaos_type']}")
        print(f"    Duration: {exp['duration']}s")
        print(f"    Target: {', '.join(exp['target_services'])}")
        print()
    
    # Run a simple experiment (dry run)
    print_section("Running Service Restart Experiment (Dry Run)")
    try:
        result = chaos_manager.run_experiment("service_restart_neo_core", dry_run=True)
        print(f"  Status: {result.status.value}")
        print(f"  Success: {'[PASS]' if result.success else '[FAIL]'}")
        print(f"  Duration: {result.duration:.1f}s")
        print(f"  Recovery Time: {result.recovery_time:.1f}s")
        
        if result.recommendations:
            print("  Recommendations:")
            for rec in result.recommendations:
                print(f"    - {rec}")
    except Exception as e:
        print(f"  Error: {e}")


def demo_chaos_suites():
    """Demonstrate chaos experiment suites"""
    print_header("CHAOS EXPERIMENT SUITES DEMO")
    
    chaos_manager = ChaosManager()
    
    # Define demo suites
    suites = {
        "Basic Resilience": [
            "service_restart_neo_core",
            "memory_pressure_high"
        ],
        "Comprehensive Testing": [
            "service_restart_all",
            "memory_pressure_high",
            "cpu_pressure_spike",
            "network_latency_high"
        ],
        "Extreme Stress": [
            "service_restart_all",
            "memory_pressure_high",
            "cpu_pressure_spike",
            "network_latency_high",
            "container_kill_random",
            "cascade_failure_core_down"
        ]
    }
    
    for suite_name, experiments in suites.items():
        print_section(f"Suite: {suite_name}")
        print(f"  Experiments: {len(experiments)}")
        
        # Run suite (dry run)
        results = []
        for i, exp_id in enumerate(experiments, 1):
            print(f"    [{i}/{len(experiments)}] {exp_id}...", end=" ")
            try:
                result = chaos_manager.run_experiment(exp_id, dry_run=True)
                results.append(result)
                print("[PASS]" if result.success else "[FAIL]")
            except Exception as e:
                print(f"Error: {e}")
        
        # Suite summary
        if results:
            successful = len([r for r in results if r.success])
            success_rate = successful / len(results)
            print(f"  Suite Result: {successful}/{len(results)} ({success_rate:.1%})")


def demo_chaos_integration():
    """Demonstrate chaos engineering integration"""
    print_header("CHAOS INTEGRATION DEMO")
    
    # Initialize chaos integration
    chaos_integration = ChaosIntegration()
    
    # Enable auto-chaos
    print_section("Enabling Auto-Chaos")
    chaos_integration.enable_auto_chaos()
    
    # Schedule experiments
    print_section("Scheduling Experiments")
    chaos_integration.schedule_experiment("service_restart_neo_core", "now", dry_run=True)
    chaos_integration.schedule_experiment("memory_pressure_high", "in_5_minutes", dry_run=True)
    
    # Run scheduled experiments
    print_section("Running Scheduled Experiments")
    chaos_integration.run_scheduled_experiments()
    
    # Generate dashboard data
    print_section("Generating Dashboard Data")
    dashboard_data = chaos_integration.generate_chaos_dashboard_data()
    print(f"  Auto-chaos enabled: {dashboard_data['auto_chaos_enabled']}")
    print(f"  Scheduled experiments: {dashboard_data['scheduled_experiments']}")
    print(f"  Running experiments: {dashboard_data['running_experiments']}")
    
    # Show trends
    trends = dashboard_data['experiment_trends']
    print(f"  Trend: {trends['trend']}")
    print(f"  Success rate: {trends['success_rate']:.1%}")
    print(f"  Confidence: {trends['confidence']:.1%}")


def demo_chaos_monitoring():
    """Demonstrate chaos monitoring capabilities"""
    print_header("CHAOS MONITORING DEMO")
    
    chaos_integration = ChaosIntegration()
    
    # Monitor system health
    print_section("System Health Monitoring")
    health = chaos_integration.chaos_manager.system_monitor.get_system_health()
    
    if 'error' in health:
        print(f"  Error: {health['error']}")
    else:
        print(f"  Healthy services: {health['healthy_services']}/{health['total_services']}")
        
        if 'system_metrics' in health:
            metrics = health['system_metrics']
            print(f"  CPU: {metrics.get('cpu_percent', 0):.1f}%")
            print(f"  Memory: {metrics.get('memory_percent', 0):.1f}%")
            print(f"  Disk: {metrics.get('disk_percent', 0):.1f}%")
    
    # Run health-based chaos
    print_section("Health-Based Chaos")
    chaos_integration.run_health_check_chaos(health_threshold=0.8)
    
    # Run load-based chaos
    print_section("Load-Based Chaos")
    chaos_integration.run_load_based_chaos(load_threshold=0.7)


def demo_chaos_reporting():
    """Demonstrate chaos reporting capabilities"""
    print_header("CHAOS REPORTING DEMO")
    
    chaos_manager = ChaosManager()
    
    # Generate chaos report
    print_section("Generating Chaos Report")
    report = chaos_manager.generate_chaos_report()
    
    print(f"  Total experiments: {report['total_experiments']}")
    print(f"  Successful: {report['successful_experiments']}")
    print(f"  Success rate: {report['success_rate']:.1%}")
    
    if report['experiments_by_type']:
        print("  By experiment type:")
        for exp_type, stats in report['experiments_by_type'].items():
            success_rate = stats['successful'] / stats['total'] if stats['total'] > 0 else 0
            print(f"    {exp_type}: {stats['successful']}/{stats['total']} ({success_rate:.1%})")
    
    if report['recommendations']:
        print("  Recommendations:")
        for rec in report['recommendations']:
            print(f"    - {rec}")
    
    # Export data
    print_section("Exporting Chaos Data")
    chaos_integration = ChaosIntegration()
    filename = chaos_integration.export_chaos_data("demo_chaos_data.json")
    print(f"  Exported to: {filename}")


def demo_advanced_chaos():
    """Demonstrate advanced chaos engineering features"""
    print_header("ADVANCED CHAOS ENGINEERING DEMO")
    
    chaos_manager = ChaosManager()
    
    # Show all experiment types
    print_section("Available Chaos Types")
    chaos_types = set()
    for exp in chaos_manager.list_experiments():
        chaos_types.add(exp['chaos_type'])
    
    for chaos_type in sorted(chaos_types):
        print(f"  • {chaos_type}")
    
    # Demonstrate different experiment types
    print_section("Experiment Type Demonstrations")
    
    experiment_demos = [
        ("Service Restart", "service_restart_neo_core"),
        ("Memory Pressure", "memory_pressure_high"),
        ("CPU Pressure", "cpu_pressure_spike"),
        ("Network Latency", "network_latency_high"),
        ("Container Kill", "container_kill_random"),
        ("Cascade Failure", "cascade_failure_core_down")
    ]
    
    for demo_name, exp_id in experiment_demos:
        print(f"  {demo_name}:")
        try:
            result = chaos_manager.run_experiment(exp_id, dry_run=True)
            print(f"    Success: {'[PASS]' if result.success else '[FAIL]'}")
            print(f"    Duration: {result.duration:.1f}s")
        except Exception as e:
            print(f"    Error: {e}")


def main():
    """Main demo function"""
    print("[CHAOS] NEO Framework Chaos Engineering Demo")
    print("This demo showcases chaos engineering capabilities")
    print("All experiments run in DRY RUN mode for safety")
    
    try:
        # Run all demos
        demo_basic_chaos()
        demo_chaos_suites()
        demo_chaos_integration()
        demo_chaos_monitoring()
        demo_chaos_reporting()
        demo_advanced_chaos()
        
        print_header("DEMO COMPLETED")
        print("[PASS] All chaos engineering demos completed successfully!")
        print("[TIP] Try running actual experiments with: python chaos_cli.py run <experiment_id>")
        print("[STATS] Generate reports with: python chaos_cli.py report")
        print("[UPDATE] Monitor system with: python chaos_cli.py monitor")
        
    except KeyboardInterrupt:
        print("\n[STOP] Demo stopped by user")
    except Exception as e:
        print(f"\n[FAIL] Demo error: {e}")


if __name__ == "__main__":
    main()
