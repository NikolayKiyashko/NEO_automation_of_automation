"""
Тест стелс-парсера на реальных сайтах
"""

import sys
import os

sys.path.append(os.path.dirname(__file__))

from stealth_web_parser import StealthWebParser
import json
import time


def test_httpbin():
    """Тест на httpbin.org - показывает заголовки"""
    print("\n[WEB] Тестируем httpbin.org...")

    parser = StealthWebParser(headless=True)

    # Тест 1: Проверка заголовков
    print("[TEST] Тест заголовков...")
    result = parser.parse_with_multiple_methods("https://httpbin.org/headers", "basic")

    if result.get("data") and result["data"].get("status") == "success":
        print(f"[OK] Успех! Метод: {result['successful_method']}")
        basic_info = result["data"]["basic_info"]
        print(f"[TITLE] Заголовок: {basic_info.get('title', 'Не найден')}")
        print(f"[DOMAIN] Домен: {basic_info.get('domain', 'Не найден')}")
    else:
        print("[ERROR] Не удалось")

    return result


def test_example_com():
    """Тест на example.com - простейший сайт"""
    print("\n[WEB] Тестируем example.com...")

    parser = StealthWebParser(headless=True)
    result = parser.parse_with_multiple_methods("https://example.com/", "medium")

    if result.get("data") and result["data"].get("status") == "success":
        print(f"[OK] Успех! Метод: {result['successful_method']}")

        basic_info = result["data"]["basic_info"]
        print(f"📄 Заголовок: {basic_info.get('title')}")
        print(f"📝 Описание: {basic_info.get('description')}")

        # Проверяем ссылки
        links = result["data"]["elements"].get("links", [])
        print(f"🔗 Найдено ссылок: {len(links)}")
        for link in links[:3]:  # Первые 3 ссылки
            print(
                f"   - {link.get('text', 'Без текста')}: {link.get('href', 'Без href')}"
            )

    else:
        print("[FAIL] Не удалось")

    return result


def test_github_login():
    """Тест формы логина GitHub"""
    print("\n[WEB] Тестируем GitHub Login...")

    parser = StealthWebParser(headless=True)
    result = parser.parse_with_multiple_methods("https://github.com/login", "medium")

    if result.get("data") and result["data"].get("status") == "success":
        print(f"[OK] Успех! Метод: {result['successful_method']}")

        # Проверяем формы
        forms = result["data"]["elements"].get("forms", [])
        print(f"📝 Найдено форм: {len(forms)}")

        for i, form in enumerate(forms):
            print(
                f"   Форма {i+1}: {form.get('method', 'GET')} -> {form.get('action', 'Нет action')}"
            )
            inputs = form.get("inputs", [])
            print(f"   Полей ввода: {len(inputs)}")

            for inp in inputs[:5]:  # Первые 5 полей
                inp_type = inp.get("type", "text")
                inp_name = inp.get("name", "Без имени")
                inp_placeholder = inp.get("placeholder", "")
                print(f"     - {inp_type}: {inp_name} ({inp_placeholder})")

        # Проверяем кнопки
        buttons = result["data"]["elements"].get("buttons", [])
        print(f"🔘 Найдено кнопок: {len(buttons)}")
        for btn in buttons[:5]:
            print(f"   - {btn.get('text', 'Без текста')} ({btn.get('type', 'button')})")

    else:
        print("[FAIL] Не удалось")

    return result


def test_wikipedia():
    """Тест Wikipedia статьи"""
    print("\n[WEB] Тестируем Wikipedia...")

    parser = StealthWebParser(headless=True)
    result = parser.parse_with_multiple_methods(
        "https://en.wikipedia.org/wiki/Web_scraping", "medium"
    )

    if result.get("data") and result["data"].get("status") == "success":
        print(f"[OK] Успех! Метод: {result['successful_method']}")

        basic_info = result["data"]["basic_info"]
        print(f"📄 Заголовок: {basic_info.get('title')}")

        # Навигация
        navigation = result["data"]["elements"].get("navigation", [])
        print(f"🧭 Найдено навигационных блоков: {len(navigation)}")

        # Ссылки
        links = result["data"]["elements"].get("links", [])
        wiki_links = [link for link in links if "/wiki/" in link.get("href", "")]
        print(f"🔗 Wiki ссылок: {len(wiki_links)}")

        # Показываем первые несколько
        for link in wiki_links[:5]:
            text = link.get("text", "").strip()
            if text and len(text) < 50:
                print(f"   - {text}")

    else:
        print("[FAIL] Не удалось")

    return result


def save_results(results, filename="real_sites_test_results.json"):
    """Сохранить результаты тестов"""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"\n💾 Результаты сохранены в {filename}")
    except Exception as e:
        print(f"[FAIL] Ошибка сохранения: {e}")


def main():
    """Главная функция тестирования"""
    print("[START] ТЕСТИРОВАНИЕ СТЕЛС-ПАРСЕРА НА РЕАЛЬНЫХ САЙТАХ")
    print("=" * 60)

    results = {"timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), "tests": {}}

    try:
        # Тест 1: httpbin.org
        print("\n" + "=" * 20 + " ТЕСТ 1: HTTPBIN " + "=" * 20)
        results["tests"]["httpbin"] = test_httpbin()

        # Тест 2: example.com
        print("\n" + "=" * 20 + " ТЕСТ 2: EXAMPLE.COM " + "=" * 17)
        results["tests"]["example"] = test_example_com()

        # Тест 3: GitHub Login
        print("\n" + "=" * 20 + " ТЕСТ 3: GITHUB LOGIN " + "=" * 16)
        results["tests"]["github"] = test_github_login()

        # Тест 4: Wikipedia
        print("\n" + "=" * 20 + " ТЕСТ 4: WIKIPEDIA " + "=" * 19)
        results["tests"]["wikipedia"] = test_wikipedia()

    except KeyboardInterrupt:
        print("\n⏹️ Тесты прерваны пользователем")
    except Exception as e:
        print(f"\n[FAIL] Критическая ошибка: {e}")

    finally:
        print("\n" + "=" * 60)
        print("🏁 Тестирование завершено!")

        # Сохраняем результаты
        save_results(results)

        # Краткая статистика
        successful_tests = sum(
            1
            for test in results["tests"].values()
            if test.get("data", {}).get("status") == "success"
        )
        total_tests = len(results["tests"])
        print(f"[STATS] Успешных тестов: {successful_tests}/{total_tests}")


if __name__ == "__main__":
    main()
