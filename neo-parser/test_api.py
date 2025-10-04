"""
Тест API стелс-парсера
"""

import requests
import json
import time


def test_stealth_api():
    """Тест стелс API"""
    print("[TEST] Тестируем стелс-парсер API...")

    # Данные для запроса
    test_data = {
        "url": "https://httpbin.org/headers",
        "parse_level": "basic",
        "headless": True,
        "use_proxy": False,
    }

    try:
        # Тест обычного parsingа
        print("[REQUEST] Обычный parsing...")
        response = requests.post(
            "http://localhost:8001/parse-web", json=test_data, timeout=30
        )

        if response.status_code == 200:
            result = response.json()
            print("[OK] Обычный parsing работает!")
            print(f"[DATA] Статус: {result.get('status')}")
        else:
            print(f"[ERROR] Error обычного parsingа: {response.status_code}")

        # Тест стелс-parsingа
        print("\n[REQUEST] Стелс-parsing...")
        response = requests.post(
            "http://localhost:8001/parse-stealth", json=test_data, timeout=60
        )

        if response.status_code == 200:
            result = response.json()
            print("[OK] Стелс-parsing работает!")
            print(f"[DATA] Статус: {result.get('status')}")

            # Детали результата
            data = result.get("data", {})
            if data:
                print(f"[METHOD] Успешный метод: {data.get('successful_method')}")
                print(f"[TRIED] Попробованные методы: {data.get('methods_tried')}")

                if data.get("data"):
                    basic_info = data["data"].get("basic_info", {})
                    print(f"[TITLE] Заголовок: {basic_info.get('title', 'Не найден')}")
                    print(f"[DOMAIN] Домен: {basic_info.get('domain', 'Не найден')}")
        else:
            print(f"[ERROR] Error стелс-parsingа: {response.status_code}")
            print(f"[RESPONSE] {response.text}")

    except requests.exceptions.ConnectionError:
        print("[ERROR] Service не запущен на localhost:8001")
        print("[INFO] Запустите service: python neo-parser/main.py")
    except Exception as e:
        print(f"[ERROR] Error: {e}")


def test_health():
    """Тест health endpoint"""
    try:
        response = requests.get("http://localhost:8001/health", timeout=5)
        if response.status_code == 200:
            print("[OK] Health check прошел")
            print(f"[DATA] {response.json()}")
            return True
        else:
            print(f"[ERROR] Health check не прошел: {response.status_code}")
            return False
    except:
        print("[ERROR] Service недоступен")
        return False


if __name__ == "__main__":
    print("=" * 50)
    print("ТЕСТ API СТЕЛС-ПАРСЕРА")
    print("=" * 50)

    # Проверяем health
    if test_health():
        # Тестируем API
        test_stealth_api()
    else:
        print("\n[INFO] Для startа serviceа выполните:")
        print("cd neo-parser && python main.py")

    print("\n[DONE] Тест completed")
