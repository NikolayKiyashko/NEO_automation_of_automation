#!/usr/bin/env python3
"""
NEO Framework - Enterprise Features CLI
Command-line interface for enterprise features and integrations
"""

import argparse
import json
import sys
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any

from enterprise_manager import EnterpriseManager, EnterpriseFeature, IntegrationType, ComplianceStandard


class EnterpriseCLI:
    """Command-line interface for enterprise features"""

    def __init__(self):
        self.enterprise_manager = EnterpriseManager()

    def create_organization(self, args):
        """Create a new organization"""
        org_id = args.org_id
        org_name = args.org_name
        features = args.features or []
        compliance = args.compliance or []

        print(f"\n{'='*80}")
        print(f"CREATING ORGANIZATION: {org_name}")
        print(f"{'='*80}")

        try:
            # Convert feature strings to enums
            feature_enums = []
            for feature_str in features:
                try:
                    feature_enums.append(EnterpriseFeature(feature_str))
                except ValueError:
                    print(f"[WARNING] Unknown feature: {feature_str}")

            # Convert compliance strings to enums
            compliance_enums = []
            for compliance_str in compliance:
                try:
                    compliance_enums.append(ComplianceStandard(compliance_str))
                except ValueError:
                    print(f"[WARNING] Unknown compliance standard: {compliance_str}")

            config = self.enterprise_manager.create_organization(
                organization_id=org_id,
                organization_name=org_name,
                features=feature_enums,
                compliance_standards=compliance_enums
            )

            print(f"[PASS] Organization created successfully")
            print(f"   Organization ID: {config.organization_id}")
            print(f"   Organization Name: {config.organization_name}")
            print(f"   Features: {[f.value for f in config.features]}")
            print(f"   Compliance Standards: {[s.value for s in config.compliance_standards]}")

        except Exception as e:
            print(f"[ERROR] Error creating organization: {e}")

    def add_user(self, args):
        """Add a new user"""
        user_id = args.user_id
        username = args.username
        email = args.email
        roles = args.roles or ["user"]
        permissions = args.permissions or ["read", "execute"]
        organization_id = args.organization_id

        print(f"\n{'='*80}")
        print(f"ADDING USER: {username}")
        print(f"{'='*80}")

        try:
            from enterprise_manager import User
            
            user = User(
                user_id=user_id,
                username=username,
                email=email,
                roles=roles,
                permissions=permissions,
                organization_id=organization_id
            )

            success = self.enterprise_manager.add_user(user)
            
            if success:
                print(f"[PASS] User added successfully")
                print(f"   User ID: {user.user_id}")
                print(f"   Username: {user.username}")
                print(f"   Email: {user.email}")
                print(f"   Roles: {user.roles}")
                print(f"   Permissions: {user.permissions}")
            else:
                print(f"[FAIL] Failed to add user")

        except Exception as e:
            print(f"[ERROR] Error adding user: {e}")

    def authenticate_user(self, args):
        """Authenticate user"""
        username = args.username
        password = args.password

        print(f"\n{'='*80}")
        print(f"AUTHENTICATING USER: {username}")
        print(f"{'='*80}")

        try:
            user = self.enterprise_manager.authenticate_user(username, password)
            
            if user:
                print(f"[PASS] User authenticated successfully")
                print(f"   User ID: {user.user_id}")
                print(f"   Username: {user.username}")
                print(f"   Email: {user.email}")
                print(f"   Roles: {user.roles}")
                print(f"   Organization: {user.organization_id}")
            else:
                print(f"[FAIL] Authentication failed")

        except Exception as e:
            print(f"[ERROR] Error authenticating user: {e}")

    def check_permission(self, args):
        """Check user permission"""
        user_id = args.user_id
        permission = args.permission
        resource = args.resource

        print(f"\n{'='*80}")
        print(f"CHECKING PERMISSION: {permission}")
        print(f"{'='*80}")

        try:
            has_permission = self.enterprise_manager.check_permission(user_id, permission, resource)
            
            if has_permission:
                print(f"[PASS] User {user_id} has permission '{permission}'")
            else:
                print(f"[FAIL] User {user_id} does not have permission '{permission}'")

        except Exception as e:
            print(f"[ERROR] Error checking permission: {e}")

    def get_audit_logs(self, args):
        """Get audit logs"""
        user_id = args.user_id
        action = args.action
        start_date = args.start_date
        end_date = args.end_date
        limit = args.limit

        print(f"\n{'='*80}")
        print("AUDIT LOGS")
        print(f"{'='*80}")

        try:
            logs = self.enterprise_manager.get_audit_logs(
                user_id=user_id,
                action=action,
                start_date=start_date,
                end_date=end_date
            )

            if not logs:
                print("No audit logs found")
                return

            # Limit results
            if limit > 0:
                logs = logs[:limit]

            print(f"Found {len(logs)} audit logs")
            print()

            for log in logs:
                print(f"[AUDIT] {log['action']} - {log['resource']}")
                print(f"   User: {log['user_id']}")
                print(f"   Resource ID: {log.get('resource_id', 'N/A')}")
                print(f"   Timestamp: {log['timestamp']}")
                if log.get('details'):
                    print(f"   Details: {log['details']}")
                print()

        except Exception as e:
            print(f"[ERROR] Error getting audit logs: {e}")

    def generate_compliance_report(self, args):
        """Generate compliance report"""
        organization_id = args.organization_id
        standard = args.standard

        print(f"\n{'='*80}")
        print(f"GENERATING COMPLIANCE REPORT: {standard}")
        print(f"{'='*80}")

        try:
            # Convert standard string to enum
            try:
                standard_enum = ComplianceStandard(standard)
            except ValueError:
                print(f"[ERROR] Unknown compliance standard: {standard}")
                return

            report = self.enterprise_manager.generate_compliance_report(organization_id, standard_enum)
            
            print(f"[PASS] Compliance report generated")
            print(f"   Report ID: {report.report_id}")
            print(f"   Standard: {report.standard.value}")
            print(f"   Status: {report.status}")
            print(f"   Score: {report.score}")
            print(f"   Findings: {len(report.findings)}")
            print(f"   Recommendations: {len(report.recommendations)}")
            
            if report.findings:
                print(f"\n[FINDINGS]")
                for finding in report.findings:
                    status_icon = "[PASS]" if finding["status"] == "compliant" else "[FAIL]"
                    print(f"   {status_icon} {finding['category']}: {finding['details']}")
            
            if report.recommendations:
                print(f"\n[RECOMMENDATIONS]")
                for i, rec in enumerate(report.recommendations, 1):
                    print(f"   {i}. {rec}")

        except Exception as e:
            print(f"[ERROR] Error generating compliance report: {e}")

    def get_analytics(self, args):
        """Get analytics data"""
        organization_id = args.organization_id
        metric_type = args.metric_type

        print(f"\n{'='*80}")
        print("ANALYTICS DATA")
        print(f"{'='*80}")

        try:
            analytics = self.enterprise_manager.get_analytics_data(organization_id, metric_type)
            
            if not analytics:
                print("No analytics data found")
                return

            if metric_type:
                print(f"[ANALYTICS] {metric_type.upper()}")
                data = analytics.get(metric_type, {})
                for key, value in data.items():
                    print(f"   {key}: {value}")
            else:
                print(f"[ANALYTICS] ALL METRICS")
                for metric_name, data in analytics.items():
                    print(f"\n   {metric_name.upper()}:")
                    for key, value in data.items():
                        print(f"     {key}: {value}")

        except Exception as e:
            print(f"[ERROR] Error getting analytics: {e}")

    def create_integration(self, args):
        """Create integration"""
        integration_type = args.integration_type
        config_file = args.config_file

        print(f"\n{'='*80}")
        print(f"CREATING INTEGRATION: {integration_type}")
        print(f"{'='*80}")

        try:
            # Convert integration type string to enum
            try:
                type_enum = IntegrationType(integration_type)
            except ValueError:
                print(f"[ERROR] Unknown integration type: {integration_type}")
                return

            # Load configuration from file
            config = {}
            if config_file:
                with open(config_file, 'r') as f:
                    config = json.load(f)

            integration_id = self.enterprise_manager.create_integration(type_enum, config)
            
            print(f"[PASS] Integration created successfully")
            print(f"   Integration ID: {integration_id}")
            print(f"   Type: {integration_type}")
            print(f"   Configuration: {config}")

        except Exception as e:
            print(f"[ERROR] Error creating integration: {e}")

    def test_integration(self, args):
        """Test integration"""
        integration_id = args.integration_id

        print(f"\n{'='*80}")
        print(f"TESTING INTEGRATION: {integration_id}")
        print(f"{'='*80}")

        try:
            success = self.enterprise_manager.test_integration(integration_id)
            
            if success:
                print(f"[PASS] Integration test successful")
            else:
                print(f"[FAIL] Integration test failed")

        except Exception as e:
            print(f"[ERROR] Error testing integration: {e}")

    def get_summary(self, args):
        """Get enterprise summary"""
        print(f"\n{'='*80}")
        print("ENTERPRISE SUMMARY")
        print(f"{'='*80}")

        try:
            summary = self.enterprise_manager.get_enterprise_summary()
            
            print(f"[STATS] OVERVIEW:")
            stats = summary["summary"]
            for key, value in stats.items():
                print(f"   {key.replace('_', ' ').title()}: {value}")
            
            if summary["feature_usage"]:
                print(f"\n[FEATURES] USAGE:")
                for feature, count in summary["feature_usage"].items():
                    print(f"   {feature.replace('_', ' ').title()}: {count}")
            
            if summary["compliance_status"]:
                print(f"\n[COMPLIANCE] STATUS:")
                for status, count in summary["compliance_status"].items():
                    print(f"   {status.replace('_', ' ').title()}: {count}")
            
            if summary["organizations"]:
                print(f"\n[ORGANIZATIONS] LIST:")
                for org in summary["organizations"]:
                    print(f"   • {org['name']} ({org['id']})")
                    print(f"     Features: {', '.join(org['features'])}")
                    print(f"     Compliance: {', '.join(org['compliance_standards'])}")

        except Exception as e:
            print(f"[ERROR] Error getting summary: {e}")

    def list_features(self, args):
        """List available enterprise features"""
        print(f"\n{'='*80}")
        print("AVAILABLE ENTERPRISE FEATURES")
        print(f"{'='*80}")

        features = [
            ("SSO Integration", "Single Sign-On integration with external providers"),
            ("RBAC", "Role-Based Access Control for fine-grained permissions"),
            ("Audit Logging", "Comprehensive audit logging and compliance"),
            ("Compliance", "Compliance reporting for various standards"),
            ("Multi-tenancy", "Multi-tenant architecture support"),
            ("Advanced Analytics", "Advanced analytics and reporting"),
            ("Custom Integrations", "Custom integration capabilities"),
            ("Enterprise Support", "Priority enterprise support")
        ]

        for feature, description in features:
            print(f"  • {feature}")
            print(f"    {description}")
            print()

    def list_integrations(self, args):
        """List available integration types"""
        print(f"\n{'='*80}")
        print("AVAILABLE INTEGRATION TYPES")
        print(f"{'='*80}")

        integrations = [
            ("SSO Provider", "Single Sign-On providers (SAML, OAuth, etc.)"),
            ("Identity Provider", "Identity and access management systems"),
            ("Notification Service", "Email, SMS, and push notification services"),
            ("Analytics Platform", "Business intelligence and analytics platforms"),
            ("Monitoring Tool", "Application and infrastructure monitoring"),
            ("Ticketing System", "Support and issue tracking systems"),
            ("Documentation System", "Knowledge management and documentation")
        ]

        for integration, description in integrations:
            print(f"  • {integration}")
            print(f"    {description}")
            print()

    def list_compliance_standards(self, args):
        """List available compliance standards"""
        print(f"\n{'='*80}")
        print("AVAILABLE COMPLIANCE STANDARDS")
        print(f"{'='*80}")

        standards = [
            ("SOC2", "Service Organization Control 2"),
            ("ISO27001", "Information Security Management System"),
            ("GDPR", "General Data Protection Regulation"),
            ("HIPAA", "Health Insurance Portability and Accountability Act"),
            ("PCI DSS", "Payment Card Industry Data Security Standard"),
            ("SOX", "Sarbanes-Oxley Act")
        ]

        for standard, description in standards:
            print(f"  • {standard}")
            print(f"    {description}")
            print()


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="NEO Framework - Enterprise Features CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python enterprise_cli.py create-org --org-id acme --org-name "ACME Corp" --features sso_integration rbac --compliance soc2
  python enterprise_cli.py add-user --user-id user1 --username john.doe --email john@acme.com --org-id acme
  python enterprise_cli.py authenticate --username john.doe --password secret
  python enterprise_cli.py check-permission --user-id user1 --permission read --resource test
  python enterprise_cli.py audit-logs --user-id user1 --limit 10
  python enterprise_cli.py compliance-report --org-id acme --standard soc2
  python enterprise_cli.py analytics --org-id acme --metric-type user_activity
  python enterprise_cli.py create-integration --type sso_provider --config-file sso_config.json
  python enterprise_cli.py test-integration --integration-id uuid
  python enterprise_cli.py summary
  python enterprise_cli.py list-features
  python enterprise_cli.py list-integrations
  python enterprise_cli.py list-compliance-standards
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Create organization
    create_org_parser = subparsers.add_parser("create-org", help="Create a new organization")
    create_org_parser.add_argument("--org-id", required=True, help="Organization ID")
    create_org_parser.add_argument("--org-name", required=True, help="Organization name")
    create_org_parser.add_argument("--features", nargs="*", help="Enterprise features to enable")
    create_org_parser.add_argument("--compliance", nargs="*", help="Compliance standards")

    # Add user
    add_user_parser = subparsers.add_parser("add-user", help="Add a new user")
    add_user_parser.add_argument("--user-id", required=True, help="User ID")
    add_user_parser.add_argument("--username", required=True, help="Username")
    add_user_parser.add_argument("--email", required=True, help="Email address")
    add_user_parser.add_argument("--roles", nargs="*", help="User roles")
    add_user_parser.add_argument("--permissions", nargs="*", help="User permissions")
    add_user_parser.add_argument("--org-id", required=True, help="Organization ID")

    # Authenticate user
    auth_parser = subparsers.add_parser("authenticate", help="Authenticate user")
    auth_parser.add_argument("--username", required=True, help="Username")
    auth_parser.add_argument("--password", required=True, help="Password")

    # Check permission
    permission_parser = subparsers.add_parser("check-permission", help="Check user permission")
    permission_parser.add_argument("--user-id", required=True, help="User ID")
    permission_parser.add_argument("--permission", required=True, help="Permission to check")
    permission_parser.add_argument("--resource", help="Resource name")

    # Get audit logs
    audit_parser = subparsers.add_parser("audit-logs", help="Get audit logs")
    audit_parser.add_argument("--user-id", help="Filter by user ID")
    audit_parser.add_argument("--action", help="Filter by action")
    audit_parser.add_argument("--start-date", help="Start date (ISO format)")
    audit_parser.add_argument("--end-date", help="End date (ISO format)")
    audit_parser.add_argument("--limit", type=int, default=50, help="Limit number of results")

    # Generate compliance report
    compliance_parser = subparsers.add_parser("compliance-report", help="Generate compliance report")
    compliance_parser.add_argument("--org-id", required=True, help="Organization ID")
    compliance_parser.add_argument("--standard", required=True, help="Compliance standard")

    # Get analytics
    analytics_parser = subparsers.add_parser("analytics", help="Get analytics data")
    analytics_parser.add_argument("--org-id", required=True, help="Organization ID")
    analytics_parser.add_argument("--metric-type", help="Specific metric type")

    # Create integration
    integration_parser = subparsers.add_parser("create-integration", help="Create integration")
    integration_parser.add_argument("--type", required=True, help="Integration type")
    integration_parser.add_argument("--config-file", help="Configuration file path")

    # Test integration
    test_integration_parser = subparsers.add_parser("test-integration", help="Test integration")
    test_integration_parser.add_argument("--integration-id", required=True, help="Integration ID")

    # Get summary
    summary_parser = subparsers.add_parser("summary", help="Get enterprise summary")

    # List features
    list_features_parser = subparsers.add_parser("list-features", help="List available features")

    # List integrations
    list_integrations_parser = subparsers.add_parser("list-integrations", help="List integration types")

    # List compliance standards
    list_compliance_parser = subparsers.add_parser("list-compliance-standards", help="List compliance standards")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    cli = EnterpriseCLI()

    try:
        if args.command == "create-org":
            cli.create_organization(args)
        elif args.command == "add-user":
            cli.add_user(args)
        elif args.command == "authenticate":
            cli.authenticate_user(args)
        elif args.command == "check-permission":
            cli.check_permission(args)
        elif args.command == "audit-logs":
            cli.get_audit_logs(args)
        elif args.command == "compliance-report":
            cli.generate_compliance_report(args)
        elif args.command == "analytics":
            cli.get_analytics(args)
        elif args.command == "create-integration":
            cli.create_integration(args)
        elif args.command == "test-integration":
            cli.test_integration(args)
        elif args.command == "summary":
            cli.get_summary(args)
        elif args.command == "list-features":
            cli.list_features(args)
        elif args.command == "list-integrations":
            cli.list_integrations(args)
        elif args.command == "list-compliance-standards":
            cli.list_compliance_standards(args)

    except KeyboardInterrupt:
        print("\n\n[STOP] Operation cancelled by user")


if __name__ == "__main__":
    main()
