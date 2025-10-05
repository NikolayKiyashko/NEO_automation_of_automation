#!/usr/bin/env python3
"""
NEO Framework Feature Management Simple Demo
Simplified demo without emojis for Windows compatibility
"""

import sys
import os
from pathlib import Path

# Add the feature management scripts to the path
sys.path.append(str(Path(__file__).parent))

from feature_manager import FeatureManager


def simple_demo():
    """Simple feature management demo"""
    print("NEO Framework Feature Management System Demo")
    print("=" * 60)

    # Initialize feature manager
    manager = FeatureManager()

    print("\n1. Feature Overview")
    print("-" * 30)

    # Load all features
    features = manager.load_features()
    print(f"Total Features: {len(features)}")

    # Count by category
    categories = {}
    for feature in features.values():
        if feature.category not in categories:
            categories[feature.category] = 0
        categories[feature.category] += 1

    print("\nFeatures by Category:")
    for category, count in sorted(categories.items()):
        print(f"  {category.replace('_', ' ').title()}: {count} features")

    # Count by status
    statuses = {}
    for feature in features.values():
        if feature.status not in statuses:
            statuses[feature.status] = 0
        statuses[feature.status] += 1

    print("\nFeatures by Status:")
    for status, count in sorted(statuses.items()):
        print(f"  {status.title()}: {count} features")

    print("\n2. Feature Flag Status (Development)")
    print("-" * 40)

    # Load feature flags
    flags = manager.load_feature_flags("development")
    feature_flags = flags.get("feature_flags", {})

    enabled_count = sum(
        1 for flag in feature_flags.values() if flag.get("enabled", False)
    )
    disabled_count = len(feature_flags) - enabled_count

    print(f"Total Feature Flags: {len(feature_flags)}")
    print(f"Enabled: {enabled_count}")
    print(f"Disabled: {disabled_count}")

    print("\nTop 5 Critical Features:")
    critical_features = [f for f in features.values() if f.priority == "critical"]
    for i, feature in enumerate(sorted(critical_features, key=lambda x: x.name)[:5], 1):
        flag_status = feature_flags.get(feature.id, {})
        enabled = flag_status.get("enabled", False)
        status_text = "ENABLED" if enabled else "DISABLED"
        print(f"  {i}. [{status_text}] {feature.name}")
        print(f"     Category: {feature.category} | Status: {feature.status}")
        print(f"     Description: {feature.description[:80]}...")

    print("\n3. AI & Analysis Features")
    print("-" * 35)

    ai_features = [f for f in features.values() if f.category == "ai_analysis"]
    for feature in sorted(ai_features, key=lambda x: x.priority):
        flag_status = feature_flags.get(feature.id, {})
        enabled = flag_status.get("enabled", False)
        status_text = "ENABLED" if enabled else "DISABLED"
        print(f"  [{status_text}] {feature.name}")
        print(f"     Priority: {feature.priority} | Coverage: {feature.test_coverage}%")
        print(
            f"     API Endpoints: {len(feature.implementation.get('api_endpoints', []))}"
        )

    print("\n4. Quality Metrics Summary")
    print("-" * 30)

    # Calculate average test coverage
    total_coverage = sum(f.test_coverage for f in features.values())
    avg_coverage = total_coverage / len(features) if features else 0
    print(f"Average Test Coverage: {avg_coverage:.1f}%")

    # Count high coverage features
    high_coverage = sum(1 for f in features.values() if f.test_coverage >= 90)
    print(f"High Coverage Features (>=90%): {high_coverage}/{len(features)}")

    # Performance impact analysis
    perf_impact = {}
    for feature in features.values():
        if feature.performance_impact not in perf_impact:
            perf_impact[feature.performance_impact] = 0
        perf_impact[feature.performance_impact] += 1

    print("\nPerformance Impact Distribution:")
    for impact, count in sorted(perf_impact.items()):
        print(f"  {impact.title()}: {count} features")

    print("\n5. Available CLI Commands")
    print("-" * 30)

    print("Available CLI Commands:")
    print("  python feature_manager.py list                    # List all features")
    print("  python feature_manager.py list --category core    # List core features")
    print("  python feature_manager.py status neo_core_service # Get feature status")
    print("  python feature_manager.py enable feature_id       # Enable feature")
    print("  python feature_manager.py disable feature_id      # Disable feature")
    print("  python feature_manager.py report                  # Generate report")
    print("  python feature_manager.py validate                # Validate configs")

    print("\n6. Environment-Specific Flags")
    print("-" * 35)

    environments = ["development", "staging", "production"]
    for env in environments:
        env_flags = manager.load_feature_flags(env)
        env_feature_flags = env_flags.get("feature_flags", {})
        env_enabled = sum(
            1 for flag in env_feature_flags.values() if flag.get("enabled", False)
        )
        env_total = len(env_feature_flags)

        print(f"  {env.title()}: {env_enabled}/{env_total} features enabled")

    print("\n" + "=" * 60)
    print("Feature Management System Demo Complete!")
    print("For more information, see feature_management/README.md")
    print("Use the CLI tools to manage features interactively")


if __name__ == "__main__":
    simple_demo()
