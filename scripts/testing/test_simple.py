#!/usr/bin/env python3
"""
Simple test to check what's happening
"""

import requests
import json

def test_simple():
    """Simple test"""
    print("🧪 Testing neo-generator...")
    
    # Test data
    test_data = {
        "project_name": "test-simple",
        "url": "https://example.com",
        "framework_type": "selenium",
        "include_docker": True,
        "include_ci_cd": False,
        "include_monitoring": False,
        "include_security": False,
        "include_performance": False,
        "environments": ["development"],
        "browsers": ["chrome"],
        "output_dir": "./generated_framework"
    }
    
    try:
        response = requests.post(
            "http://localhost:8002/generate-enterprise-framework",
            json=test_data,
            timeout=30
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Success: {result.get('success', False)}")
            print(f"Output: {result.get('output_directory', 'N/A')}")
            print(f"User: {result.get('user_directory', 'N/A')}")
            print(f"Files: {result.get('generated_files', 0)}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_simple()
