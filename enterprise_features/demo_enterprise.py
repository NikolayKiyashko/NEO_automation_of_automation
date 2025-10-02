#!/usr/bin/env python3
"""
NEO Framework - Enterprise Features Demo
Demonstration of enterprise features and integrations
"""

import time
import json
import random
from datetime import datetime, timedelta
from enterprise_manager import EnterpriseManager, EnterpriseFeature, IntegrationType, ComplianceStandard


def print_section(title: str):
    """Print section header"""
    print(f"\n{'='*80}")
    print(f" {title}")
    print(f"{'='*80}")


def print_step(step: str, description: str = ""):
    """Print step information"""
    print(f"\n[STEP] {step}")
    if description:
        print(f"       {description}")


def print_result(success: bool, message: str, details: str = ""):
    """Print result"""
    status = "[PASS]" if success else "[FAIL]"
    print(f"{status} {message}")
    if details:
        print(f"       {details}")


def demo_organization_management():
    """Demo organization management"""
    print_section("ORGANIZATION MANAGEMENT")
    
    enterprise_manager = EnterpriseManager()
    
    # Create organizations
    print_step("1", "Creating multiple organizations")
    
    organizations = [
        {
            "id": "acme_corp",
            "name": "ACME Corporation",
            "features": [EnterpriseFeature.SSO_INTEGRATION, EnterpriseFeature.RBAC, EnterpriseFeature.AUDIT_LOGGING],
            "compliance": [ComplianceStandard.SOC2, ComplianceStandard.ISO27001]
        },
        {
            "id": "tech_startup",
            "name": "Tech Startup Inc",
            "features": [EnterpriseFeature.RBAC, EnterpriseFeature.ADVANCED_ANALYTICS],
            "compliance": [ComplianceStandard.GDPR]
        },
        {
            "id": "healthcare_org",
            "name": "Healthcare Solutions",
            "features": [EnterpriseFeature.SSO_INTEGRATION, EnterpriseFeature.RBAC, EnterpriseFeature.COMPLIANCE, EnterpriseFeature.MULTI_TENANCY],
            "compliance": [ComplianceStandard.HIPAA, ComplianceStandard.SOC2]
        }
    ]
    
    for org in organizations:
        try:
            config = enterprise_manager.create_organization(
                organization_id=org["id"],
                organization_name=org["name"],
                features=org["features"],
                compliance_standards=org["compliance"]
            )
            print_result(True, f"Created organization: {org['name']}", f"Features: {len(config.features)}, Compliance: {len(config.compliance_standards)}")
        except Exception as e:
            print_result(False, f"Failed to create organization: {org['name']}", str(e))


def demo_user_management():
    """Demo user management"""
    print_section("USER MANAGEMENT")
    
    enterprise_manager = EnterpriseManager()
    
    # Add users
    print_step("1", "Adding users to organizations")
    
    users = [
        {
            "user_id": "admin_acme",
            "username": "admin.acme",
            "email": "admin@acme.com",
            "roles": ["admin"],
            "permissions": ["*"],
            "organization_id": "acme_corp"
        },
        {
            "user_id": "user_acme_1",
            "username": "john.doe",
            "email": "john.doe@acme.com",
            "roles": ["user"],
            "permissions": ["read", "execute"],
            "organization_id": "acme_corp"
        },
        {
            "user_id": "user_acme_2",
            "username": "jane.smith",
            "email": "jane.smith@acme.com",
            "roles": ["user", "viewer"],
            "permissions": ["read"],
            "organization_id": "acme_corp"
        },
        {
            "user_id": "admin_tech",
            "username": "admin.tech",
            "email": "admin@techstartup.com",
            "roles": ["admin"],
            "permissions": ["*"],
            "organization_id": "tech_startup"
        },
        {
            "user_id": "user_tech_1",
            "username": "dev.lead",
            "email": "dev.lead@techstartup.com",
            "roles": ["user"],
            "permissions": ["read", "execute", "create"],
            "organization_id": "tech_startup"
        }
    ]
    
    for user_data in users:
        try:
            from enterprise_manager import User
            user = User(**user_data)
            success = enterprise_manager.add_user(user)
            print_result(success, f"Added user: {user.username}", f"Roles: {user.roles}, Org: {user.organization_id}")
        except Exception as e:
            print_result(False, f"Failed to add user: {user_data['username']}", str(e))
    
    # Test authentication
    print_step("2", "Testing user authentication")
    
    auth_tests = [
        ("admin.acme", "password123"),
        ("john.doe", "password123"),
        ("invalid.user", "password123")
    ]
    
    for username, password in auth_tests:
        user = enterprise_manager.authenticate_user(username, password)
        if user:
            print_result(True, f"Authentication successful: {username}", f"User ID: {user.user_id}")
        else:
            print_result(False, f"Authentication failed: {username}")
    
    # Test permissions
    print_step("3", "Testing user permissions")
    
    permission_tests = [
        ("admin_acme", "read", "test_resource"),
        ("admin_acme", "write", "test_resource"),
        ("user_acme_1", "read", "test_resource"),
        ("user_acme_1", "write", "test_resource"),
        ("user_acme_2", "read", "test_resource"),
        ("user_acme_2", "write", "test_resource")
    ]
    
    for user_id, permission, resource in permission_tests:
        has_permission = enterprise_manager.check_permission(user_id, permission, resource)
        print_result(has_permission, f"Permission check: {user_id} -> {permission}", f"Resource: {resource}")


