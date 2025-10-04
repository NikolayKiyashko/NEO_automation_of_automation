#!/usr/bin/env python3
"""
NEO Framework - Enhanced Integration Demo
Демонстрация улучшенной интеграции краулера и парсера
"""

import asyncio
import json
from enhanced_integration_manager import EnhancedCrawlerIntegrationManager


async def demo_enhanced_integration():
    """Демонстрация улучшенной интеграции"""
    print("[START] NEO FRAMEWORK - ENHANCED INTEGRATION DEMO")
    print("=" * 60)

    # Инициализация менеджера
    integration = EnhancedCrawlerIntegrationManager()

    # Check статуса serviceов
    print("[CHECK] Check статуса serviceов...")
    status = integration.get_integration_status()

    if not status["integration_ready"]:
        print("[FAIL] Integration недоступна!")
        print(f"Доступные serviceы: {status['available_services']}")
        return

    print("[OK] Все serviceы доступны!")
    print()

    # Тестовые сайты для analysisа
    test_sites = [
        {
            "url": "https://example.com",
            "max_pages": 5,
            "depth": "basic",
            "description": "Простой сайт для базового analysisа",
        },
        {
            "url": "https://httpbin.org",
            "max_pages": 10,
            "depth": "standard",
            "description": "API testing с формами",
        },
    ]

    for site in test_sites:
        print(f"\n🌐 Analysis сайта: {site['url']}")
        print(f"📝 Описание: {site['description']}")
        print(f"⚙️ Параметры: {site['max_pages']} страниц, глубина {site['depth']}")
        print("-" * 60)

        try:
            # Start полного analysisа
            results = await integration.full_website_analysis(
                start_url=site["url"],
                max_pages=site["max_pages"],
                stealth_mode=True,
                analysis_depth=site["depth"],
            )

            if "error" in results:
                print(f"[FAIL] Error analysisа: {results['error']}")
                continue

            # Сохранение результатов
            filename = f"enhanced_analysis_{site['url'].replace('https://', '').replace('/', '_')}.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=2, ensure_ascii=False)

            print(f"💾 Результаты сохранены в: {filename}")

            # Краткая сводка
            summary = results["analysis_summary"]
            print(f"\n[STATS] СВОДКА АНАЛИЗА:")
            print(f"  • Страниц обработано: {summary['total_pages_parsed']}")
            print(f"  • Форм found: {summary['total_forms_found']}")
            print(f"  • Элементов found: {summary['total_elements_found']}")
            print(f"  • Ссылок found: {summary['total_links_found']}")
            print(f"  • Сценариев сгенерировано: {summary['user_scenarios_generated']}")
            print(f"  • Время analysisа: {summary['analysis_duration_seconds']:.2f} сек")

        except Exception as e:
            print(f"[FAIL] Error при analysisе {site['url']}: {e}")

    print("\n[SUCCESS] Демонстрация completedа!")
    print("Проверьте сгенерированные JSON файлы для детальных результатов.")


if __name__ == "__main__":
    asyncio.run(demo_enhanced_integration())
