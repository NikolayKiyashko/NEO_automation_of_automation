#!/usr/bin/env python3
"""
NEO Framework - Monitoring & Observability Demo
Demonstration of monitoring and observability capabilities
"""

import time
import random
from datetime import datetime, timedelta
from monitoring_manager import MonitoringManager, MetricType, AlertSeverity, ServiceStatus


def print_header(title: str):
    """Print a formatted header"""
    print(f"\n{'='*80}")
    print(f" {title}")
    print(f"{'='*80}")


def print_section(title: str):
    """Print a formatted section"""
    print(f"\n[MONITOR] {title}")
    print("-" * 60)


def demo_basic_monitoring():
    """Demonstrate basic monitoring capabilities"""
    print_header("BASIC MONITORING CAPABILITIES DEMO")

    # Initialize monitoring manager
    monitoring = MonitoringManager()

    # Show available metric collectors
    print_section("Available Metric Collectors")
    collectors = monitoring.metric_collectors
    for name, collector in collectors.items():
        print(f"  • {name.title()} Collector")

    # Show available alert managers
    print_section("Available Alert Managers")
    alert_managers = monitoring.alert_managers
    for name, manager in alert_managers.items():
        print(f"  • {name.title()} Alert Manager")

    # Show available dashboard generators
    print_section("Available Dashboard Generators")
    dashboards = monitoring.dashboard_generators
    for name, generator in dashboards.items():
        print(f"  • {name.title()} Dashboard Generator")

    # Show predefined alert rules
    print_section("Predefined Alert Rules")
    rules = monitoring.alert_rules
    for rule_id, rule in rules.items():
        print(f"  • {rule_id}: {rule['description']}")
        print(f"    Metric: {rule['metric_name']}, Threshold: {rule['threshold']}, Severity: {rule['severity'].value}")


def demo_metric_collection():
    """Demonstrate metric collection"""
    print_header("METRIC COLLECTION DEMO")

    monitoring = MonitoringManager()

    # Collect system metrics
    print_section("System Metrics Collection")
    system_collector = monitoring.metric_collectors["system"]
    system_metrics = system_collector.collect_metrics(monitoring.service_urls)
    
    print(f"  Collected {len(system_metrics)} system metrics:")
    for metric in system_metrics:
        print(f"    • {metric.name}: {metric.value} {metric.metric_type.value}")

    # Collect application metrics
    print_section("Application Metrics Collection")
    app_collector = monitoring.metric_collectors["application"]
    app_metrics = app_collector.collect_metrics(monitoring.service_urls)
    
    print(f"  Collected {len(app_metrics)} application metrics:")
    for metric in app_metrics:
        print(f"    • {metric.name}: {metric.value} {metric.metric_type.value}")

    # Collect network metrics
    print_section("Network Metrics Collection")
    network_collector = monitoring.metric_collectors["network"]
    network_metrics = network_collector.collect_metrics(monitoring.service_urls)
    
    print(f"  Collected {len(network_metrics)} network metrics:")
    for metric in network_metrics:
        print(f"    • {metric.name}: {metric.value} {metric.metric_type.value}")

    # Collect database metrics
    print_section("Database Metrics Collection")
    db_collector = monitoring.metric_collectors["database"]
    db_metrics = db_collector.collect_metrics(monitoring.service_urls)
    
    print(f"  Collected {len(db_metrics)} database metrics:")
    for metric in db_metrics:
        print(f"    • {metric.name}: {metric.value} {metric.metric_type.value}")


def demo_service_health():
    """Demonstrate service health monitoring"""
    print_header("SERVICE HEALTH MONITORING DEMO")

    monitoring = MonitoringManager()

    # Check service health
    print_section("Service Health Check")
    monitoring._check_service_health()
    
    health_data = monitoring.get_service_health()
    for service in health_data:
        status_icon = "[HEALTHY]" if service["status"] == "healthy" else "[DEGRADED]" if service["status"] == "degraded" else "[UNHEALTHY]"
        print(f"  {status_icon} {service['service_name']}")
        print(f"    Status: {service['status']}")
        print(f"    Uptime: {service['uptime']:.1f}%")
        print(f"    Response Time: {service['response_time']:.2f}ms")
        print(f"    Error Rate: {service['error_rate']:.1f}%")
        print(f"    Last Check: {service['last_check']}")
        print()