def demo_audit_logging():
    """Demo audit logging"""
    print_section("AUDIT LOGGING")
    
    enterprise_manager = EnterpriseManager()
    
    # Simulate various activities
    print_step("1", "Simulating user activities for audit logging")
    
    activities = [
        ("admin_acme", "user_login", "authentication", None),
        ("admin_acme", "create_user", "user", "user_new_1"),
        ("user_acme_1", "execute_test", "test_suite", "e2e_tests"),
        ("user_acme_1", "view_report", "report", "test_report_1"),
        ("user_acme_2", "view_dashboard", "dashboard", "main_dashboard"),
        ("admin_tech", "create_organization", "organization", "new_org"),
        ("dev.lead", "run_analysis", "analysis", "project_analysis")
    ]
    
    for user_id, action, resource, resource_id in activities:
        enterprise_manager._log_audit_event(
            user_id=user_id,
            action=action,
            resource=resource,
            resource_id=resource_id,
            details={"timestamp": datetime.now().isoformat(), "ip": "192.168.1.100"}
        )
        print_result(True, f"Logged activity: {action}", f"User: {user_id}, Resource: {resource}")
    
    # Get audit logs
    print_step("2", "Retrieving audit logs")
    
    # All logs
    all_logs = enterprise_manager.get_audit_logs()
    print_result(True, f"Retrieved {len(all_logs)} audit logs")
    
    # Filtered logs
    user_logs = enterprise_manager.get_audit_logs(user_id="admin_acme")
    print_result(True, f"Retrieved {len(user_logs)} logs for admin_acme")
    
    # Action filtered logs
    action_logs = enterprise_manager.get_audit_logs(action="user_login")
    print_result(True, f"Retrieved {len(action_logs)} login logs")
    
    # Show sample logs
    print_step("3", "Sample audit logs")
    for log in all_logs[:5]:  # Show first 5 logs
        print(f"   [{log['timestamp']}] {log['user_id']} -> {log['action']} ({log['resource']})")


def demo_compliance_reporting():
    """Demo compliance reporting"""
    print_section("COMPLIANCE REPORTING")
    
    enterprise_manager = EnterpriseManager()
    
    # Generate compliance reports
    print_step("1", "Generating compliance reports for different standards")
    
    compliance_tests = [
        ("acme_corp", ComplianceStandard.SOC2),
        ("acme_corp", ComplianceStandard.ISO27001),
        ("healthcare_org", ComplianceStandard.HIPAA),
        ("tech_startup", ComplianceStandard.GDPR)
    ]
    
    for org_id, standard in compliance_tests:
        try:
            report = enterprise_manager.generate_compliance_report(org_id, standard)
            print_result(True, f"Generated {standard.value} report for {org_id}", 
                        f"Status: {report.status}, Score: {report.score}")
            
            # Show findings
            if report.findings:
                print(f"       Findings: {len(report.findings)}")
                for finding in report.findings[:2]:  # Show first 2 findings
                    status_icon = "[PASS]" if finding["status"] == "compliant" else "[FAIL]"
                    print(f"         {status_icon} {finding['category']}: {finding['details']}")
            
            # Show recommendations
            if report.recommendations:
                print(f"       Recommendations: {len(report.recommendations)}")
                for rec in report.recommendations[:2]:  # Show first 2 recommendations
                    print(f"         • {rec}")
                    
        except Exception as e:
            print_result(False, f"Failed to generate {standard.value} report for {org_id}", str(e))


