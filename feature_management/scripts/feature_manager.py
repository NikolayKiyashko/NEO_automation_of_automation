#!/usr/bin/env python3
"""
NEO Framework Feature Manager
Centralized feature management system for NEO Framework
"""

import os
import yaml
import json
import argparse
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
from dataclasses import dataclass, asdict


@dataclass
class Feature:
    """Feature data structure"""

    id: str
    name: str
    description: str
    category: str
    status: str
    priority: str
    implementation: Dict[str, Any]
    target_users: List[str]
    use_cases: List[str]
    documentation: str
    created_date: str
    last_updated: str
    version: str
    test_coverage: int = 0
    performance_impact: str = "low"
    security_impact: str = "low"


class FeatureManager:
    """Feature management system"""

    def __init__(self, base_path: str = "feature_management"):
        self.base_path = Path(base_path)
        self.features_path = self.base_path / "features"
        self.flags_path = self.base_path / "feature_flags"

    def load_features(self, category: str = None) -> Dict[str, Feature]:
        """Load features from YAML files"""
        features = {}

        if category:
            feature_files = [self.features_path / f"{category}_features.yaml"]
        else:
            feature_files = list(self.features_path.glob("*_features.yaml"))

        for file_path in feature_files:
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f)

                if "features" in data:
                    for feature_id, feature_data in data["features"].items():
                        features[feature_id] = Feature(**feature_data)

        return features

    def load_feature_flags(self, environment: str = "development") -> Dict[str, Any]:
        """Load feature flags for specific environment"""
        flags_file = self.flags_path / f"{environment}.yaml"

        if not flags_file.exists():
            return {}

        with open(flags_file, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    def list_features(
        self, category: str = None, status: str = None, priority: str = None
    ) -> List[Feature]:
        """List features with optional filtering"""
        features = self.load_features(category)

        filtered_features = []
        for feature in features.values():
            if status and feature.status != status:
                continue
            if priority and feature.priority != priority:
                continue
            filtered_features.append(feature)

        return sorted(filtered_features, key=lambda x: x.name)

    def get_feature_status(self, feature_id: str) -> Optional[Feature]:
        """Get detailed feature status"""
        features = self.load_features()
        return features.get(feature_id)

    def get_feature_flags_status(
        self, feature_id: str, environment: str = "development"
    ) -> Dict[str, Any]:
        """Get feature flag status for specific environment"""
        flags = self.load_feature_flags(environment)

        if "feature_flags" not in flags:
            return {"enabled": False, "environment": environment}

        feature_flags = flags["feature_flags"].get(feature_id, {})
        feature_flags["environment"] = environment
        return feature_flags

    def enable_feature(self, feature_id: str, environment: str = "development"):
        """Enable feature for specific environment"""
        flags_file = self.flags_path / f"{environment}.yaml"

        # Load existing flags
        flags = self.load_feature_flags(environment)
        if "feature_flags" not in flags:
            flags["feature_flags"] = {}

        # Enable feature
        if feature_id not in flags["feature_flags"]:
            flags["feature_flags"][feature_id] = {}

        flags["feature_flags"][feature_id]["enabled"] = True
        flags["feature_flags"][feature_id]["last_updated"] = datetime.now().isoformat()

        # Save flags
        with open(flags_file, "w", encoding="utf-8") as f:
            yaml.dump(flags, f, default_flow_style=False, allow_unicode=True)

        print(f"[SUCCESS] Feature '{feature_id}' enabled for {environment} environment")

    def disable_feature(self, feature_id: str, environment: str = "development"):
        """Disable feature for specific environment"""
        flags_file = self.flags_path / f"{environment}.yaml"

        # Load existing flags
        flags = self.load_feature_flags(environment)
        if "feature_flags" not in flags:
            flags["feature_flags"] = {}

        # Disable feature
        if feature_id not in flags["feature_flags"]:
            flags["feature_flags"][feature_id] = {}

        flags["feature_flags"][feature_id]["enabled"] = False
        flags["feature_flags"][feature_id]["last_updated"] = datetime.now().isoformat()

        # Save flags
        with open(flags_file, "w", encoding="utf-8") as f:
            yaml.dump(flags, f, default_flow_style=False, allow_unicode=True)

        print(
            f"[SUCCESS] Feature '{feature_id}' disabled for {environment} environment"
        )

    def update_feature_status(self, feature_id: str, new_status: str):
        """Update feature lifecycle status"""
        features = self.load_features()
        feature = features.get(feature_id)

        if not feature:
            print(f"[ERROR] Feature '{feature_id}' not found")
            return

        # Update status
        feature.status = new_status
        feature.last_updated = datetime.now().isoformat()

        # Find and update the feature in the appropriate file
        category = feature.category
        feature_file = self.features_path / f"{category}_features.yaml"

        if feature_file.exists():
            with open(feature_file, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)

            if "features" in data and feature_id in data["features"]:
                data["features"][feature_id]["status"] = new_status
                data["features"][feature_id]["last_updated"] = feature.last_updated

                with open(feature_file, "w", encoding="utf-8") as f:
                    yaml.dump(data, f, default_flow_style=False, allow_unicode=True)

                print(
                    f"[SUCCESS] Feature '{feature_id}' status updated to '{new_status}'"
                )
            else:
                print(f"[ERROR] Feature '{feature_id}' not found in {feature_file}")

    def generate_feature_report(self, output_format: str = "text") -> str:
        """Generate comprehensive feature report"""
        features = self.load_features()
        flags = self.load_feature_flags("development")

        if output_format == "json":
            return json.dumps(
                {
                    "features": {k: asdict(v) for k, v in features.items()},
                    "feature_flags": flags.get("feature_flags", {}),
                },
                indent=2,
            )

        # Text format
        report = []
        report.append("=" * 80)
        report.append("NEO FRAMEWORK FEATURE REPORT")
        report.append("=" * 80)
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Total Features: {len(features)}")
        report.append("")

        # Group by category
        categories = {}
        for feature in features.values():
            if feature.category not in categories:
                categories[feature.category] = []
            categories[feature.category].append(feature)

        for category, category_features in categories.items():
            report.append(
                f"📁 {category.upper().replace('_', ' ')} ({len(category_features)} features)"
            )
            report.append("-" * 60)

            for feature in sorted(category_features, key=lambda x: x.priority):
                status_emoji = {
                    "stable": "✅",
                    "beta": "🧪",
                    "alpha": "🔬",
                    "planned": "📋",
                    "deprecated": "⚠️",
                }.get(feature.status, "❓")

                priority_emoji = {
                    "critical": "🔴",
                    "high": "🟠",
                    "medium": "🟡",
                    "low": "🟢",
                    "experimental": "🟣",
                }.get(feature.priority, "⚪")

                # Check if feature is enabled
                feature_flag = flags.get("feature_flags", {}).get(feature.id, {})
                enabled = feature_flag.get("enabled", False)
                enabled_emoji = "🟢" if enabled else "🔴"

                report.append(
                    f"  {status_emoji} {priority_emoji} {enabled_emoji} {feature.name}"
                )
                report.append(f"      ID: {feature.id}")
                report.append(
                    f"      Status: {feature.status} | Priority: {feature.priority}"
                )
                report.append(f"      Enabled: {'Yes' if enabled else 'No'}")
                report.append(
                    f"      Version: {feature.version} | Coverage: {feature.test_coverage}%"
                )
                report.append(f"      Description: {feature.description}")
                report.append("")

        return "\n".join(report)

    def validate_features(self) -> List[str]:
        """Validate feature configurations"""
        errors = []
        features = self.load_features()

        for feature_id, feature in features.items():
            # Check required fields
            if not feature.name:
                errors.append(f"Feature '{feature_id}' missing name")
            if not feature.description:
                errors.append(f"Feature '{feature_id}' missing description")
            if feature.category not in [
                "core",
                "ai_analysis",
                "workflows",
                "enterprise_frameworks",
                "testing",
                "data_config",
                "security",
                "monitoring",
                "integrations",
            ]:
                errors.append(
                    f"Feature '{feature_id}' has invalid category: {feature.category}"
                )
            if feature.status not in [
                "stable",
                "beta",
                "alpha",
                "planned",
                "deprecated",
            ]:
                errors.append(
                    f"Feature '{feature_id}' has invalid status: {feature.status}"
                )
            if feature.priority not in [
                "critical",
                "high",
                "medium",
                "low",
                "experimental",
            ]:
                errors.append(
                    f"Feature '{feature_id}' has invalid priority: {feature.priority}"
                )

            # Check file existence
            for file_path in feature.implementation.get("files", []):
                if not Path(file_path).exists():
                    errors.append(
                        f"Feature '{feature_id}' references non-existent file: {file_path}"
                    )

            # Check documentation existence
            if feature.documentation and not Path(feature.documentation).exists():
                errors.append(
                    f"Feature '{feature_id}' references non-existent documentation: {feature.documentation}"
                )

        return errors


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(description="NEO Framework Feature Manager")
    parser.add_argument(
        "--base-path",
        default="feature_management",
        help="Base path for feature management files",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # List features command
    list_parser = subparsers.add_parser("list", help="List features")
    list_parser.add_argument("--category", help="Filter by category")
    list_parser.add_argument("--status", help="Filter by status")
    list_parser.add_argument("--priority", help="Filter by priority")
    list_parser.add_argument(
        "--format", choices=["text", "json"], default="text", help="Output format"
    )

    # Feature status command
    status_parser = subparsers.add_parser("status", help="Get feature status")
    status_parser.add_argument("feature_id", help="Feature ID")
    status_parser.add_argument(
        "--environment", default="development", help="Environment for feature flags"
    )

    # Enable/disable commands
    enable_parser = subparsers.add_parser("enable", help="Enable feature")
    enable_parser.add_argument("feature_id", help="Feature ID")
    enable_parser.add_argument(
        "--environment", default="development", help="Environment"
    )

    disable_parser = subparsers.add_parser("disable", help="Disable feature")
    disable_parser.add_argument("feature_id", help="Feature ID")
    disable_parser.add_argument(
        "--environment", default="development", help="Environment"
    )

    # Update status command
    update_parser = subparsers.add_parser("update-status", help="Update feature status")
    update_parser.add_argument("feature_id", help="Feature ID")
    update_parser.add_argument("new_status", help="New status")

    # Report command
    report_parser = subparsers.add_parser("report", help="Generate feature report")
    report_parser.add_argument(
        "--format", choices=["text", "json"], default="text", help="Output format"
    )

    # Validate command
    validate_parser = subparsers.add_parser(
        "validate", help="Validate feature configurations"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    manager = FeatureManager(args.base_path)

    if args.command == "list":
        features = manager.list_features(args.category, args.status, args.priority)

        if args.format == "json":
            print(json.dumps([asdict(f) for f in features], indent=2))
        else:
            for feature in features:
                print(f"[FEATURE] {feature.name} ({feature.id})")
                print(
                    f"   Category: {feature.category} | Status: {feature.status} | Priority: {feature.priority}"
                )
                print(f"   Description: {feature.description}")
                print()

    elif args.command == "status":
        feature = manager.get_feature_status(args.feature_id)
        if feature:
            print(f"[FEATURE] {feature.name}")
            print(f"   ID: {feature.id}")
            print(f"   Category: {feature.category}")
            print(f"   Status: {feature.status}")
            print(f"   Priority: {feature.priority}")
            print(f"   Version: {feature.version}")
            print(f"   Description: {feature.description}")
            print(f"   Target Users: {', '.join(feature.target_users)}")
            print(f"   Use Cases: {', '.join(feature.use_cases)}")
            print()

            # Feature flags status
            flags = manager.get_feature_flags_status(args.feature_id, args.environment)
            print(f"[FLAGS] Feature Flags ({args.environment}):")
            print(f"   Enabled: {flags.get('enabled', False)}")
            if "description" in flags:
                print(f"   Description: {flags['description']}")
        else:
            print(f"[ERROR] Feature '{args.feature_id}' not found")

    elif args.command == "enable":
        manager.enable_feature(args.feature_id, args.environment)

    elif args.command == "disable":
        manager.disable_feature(args.feature_id, args.environment)

    elif args.command == "update-status":
        manager.update_feature_status(args.feature_id, args.new_status)

    elif args.command == "report":
        report = manager.generate_feature_report(args.format)
        print(report)

    elif args.command == "validate":
        errors = manager.validate_features()
        if errors:
            print("[ERROR] Validation errors found:")
            for error in errors:
                print(f"   - {error}")
        else:
            print("[SUCCESS] All features are valid")


if __name__ == "__main__":
    main()
