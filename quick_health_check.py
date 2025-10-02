#!/usr/bin/env python3
"""
Quick health check for all NEO services
"""

import requests
import time


def check_service_health():
    """Check health of all services"""

    services = {
        "neo-core": "http://localhost:8000",
        "neo-parser": "http://localhost:8001",
        "neo-generator": "http://localhost:8002",
        "neo-runner": "http://localhost:8003",
        "neo-ci": "http://localhost:8004",
    }

    print("=== NEO Framework Health Check ===")
    print()

    healthy_services = 0
    total_services = len(services)

    for service_name, url in services.items():
        try:
            response = requests.get(f"{url}/health", timeout=5)
            if response.status_code == 200:
                print(f"[PASS] {service_name}: OK")
                healthy_services += 1
            else:
                print(f"[FAIL] {service_name}: HTTP {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"[ERROR] {service_name}: {str(e)}")
        except Exception as e:
            print(f"[ERROR] {service_name}: Unexpected error - {str(e)}")

    print()
    print(f"Health Summary: {healthy_services}/{total_services} services healthy")

    if healthy_services == total_services:
        print("[SUCCESS] All services are healthy!")
        return True
    else:
        print(f"[WARNING] {total_services - healthy_services} services have issues")
        return False


if __name__ == "__main__":
    check_service_health()
