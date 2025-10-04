#!/usr/bin/env python3
"""
NEO Framework - Quick Integration
Быстрый start интеграции краулера и парсера
"""

import asyncio
import sys
from enhanced_integration_manager import EnhancedCrawlerIntegrationManager


async def quick_analysis(url: str):
    """Быстрый analysis сайта"""
    print(f"[QUICK] Быстрый analysis: {url}")
    print("=" * 50)

    integration = EnhancedCrawlerIntegrationManager()

    # Check serviceов
    status = integration.get_integration_status()
    if not status["integration_ready"]:
        print("[ERROR] Serviceы недоступны!")
        return False

    print("[OK] Serviceы готовы!")

    # Быстрый analysis
    results = await integration.full_website_analysis(
        start_url=url, max_pages=5, stealth_mode=True, analysis_depth="basic"
    )

    if "error" in results:
        print(f"[ERROR] {results['error']}")
        return False

    # Краткая сводка
    summary = results["analysis_summary"]
    print(f"\n[RESULTS] Результаты analysisа:")
    print(f"  Страниц: {summary['total_pages_parsed']}")
    print(f"  Форм: {summary['total_forms_found']}")
    print(f"  Элементов: {summary['total_elements_found']}")
    print(f"  Ссылок: {summary['total_links_found']}")
    print(f"  Сценариев: {summary['user_scenarios_generated']}")
    print(f"  Время: {summary['analysis_duration_seconds']:.1f}с")

    # Показываем сценарии
    if results.get("user_scenarios"):
        print(f"\n[SCENARIOS] Сценарии:")
        for i, scenario in enumerate(results["user_scenarios"], 1):
            print(f"  {i}. {scenario['title']}")

    return True


def main():
    if len(sys.argv) != 2:
        print("Использование: python quick_integration.py <URL>")
        print("Пример: python quick_integration.py https://example.com")
        return

    url = sys.argv[1]
    success = asyncio.run(quick_analysis(url))

    if success:
        print("\n[SUCCESS] Analysis completed!")
    else:
        print("\n[FAILED] Analysis не удался!")


if __name__ == "__main__":
    main()
