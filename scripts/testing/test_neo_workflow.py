#!/usr/bin/env python3
"""
Test NEO Framework Workflow
Automated test of the complete workflow
"""

import requests
import time
import json
from typing import Dict, Any

# Service URLs
SERVICES = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001", 
    "neo-generator": "http://localhost:8002",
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
    
    test_url = "https://example.com"
    
    try:
        response = requests.post(
            f"{SERVICES['neo-parser']}/parse",
            json={
                "url": test_url,
                "parse_level": "medium"
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"[OK] Parser: Successfully parsed {test_url}")
            print(f"   Found {len(data.get('data', {}).get('forms', []))} forms")
            print(f"   Found {len(data.get('data', {}).get('buttons', []))} buttons")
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
    
    analysis_data = {
        "url": "https://example.com",
        "name": "example.com",
        "credentials": None,
        "documentation": None,
        "settings": {
            "parsing_data": parsing_data,
            "test_data": "",
        }
    }
    
    try:
        response = requests.post(
            f"{SERVICES['neo-core']}/analyze-project",
            json=analysis_data,
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print("[OK] Core: Analysis completed")
            print(f"   Test scenarios: {len(data.get('test_plan', {}).get('test_scenarios', []))}")
            return data
        else:
            print(f"[FAIL] Core: Failed with status {response.status_code}")
            return None
            
    except Exception as e:
        print(f"[FAIL] Core: Error - {e}")
        return None

def test_generator(analysis_data: Dict[str, Any]):
    """Test NEO-Generator"""
    print("\n[BUILD] Testing NEO-Generator...")
    
    generate_data = {
        "project_name": "example.com",
        "framework_type": "enterprise",
        "testing_frameworks": ["selenium", "playwright"],
        "include_email_integration": True,
        "include_api_testing": True,
        "include_docker": True,
        "include_ci_cd": True,
        "project_data": analysis_data,
        "url": "https://example.com",
    }
    
    try:
        response = requests.post(
            f"{SERVICES['neo-generator']}/generate-enterprise-framework",
            json=generate_data,
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            print("[OK] Generator: Framework generated")
            print(f"   Generated files: {data.get('generated_files', 0)}")
            print(f"   Components: {data.get('components_generated', 0)}")
            return data
        else:
            print(f"[FAIL] Generator: Failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            return None
            
    except Exception as e:
        print(f"[FAIL] Generator: Error - {e}")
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
    
    # Test 4: Generator
    generator_data = test_generator(analysis_data)
    if not generator_data:
        print("\n[FAIL] Generator test failed!")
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



