#!/usr/bin/env python3
"""
Test NEO Framework Workflow
Automated test of the complete workflow
"""

import requests
from typing import Dict, Any

# Service URLs
SERVICES = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001",
    # "neo-generator": "http://localhost:8002",  # DEPRECATED in v2.0
    "allure": "http://localhost:5050",
    "selenium-hub": "http://localhost:4444",
}


def test_service_health():
    """Test all services health"""
    print("[CHECK] Testing service health...")

    for service_name, service_url in SERVICES.items():
        try:
            if service_name == "allure":
                response = requests.get(f"{service_url}/", timeout=5)
            elif service_name == "selenium-hub":
                response = requests.get(f"{service_url}/wd/hub/status", timeout=5)
            else:
                response = requests.get(f"{service_url}/health", timeout=5)

            if response.status_code == 200:
                print(f"[OK] {service_name}: Healthy")
            else:
                print(f"[FAIL] {service_name}: Unhealthy ({response.status_code})")
                return False
        except Exception as e:
            print(f"[FAIL] {service_name}: Error - {e}")
            return False

    print("[SUCCESS] All services are healthy!")
    return True


def test_parser():
    """Test NEO-Parser"""
    print("\n[PARSE] Testing NEO-Parser...")

    test_url = "https://nkiyashko.ru"

    try:
        response = requests.post(
            f"{SERVICES['neo-parser']}/parse-stealth",
            json={
                "url": test_url,
                "parse_level": "deep",
                "headless": True,
                "use_proxy": False
            },
            timeout=120,
        )

        if response.status_code == 200:
            data = response.json()
            print(f"[OK] Parser: Successfully parsed {test_url}")

            # Handle stealth parser response structure
            if 'data' in data and 'data' in data['data']:
                # Stealth parser structure: data.data.data
                forms = data['data']['data'].get('forms', [])
                buttons = data['data']['data'].get('buttons', [])
            else:
                # Regular parser structure: data.data
                forms = data.get('data', {}).get('forms', [])
                buttons = data.get('data', {}).get('buttons', [])

            print(f"   Found {len(forms)} forms")
            print(f"   Found {len(buttons)} buttons")

            # Show form details if found
            if forms:
                print("   Form details:")
                for i, form in enumerate(forms[:2]):  # Show first 2 forms
                    inputs = form.get('inputs', [])
                    print(f"     Form {i+1}: {len(inputs)} inputs")
                    for inp in inputs[:3]:  # Show first 3 inputs
                        name = inp.get('name', 'No name')
                        inp_type = inp.get('type', 'No type')
                        placeholder = inp.get('placeholder', 'No placeholder')
                        # Handle encoding issues
                        try:
                            print(f"       - {name} ({inp_type}): {placeholder}")
                        except UnicodeEncodeError:
                            print(f"       - {name} ({inp_type}): [placeholder with special chars]")

            return data
        else:
            print(f"[FAIL] Parser: Failed with status {response.status_code}")
            return None

    except Exception as e:
        print(f"[FAIL] Parser: Error - {e}")
        return None


def test_core_analysis(parsing_data: Dict[str, Any]):
    """Test NEO-Core analysis"""
    print("\n[AI] Testing NEO-Core analysis...")

    # Handle stealth parser data structure
    if parsing_data and 'data' in parsing_data and 'data' in parsing_data['data']:
        # Extract actual parsing data from stealth parser response
        actual_parsing_data = parsing_data['data']['data']
    else:
        # Regular parser data
        actual_parsing_data = parsing_data.get('data', {}) if parsing_data else {}

    analysis_data = {
        "url": "https://nkiyashko.ru",
        "name": "nkiyashko.ru",
        "credentials": None,
        "documentation": None,
        "settings": {
            "parsing_data": actual_parsing_data,
            "test_data": "",
        },
    }

    try:
        response = requests.post(
            f"{SERVICES['neo-core']}/analyze-project", json=analysis_data, timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            print("[OK] Core: Analysis completed")

            # Check both test_scenarios and test_plan.test_scenarios
            test_scenarios = data.get('test_scenarios', [])
            if not test_scenarios:
                test_scenarios = data.get('test_plan', {}).get('test_scenarios', [])

            print(f"   Test scenarios: {len(test_scenarios)}")

            if test_scenarios:
                print("   Test scenario details:")
                for i, scenario in enumerate(test_scenarios[:3]):
                    name = scenario.get('name', 'No name')
                    print(f"     {i+1}. {name}")

            return data
        else:
            print(f"[FAIL] Core: Failed with status {response.status_code}")
            return None

    except Exception as e:
        print(f"[FAIL] Core: Error - {e}")
        return None


def test_framework_generation(analysis_data: Dict[str, Any]):
    """Test NEO-Core framework generation"""
    print("\n[BUILD] Testing NEO-Core Framework Generation...")

    # Extract parsing data from analysis_data
    parsing_data = analysis_data.get('parsing_data', {})
    test_plan = analysis_data.get('test_plan', {})

    framework_data = {
        "parsing_data": parsing_data,
        "test_plan": test_plan,
        "framework_type": "python",
        "output_dir": "white_rabbit"
    }

    try:
        response = requests.post(
            f"{SERVICES['neo-core']}/generate-framework",
            json=framework_data,
            timeout=60,
        )

        if response.status_code == 200:
            data = response.json()
            print("[OK] Framework: Generation completed")
            print(f"   Website: {data.get('website', 'Unknown')}")
            print(f"   Framework type: {data.get('framework_type', 'Unknown')}")
            print(f"   Output directory: {data.get('output_directory', 'Unknown')}")
            print(f"   Generated files: {len(data.get('generated_files', []))}")
            print(f"   Features: {', '.join(data.get('features', [])[:5])}...")
            return data
        else:
            print(f"[FAIL] Framework: Failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            return None

    except Exception as e:
        print(f"[FAIL] Framework: Error - {e}")
        return None


def main():
    """Main test function"""
    print("[TARGET] NEO Framework Automated Test")
    print("=" * 50)

    # Test 1: Service Health
    if not test_service_health():
        print("\n[FAIL] Service health check failed!")
        return False

    # Test 2: Parser
    parsing_data = test_parser()
    if not parsing_data:
        print("\n[FAIL] Parser test failed!")
        return False

    # Test 3: Core Analysis
    analysis_data = test_core_analysis(parsing_data)
    if not analysis_data:
        print("\n[FAIL] Core analysis test failed!")
        return False

    # Test 4: Framework Generation
    framework_data = test_framework_generation(analysis_data)
    if not framework_data:
        print("\n[FAIL] Framework generation test failed!")
        return False

    print("\n[SUCCESS] All tests passed!")
    print("[OK] NEO Framework is working correctly!")

    return True


if __name__ == "__main__":
    try:
        success = main()
        exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n🛑 Test interrupted by user")
        exit(1)
    except Exception as e:
        print(f"\n[FAIL] Test failed with error: {e}")
        exit(1)
