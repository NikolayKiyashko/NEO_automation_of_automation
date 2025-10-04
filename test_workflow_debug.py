#!/usr/bin/env python3
"""
Debug script to test the complete workflow
"""

import requests
import json
import time

# Service URLs
SERVICES = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001", 
    "neo-generator": "http://localhost:8002",
    "neo-runner": "http://localhost:8003",
}

def test_health():
    """Test all services health"""
    print("[CHECK] Testing service health...")
    
    for service, url in SERVICES.items():
        try:
            response = requests.get(f"{url}/health", timeout=5)
            if response.status_code == 200:
                print(f"[OK] {service}: OK")
            else:
                print(f"[FAIL] {service}: {response.status_code}")
        except Exception as e:
            print(f"[FAIL] {service}: {e}")

def test_generator():
    """Test neo-generator directly"""
    print("\n🧪 Testing neo-generator...")
    
    test_data = {
        "project_name": "test-debug",
        "url": "https://example.com",
        "framework_type": "selenium",
        "include_docker": True,
        "include_ci_cd": True,
        "include_monitoring": True,
        "include_security": True,
        "include_performance": True,
        "environments": ["development"],
        "browsers": ["chrome"],
        "output_dir": "./generated_framework"
    }
    
    try:
        response = requests.post(
            f"{SERVICES['neo-generator']}/generate-enterprise-framework",
            json=test_data,
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"[OK] Generator: {result.get('success', False)}")
            print(f"📁 Output: {result.get('output_directory', 'N/A')}")
            print(f"📂 User: {result.get('user_directory', 'N/A')}")
            print(f"[STATS] Files: {result.get('generated_files', 0)}")
            return result
        else:
            print(f"[FAIL] Generator: {response.status_code}")
            print(f"Error: {response.text}")
            return None
            
    except Exception as e:
        print(f"[FAIL] Generator error: {e}")
        return None

def test_runner(test_dir):
    """Test neo-runner with generated tests"""
    print(f"\n🏃 Testing neo-runner with: {test_dir}")
    
    test_data = {
        "test_suite": "e2e_tests",
        "framework": "selenium", 
        "browsers": ["chrome"],
        "parallel": False,
        "test_directory": test_dir,
    }
    
    try:
        response = requests.post(
            f"{SERVICES['neo-runner']}/run-tests",
            json=test_data,
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"[OK] Runner: {result.get('success', False)}")
            print(f"[STATS] Results: {result.get('results', {})}")
            return result
        else:
            print(f"[FAIL] Runner: {response.status_code}")
            print(f"Error: {response.text}")
            return None
            
    except Exception as e:
        print(f"[FAIL] Runner error: {e}")
        return None

def main():
    """Main test function"""
    print("[START] NEO Framework Debug Test")
    print("=" * 50)
    
    # Test 1: Health check
    test_health()
    
    # Test 2: Generator
    gen_result = test_generator()
    
    if gen_result and gen_result.get('success'):
        # Test 3: Runner with generated tests
        output_dir = gen_result.get('output_directory')
        if output_dir:
            # Convert to Docker path
            docker_path = output_dir.replace('./generated_framework', '/app/generated_frameworks')
            test_runner(docker_path)
        else:
            print("[FAIL] No output directory from generator")
    else:
        print("[FAIL] Generator failed, skipping runner test")
    
    print("\n🏁 Debug test completed")

if __name__ == "__main__":
    main()
