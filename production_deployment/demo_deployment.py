#!/usr/bin/env python3
"""
NEO Framework - Production Deployment Demo
Demonstration of deployment and scaling capabilities
"""

import time
import os
from datetime import datetime, timedelta
from deployment_manager import DeploymentManager, DeploymentStatus, EnvironmentType, ScalingStrategy


def print_header(title: str):
    """Print a formatted header"""
    print(f"\n{'='*80}")
    print(f" {title}")
    print(f"{'='*80}")


def print_section(title: str):
    """Print a formatted section"""
    print(f"\n[DEPLOY] {title}")
    print("-" * 60)


def demo_deployment_configs():
    """Demonstrate deployment configurations"""
    print_header("DEPLOYMENT CONFIGURATIONS DEMO")

    # Initialize deployment manager
    deployment_manager = DeploymentManager()

    # Show available configurations
    print_section("Available Deployment Configurations")
    configs = deployment_manager.deployment_configs
    
    for config_name, config in configs.items():
        print(f"  • {config.name}")
        print(f"    Environment: {config.environment.value}")
        print(f"    Version: {config.version}")
        print(f"    Services: {', '.join(config.services)}")
        print(f"    Replicas: {config.replicas}")
        print(f"    Scaling Strategy: {config.scaling_strategy.value}")
        print(f"    Rollback Enabled: {'Yes' if config.rollback_enabled else 'No'}")
        print()


def demo_deployment_process():
    """Demonstrate deployment process"""
    print_header("DEPLOYMENT PROCESS DEMO")

    deployment_manager = DeploymentManager()

    # Deploy to different environments
    environments = ["neo-development", "neo-staging", "neo-production"]
    
    for env in environments:
        print_section(f"Deploying to {env}")
        
        try:
            result = deployment_manager.deploy(env, dry_run=True)
            
            status_icon = "[PASS]" if result.success else "[FAIL]"
            print(f"  {status_icon} Deployment Result")
            print(f"    Deployment ID: {result.deployment_id}")
            print(f"    Status: {result.status.value}")
            print(f"    Duration: {result.duration:.2f}s")
            print(f"    Services Deployed: {len(result.services_deployed)}")
            print(f"    Services Failed: {len(result.services_failed)}")
            
            if result.services_deployed:
                print(f"    Deployed Services: {', '.join(result.services_deployed)}")
            
            if result.services_failed:
                print(f"    Failed Services: {', '.join(result.services_failed)}")
            
        except Exception as e:
            print(f"  [ERROR] {e}")


def demo_scaling_operations():
    """Demonstrate scaling operations"""
    print_header("SCALING OPERATIONS DEMO")

    deployment_manager = DeploymentManager()

    # Scale different services
    scaling_operations = [
        ("neo-core", 3),
        ("neo-parser", 2),
        ("neo-generator", 4),
        ("neo-runner", 2),
        ("neo-ci", 1)
    ]
    
    for service_name, replicas in scaling_operations:
        print_section(f"Scaling {service_name} to {replicas} replicas")
        
        try:
            success = deployment_manager.scale_service(service_name, replicas)
            
            if success:
                print(f"  [PASS] Service {service_name} scaled to {replicas} replicas")
            else:
                print(f"  [FAIL] Failed to scale service {service_name}")
                
        except Exception as e:
            print(f"  [ERROR] {e}")


def demo_health_monitoring():
    """Demonstrate health monitoring"""
    print_header("HEALTH MONITORING DEMO")

    deployment_manager = DeploymentManager()

    # Start health monitoring
    print_section("Starting Health Monitoring")
    print("  Monitoring for 10 seconds...")
    
    try:
        deployment_manager.start_health_monitoring(interval=2)
        
        for i in range(5):  # 5 iterations = 10 seconds
            time.sleep(2)
            
            # Get health status
            health_status = deployment_manager._get_health_status_summary()
            
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"  [{timestamp}] Health Status:")
            print(f"    Total Services: {health_status['total_services']}")
            print(f"    Healthy Services: {health_status['healthy_services']}")
            print(f"    Unhealthy Services: {health_status['unhealthy_services']}")
            print(f"    Health Percentage: {health_status['health_percentage']:.1f}%")
        
        deployment_manager.stop_health_monitoring()
        print("  [STOP] Health monitoring completed")
        
    except Exception as e:
        print(f"  [ERROR] {e}")