def demo_alert_system():
    """Demonstrate alert system"""
    print_header("ALERT SYSTEM DEMO")

    monitoring = MonitoringManager()

    # Show alert rules
    print_section("Alert Rules Configuration")
    rules = monitoring.alert_rules
    for rule_id, rule in rules.items():
        print(f"  • {rule_id}")
        print(f"    Metric: {rule['metric_name']}")
        print(f"    Threshold: {rule['threshold']}")
        print(f"    Severity: {rule['severity'].value}")
        print(f"    Description: {rule['description']}")
        print()

    # Simulate some metrics to trigger alerts
    print_section("Simulating High CPU Usage Alert")
    
    # Create a high CPU usage metric
    from monitoring_manager import Metric
    high_cpu_metric = Metric(
        name="cpu_usage_percent",
        value=85.0,  # Above threshold of 80
        metric_type=MetricType.GAUGE,
        service="system",
        labels={"host": "localhost"}
    )
    
    monitoring._store_metric(high_cpu_metric)
    
    # Evaluate alert rules
    monitoring._evaluate_alert_rules()
    
    # Check for alerts
    alerts = monitoring.get_alerts(status="firing")
    if alerts:
        print(f"  [ALERT] {len(alerts)} alerts are firing:")
        for alert in alerts:
            print(f"    • {alert['name']}: {alert['description']}")
            print(f"      Current Value: {alert['current_value']}, Threshold: {alert['threshold_value']}")
    else:
        print("  [OK] No alerts are currently firing")


def demo_dashboards():
    """Demonstrate dashboard generation"""
    print_header("DASHBOARD GENERATION DEMO")

    monitoring = MonitoringManager()

    # Generate different types of dashboards
    dashboard_types = ["system", "application", "business"]
    
    for dashboard_type in dashboard_types:
        print_section(f"{dashboard_type.title()} Dashboard")
        
        try:
            dashboard = monitoring.generate_dashboard(dashboard_type)
            print(f"  Title: {dashboard['title']}")
            print(f"  Type: {dashboard['type']}")
            
            if "widgets" in dashboard:
                print(f"  Widgets: {len(dashboard['widgets'])}")
                for widget in dashboard["widgets"]:
                    print(f"    • {widget['title']} ({widget['type']})")
        except Exception as e:
            print(f"  Error: {e}")


def demo_monitoring_report():
    """Demonstrate monitoring report generation"""
    print_header("MONITORING REPORT GENERATION DEMO")

    monitoring = MonitoringManager()

    # Generate comprehensive report
    print_section("Generating Comprehensive Report")
    
    try:
        report = monitoring.generate_report()
        
        print("  Report Summary:")
        summary = report["summary"]
        print(f"    Total Metrics: {summary['total_metrics']}")
        print(f"    Active Alerts: {summary['active_alerts']}")
        print(f"    Healthy Services: {summary['healthy_services']}/{summary['total_services']}")
        print(f"    Uptime Percentage: {summary['uptime_percentage']:.1f}%")
        
        if report["metrics_by_type"]:
            print("  Metrics by Type:")
            for metric_type, count in report["metrics_by_type"].items():
                print(f"    {metric_type}: {count}")
        
        if report["alerts_by_severity"]:
            print("  Alerts by Severity:")
            for severity, count in report["alerts_by_severity"].items():
                print(f"    {severity}: {count}")
        
        if report["top_metrics"]:
            print("  Top Metrics:")
            for metric in report["top_metrics"][:5]:
                print(f"    {metric['name']}: {metric['count']} data points")
        
    except Exception as e:
        print(f"  Error: {e}")


def demo_live_monitoring():
    """Demonstrate live monitoring"""
    print_header("LIVE MONITORING DEMO")

    monitoring = MonitoringManager()

    # Start monitoring
    print_section("Starting Live Monitoring")
    print("  Monitoring for 10 seconds...")
    
    try:
        monitoring.start_monitoring(interval=2)
        
        for i in range(5):  # 5 iterations = 10 seconds
            time.sleep(2)
            
            # Get current status
            health = monitoring.get_service_health()
            alerts = monitoring.get_alerts(status="firing")
            
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"  [{timestamp}] System Status:")
            
            # Service health
            for service in health:
                status_icon = "[HEALTHY]" if service["status"] == "healthy" else "[DEGRADED]" if service["status"] == "degraded" else "[UNHEALTHY]"
                print(f"    {status_icon} {service['service_name']} - {service['response_time']:.1f}ms")
            
            # Active alerts
            if alerts:
                print(f"    [ALERTS] {len(alerts)} active alerts")
            else:
                print(f"    [OK] No active alerts")
        
        monitoring.stop_monitoring()
        print("  [STOP] Live monitoring completed")
        
    except Exception as e:
        print(f"  Error: {e}")