def demo_analytics():
    """Demo analytics"""
    print_section("ANALYTICS")
    
    enterprise_manager = EnterpriseManager()
    
    # Get analytics for different organizations
    print_step("1", "Retrieving analytics data")
    
    organizations = ["acme_corp", "tech_startup", "healthcare_org"]
    
    for org_id in organizations:
        try:
            analytics = enterprise_manager.get_analytics_data(org_id)
            print_result(True, f"Retrieved analytics for {org_id}")
            
            # Show analytics summary
            for metric_type, data in analytics.items():
                print(f"       {metric_type.upper()}:")
                for key, value in data.items():
                    print(f"         {key}: {value}")
            print()
            
        except Exception as e:
            print_result(False, f"Failed to get analytics for {org_id}", str(e))
    
    # Get specific metric types
    print_step("2", "Retrieving specific metric types")
    
    metric_types = ["user_activity", "system_usage", "performance_metrics"]
    
    for metric_type in metric_types:
        try:
            analytics = enterprise_manager.get_analytics_data("acme_corp", metric_type)
            print_result(True, f"Retrieved {metric_type} for acme_corp")
            for key, value in analytics.get(metric_type, {}).items():
                print(f"       {key}: {value}")
        except Exception as e:
            print_result(False, f"Failed to get {metric_type}", str(e))


def demo_integrations():
    """Demo integrations"""
    print_section("INTEGRATIONS")
    
    enterprise_manager = EnterpriseManager()
    
    # Create integrations
    print_step("1", "Creating various integrations")
    
    integration_configs = [
        {
            "type": IntegrationType.SSO_PROVIDER,
            "config": {
                "provider": "Okta",
                "saml_endpoint": "https://acme.okta.com/saml",
                "certificate": "cert_data_here"
            }
        },
        {
            "type": IntegrationType.NOTIFICATION_SERVICE,
            "config": {
                "provider": "Slack",
                "webhook_url": "https://hooks.slack.com/services/...",
                "channels": ["#alerts", "#notifications"]
            }
        },
        {
            "type": IntegrationType.ANALYTICS_PLATFORM,
            "config": {
                "provider": "Google Analytics",
                "tracking_id": "GA-123456789",
                "api_key": "api_key_here"
            }
        },
        {
            "type": IntegrationType.MONITORING_TOOL,
            "config": {
                "provider": "DataDog",
                "api_key": "dd_api_key",
                "app_key": "dd_app_key"
            }
        }
    ]
    
    integration_ids = []
    
    for integration in integration_configs:
        try:
            integration_id = enterprise_manager.create_integration(
                integration["type"], 
                integration["config"]
            )
            integration_ids.append(integration_id)
            print_result(True, f"Created {integration['type'].value} integration", f"ID: {integration_id}")
        except Exception as e:
            print_result(False, f"Failed to create {integration['type'].value} integration", str(e))
    
    # Test integrations
    print_step("2", "Testing integrations")
    
    for integration_id in integration_ids:
        try:
            success = enterprise_manager.test_integration(integration_id)
            print_result(success, f"Integration test: {integration_id}")
        except Exception as e:
            print_result(False, f"Integration test failed: {integration_id}", str(e))


def demo_enterprise_summary():
    """Demo enterprise summary"""
    print_section("ENTERPRISE SUMMARY")
    
    enterprise_manager = EnterpriseManager()
    
    print_step("1", "Generating comprehensive enterprise summary")
    
    try:
        summary = enterprise_manager.get_enterprise_summary()
        
        # Overview statistics
        print_result(True, "Enterprise Overview")
        stats = summary["summary"]
        for key, value in stats.items():
            print(f"       {key.replace('_', ' ').title()}: {value}")
        
        # Feature usage
        if summary["feature_usage"]:
            print(f"\n       [FEATURES] USAGE:")
            for feature, count in summary["feature_usage"].items():
                print(f"         {feature.replace('_', ' ').title()}: {count}")
        
        # Compliance status
        if summary["compliance_status"]:
            print(f"\n       [COMPLIANCE] STATUS:")
            for status, count in summary["compliance_status"].items():
                print(f"         {status.replace('_', ' ').title()}: {count}")
        
        # Organizations
        if summary["organizations"]:
            print(f"\n       [ORGANIZATIONS] LIST:")
            for org in summary["organizations"]:
                print(f"         • {org['name']} ({org['id']})")
                print(f"           Features: {', '.join(org['features'])}")
                print(f"           Compliance: {', '.join(org['compliance_standards'])}")
        
    except Exception as e:
        print_result(False, "Failed to generate enterprise summary", str(e))


