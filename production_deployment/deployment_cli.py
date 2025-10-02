#!/usr/bin/env python3
"""
NEO Framework - Production Deployment CLI
Command-line interface for deployment and scaling management
"""

import argparse
import json
import sys
import time
import yaml
from datetime import datetime, timedelta
from typing import List, Dict, Any

from deployment_manager import DeploymentManager, DeploymentStatus, EnvironmentType, ScalingStrategy


class DeploymentCLI:
    """Command-line interface for production deployment"""

    def __init__(self):
        self.deployment_manager = DeploymentManager()

    def list_configs(self, args):
        """List available deployment configurations"""
        configs = self.deployment_manager.deployment_configs

        if not configs:
            print("No deployment configurations available")
            return

        print(f"\n{'='*80}")
        print("AVAILABLE DEPLOYMENT CONFIGURATIONS")
        print(f"{'='*80}")

        for config_name, config in configs.items():
            print(f"\n[DEPLOY] {config.name}")
            print(f"   Environment: {config.environment.value}")
            print(f"   Version: {config.version}")
            print(f"   Services: {', '.join(config.services)}")
            print(f"   Replicas: {config.replicas}")
            print(f"   Scaling Strategy: {config.scaling_strategy.value}")
            print(f"   Rollback Enabled: {'Yes' if config.rollback_enabled else 'No'}")

    def deploy(self, args):
        """Deploy services using specified configuration"""
        config_name = args.config_name
        dry_run = args.dry_run

        try:
            print(f"\n{'='*80}")
            print(f"DEPLOYING: {config_name.upper()}")
            print(f"{'='*80}")

            if dry_run:
                print("[DRY] DRY RUN MODE - No actual deployment will be performed")

            result = self.deployment_manager.deploy(config_name, dry_run=dry_run)

            print(f"\n[STATS] DEPLOYMENT RESULTS:")
            print(f"   Deployment ID: {result.deployment_id}")
            print(f"   Success: {'[PASS]' if result.success else '[FAIL]'}")
            print(f"   Status: {result.status.value}")
            print(f"   Duration: {result.duration:.2f}s")
            print(f"   Services Deployed: {len(result.services_deployed)}")
            print(f"   Services Failed: {len(result.services_failed)}")

            if result.services_deployed:
                print(f"\n[SUCCESS] DEPLOYED SERVICES:")
                for service in result.services_deployed:
                    print(f"   • {service}")

            if result.services_failed:
                print(f"\n[FAILED] FAILED SERVICES:")
                for service in result.services_failed:
                    print(f"   • {service}")

            if result.logs:
                print(f"\n[LOGS] DEPLOYMENT LOGS:")
                for log in result.logs[-10:]:  # Show last 10 logs
                    print(f"   {log}")

            if result.error_message:
                print(f"\n[ERROR] {result.error_message}")

            # Save result to file
            if args.save:
                filename = f"deployment_result_{result.deployment_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, "w") as f:
                    json.dump(asdict(result), f, indent=2, default=str)
                print(f"\n[SAVE] Result saved to: {filename}")

        except Exception as e:
            print(f"[ERROR] Error deploying: {e}")
            sys.exit(1)

    def show_status(self, args):
        """Show deployment status"""
        deployment_id = args.deployment_id

        print(f"\n{'='*80}")
        print("DEPLOYMENT STATUS")
        print(f"{'='*80}")

        try:
            if deployment_id:
                result = self.deployment_manager.get_deployment_status(deployment_id)
                if result:
                    self._print_deployment_status(result)
                else:
                    print(f"Deployment {deployment_id} not found")
            else:
                results = self.deployment_manager.get_deployment_status()
                if not results:
                    print("No deployments found")
                    return
                
                for result in results:
                    self._print_deployment_status(result)
                    print()

        except Exception as e:
            print(f"[ERROR] Error getting deployment status: {e}")

    def _print_deployment_status(self, result):
        """Print deployment status information"""
        status_icon = "[SUCCESS]" if result.success else "[FAILED]"
        print(f"{status_icon} {result.config.name}")
        print(f"   Deployment ID: {result.deployment_id}")
        print(f"   Status: {result.status.value}")
        print(f"   Environment: {result.config.environment.value}")
        print(f"   Version: {result.config.version}")
        print(f"   Duration: {result.duration:.2f}s")
        print(f"   Start Time: {result.start_time}")
        if result.end_time:
            print(f"   End Time: {result.end_time}")
        print(f"   Services: {len(result.services_deployed)}/{len(result.config.services)}")
        print(f"   Rollback Available: {'Yes' if result.rollback_available else 'No'}")

    def rollback(self, args):
        """Rollback a deployment"""
        deployment_id = args.deployment_id

        print(f"\n{'='*80}")
        print(f"ROLLING BACK DEPLOYMENT: {deployment_id}")
        print(f"{'='*80}")

        try:
            success = self.deployment_manager.rollback(deployment_id)
            
            if success:
                print("[PASS] Deployment rolled back successfully")
            else:
                print("[FAIL] Rollback failed")

        except Exception as e:
            print(f"[ERROR] Error rolling back: {e}")

    def scale(self, args):
        """Scale a service"""
        service_name = args.service_name
        replicas = args.replicas

        print(f"\n{'='*80}")
        print(f"SCALING SERVICE: {service_name}")
        print(f"Target Replicas: {replicas}")
        print(f"{'='*80}")

        try:
            success = self.deployment_manager.scale_service(service_name, replicas)
            
            if success:
                print(f"[PASS] Service {service_name} scaled to {replicas} replicas")
            else:
                print(f"[FAIL] Failed to scale service {service_name}")

        except Exception as e:
            print(f"[ERROR] Error scaling service: {e}")

    def health_check(self, args):
        """Check service health"""
        service_name = args.service_name

        print(f"\n{'='*80}")
        print("SERVICE HEALTH CHECK")
        print(f"{'='*80}")

        try:
            if service_name:
                # Check specific service
                health_status = self.deployment_manager._get_health_status_summary()
                print(f"Service: {service_name}")
                print(f"Overall Health: {health_status['health_percentage']:.1f}%")
            else:
                # Check all services
                health_status = self.deployment_manager._get_health_status_summary()
                print(f"Total Services: {health_status['total_services']}")
                print(f"Healthy Services: {health_status['healthy_services']}")
                print(f"Unhealthy Services: {health_status['unhealthy_services']}")
                print(f"Health Percentage: {health_status['health_percentage']:.1f}%")

        except Exception as e:
            print(f"[ERROR] Error checking health: {e}")

    def start_monitoring(self, args):
        """Start health monitoring"""
        interval = args.interval

        print(f"\n{'='*80}")
        print(f"STARTING HEALTH MONITORING")
        print(f"Interval: {interval}s")
        print(f"{'='*80}")

        try:
            self.deployment_manager.start_health_monitoring(interval=interval)
            print("[PASS] Health monitoring started")
            print("Press Ctrl+C to stop monitoring")

            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                self.deployment_manager.stop_health_monitoring()
                print("\n[STOP] Health monitoring stopped")

        except Exception as e:
            print(f"[ERROR] Error starting monitoring: {e}")

    def generate_report(self, args):
        """Generate deployment report"""
        print(f"\n{'='*80}")
        print("GENERATING DEPLOYMENT REPORT")
        print(f"{'='*80}")

        try:
            report = self.deployment_manager.generate_deployment_report()
            
            print(f"[STATS] SUMMARY:")
            summary = report["summary"]
            print(f"   Total Deployments: {summary['total_deployments']}")
            print(f"   Successful: {summary['successful_deployments']}")
            print(f"   Failed: {summary['failed_deployments']}")
            print(f"   Success Rate: {summary['success_rate']:.1f}%")
            print(f"   Average Deployment Time: {summary['average_deployment_time']:.2f}s")

            if report["deployments_by_environment"]:
                print(f"\n[DEPLOY] BY ENVIRONMENT:")
                for env, count in report["deployments_by_environment"].items():
                    print(f"   {env}: {count}")

            if report["health_status"]:
                health = report["health_status"]
                print(f"\n[HEALTH] SERVICE HEALTH:")
                print(f"   Total Services: {health['total_services']}")
                print(f"   Healthy: {health['healthy_services']}")
                print(f"   Unhealthy: {health['unhealthy_services']}")
                print(f"   Health Percentage: {health['health_percentage']:.1f}%")

            # Save report
            if args.save:
                filename = f"deployment_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, "w") as f:
                    json.dump(report, f, indent=2)
                print(f"\n[SAVE] Report saved to: {filename}")

        except Exception as e:
            print(f"[ERROR] Error generating report: {e}")

    def create_manifests(self, args):
        """Create Kubernetes manifests"""
        config_name = args.config_name
        output_dir = args.output_dir

        print(f"\n{'='*80}")
        print(f"CREATING KUBERNETES MANIFESTS: {config_name}")
        print(f"Output Directory: {output_dir}")
        print(f"{'='*80}")

        try:
            manifests = self.deployment_manager.create_kubernetes_manifests(config_name)
            
            # Create output directory
            os.makedirs(output_dir, exist_ok=True)
            
            for filename, content in manifests.items():
                filepath = os.path.join(output_dir, filename)
                with open(filepath, "w") as f:
                    f.write(content)
                print(f"[CREATE] {filepath}")
            
            print(f"\n[PASS] Created {len(manifests)} manifest files")

        except Exception as e:
            print(f"[ERROR] Error creating manifests: {e}")

    def create_compose(self, args):
        """Create Docker Compose configuration"""
        config_name = args.config_name
        output_file = args.output_file

        print(f"\n{'='*80}")
        print(f"CREATING DOCKER COMPOSE: {config_name}")
        print(f"Output File: {output_file}")
        print(f"{'='*80}")

        try:
            compose_content = self.deployment_manager.create_docker_compose(config_name)
            
            with open(output_file, "w") as f:
                f.write(compose_content)
            
            print(f"[CREATE] {output_file}")
            print(f"[PASS] Docker Compose configuration created")

        except Exception as e:
            print(f"[ERROR] Error creating Docker Compose: {e}")

    def validate_config(self, args):
        """Validate deployment configuration"""
        config_name = args.config_name

        print(f"\n{'='*80}")
        print(f"VALIDATING CONFIGURATION: {config_name}")
        print(f"{'='*80}")

        try:
            if config_name not in self.deployment_manager.deployment_configs:
                print(f"[FAIL] Configuration {config_name} not found")
                return
            
            config = self.deployment_manager.deployment_configs[config_name]
            issues = []
            
            # Validate services
            if not config.services:
                issues.append("No services defined")
            
            # Validate replicas
            if config.replicas < 1:
                issues.append("Replicas must be at least 1")
            
            # Validate resource limits
            if config.resource_limits:
                if "cpu" in config.resource_limits:
                    cpu = config.resource_limits["cpu"]
                    if not cpu.endswith(("m", "")) and not cpu.isdigit():
                        issues.append("CPU limit format invalid")
                
                if "memory" in config.resource_limits:
                    memory = config.resource_limits["memory"]
                    if not memory.endswith(("Mi", "Gi", "M", "G")):
                        issues.append("Memory limit format invalid")
            
            # Validate health check
            if not config.health_check_url.startswith("/"):
                issues.append("Health check URL must start with /")
            
            if config.health_check_interval < 1:
                issues.append("Health check interval must be at least 1 second")
            
            if config.health_check_timeout < 1:
                issues.append("Health check timeout must be at least 1 second")
            
            # Display results
            if not issues:
                print("[PASS] Configuration validation successful!")
                print(f"   Environment: {config.environment.value}")
                print(f"   Services: {len(config.services)}")
                print(f"   Replicas: {config.replicas}")
                print(f"   Scaling Strategy: {config.scaling_strategy.value}")
            else:
                print("[FAIL] Configuration validation failed!")
                print("Issues found:")
                for issue in issues:
                    print(f"   - {issue}")

        except Exception as e:
            print(f"[ERROR] Error validating configuration: {e}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="NEO Framework - Production Deployment CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python deployment_cli.py list-configs
  python deployment_cli.py deploy neo-development --dry-run
  python deployment_cli.py deploy neo-production --save
  python deployment_cli.py status --deployment-id <id>
  python deployment_cli.py rollback --deployment-id <id>
  python deployment_cli.py scale --service-name neo-core --replicas 3
  python deployment_cli.py health-check --service-name neo-core
  python deployment_cli.py start-monitoring --interval 30
  python deployment_cli.py report --save
  python deployment_cli.py create-manifests neo-production --output-dir ./k8s
  python deployment_cli.py create-compose neo-development --output-file docker-compose.yml
  python deployment_cli.py validate-config neo-production
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # List configurations
    list_configs_parser = subparsers.add_parser("list-configs", help="List available deployment configurations")

    # Deploy
    deploy_parser = subparsers.add_parser("deploy", help="Deploy services using specified configuration")
    deploy_parser.add_argument("config_name", help="Configuration name to deploy")
    deploy_parser.add_argument("--dry-run", action="store_true", help="Simulate deployment without actual deployment")
    deploy_parser.add_argument("--save", action="store_true", help="Save deployment result to file")

    # Show status
    status_parser = subparsers.add_parser("status", help="Show deployment status")
    status_parser.add_argument("--deployment-id", help="Specific deployment ID to show")

    # Rollback
    rollback_parser = subparsers.add_parser("rollback", help="Rollback a deployment")
    rollback_parser.add_argument("--deployment-id", required=True, help="Deployment ID to rollback")

    # Scale
    scale_parser = subparsers.add_parser("scale", help="Scale a service")
    scale_parser.add_argument("--service-name", required=True, help="Service name to scale")
    scale_parser.add_argument("--replicas", type=int, required=True, help="Target number of replicas")

    # Health check
    health_parser = subparsers.add_parser("health-check", help="Check service health")
    health_parser.add_argument("--service-name", help="Specific service to check")

    # Start monitoring
    monitoring_parser = subparsers.add_parser("start-monitoring", help="Start health monitoring")
    monitoring_parser.add_argument("--interval", type=int, default=30, help="Monitoring interval in seconds")

    # Generate report
    report_parser = subparsers.add_parser("report", help="Generate deployment report")
    report_parser.add_argument("--save", action="store_true", help="Save report to file")

    # Create manifests
    manifests_parser = subparsers.add_parser("create-manifests", help="Create Kubernetes manifests")
    manifests_parser.add_argument("config_name", help="Configuration name")
    manifests_parser.add_argument("--output-dir", default="./k8s", help="Output directory for manifests")

    # Create compose
    compose_parser = subparsers.add_parser("create-compose", help="Create Docker Compose configuration")
    compose_parser.add_argument("config_name", help="Configuration name")
    compose_parser.add_argument("--output-file", default="docker-compose.yml", help="Output file for compose")

    # Validate config
    validate_parser = subparsers.add_parser("validate-config", help="Validate deployment configuration")
    validate_parser.add_argument("config_name", help="Configuration name to validate")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    cli = DeploymentCLI()

    try:
        if args.command == "list-configs":
            cli.list_configs(args)
        elif args.command == "deploy":
            cli.deploy(args)
        elif args.command == "status":
            cli.show_status(args)
        elif args.command == "rollback":
            cli.rollback(args)
        elif args.command == "scale":
            cli.scale(args)
        elif args.command == "health-check":
            cli.health_check(args)
        elif args.command == "start-monitoring":
            cli.start_monitoring(args)
        elif args.command == "report":
            cli.generate_report(args)
        elif args.command == "create-manifests":
            cli.create_manifests(args)
        elif args.command == "create-compose":
            cli.create_compose(args)
        elif args.command == "validate-config":
            cli.validate_config(args)

    except KeyboardInterrupt:
        print("\n\n[STOP] Operation cancelled by user")


if __name__ == "__main__":
    main()