def demo_rollback_operations():
    """Demonstrate rollback operations"""
    print_header("ROLLBACK OPERATIONS DEMO")

    deployment_manager = DeploymentManager()

    # Simulate some deployments first
    print_section("Simulating Deployments")
    
    try:
        # Deploy to development
        result = deployment_manager.deploy("neo-development", dry_run=True)
        print(f"  [DEPLOY] Development deployment: {result.deployment_id}")
        
        # Deploy to staging
        result = deployment_manager.deploy("neo-staging", dry_run=True)
        print(f"  [DEPLOY] Staging deployment: {result.deployment_id}")
        
        # Show deployment status
        print_section("Deployment Status")
        deployments = deployment_manager.get_deployment_status()
        
        for deployment in deployments:
            status_icon = "[SUCCESS]" if deployment.success else "[FAILED]"
            print(f"  {status_icon} {deployment.config.name}")
            print(f"    ID: {deployment.deployment_id}")
            print(f"    Status: {deployment.status.value}")
            print(f"    Duration: {deployment.duration:.2f}s")
            print(f"    Rollback Available: {'Yes' if deployment.rollback_available else 'No'}")
        
        # Simulate rollback
        if deployments:
            latest_deployment = deployments[-1]
            print_section(f"Rolling back deployment: {latest_deployment.deployment_id}")
            
            success = deployment_manager.rollback(latest_deployment.deployment_id)
            
            if success:
                print(f"  [PASS] Deployment {latest_deployment.deployment_id} rolled back successfully")
            else:
                print(f"  [FAIL] Rollback failed for deployment {latest_deployment.deployment_id}")
        
    except Exception as e:
        print(f"  [ERROR] {e}")


def demo_kubernetes_manifests():
    """Demonstrate Kubernetes manifest generation"""
    print_header("KUBERNETES MANIFESTS DEMO")

    deployment_manager = DeploymentManager()

    # Generate manifests for different environments
    environments = ["neo-development", "neo-staging", "neo-production"]
    
    for env in environments:
        print_section(f"Generating Kubernetes Manifests for {env}")
        
        try:
            manifests = deployment_manager.create_kubernetes_manifests(env)
            
            print(f"  Generated {len(manifests)} manifest files:")
            for filename in manifests.keys():
                print(f"    • {filename}")
            
            # Show sample manifest content
            if manifests:
                first_manifest = list(manifests.keys())[0]
                content = manifests[first_manifest]
                lines = content.split('\n')[:10]  # First 10 lines
                print(f"  Sample content from {first_manifest}:")
                for line in lines:
                    print(f"    {line}")
                content_lines = content.split('\n')
                if len(content_lines) > 10:
                    print(f"    ... ({len(content_lines) - 10} more lines)")
            
        except Exception as e:
            print(f"  [ERROR] {e}")


def demo_docker_compose():
    """Demonstrate Docker Compose generation"""
    print_header("DOCKER COMPOSE DEMO")

    deployment_manager = DeploymentManager()

    # Generate compose files for different environments
    environments = ["neo-development", "neo-staging", "neo-production"]
    
    for env in environments:
        print_section(f"Generating Docker Compose for {env}")
        
        try:
            compose_content = deployment_manager.create_docker_compose(env)
            
            print(f"  Generated Docker Compose configuration")
            print(f"  Content length: {len(compose_content)} characters")
            
            # Show sample content
            lines = compose_content.split('\n')[:15]  # First 15 lines
            print(f"  Sample content:")
            for line in lines:
                print(f"    {line}")
            compose_lines = compose_content.split('\n')
            if len(compose_lines) > 15:
                print(f"    ... ({len(compose_lines) - 15} more lines)")
            
        except Exception as e:
            print(f"  [ERROR] {e}")


