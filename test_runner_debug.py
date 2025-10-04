#!/usr/bin/env python3
"""
Debug script to test neo-runner execution details
"""

import requests
import json

def test_runner_detailed():
    """Test neo-runner with detailed output"""
    print("[CHECK] Testing neo-runner execution details...")
    
    test_data = {
        "test_suite": "e2e_tests",
        "framework": "python_selenium",
        "browsers": ["chrome"],
        "parallel": False,
        "test_directory": "/app/generated_frameworks/example.com",
    }
    
    try:
        # Start test execution
        response = requests.post(
            "http://localhost:8003/run-tests",
            json=test_data,
            timeout=60
        )
        
        print(f"Start Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            run_id = result.get('run_id')
            print(f"Run ID: {run_id}")
            print(f"Start Results: {json.dumps(result, indent=2)}")
            
            # Wait for completion
            if run_id:
                print("\n⏳ Waiting for test completion...")
                import time
                for i in range(10):  # Wait up to 20 seconds
                    time.sleep(2)
                    status_response = requests.get(f"http://localhost:8003/runs/{run_id}")
                    if status_response.status_code == 200:
                        status_result = status_response.json()
                        print(f"Status: {status_result.get('status', 'unknown')}")
                        if status_result.get('status') in ['completed', 'failed']:
                            print(f"Final Results: {json.dumps(status_result, indent=2)}")
                            break
                    else:
                        print(f"Status check failed: {status_response.status_code}")
                else:
                    print("[FAIL] Timeout waiting for completion")
        else:
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"Error: {e}")

def test_runner_status():
    """Test neo-runner status"""
    print("\n[STATS] Testing neo-runner status...")
    
    try:
        response = requests.get("http://localhost:8003/status", timeout=5)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {json.dumps(result, indent=2)}")
        else:
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("[START] Neo-Runner Debug Test")
    print("=" * 50)
    
    test_runner_status()
    test_runner_detailed()
    
    print("\n🏁 Debug test completed")
