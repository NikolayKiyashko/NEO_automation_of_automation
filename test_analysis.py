import requests
import json
import time

def test_website_analysis():
    """Тестируем анализ сайта nkiyashko.ru"""

    # Данные для анализа
    analysis_data = {
        "url": "https://nkiyashko.ru",
        "analysis_level": "comprehensive",
        "max_pages": 10,
        "headless": False
    }

    print("Начинаем анализ сайта nkiyashko.ru...")
    print(f"Параметры анализа: {json.dumps(analysis_data, indent=2, ensure_ascii=False)}")

    try:
        # Отправляем запрос на анализ
        response = requests.post(
            "http://localhost:8000/analyze-website",
            json=analysis_data,
            timeout=300  # 5 минут таймаут
        )

        if response.status_code == 200:
            result = response.json()
            print("Анализ завершен успешно!")
            print(f"Статус: {result.get('status', 'unknown')}")
            print(f"Страниц проанализировано: {result.get('analysis_data', {}).get('pages_analyzed', 0)}")
            print(f"Тестовых сценариев: {len(result.get('analysis_data', {}).get('test_scenarios', []))}")

            # Сохраняем результат
            with open('nkiyashko_analysis_result.json', 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            print("Результат сохранен в nkiyashko_analysis_result.json")

            return result
        else:
            print(f"Ошибка анализа: {response.status_code}")
            print(f"Ответ: {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Ошибка запроса: {e}")
        return None
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        return None

def test_framework_generation():
    """Тестируем генерацию фреймворка"""

    print("\nНачинаем генерацию тестового фреймворка...")

    # Данные для генерации фреймворка
    framework_data = {
        "analysis_request": {
            "url": "https://nkiyashko.ru",
            "analysis_level": "comprehensive"
        },
        "framework_type": "python",
        "output_dir": "generated_tests"
    }

    try:
        # Отправляем запрос на генерацию фреймворка
        response = requests.post(
            "http://localhost:8000/analyze-website-and-generate-framework",
            json=framework_data,
            timeout=600  # 10 минут таймаут
        )

        if response.status_code == 200:
            result = response.json()
            print("Генерация фреймворка завершена успешно!")
            print(f"Директория: {result.get('output_dir', 'unknown')}")
            print(f"Статус: {result.get('status', 'unknown')}")

            # Сохраняем результат
            with open('nkiyashko_framework_result.json', 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            print("Результат генерации сохранен в nkiyashko_framework_result.json")

            return result
        else:
            print(f"Ошибка генерации: {response.status_code}")
            print(f"Ответ: {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Ошибка запроса: {e}")
        return None
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        return None

if __name__ == "__main__":
    print("Тестирование NEO Core Service v2.0.0")
    print("=" * 50)

    # Тест 1: Анализ сайта
    analysis_result = test_website_analysis()

    if analysis_result:
        # Тест 2: Генерация фреймворка
        framework_result = test_framework_generation()

        if framework_result:
            print("\nВсе тесты прошли успешно!")
        else:
            print("\nАнализ прошел, но генерация фреймворка не удалась")
    else:
        print("\nАнализ сайта не удался")

    print("\n" + "=" * 50)
    print("Тестирование завершено")
