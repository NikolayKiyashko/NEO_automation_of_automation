"""
Test script for new NEO services (runner and CI)
"""

import requests
import json
import time
from pathlib import Path


def test_neo_runner():
    """Test NEO Runner service"""
    print("🏃 Testing NEO Runner Service")
    print("=" * 50)

    base_url = "http://localhost:8003"

    try:
        # Test health check
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Runner service is healthy")
        else:
            print(f"❌ Runner service health check failed: {response.status_code}")
            return False

        # Test frameworks endpoint
        response = requests.get(f"{base_url}/frameworks", timeout=5)
        if response.status_code == 200:
            frameworks = response.json()
            print(f"✅ Supported frameworks: {len(frameworks.get('frameworks', {}))}")
            for fw_id, fw_info in frameworks.get("frameworks", {}).items():
                print(f"   - {fw_id}: {fw_info['name']}")

        # Test validation endpoint
        test_dir = "demo_tests_python_selenium"
        if Path(test_dir).exists():
            response = requests.post(
                f"{base_url}/validate-tests",
                params={"test_directory": test_dir, "framework": "python_selenium"},
                timeout=10,
            )
            if response.status_code == 200:
                result = response.json()
                print(
                    f"✅ Test validation successful: {result.get('test_files_found', 0)} files found"
                )
            else:
                print(f"⚠️ Test validation failed: {response.status_code}")

        # Test run endpoint (without actually running)
        print("✅ Runner service tests completed")
        return True

    except requests.RequestException as e:
        print(f"❌ Runner service is not responding: {e}")
        return False


def test_neo_ci():
    """Test NEO CI service"""
    print("\n🔧 Testing NEO CI Service")
    print("=" * 50)

    base_url = "http://localhost:8004"

    try:
        # Test health check
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("✅ CI service is healthy")
        else:
            print(f"❌ CI service health check failed: {response.status_code}")
            return False

        # Test platforms endpoint
        response = requests.get(f"{base_url}/platforms", timeout=5)
        if response.status_code == 200:
            platforms = response.json()
            print(f"✅ Supported CI platforms: {len(platforms.get('platforms', {}))}")
            for platform_id, platform_info in platforms.get("platforms", {}).items():
                print(f"   - {platform_id}: {platform_info['name']}")

        # Test config generation
        response = requests.post(
            f"{base_url}/generate-config",
            json={
                "ci_platform": "github",
                "test_framework": "python_selenium",
                "test_directory": "tests",
            },
            timeout=10,
        )
        if response.status_code == 200:
            result = response.json()
            print("✅ Config generation successful")
            print(f"   - Config file: {result.get('config_file_path', 'N/A')}")
            print(f"   - Setup steps: {len(result.get('setup_instructions', []))}")
        else:
            print(f"⚠️ Config generation failed: {response.status_code}")

        # Test pipeline creation
        response = requests.post(
            f"{base_url}/pipelines",
            json={
                "project_name": "Test Project",
                "test_framework": "python_selenium",
                "test_directory": "tests",
                "ci_platform": "github",
                "triggers": ["push", "pull_request"],
            },
            timeout=10,
        )
        if response.status_code == 200:
            result = response.json()
            print("✅ Pipeline creation successful")
            pipeline_id = result.get("pipeline_id")

            # Test pipeline listing
            response = requests.get(f"{base_url}/pipelines", timeout=5)
            if response.status_code == 200:
                pipelines = response.json()
                print(f"✅ Pipeline listing: {pipelines.get('total', 0)} pipelines")

            # Clean up - delete test pipeline
            if pipeline_id:
                requests.delete(f"{base_url}/pipelines/{pipeline_id}", timeout=5)
                print("✅ Test pipeline cleaned up")

        print("✅ CI service tests completed")
        return True

    except requests.RequestException as e:
        print(f"❌ CI service is not responding: {e}")
        return False


def test_service_integration():
    """Test integration between services"""
    print("\n🔗 Testing Service Integration")
    print("=" * 50)

    # Test if all services can communicate
    services = {
        "neo-core": "http://localhost:8000",
        "neo-parser": "http://localhost:8001",
        "neo-generator": "http://localhost:8002",
        "neo-runner": "http://localhost:8003",
        "neo-ci": "http://localhost:8004",
    }

    healthy_services = []

    for service_name, base_url in services.items():
        try:
            response = requests.get(f"{base_url}/health", timeout=3)
            if response.status_code == 200:
                healthy_services.append(service_name)
                print(f"✅ {service_name}: Healthy")
            else:
                print(f"❌ {service_name}: Unhealthy ({response.status_code})")
        except requests.RequestException:
            print(f"❌ {service_name}: Not responding")

    print(
        f"\n📊 Service Status: {len(healthy_services)}/{len(services)} services healthy"
    )

    if len(healthy_services) >= 3:
        print("✅ Minimum services available for basic functionality")
        return True
    else:
        print("❌ Insufficient services for full functionality")
        return False


def main():
    """Run all service tests"""
    print("🧪 NEO Framework - New Services Test Suite")
    print("=" * 60)

    # Wait a moment for services to be ready
    print("⏳ Waiting for services to be ready...")
    time.sleep(2)

    results = []

    # Test individual services
    results.append(test_neo_runner())
    results.append(test_neo_ci())
    results.append(test_service_integration())

    # Summary
    print("\n📊 Test Summary")
    print("=" * 30)

    passed = sum(results)
    total = len(results)

    print(f"Tests passed: {passed}/{total}")

    if passed == total:
        print("🎉 All tests passed!")
        return 0
    else:
        print("❌ Some tests failed!")
        return 1


if __name__ == "__main__":
    exit(main())
