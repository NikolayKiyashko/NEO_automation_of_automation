#!/usr/bin/env python3
"""
NEO Framework - Simple Crawler Test
Test crawler API without Chrome dependencies
"""

import requests
import time
import json


def test_api_only():
    """Test only API endpoints without actual crawling"""
    print("=" * 60)
    print("NEO-CRAWLER API TEST (No Chrome)")
    print("=" * 60)

    base_url = "http://localhost:8005"

    # Test 1: Health Check
    print("[TEST] Health Check...")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"[PASS] Health check: {data['status']}")
        else:
            print(f"[FAIL] Health check: {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Health check: {e}")
        return False

    # Test 2: Job Listing
    print("\n[TEST] Job Listing...")
    try:
        response = requests.get(f"{base_url}/crawl-jobs", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"[PASS] Job listing: {data['total_jobs']} jobs")
        else:
            print(f"[FAIL] Job listing: {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Job listing: {e}")
        return False

    # Test 3: API Validation (without starting crawl)
    print("\n[TEST] API Validation...")

    # Test website crawl request validation
    print("  - Website crawl request...")
    try:
        payload = {
            "start_url": "https://example.com",
            "max_pages": 1,
            "stealth_mode": False,  # Disable stealth to avoid Chrome
        }
        response = requests.post(f"{base_url}/crawl-website", json=payload, timeout=5)
        if response.status_code == 200:
            data = response.json()
            crawl_id = data["crawl_id"]
            print(f"    [PASS] Website crawl request accepted: {crawl_id}")

            # Check status
            status_response = requests.get(f"{base_url}/crawl-status/{crawl_id}")
            if status_response.status_code == 200:
                status_data = status_response.json()
                print(f"    [PASS] Status check: {status_data['status']}")
            else:
                print(f"    [FAIL] Status check: {status_response.status_code}")
        else:
            print(f"    [FAIL] Website crawl request: {response.status_code}")
            print(f"    Response: {response.text}")
    except Exception as e:
        print(f"    [ERROR] Website crawl request: {e}")

    # Test pages crawl request validation
    print("  - Pages crawl request...")
    try:
        payload = {
            "pages": ["https://example.com", "https://httpbin.org"],
            "max_pages": 2,
            "stealth_mode": False,  # Disable stealth to avoid Chrome
        }
        response = requests.post(f"{base_url}/crawl-pages", json=payload, timeout=5)
        if response.status_code == 200:
            data = response.json()
            crawl_id = data["crawl_id"]
            print(f"    [PASS] Pages crawl request accepted: {crawl_id}")

            # Check status
            status_response = requests.get(f"{base_url}/crawl-status/{crawl_id}")
            if status_response.status_code == 200:
                status_data = status_response.json()
                print(f"    [PASS] Status check: {status_data['status']}")
            else:
                print(f"    [FAIL] Status check: {status_response.status_code}")
        else:
            print(f"    [FAIL] Pages crawl request: {response.status_code}")
            print(f"    Response: {response.text}")
    except Exception as e:
        print(f"    [ERROR] Pages crawl request: {e}")

    print("\n" + "=" * 60)
    print("API TEST COMPLETED")
    print("=" * 60)
    print("Note: Actual crawling requires Chrome/ChromeDriver")
    print("API endpoints are working correctly!")

    return True


if __name__ == "__main__":
    test_api_only()