def demo_metric_analysis():
    """Demonstrate metric analysis capabilities"""
    print_header("METRIC ANALYSIS DEMO")

    monitoring = MonitoringManager()

    # Collect some sample metrics
    print_section("Collecting Sample Metrics")
    
    # Simulate collecting metrics over time
    for i in range(10):
        # CPU usage with some variation
        cpu_usage = 50 + random.uniform(-10, 20)
        from monitoring_manager import Metric
        metric = Metric(
            name="cpu_usage_percent",
            value=cpu_usage,
            metric_type=MetricType.GAUGE,
            service="system",
            labels={"host": "localhost", "iteration": str(i)}
        )
        monitoring._store_metric(metric)
        
        # Memory usage with some variation
        memory_usage = 60 + random.uniform(-5, 15)
        metric = Metric(
            name="memory_usage_percent",
            value=memory_usage,
            metric_type=MetricType.GAUGE,
            service="system",
            labels={"host": "localhost", "iteration": str(i)}
        )
        monitoring._store_metric(metric)
    
    print(f"  Collected 20 sample metrics")

    # Analyze metrics
    print_section("Metric Analysis")
    
    # Get CPU usage metrics
    cpu_metrics = monitoring.get_metrics("cpu_usage_percent")
    if cpu_metrics:
        values = [m["value"] for m in cpu_metrics]
        avg_cpu = sum(values) / len(values)
        max_cpu = max(values)
        min_cpu = min(values)
        
        print(f"  CPU Usage Analysis:")
        print(f"    Average: {avg_cpu:.1f}%")
        print(f"    Maximum: {max_cpu:.1f}%")
        print(f"    Minimum: {min_cpu:.1f}%")
        print(f"    Data Points: {len(values)}")
    
    # Get memory usage metrics
    memory_metrics = monitoring.get_metrics("memory_usage_percent")
    if memory_metrics:
        values = [m["value"] for m in memory_metrics]
        avg_memory = sum(values) / len(values)
        max_memory = max(values)
        min_memory = min(values)
        
        print(f"  Memory Usage Analysis:")
        print(f"    Average: {avg_memory:.1f}%")
        print(f"    Maximum: {max_memory:.1f}%")
        print(f"    Minimum: {min_memory:.1f}%")
        print(f"    Data Points: {len(values)}")


def demo_alert_management():
    """Demonstrate alert management"""
    print_header("ALERT MANAGEMENT DEMO")

    monitoring = MonitoringManager()

    # Add custom alert rule
    print_section("Adding Custom Alert Rule")
    
    try:
        monitoring.add_alert_rule("demo_high_memory", {
            "metric_name": "memory_usage_percent",
            "threshold": 70.0,
            "severity": AlertSeverity.MEDIUM,
            "description": "Memory usage is above 70%",
            "service": "system"
        })
        print("  [PASS] Custom alert rule added successfully")
    except Exception as e:
        print(f"  [ERROR] Error adding alert rule: {e}")

    # Test alert rule
    print_section("Testing Alert Rule")
    
    # Create a high memory usage metric
    from monitoring_manager import Metric
    high_memory_metric = Metric(
        name="memory_usage_percent",
        value=75.0,  # Above threshold of 70
        metric_type=MetricType.GAUGE,
        service="system",
        labels={"host": "localhost"}
    )
    
    monitoring._store_metric(high_memory_metric)
    monitoring._evaluate_alert_rules()
    
    # Check for alerts
    alerts = monitoring.get_alerts(status="firing")
    if alerts:
        print(f"  [ALERT] {len(alerts)} alerts are firing:")
        for alert in alerts:
            if alert["name"] == "demo_high_memory":
                print(f"    • {alert['name']}: {alert['description']}")
                print(f"      Current Value: {alert['current_value']}, Threshold: {alert['threshold_value']}")
    else:
        print("  [OK] No alerts are currently firing")


def demo_data_management():
    """Demonstrate data management capabilities"""
    print_header("DATA MANAGEMENT DEMO")

    monitoring = MonitoringManager()

    # Show database structure
    print_section("Database Structure")
    print("  Tables:")
    print("    • metrics - Store monitoring metrics")
    print("    • alerts - Store alert information")
    print("    • service_health - Store service health status")
    print("    • logs - Store log entries")

    # Show data retention
    print_section("Data Retention")
    print("  • Metrics: 24 hours (configurable)")
    print("  • Alerts: Indefinite (with status tracking)")
    print("  • Service Health: 24 hours (configurable)")
    print("  • Logs: 24 hours (configurable)")

    # Show data cleanup
    print_section("Data Cleanup")
    print("  • Automatic cleanup of old data")
    print("  • Configurable retention periods")
    print("  • Database optimization")


def main():
    """Main demo function"""
    print("NEO Framework - Monitoring & Observability Demo")
    print("This demo showcases monitoring and observability capabilities")
    
    try:
        # Run all demos
        demo_basic_monitoring()
        demo_metric_collection()
        demo_service_health()
        demo_alert_system()
        demo_dashboards()
        demo_monitoring_report()
        demo_live_monitoring()
        demo_metric_analysis()
        demo_alert_management()
        demo_data_management()
        
        print_header("DEMO COMPLETED")
        print("[PASS] All monitoring and observability demos completed successfully!")
        print("[TIP] Try starting monitoring with: python monitoring_cli.py start --interval 30")
        print("[STATS] Generate reports with: python monitoring_cli.py report")
        print("[LIVE] Live monitoring with: python monitoring_cli.py live --interval 5")
        
    except KeyboardInterrupt:
        print("\n[STOP] Demo stopped by user")


if __name__ == "__main__":
    main()
