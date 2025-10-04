#!/usr/bin/env python3
"""
Test script for enterprise framework generation
"""

import sys
import os

sys.path.append("neo-generator")

from enterprise_framework_generator import (
    EnterpriseFrameworkGenerator,
    FrameworkConfig,
    FrameworkType,
    TestingFramework,
)


def test_enterprise_generation():
    """Test enterprise framework generation"""

    print("[START] Testing Enterprise Framework Generation...")

    # Create configuration
    config = FrameworkConfig(
        project_name="TestProject",
        framework_type=FrameworkType.ENTERPRISE,
        testing_frameworks=[TestingFramework.SELENIUM],
        include_email_integration=True,
        include_api_testing=True,
        include_docker=True,
        include_ci_cd=True,
        include_allure=True,
        include_html_reports=True,
    )

    # Create generator
    generator = EnterpriseFrameworkGenerator()

    # Generate framework
    print("📁 Generating framework...")
    result = generator.generate_enterprise_framework(
        config=config, output_dir="test_generated_framework"
    )

    # Print results
    print(f"[OK] Success: {result['success']}")
    if result["success"]:
        print(f"📂 Output Directory: {result['output_directory']}")
        print(f"📄 Generated Files: {len(result.get('generated_files', []))}")
        print(f"[FIX] Components: {result.get('components_generated', 0)}")
        print(f"⭐ Features: {', '.join(result.get('features', []))}")

        # List some generated files
        files = result.get("generated_files", [])
        if files:
            print("\n[INFO] Sample Generated Files:")
            for i, file_path in enumerate(files[:10]):  # Show first 10 files
                print(f"  {i+1}. {file_path}")
            if len(files) > 10:
                print(f"  ... and {len(files) - 10} more files")
    else:
        print(f"[FAIL] Error: {result.get('error', 'Unknown error')}")

    return result


if __name__ == "__main__":
    test_enterprise_generation()
