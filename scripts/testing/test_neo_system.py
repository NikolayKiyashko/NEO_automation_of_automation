#!/usr/bin/env python3
"""
Test script for NEO Framework validation
"""

import requests
import json
import time


def test_neo_system():
    """Test all NEO Framework components"""

    print("Testing NEO Framework")
    print("=" * 50)

    # 1. Check health of all services
    print("\nChecking service health...")

    services = {
        "NEO-Core": "http://localhost:8000/health",
        # "NEO-Generator": "http://localhost:8002/health",  # DEPRECATED in v2.0
        "NEO-Parser": "http://localhost:8001/health",
        "Allure": "http://localhost:5050/",
        "Selenium Hub": "http://localhost:4444/wd/hub/status",
    }

    healthy_services = 0
    for name, url in services.items():
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"[OK] {name}: Healthy")
                healthy_services += 1
            else:
                print(f"[FAIL] {name}: Unhealthy (Status: {response.status_code})")
        except Exception as e:
            print(f"[FAIL] {name}: Unreachable ({str(e)})")

    print(f"\nЗдоровых serviceов: {healthy_services}/{len(services)}")

    if healthy_services < len(services):
        print("Не все serviceы здоровы!")
        return False

    # 2. Testing NEO-Core (AI analysis)
    print("\nTesting AI analysisа (NEO-Core)...")

    try:
        analysis_data = {
            "url": "https://example.com",
            "name": "Test Project",
            "settings": {"framework_type": "selenium", "complexity": "medium"},
        }

        response = requests.post(
            "http://localhost:8000/analyze-project", json=analysis_data, timeout=30
        )

        if response.status_code == 200:
            result = response.json()
            print("[OK] AI analysis успешен!")
            print(f"   - Статус: {result.get('status', 'unknown')}")
            print(
                f"   - Приоритет: {result.get('test_plan', {}).get('priority', 'unknown')}"
            )
            print(
                f"   - Время: {result.get('test_plan', {}).get('estimated_time', 'unknown')}"
            )
            print(f"   - Сценарии: {len(result.get('test_scenarios', []))}")
            print(f"   - AI доступен: {result.get('ai_available', False)}")
        else:
            print(f"[FAIL] Error AI analysisа: {response.status_code}")
            return False

    except Exception as e:
        print(f"[FAIL] Error при тестировании AI: {str(e)}")
        return False

    # 3. Testing NEO-Generator
    print("\nTesting генератора тестов (NEO-Generator)...")

    try:
        generation_data = {
            "test_type": "e2e",
            "framework": "selenium",
            "stack": "python",
            "data": {
                "url": "https://example.com",
                "elements": [
                    {"type": "button", "text": "Login", "id": "login-btn"},
                    {"type": "input", "placeholder": "Email", "id": "email-input"},
                ],
            },
        }

        response = requests.post(
            "http://localhost:8000/generate-framework", json=generation_data, timeout=30  # Updated to Core endpoint
        )

        if response.status_code == 200:
            result = response.json()
            print("[OK] Generation тестов успешна!")
            print(f"   - Статус: {result.get('status', 'unknown')}")
            print(f"   - Тестов createdо: {len(result.get('generated_tests', []))}")
        else:
            print(f"[FAIL] Error генерации: {response.status_code}")
            print(f"   Ответ: {response.text}")

    except Exception as e:
        print(f"[FAIL] Error при тестировании генератора: {str(e)}")

    # 4. Testing NEO-Parser
    print("\nTesting парсера (NEO-Parser)...")

    try:
        parse_data = {
            "url": "https://example.com",
            "stealth_mode": True,
            "extract_elements": True,
        }

        response = requests.post(
            "http://localhost:8001/parse-stealth", json=parse_data, timeout=60
        )

        if response.status_code == 200:
            result = response.json()
            print("[OK] Parsing успешен!")
            print(f"   - Статус: {result.get('status', 'unknown')}")
            print(f"   - Элементов found: {len(result.get('elements', []))}")
        else:
            print(f"[FAIL] Error parsingа: {response.status_code}")

    except Exception as e:
        print(f"[FAIL] Error при тестировании парсера: {str(e)}")

    print("\nTesting completed!")
    print("=" * 50)

    return True


if __name__ == "__main__":
    test_neo_system()
