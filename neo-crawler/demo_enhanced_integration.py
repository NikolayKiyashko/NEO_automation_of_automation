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
    print("🚀 NEO FRAMEWORK - ENHANCED INTEGRATION DEMO")
    print("=" * 60)

    # Инициализация менеджера
    integration = EnhancedCrawlerIntegrationManager()

    # Проверка статуса сервисов
    print("🔍 Проверка статуса сервисов...")
    status = integration.get_integration_status()

    if not status["integration_ready"]:
        print("❌ Интеграция недоступна!")
        print(f"Доступные сервисы: {status['available_services']}")
        return

    print("✅ Все сервисы доступны!")
    print()

    # Тестовые сайты для анализа
    test_sites = [
        {
            "url": "https://example.com",
            "max_pages": 5,
            "depth": "basic",
            "description": "Простой сайт для базового анализа",
        },
        {
            "url": "https://httpbin.org",
            "max_pages": 10,
            "depth": "standard",
            "description": "API тестирование с формами",
        },
    ]

    for site in test_sites:
        print(f"\n🌐 Анализ сайта: {site['url']}")
        print(f"📝 Описание: {site['description']}")
        print(f"⚙️ Параметры: {site['max_pages']} страниц, глубина {site['depth']}")
        print("-" * 60)

        try:
            # Запуск полного анализа
            results = await integration.full_website_analysis(
                start_url=site["url"],
                max_pages=site["max_pages"],
                stealth_mode=True,
                analysis_depth=site["depth"],
            )

            if "error" in results:
                print(f"❌ Ошибка анализа: {results['error']}")
                continue

            # Сохранение результатов
            filename = f"enhanced_analysis_{site['url'].replace('https://', '').replace('/', '_')}.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(results, f, indent=2, ensure_ascii=False)

            print(f"💾 Результаты сохранены в: {filename}")

            # Краткая сводка
            summary = results["analysis_summary"]
            print(f"\n📊 СВОДКА АНАЛИЗА:")
            print(f"  • Страниц обработано: {summary['total_pages_parsed']}")
            print(f"  • Форм найдено: {summary['total_forms_found']}")
            print(f"  • Элементов найдено: {summary['total_elements_found']}")
            print(f"  • Ссылок найдено: {summary['total_links_found']}")
            print(f"  • Сценариев сгенерировано: {summary['user_scenarios_generated']}")
            print(f"  • Время анализа: {summary['analysis_duration_seconds']:.2f} сек")

        except Exception as e:
            print(f"❌ Ошибка при анализе {site['url']}: {e}")

    print("\n🎉 Демонстрация завершена!")
    print("Проверьте сгенерированные JSON файлы для детальных результатов.")


if __name__ == "__main__":
    asyncio.run(demo_enhanced_integration())
