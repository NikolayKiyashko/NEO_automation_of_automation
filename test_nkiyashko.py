import sys
import asyncio
import json
sys.path.append('local_services/neo-core')

from web_analyzer import WebAnalyzer

async def test_nkiyashko_analysis():
    print("Начинаем анализ сайта nkiyashko.ru...")

    analyzer = WebAnalyzer(headless=False)  # Показываем браузер для отладки

    try:
        result = await analyzer.analyze_website(
            url="https://nkiyashko.ru",
            analysis_level="comprehensive",
            max_pages=5
        )

        print(f"Анализ завершен. Статус: {result.get('status', 'unknown')}")
        print(f"Страниц проанализировано: {result.get('pages_analyzed', 0)}")
        print(f"Тестовых сценариев: {len(result.get('test_scenarios', []))}")
        print(f"API endpoints: {len(result.get('api_endpoints', []))}")

        # Сохраняем результат
        with open('nkiyashko_analysis_result.json', 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print("Результат сохранен в nkiyashko_analysis_result.json")

        # Показываем краткую информацию о найденных элементах
        if 'discovered_elements' in result:
            elements = result['discovered_elements']
            print(f"\nНайдено элементов: {len(elements)}")

            # Группируем по типам
            element_types = {}
            for element in elements:
                tag = element.get('tag_name', 'unknown')
                element_types[tag] = element_types.get(tag, 0) + 1

            print("Типы элементов:")
            for tag, count in sorted(element_types.items()):
                print(f"  {tag}: {count}")

        # Показываем тестовые сценарии
        if 'test_scenarios' in result:
            scenarios = result['test_scenarios']
            print(f"\nТестовые сценарии:")
            for i, scenario in enumerate(scenarios[:5], 1):  # Показываем первые 5
                print(f"  {i}. {scenario.get('name', 'Unnamed')} ({scenario.get('type', 'Unknown')})")

        return result

    except Exception as e:
        print(f"Ошибка при анализе: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    result = asyncio.run(test_nkiyashko_analysis())
    if result:
        print("\nАнализ сайта nkiyashko.ru завершен успешно!")
    else:
        print("\nАнализ сайта nkiyashko.ru не удался")
