#!/usr/bin/env python3
"""
Debug script to check paths and test execution
"""

import requests
import json


def test_paths():
    """Test path resolution"""
    print("[CHECK] Testing path resolution...")

    # Test neo-runner with different paths
    test_paths = [
        "/app/generated_frameworks/example.com",
        "/app/generated_frameworks/example.com/tests",
    ]

    for test_path in test_paths:
        print(f"\n📁 Testing path: {test_path}")

        test_data = {
            "test_suite": "e2e_tests",
            "framework": "python_selenium",
            "browsers": ["chrome"],
            "parallel": False,
            "test_directory": test_path,
        }

        try:
            response = requests.post(
                "http://localhost:8003/run-tests", json=test_data, timeout=10
            )

            print(f"Status: {response.status_code}")
            if response.status_code != 200:
                print(f"Error: {response.text}")
            else:
                result = response.json()
                print(f"Success: {result.get('success', False)}")

        except Exception as e:
            print(f"Error: {e}")


def test_generator():
    """Test generator to see what it creates"""
    print("\n🧪 Testing generator...")

    test_data = {
        "project_name": "example.com",
        "url": "https://example.com",
        "framework_type": "enterprise",
        "testing_frameworks": ["selenium"],
        "include_docker": True,
        "include_ci_cd": False,
        "include_monitoring": False,
        "include_security": False,
        "include_performance": False,
        "environments": ["development"],
        "browsers": ["chrome"],
        "output_dir": "./generated_framework",
    }

    try:
        response = requests.post(
            "http://localhost:8002/generate-enterprise-framework",
            json=test_data,
            timeout=30,
        )

        if response.status_code == 200:
            result = response.json()
            print(f"Success: {result.get('success', False)}")
            print(f"Output: {result.get('output_directory', 'N/A')}")
            print(f"User: {result.get('user_directory', 'N/A')}")
            print(f"Files: {result.get('generated_files', 0)}")

            # List generated files
            if result.get("generated_files"):
                print("Generated files:")
                for file in result.get("generated_files", []):
                    print(f"  - {file}")
        else:
            print(f"Error: {response.status_code}")
            print(f"Response: {response.text}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("[START] Path Debug Test")
    print("=" * 50)

    # Test generator first
    test_generator()

    # Then test different paths
    test_paths()

    print("\n🏁 Debug test completed")
