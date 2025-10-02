#!/usr/bin/env python3
"""
Simple QA Runner for Comprehensive Tests
No emojis, minimal dependencies
"""

import sys
import subprocess
import requests
import json
import time

def test_integration():
    """Simple integration test"""
    
    services = {
        "neo-core": "http://localhost:8000",
        "neo-parser": "http://localhost:8001", 
        "neo-generator": "http://localhost:8002",
        "neo-runner": "http://localhost:8003",
        "neo-ci": "http://localhost:8004"
    }
    
    print("[QA] Running integration tests...")
    
    # Test service health
    all_healthy = True
    for service_name, url in services.items():
        try:
            response = requests.get(f"{url}/health", timeout=5)
            if response.status_code == 200:
                print(f"[PASS] {service_name} health check")
            else:
                print(f"[FAIL] {service_name} health check - HTTP {response.status_code}")
                all_healthy = False
        except Exception as e:
            print(f"[ERROR] {service_name} health check - {str(e)}")
            all_healthy = False
    
    # Test basic API functionality
    try:
        # Test NEO-Core
        response = requests.post(
            f"{services['neo-core']}/analyze-project",
            json={
                "url": "https://httpbin.org/get",
                "name": "QA Integration test",
                "settings": {"parsing_level": "basic", "test_types": ["e2e"]}
            },
            timeout=10
        )
        if response.status_code == 200:
            print("[PASS] NEO-Core API integration")
        else:
            print(f"[FAIL] NEO-Core API integration - HTTP {response.status_code}")
            all_healthy = False
            
    except Exception as e:
        print(f"[ERROR] NEO-Core API integration - {str(e)}")
        all_healthy = False
    
    if all_healthy:
        print("[SUCCESS] All integration tests passed")
        return 0
    else:
        print("[PARTIAL] Some integration tests failed")
        return 1

def main():
    """Main entry point"""
    
    if len(sys.argv) > 1 and sys.argv[1] == "--integration-only":
        return test_integration()
    else:
        print("[QA] Simple QA Runner")
        print("Usage: python simple_qa_runner.py --integration-only")
        return test_integration()

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
