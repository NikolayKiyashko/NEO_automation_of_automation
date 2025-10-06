import sys
import asyncio
sys.path.append('local_services/neo-core')

from web_analyzer import WebAnalyzer

async def test_webanalyzer():
    print("Создаем WebAnalyzer...")
    analyzer = WebAnalyzer(headless=True)

    print("Тестируем анализ простого сайта...")
    try:
        result = await analyzer.analyze_website(
            url="https://example.com",
            analysis_level="basic",
            max_pages=1
        )
        print(f"Анализ завершен. Статус: {result.get('status', 'unknown')}")
        print(f"Страниц проанализировано: {result.get('pages_analyzed', 0)}")

        return True
    except Exception as e:
        print(f"Ошибка при анализе: {e}")
        return False

if __name__ == "__main__":
    result = asyncio.run(test_webanalyzer())
    if result:
        print("WebAnalyzer работает корректно")
    else:
        print("WebAnalyzer имеет проблемы")
