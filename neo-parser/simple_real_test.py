"""
Простой тест стелс-парсера на реальных сайтах
"""

import sys
import os

sys.path.append(os.path.dirname(__file__))

from stealth_web_parser import StealthWebParser


def test_httpbin():
    """Тест на httpbin.org"""
    print("\n[TEST] httpbin.org...")

    parser = StealthWebParser(headless=True)
    result = parser.parse_with_multiple_methods("https://httpbin.org/headers", "basic")

    if result.get("data") and result["data"].get("status") == "success":
        print(f"[OK] Метод: {result['successful_method']}")
        basic_info = result["data"]["basic_info"]
        print(f"[TITLE] {basic_info.get('title', 'Не найден')}")
        print(f"[DOMAIN] {basic_info.get('domain', 'Не найден')}")
        return True
    else:
        print(f"[ERROR] {result.get('error', 'Неизвестная ошибка')}")
        return False


def test_example():
    """Тест на example.com"""
    print("\n[TEST] example.com...")

    parser = StealthWebParser(headless=True)
    result = parser.parse_with_multiple_methods("https://example.com/", "medium")

    if result.get("data") and result["data"].get("status") == "success":
        print(f"[OK] Метод: {result['successful_method']}")

        basic_info = result["data"]["basic_info"]
        print(f"[TITLE] {basic_info.get('title')}")

        # Ссылки
        links = result["data"]["elements"].get("links", [])
        print(f"[LINKS] Найдено: {len(links)}")
        for link in links[:3]:
            text = link.get("text", "Без текста")[:30]
            href = link.get("href", "Без href")[:50]
            print(f"  - {text}: {href}")

        return True
    else:
        print(f"[ERROR] {result.get('error', 'Неизвестная ошибка')}")
        return False


def test_github():
    """Тест GitHub login"""
    print("\n[TEST] github.com/login...")

    parser = StealthWebParser(headless=True)
    result = parser.parse_with_multiple_methods("https://github.com/login", "medium")

    if result.get("data") and result["data"].get("status") == "success":
        print(f"[OK] Метод: {result['successful_method']}")

        # Формы
        forms = result["data"]["elements"].get("forms", [])
        print(f"[FORMS] Найдено: {len(forms)}")

        for i, form in enumerate(forms[:2]):
            method = form.get("method", "GET")
            action = form.get("action", "Нет action")[:30]
            inputs = len(form.get("inputs", []))
            print(f"  Форма {i+1}: {method} -> {action} ({inputs} полей)")

        # Кнопки
        buttons = result["data"]["elements"].get("buttons", [])
        print(f"[BUTTONS] Найдено: {len(buttons)}")
        for btn in buttons[:3]:
            text = btn.get("text", "Без текста")[:20]
            btn_type = btn.get("type", "button")
            print(f"  - {text} ({btn_type})")

        return True
    else:
        print(f"[ERROR] {result.get('error', 'Неизвестная ошибка')}")
        return False


def main():
    print("=" * 50)
    print("ТЕСТ СТЕЛС-ПАРСЕРА НА РЕАЛЬНЫХ САЙТАХ")
    print("=" * 50)

    tests = [
        ("httpbin.org", test_httpbin),
        ("example.com", test_example),
        ("github.com", test_github),
    ]

    results = []

    for name, test_func in tests:
        try:
            success = test_func()
            results.append((name, success))
        except Exception as e:
            print(f"[ERROR] {name}: {e}")
            results.append((name, False))

    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ:")

    successful = 0
    for name, success in results:
        status = "[OK]" if success else "[FAIL]"
        print(f"{status} {name}")
        if success:
            successful += 1

    print(f"\nУспешно: {successful}/{len(results)}")
    print("=" * 50)


if __name__ == "__main__":
    main()