def demo_deployment_reporting():
    """Demonstrate deployment reporting"""
    print_header("DEPLOYMENT REPORTING DEMO")

    deployment_manager = DeploymentManager()

    # Generate comprehensive report
    print_section("Generating Deployment Report")
    
    try:
        report = deployment_manager.generate_deployment_report()
        
        print("  Report Summary:")
        summary = report["summary"]
        print(f"    Total Deployments: {summary['total_deployments']}")
        print(f"    Successful: {summary['successful_deployments']}")
        print(f"    Failed: {summary['failed_deployments']}")
        print(f"    Success Rate: {summary['success_rate']:.1f}%")
        print(f"    Average Deployment Time: {summary['average_deployment_time']:.2f}s")
        
        if report["deployments_by_environment"]:
            print("  Deployments by Environment:")
            for env, count in report["deployments_by_environment"].items():
                print(f"    {env}: {count}")
        
        if report["health_status"]:
            health = report["health_status"]
            print("  Service Health:")
            print(f"    Total Services: {health['total_services']}")
            print(f"    Healthy: {health['healthy_services']}")
            print(f"    Unhealthy: {health['unhealthy_services']}")
            print(f"    Health Percentage: {health['health_percentage']:.1f}%")
        
        if report["recent_deployments"]:
            print("  Recent Deployments:")
            for deployment in report["recent_deployments"][:3]:
                status_icon = "[SUCCESS]" if deployment["success"] else "[FAILED]"
                print(f"    {status_icon} {deployment['config']['name']} - {deployment['status']}")
        
    except Exception as e:
        print(f"  [ERROR] {e}")


def demo_configuration_validation():
    """Demonstrate configuration validation"""
    print_header("CONFIGURATION VALIDATION DEMO")

    deployment_manager = DeploymentManager()

    # Validate different configurations
    configs = ["neo-development", "neo-staging", "neo-production"]
    
    for config_name in configs:
        print_section(f"Validating Configuration: {config_name}")
        
        try:
            if config_name not in deployment_manager.deployment_configs:
                print(f"  [FAIL] Configuration {config_name} not found")
                continue
            
            config = deployment_manager.deployment_configs[config_name]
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
                print(f"  [PASS] Configuration validation successful!")
                print(f"    Environment: {config.environment.value}")
                print(f"    Services: {len(config.services)}")
                print(f"    Replicas: {config.replicas}")
                print(f"    Scaling Strategy: {config.scaling_strategy.value}")
            else:
                print(f"  [FAIL] Configuration validation failed!")
                print("    Issues found:")
                for issue in issues:
                    print(f"      - {issue}")
        
        except Exception as e:
            print(f"  [ERROR] {e}")


def demo_advanced_features():
    """Demonstrate advanced deployment features"""
    print_header("ADVANCED DEPLOYMENT FEATURES DEMO")

    deployment_manager = DeploymentManager()

    # Show advanced features
    print_section("Advanced Deployment Features")
    
    features = [
        "Blue-Green Deployments",
        "Canary Deployments", 
        "Rolling Updates",
        "Auto-scaling",
        "Health Checks",
        "Rollback Capabilities",
        "Multi-environment Support",
        "Resource Management",
        "Secret Management",
        "Volume Management",
        "Network Configuration",
        "Label and Annotation Support"
    ]
    
    for feature in features:
        print(f"  • {feature}")
    
    print_section("Deployment Strategies")
    
    strategies = [
        "Manual Scaling - Full control over replica count",
        "Horizontal Scaling - Scale based on load",
        "Vertical Scaling - Scale based on resource usage",
        "Auto Scaling - Intelligent scaling based on metrics"
    ]
    
    for strategy in strategies:
        print(f"  • {strategy}")
    
    print_section("Environment Types")
    
    environments = [
        "Development - Single replica, debug enabled",
        "Staging - Multiple replicas, production-like",
        "Production - High availability, optimized resources",
        "Testing - Isolated environment for testing"
    ]
    
    for env in environments:
        print(f"  • {env}")


def main():
    """Main demo function"""
    print("NEO Framework - Production Deployment Demo")
    print("This demo showcases deployment and scaling capabilities")
    
    try:
        # Run all demos
        demo_deployment_configs()
        demo_deployment_process()
        demo_scaling_operations()
        demo_health_monitoring()
        demo_rollback_operations()
        demo_kubernetes_manifests()
        demo_docker_compose()
        demo_deployment_reporting()
        demo_configuration_validation()
        demo_advanced_features()
        
        print_header("DEMO COMPLETED")
        print("[PASS] All production deployment demos completed successfully!")
        print("[TIP] Try deploying with: python deployment_cli.py deploy neo-development --dry-run")
        print("[STATS] Generate reports with: python deployment_cli.py report")
        print("[SCALE] Scale services with: python deployment_cli.py scale --service-name neo-core --replicas 3")
        
    except KeyboardInterrupt:
        print("\n[STOP] Demo stopped by user")


if __name__ == "__main__":
    main()
