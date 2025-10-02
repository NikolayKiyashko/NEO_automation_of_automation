#!/usr/bin/env python3
"""
Quick test for rate limiting functionality
"""

import requests
import time


def test_rate_limiting():
    """Test rate limiting on all services"""

    services = {
        "neo-core": "http://localhost:8000",
        "neo-parser": "http://localhost:8001",
        "neo-generator": "http://localhost:8002",
        "neo-runner": "http://localhost:8003",
        "neo-ci": "http://localhost:8004",
    }

    print("Testing rate limiting on all services...")

    for service_name, url in services.items():
        print(f"\nTesting {service_name}...")

        # Send rapid requests
        rate_limited_count = 0
        successful_count = 0

        for i in range(50):  # 50 rapid requests
            try:
                response = requests.get(f"{url}/health", timeout=2)
                if response.status_code == 200:
                    successful_count += 1
                elif response.status_code == 429:
                    rate_limited_count += 1
                    print(f"  Rate limited at request {i+1}")
            except Exception as e:
                print(f"  Error at request {i+1}: {e}")

            time.sleep(0.01)  # 10ms between requests

        print(
            f"  Results: {successful_count} successful, {rate_limited_count} rate limited"
        )

        if rate_limited_count > 0:
            print(f"  [PASS] Rate limiting is working!")
        else:
            print(f"  [FAIL] No rate limiting detected")


if __name__ == "__main__":
    test_rate_limiting()
