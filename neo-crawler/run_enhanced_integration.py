#!/usr/bin/env python3
"""
NEO Framework - Enhanced Integration Runner
Start улучшенной интеграции краулера и парсера
"""

import asyncio
import json
import sys
from enhanced_integration_manager import EnhancedCrawlerIntegrationManager


async def run_website_analysis(url: str, max_pages: int = 10, depth: str = "standard"):
    """Start analysisа сайта с улучшенной интеграцией"""
    print(f"[START] Start analysisа сайта: {url}")
    print(f"[PARAMS] Параметры: {max_pages} страниц, глубина {depth}")
    print("=" * 60)

    # Инициализация менеджера
    integration = EnhancedCrawlerIntegrationManager()

    # Check статуса serviceов
    print("[CHECK] Check доступности serviceов...")
    status = integration.get_integration_status()

    if not status["integration_ready"]:
        print("[ERROR] Integration недоступна!")
        print(f"Доступные serviceы: {status['available_services']}")
        print("\nУбедитесь, что запущены:")
        print("  - NEO-Parser на порту 8001")
        print("  - NEO-Crawler на порту 8005")
        return False

    print("[OK] Все serviceы доступны!")
    print()

    try:
        # Start полного analysisа
        results = await integration.full_website_analysis(
            start_url=url, max_pages=max_pages, stealth_mode=True, analysis_depth=depth
        )

        if "error" in results:
            print(f"[ERROR] Error analysisа: {results['error']}")
            return False

        # Сохранение результатов
        filename = f"enhanced_analysis_{url.replace('https://', '').replace('http://', '').replace('/', '_')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        print(f"\n[SAVE] Результаты сохранены в: {filename}")

        # Детальная сводка
        summary = results["analysis_summary"]
        print(f"\n[SUMMARY] ДЕТАЛЬНАЯ СВОДКА АНАЛИЗА:")
        print(f"  Сайт: {summary['start_url']}")
        print(f"  Страниц обработано: {summary['total_pages_parsed']}")
        print(f"  Форм found: {summary['total_forms_found']}")
        print(f"  Элементов found: {summary['total_elements_found']}")
        print(f"  Ссылок found: {summary['total_links_found']}")
        print(f"  Сценариев сгенерировано: {summary['user_scenarios_generated']}")
        print(f"  Время analysisа: {summary['analysis_duration_seconds']:.2f} сек")
        print(f"  Глубина analysisа: {summary['analysis_depth']}")

        # Показываем пользовательские сценарии
        if results.get("user_scenarios"):
            print(f"\n[SCENARIOS] ПОЛЬЗОВАТЕЛЬСКИЕ СЦЕНАРИИ:")
            for i, scenario in enumerate(results["user_scenarios"], 1):
                print(f"  {i}. {scenario['title']} ({scenario['priority']})")
                print(f"     {scenario['description']}")

        # Показываем точки взаимодействия
        if results.get("analysis_results", {}).get("user_interaction_points"):
            print(f"\n[INTERACTIONS] ТОЧКИ ВЗАИМОДЕЙСТВИЯ ПОЛЬЗОВАТЕЛЯ:")
            for point in results["analysis_results"]["user_interaction_points"][
                :5
            ]:  # Топ 5
                print(
                    f"  • {point['url']} (форм: {point['forms_count']}, элементов: {point['elements_count']})"
                )

        return True

    except Exception as e:
        print(f"[ERROR] Error при analysisе: {e}")
        return False


def main():
    """Главная функция"""
    if len(sys.argv) < 2:
        print(
            "Использование: python run_enhanced_integration.py <URL> [max_pages] [depth]"
        )
        print("Примеры:")
        print("  python run_enhanced_integration.py https://example.com")
        print("  python run_enhanced_integration.py https://httpbin.org 15 deep")
        print("  python run_enhanced_integration.py https://github.com 20 standard")
        return

    url = sys.argv[1]
    max_pages = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    depth = sys.argv[3] if len(sys.argv) > 3 else "standard"

    if depth not in ["basic", "standard", "deep"]:
        print("[FAIL] Неверная глубина analysisа. Используйте: basic, standard, deep")
        return

    # Start analysisа
    success = asyncio.run(run_website_analysis(url, max_pages, depth))

    if success:
        print("\n[SUCCESS] Analysis success completed!")
    else:
        print("\n[FAILED] Analysis завершился с errorми")
        sys.exit(1)


if __name__ == "__main__":
    main()