def demo_advanced_features():
    """Demo advanced enterprise features"""
    print_section("ADVANCED ENTERPRISE FEATURES")
    
    enterprise_manager = EnterpriseManager()
    
    # Multi-tenancy demo
    print_step("1", "Multi-tenancy demonstration")
    
    # Create tenant-specific users
    tenants = ["tenant_a", "tenant_b", "tenant_c"]
    
    for i, tenant in enumerate(tenants):
        try:
            from enterprise_manager import User
            user = User(
                user_id=f"user_tenant_{i+1}",
                username=f"user.{tenant}",
                email=f"user@{tenant}.com",
                roles=["user"],
                permissions=["read", "execute"],
                organization_id="acme_corp",
                tenant_id=tenant
            )
            success = enterprise_manager.add_user(user)
            print_result(success, f"Created tenant user: {user.username}", f"Tenant: {tenant}")
        except Exception as e:
            print_result(False, f"Failed to create tenant user for {tenant}", str(e))
    
    # Enterprise support demo
    print_step("2", "Enterprise support system")
    
    support_manager = enterprise_manager.support_manager
    
    # Create support tickets
    ticket_priorities = ["critical", "high", "medium", "low"]
    
    for i, priority in enumerate(ticket_priorities):
        try:
            ticket_id = support_manager.create_support_ticket(
                user_id=f"user_tenant_{i+1}",
                priority=priority,
                description=f"Support ticket for {priority} priority issue"
            )
            print_result(True, f"Created {priority} priority ticket", f"Ticket ID: {ticket_id}")
            
            # Check SLA status
            sla_status = support_manager.get_sla_status(ticket_id)
            print(f"       SLA Status: {sla_status['sla_status']} ({sla_status['elapsed_hours']:.1f}h / {sla_status['sla_hours']}h)")
            
        except Exception as e:
            print_result(False, f"Failed to create {priority} priority ticket", str(e))
    
    # Analytics collection demo
    print_step("3", "Advanced analytics collection")
    
    analytics_manager = enterprise_manager.analytics_manager
    
    # Collect various metrics
    metrics = [
        ("api_calls", 1500),
        ("test_executions", 250),
        ("user_sessions", 45),
        ("error_rate", 0.5),
        ("response_time", 120.5)
    ]
    
    for metric_name, value in metrics:
        try:
            analytics_manager.collect_metric(
                metric_name, 
                value, 
                {"organization": "acme_corp", "timestamp": datetime.now().isoformat()}
            )
            print_result(True, f"Collected metric: {metric_name}", f"Value: {value}")
        except Exception as e:
            print_result(False, f"Failed to collect metric: {metric_name}", str(e))
    
    # Get analytics summary
    try:
        analytics_summary = analytics_manager.get_metrics_summary()
        print_result(True, "Analytics Summary")
        for metric, data in analytics_summary.items():
            print(f"       {metric}: {data}")
    except Exception as e:
        print_result(False, "Failed to get analytics summary", str(e))


def main():
    """Main demo function"""
    print("NEO Framework - Enterprise Features Demo")
    print("=" * 80)
    print("Demonstrating advanced enterprise features and integrations")
    print("=" * 80)
    
    try:
        # Run all demos
        demo_organization_management()
        time.sleep(1)
        
        demo_user_management()
        time.sleep(1)
        
        demo_audit_logging()
        time.sleep(1)
        
        demo_compliance_reporting()
        time.sleep(1)
        
        demo_analytics()
        time.sleep(1)
        
        demo_integrations()
        time.sleep(1)
        
        demo_advanced_features()
        time.sleep(1)
        
        demo_enterprise_summary()
        
        print_section("DEMO COMPLETED")
        print_result(True, "Enterprise Features Demo completed successfully!")
        print("All enterprise features demonstrated:")
        print("  • Organization management")
        print("  • User management and RBAC")
        print("  • Audit logging")
        print("  • Compliance reporting")
        print("  • Analytics and metrics")
        print("  • Integration management")
        print("  • Multi-tenancy")
        print("  • Enterprise support")
        print("  • Advanced analytics")
        
    except KeyboardInterrupt:
        print("\n\n[STOP] Demo interrupted by user")
    except Exception as e:
        print(f"\n[ERROR] Demo failed: {e}")


if __name__ == "__main__":
    main()
