#!/usr/bin/env python3
"""
NEO Framework - Monitoring & Observability CLI
Command-line interface for monitoring and observability
"""

import argparse
import json
import sys
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any

from monitoring_manager import MonitoringManager, AlertSeverity, ServiceStatus


class MonitoringCLI:
    """Command-line interface for monitoring and observability"""

    def __init__(self):
        self.monitoring = MonitoringManager()

    def start_monitoring(self, args):
        """Start monitoring system"""
        interval = args.interval
        duration = args.duration

        print(f"\n{'='*80}")
        print("STARTING MONITORING SYSTEM")
        print(f"Interval: {interval}s, Duration: {duration}s")
        print(f"{'='*80}")

        try:
            self.monitoring.start_monitoring(interval=interval)
            
            if duration > 0:
                print(f"Monitoring for {duration} seconds...")
                time.sleep(duration)
                self.monitoring.stop_monitoring()
                print("Monitoring completed")
            else:
                print("Monitoring started. Press Ctrl+C to stop.")
                try:
                    while True:
                        time.sleep(1)
                except KeyboardInterrupt:
                    self.monitoring.stop_monitoring()
                    print("\nMonitoring stopped by user")

        except Exception as e:
            print(f"[ERROR] Error starting monitoring: {e}")
            sys.exit(1)

    def stop_monitoring(self, args):
        """Stop monitoring system"""
        print(f"\n{'='*80}")
        print("STOPPING MONITORING SYSTEM")
        print(f"{'='*80}")

        try:
            self.monitoring.stop_monitoring()
            print("[PASS] Monitoring stopped successfully")
        except Exception as e:
            print(f"[ERROR] Error stopping monitoring: {e}")

    def show_metrics(self, args):
        """Show monitoring metrics"""
        metric_name = args.metric_name
        service = args.service
        limit = args.limit

        print(f"\n{'='*80}")
        print("MONITORING METRICS")
        print(f"{'='*80}")

        try:
            metrics = self.monitoring.get_metrics(
                metric_name=metric_name,
                service=service
            )

            if not metrics:
                print("No metrics found")
                return

            # Limit results
            if limit > 0:
                metrics = metrics[:limit]

            print(f"Found {len(metrics)} metrics")
            print()

            # Group by metric name
            by_name = {}
            for metric in metrics:
                name = metric["name"]
                if name not in by_name:
                    by_name[name] = []
                by_name[name].append(metric)

            for name, metric_list in by_name.items():
                print(f"[METRIC] {name}")
                print(f"   Count: {len(metric_list)}")
                
                if metric_list:
                    latest = metric_list[0]  # Most recent
                    print(f"   Latest Value: {latest['value']}")
                    print(f"   Type: {latest['metric_type']}")
                    print(f"   Service: {latest['service']}")
                    print(f"   Timestamp: {latest['timestamp']}")
                    
                    if latest['labels']:
                        print(f"   Labels: {latest['labels']}")
                
                print()

        except Exception as e:
            print(f"[ERROR] Error getting metrics: {e}")

    def show_alerts(self, args):
        """Show monitoring alerts"""
        status = args.status
        severity = args.severity
        service = args.service

        print(f"\n{'='*80}")
        print("MONITORING ALERTS")
        print(f"{'='*80}")

        try:
            alerts = self.monitoring.get_alerts(
                status=status,
                severity=severity,
                service=service
            )

            if not alerts:
                print("No alerts found")
                return

            print(f"Found {len(alerts)} alerts")
            print()

            for alert in alerts:
                status_icon = "[FIRING]" if alert["status"] == "firing" else "[RESOLVED]"
                severity_icon = {
                    "critical": "[CRITICAL]",
                    "high": "[HIGH]",
                    "medium": "[MEDIUM]",
                    "low": "[LOW]",
                    "info": "[INFO]"
                }.get(alert["severity"], "[UNKNOWN]")
                
                print(f"{status_icon} {severity_icon} {alert['name']}")
                print(f"   Description: {alert['description']}")
                print(f"   Service: {alert['service']}")
                print(f"   Metric: {alert['metric_name']}")
                print(f"   Current Value: {alert['current_value']}")
                print(f"   Threshold: {alert['threshold_value']}")
                print(f"   Created: {alert['created_at']}")
                
                if alert["resolved_at"]:
                    print(f"   Resolved: {alert['resolved_at']}")
                
                print()

        except Exception as e:
            print(f"[ERROR] Error getting alerts: {e}")

    def show_health(self, args):
        """Show service health status"""
        service = args.service

        print(f"\n{'='*80}")
        print("SERVICE HEALTH STATUS")
        print(f"{'='*80}")

        try:
            if service:
                health = self.monitoring.get_service_health(service)
                if health:
                    self._print_service_health(health)
                else:
                    print(f"Service {service} not found")
            else:
                health_list = self.monitoring.get_service_health()
                for health in health_list:
                    self._print_service_health(health)
                    print()

        except Exception as e:
            print(f"[ERROR] Error getting service health: {e}")

    def _print_service_health(self, health: Dict[str, Any]):
        """Print service health information"""
        status_icon = {
            "healthy": "[HEALTHY]",
            "degraded": "[DEGRADED]",
            "unhealthy": "[UNHEALTHY]",
            "unknown": "[UNKNOWN]"
        }.get(health["status"], "[UNKNOWN]")
        
        print(f"{status_icon} {health['service_name']}")
        print(f"   Status: {health['status']}")
        print(f"   Uptime: {health['uptime']:.1f}%")
        print(f"   Response Time: {health['response_time']:.2f}ms")
        print(f"   Error Rate: {health['error_rate']:.1f}%")
        print(f"   Last Check: {health['last_check']}")
        
        if health["checks"]:
            print("   Health Checks:")
            for check in health["checks"]:
                check_status = "[PASS]" if check.get("status") == "pass" else "[FAIL]"
                print(f"     {check_status} {check['name']}")
                if "response_time" in check:
                    print(f"       Response Time: {check['response_time']:.2f}ms")
                if "error" in check:
                    print(f"       Error: {check['error']}")

    def generate_dashboard(self, args):
        """Generate monitoring dashboard"""
        dashboard_type = args.dashboard_type

        print(f"\n{'='*80}")
        print(f"GENERATING {dashboard_type.upper()} DASHBOARD")
        print(f"{'='*80}")

        try:
            dashboard = self.monitoring.generate_dashboard(dashboard_type)
            
            print(f"Dashboard: {dashboard['title']}")
            print(f"Type: {dashboard['type']}")
            print()
            
            if "widgets" in dashboard:
                print("Widgets:")
                for widget in dashboard["widgets"]:
                    print(f"  • {widget['title']} ({widget['type']})")
                    if "data" in widget and widget["data"]:
                        print(f"    Data Points: {len(widget['data'])}")
            
            # Save dashboard
            if args.save:
                filename = f"dashboard_{dashboard_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, "w") as f:
                    json.dump(dashboard, f, indent=2)
                print(f"\n[SAVE] Dashboard saved to: {filename}")

        except Exception as e:
            print(f"[ERROR] Error generating dashboard: {e}")

    def generate_report(self, args):
        """Generate monitoring report"""
        print(f"\n{'='*80}")
        print("GENERATING MONITORING REPORT")
        print(f"{'='*80}")

        try:
            report = self.monitoring.generate_report()
            
            print(f"[STATS] SUMMARY:")
            summary = report["summary"]
            print(f"   Total Metrics: {summary['total_metrics']}")
            print(f"   Active Alerts: {summary['active_alerts']}")
            print(f"   Healthy Services: {summary['healthy_services']}/{summary['total_services']}")
            print(f"   Uptime Percentage: {summary['uptime_percentage']:.1f}%")
            
            if report["metrics_by_type"]:
                print(f"\n[METRICS] BY TYPE:")
                for metric_type, count in report["metrics_by_type"].items():
                    print(f"   {metric_type}: {count}")
            
            if report["alerts_by_severity"]:
                print(f"\n[ALERTS] BY SEVERITY:")
                for severity, count in report["alerts_by_severity"].items():
                    print(f"   {severity}: {count}")
            
            if report["recent_alerts"]:
                print(f"\n[ALERTS] RECENT ALERTS:")
                for alert in report["recent_alerts"][:5]:
                    status_icon = "[FIRING]" if alert["status"] == "firing" else "[RESOLVED]"
                    print(f"   {status_icon} {alert['name']} - {alert['description']}")
            
            if report["top_metrics"]:
                print(f"\n[METRICS] TOP METRICS:")
                for metric in report["top_metrics"][:5]:
                    print(f"   {metric['name']}: {metric['count']} data points")
            
            # Save report
            if args.save:
                filename = f"monitoring_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, "w") as f:
                    json.dump(report, f, indent=2)
                print(f"\n[SAVE] Report saved to: {filename}")

        except Exception as e:
            print(f"[ERROR] Error generating report: {e}")

    def add_alert_rule(self, args):
        """Add a new alert rule"""
        rule_id = args.rule_id
        metric_name = args.metric_name
        threshold = args.threshold
        severity = args.severity
        description = args.description
        service = args.service

        print(f"\n{'='*80}")
        print("ADDING ALERT RULE")
        print(f"{'='*80}")

        try:
            rule_config = {
                "metric_name": metric_name,
                "threshold": threshold,
                "severity": AlertSeverity(severity),
                "description": description,
                "service": service
            }
            
            self.monitoring.add_alert_rule(rule_id, rule_config)
            print(f"[PASS] Alert rule '{rule_id}' added successfully")
            print(f"   Metric: {metric_name}")
            print(f"   Threshold: {threshold}")
            print(f"   Severity: {severity}")
            print(f"   Service: {service}")

        except Exception as e:
            print(f"[ERROR] Error adding alert rule: {e}")

    def test_alert(self, args):
        """Test alert rule"""
        rule_id = args.rule_id

        print(f"\n{'='*80}")
        print(f"TESTING ALERT RULE: {rule_id}")
        print(f"{'='*80}")

        try:
            if rule_id not in self.monitoring.alert_rules:
                print(f"Alert rule '{rule_id}' not found")
                return
            
            rule = self.monitoring.alert_rules[rule_id]
            print(f"Rule: {rule}")
            
            # Get current metric value
            metrics = self.monitoring.get_metrics(metric_name=rule["metric_name"])
            if metrics:
                latest_metric = metrics[0]
                current_value = latest_metric["value"]
                threshold = rule["threshold"]
                
                print(f"Current Value: {current_value}")
                print(f"Threshold: {threshold}")
                
                if current_value > threshold:
                    print("[ALERT] Threshold exceeded - Alert would fire")
                else:
                    print("[OK] Threshold not exceeded - Alert would not fire")
            else:
                print("No metrics found for this rule")

        except Exception as e:
            print(f"[ERROR] Error testing alert rule: {e}")

    def monitor_live(self, args):
        """Live monitoring display"""
        interval = args.interval
        duration = args.duration

        print(f"\n{'='*80}")
        print("LIVE MONITORING")
        print(f"Interval: {interval}s, Duration: {duration}s")
        print(f"{'='*80}")

        try:
            start_time = time.time()
            
            while True:
                # Get current status
                health = self.monitoring.get_service_health()
                alerts = self.monitoring.get_alerts(status="firing")
                
                timestamp = datetime.now().strftime("%H:%M:%S")
                print(f"\n[{timestamp}] System Status:")
                
                # Service health
                for service in health:
                    status_icon = "[HEALTHY]" if service["status"] == "healthy" else "[DEGRADED]" if service["status"] == "degraded" else "[UNHEALTHY]"
                    print(f"   {status_icon} {service['service_name']} - {service['response_time']:.1f}ms")
                
                # Active alerts
                if alerts:
                    print(f"   [ALERTS] {len(alerts)} active alerts")
                    for alert in alerts[:3]:  # Show first 3
                        print(f"     - {alert['name']}: {alert['description']}")
                
                # Check duration
                if duration > 0 and time.time() - start_time >= duration:
                    break
                
                time.sleep(interval)

        except KeyboardInterrupt:
            print("\n\n[STOP] Live monitoring stopped by user")
        except Exception as e:
            print(f"[ERROR] Error in live monitoring: {e}")

    def cleanup_data(self, args):
        """Clean up old monitoring data"""
        days = args.days

        print(f"\n{'='*80}")
        print(f"CLEANING UP DATA OLDER THAN {days} DAYS")
        print(f"{'='*80}")

        try:
            # This would be implemented in the monitoring manager
            print("[INFO] Cleanup functionality will be implemented in future versions")
            print(f"Would clean up data older than {days} days")

        except Exception as e:
            print(f"[ERROR] Error cleaning up data: {e}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="NEO Framework - Monitoring & Observability CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python monitoring_cli.py start --interval 30 --duration 60
  python monitoring_cli.py metrics --service neo-core --limit 10
  python monitoring_cli.py alerts --status firing --severity critical
  python monitoring_cli.py health --service neo-core
  python monitoring_cli.py dashboard --type system --save
  python monitoring_cli.py report --save
  python monitoring_cli.py add-rule --rule-id high_cpu --metric-name cpu_usage_percent --threshold 80 --severity high --description "High CPU usage" --service system
  python monitoring_cli.py test-alert --rule-id high_cpu
  python monitoring_cli.py live --interval 5 --duration 30
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Start monitoring
    start_parser = subparsers.add_parser("start", help="Start monitoring system")
    start_parser.add_argument("--interval", type=int, default=30, help="Monitoring interval in seconds")
    start_parser.add_argument("--duration", type=int, default=0, help="Monitoring duration in seconds (0 = infinite)")

    # Stop monitoring
    stop_parser = subparsers.add_parser("stop", help="Stop monitoring system")

    # Show metrics
    metrics_parser = subparsers.add_parser("metrics", help="Show monitoring metrics")
    metrics_parser.add_argument("--metric-name", help="Filter by metric name")
    metrics_parser.add_argument("--service", help="Filter by service")
    metrics_parser.add_argument("--limit", type=int, default=50, help="Limit number of results")

    # Show alerts
    alerts_parser = subparsers.add_parser("alerts", help="Show monitoring alerts")
    alerts_parser.add_argument("--status", help="Filter by alert status (firing, resolved)")
    alerts_parser.add_argument("--severity", help="Filter by alert severity (critical, high, medium, low, info)")
    alerts_parser.add_argument("--service", help="Filter by service")

    # Show health
    health_parser = subparsers.add_parser("health", help="Show service health status")
    health_parser.add_argument("--service", help="Show specific service health")

    # Generate dashboard
    dashboard_parser = subparsers.add_parser("dashboard", help="Generate monitoring dashboard")
    dashboard_parser.add_argument("--type", default="system", choices=["system", "application", "business"], help="Dashboard type")
    dashboard_parser.add_argument("--save", action="store_true", help="Save dashboard to file")

    # Generate report
    report_parser = subparsers.add_parser("report", help="Generate monitoring report")
    report_parser.add_argument("--save", action="store_true", help="Save report to file")

    # Add alert rule
    add_rule_parser = subparsers.add_parser("add-rule", help="Add new alert rule")
    add_rule_parser.add_argument("--rule-id", required=True, help="Rule ID")
    add_rule_parser.add_argument("--metric-name", required=True, help="Metric name to monitor")
    add_rule_parser.add_argument("--threshold", type=float, required=True, help="Threshold value")
    add_rule_parser.add_argument("--severity", required=True, choices=["critical", "high", "medium", "low", "info"], help="Alert severity")
    add_rule_parser.add_argument("--description", required=True, help="Alert description")
    add_rule_parser.add_argument("--service", required=True, help="Service name")

    # Test alert
    test_alert_parser = subparsers.add_parser("test-alert", help="Test alert rule")
    test_alert_parser.add_argument("--rule-id", required=True, help="Rule ID to test")

    # Live monitoring
    live_parser = subparsers.add_parser("live", help="Live monitoring display")
    live_parser.add_argument("--interval", type=int, default=5, help="Update interval in seconds")
    live_parser.add_argument("--duration", type=int, default=0, help="Monitoring duration in seconds (0 = infinite)")

    # Cleanup data
    cleanup_parser = subparsers.add_parser("cleanup", help="Clean up old monitoring data")
    cleanup_parser.add_argument("--days", type=int, default=7, help="Keep data newer than this many days")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    cli = MonitoringCLI()

    try:
        if args.command == "start":
            cli.start_monitoring(args)
        elif args.command == "stop":
            cli.stop_monitoring(args)
        elif args.command == "metrics":
            cli.show_metrics(args)
        elif args.command == "alerts":
            cli.show_alerts(args)
        elif args.command == "health":
            cli.show_health(args)
        elif args.command == "dashboard":
            cli.generate_dashboard(args)
        elif args.command == "report":
            cli.generate_report(args)
        elif args.command == "add-rule":
            cli.add_alert_rule(args)
        elif args.command == "test-alert":
            cli.test_alert(args)
        elif args.command == "live":
            cli.monitor_live(args)
        elif args.command == "cleanup":
            cli.cleanup_data(args)

    except KeyboardInterrupt:
        print("\n\n[STOP] Operation cancelled by user")


if __name__ == "__main__":
    main()
