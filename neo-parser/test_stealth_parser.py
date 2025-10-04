"""
Тест стелс-парсера
"""

import asyncio
import json
import time
from stealth_web_parser import StealthWebParser
from stealth_config import StealthConfig, TEST_SITES, CLOUDFLARE_TEST_SITES


def test_basic_stealth():
    """Базовый тест стелс-парсера"""
    print("[STEALTH] Тестируем базовый стелс-парсер...")

    parser = StealthWebParser(headless=True)

    # Тестируем на простом сайте
    test_url = "https://httpbin.org/headers"
    print(f"[TEST] Тестируем на: {test_url}")

    start_time = time.time()
    result = parser.parse_with_multiple_methods(test_url, "medium")
    end_time = time.time()

    print(f"[TIME] Время выполнения: {end_time - start_time:.2f} секунд")
    print(f"[SUCCESS] Успешный метод: {result.get('successful_method', 'Неизвестно')}")
    print(f"[METHODS] Попробованные методы: {result.get('methods_tried', [])}")

    if result.get("data") and result["data"].get("status") == "success":
        print("[SUCCESS] Parsing успешен!")
        basic_info = result["data"].get("basic_info", {})
        print(f"[INFO] Заголовок страницы: {basic_info.get('title', 'Не найден')}")
        print(f"[INFO] Домен: {basic_info.get('domain', 'Не найден')}")
    else:
        print("[ERROR] Parsing не удался")
        print(f"Error: {result.get('error', 'Неизвестная error')}")

    return result


def test_bot_detection_sites():
    """Тест на сайтах с детектированием ботов"""
    print("\n[BOT_TEST] Тестируем на сайтах с детектированием ботов...")

    parser = StealthWebParser(headless=False)  # Не headless для лучшего обхода

    for site in TEST_SITES[:2]:  # Тестируем только первые 2
        print(f"\n[TARGET] Тестируем: {site}")

        try:
            start_time = time.time()
            result = parser.parse_with_multiple_methods(site, "basic")
            end_time = time.time()

            print(f"[TIME] Время: {end_time - start_time:.2f}s")
            print(f"[SUCCESS] Метод: {result.get('successful_method', 'Неизвестно')}")

            if result.get("data") and result["data"].get("status") == "success":
                print("[SUCCESS] Обход успешен!")
            else:
                print("[ERROR] Обход не удался")

        except Exception as e:
            print(f"[ERROR] Error: {e}")


def test_cloudflare_bypass():
    """Тест обхода Cloudflare"""
    print("\n☁️ Тестируем обход Cloudflare...")

    parser = StealthWebParser(headless=False)

    for site in CLOUDFLARE_TEST_SITES[:1]:  # Тестируем только первый
        print(f"\n[CLOUDFLARE] Тестируем Cloudflare на: {site}")

        try:
            start_time = time.time()
            result = parser.parse_with_multiple_methods(site, "basic")
            end_time = time.time()

            print(f"[TIME] Время: {end_time - start_time:.2f}s")
            print(f"[SUCCESS] Метод: {result.get('successful_method', 'Неизвестно')}")

            if result.get("data") and result["data"].get("status") == "success":
                print("[SUCCESS] Cloudflare обойден!")
            else:
                print("[ERROR] Cloudflare не обойден")

        except Exception as e:
            print(f"[ERROR] Error: {e}")


def test_different_methods():
    """Тест различных методов parsingа"""
    print("\n[METHODS] Тестируем различные методы parsingа...")

    test_url = "https://example.com"

    # Тест 1: Только CloudScraper
    print("\n1️⃣ Тест CloudScraper...")
    parser = StealthWebParser()
    result = parser._bypass_cloudflare(test_url)
    if result:
        print("[SUCCESS] CloudScraper работает")
    else:
        print("[ERROR] CloudScraper не работает")

    # Тест 2: Полный стелс-парсер
    print("\n2️⃣ Тест полного стелс-парсера...")
    result = parser.parse_with_multiple_methods(test_url, "medium")
    print(f"Результат: {result.get('successful_method', 'Не удалось')}")


def test_human_behavior():
    """Тест человекоподобного поведения"""
    print("\n👤 Тестируем человекоподобное поведение...")

    config = StealthConfig()

    print("🎲 Случайные задержки:")
    for delay_type in ["default", "typing", "scroll", "mouse", "page_load"]:
        delay = config.get_human_delay(delay_type)
        print(f"  {delay_type}: {delay:.3f}s")

    print("\n[STEALTH] Случайные User-Agent'ы:")
    for i in range(3):
        ua = config.get_random_user_agent()
        print(f"  {i+1}: {ua[:50]}...")

    print("\n[INFO] Случайные заголовки:")
    headers = config.get_random_headers()
    for key, value in list(headers.items())[:3]:
        print(f"  {key}: {value}")


def save_test_results(results: dict, filename: str = "stealth_test_results.json"):
    """Сохранение результатов тестов"""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"💾 Результаты сохранены в {filename}")
    except Exception as e:
        print(f"[ERROR] Error сохранения: {e}")


def main():
    """Главная функция тестирования"""
    print("[START] Start тестов стелс-парсера NEO")
    print("=" * 50)

    all_results = {"timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), "tests": {}}

    try:
        # Тест 1: Базовый тест
        print("\n" + "=" * 20 + " ТЕСТ 1 " + "=" * 20)
        result1 = test_basic_stealth()
        all_results["tests"]["basic"] = result1

        # Тест 2: Человекоподобное поведение
        print("\n" + "=" * 20 + " ТЕСТ 2 " + "=" * 20)
        test_human_behavior()

        # Тест 3: Различные методы
        print("\n" + "=" * 20 + " ТЕСТ 3 " + "=" * 20)
        test_different_methods()

        # Тест 4: Детектирование ботов (осторожно - может быть медленным)
        print("\n" + "=" * 20 + " ТЕСТ 4 " + "=" * 20)
        print("[WARN] Этот тест может быть медленным...")
        user_input = input("Продолжить? (y/n): ")
        if user_input.lower() == "y":
            test_bot_detection_sites()

        # Тест 5: Cloudflare (очень осторожно)
        print("\n" + "=" * 20 + " ТЕСТ 5 " + "=" * 20)
        print("[WARN] Этот тест может вызвать блокировку IP...")
        user_input = input("Продолжить? (y/n): ")
        if user_input.lower() == "y":
            test_cloudflare_bypass()

    except KeyboardInterrupt:
        print("\n⏹️ Тесты прерваны пользователем")
    except Exception as e:
        print(f"\n[ERROR] Критическая error: {e}")

    finally:
        print("\n" + "=" * 50)
        print("🏁 Testing completed!")

        # Сохраняем результаты
        save_test_results(all_results)


if __name__ == "__main__":
    main()
