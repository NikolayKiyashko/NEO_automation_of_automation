import sys
import os
sys.path.append('local_services/neo-core')

try:
    from web_analyzer import WebAnalyzer
    print("WebAnalyzer импортирован успешно")

    # Создаем экземпляр
    analyzer = WebAnalyzer()
    print("WebAnalyzer создан успешно")

    # Проверяем атрибуты
    print(f"AuthHandler: {hasattr(analyzer, 'auth_handler')}")
    print(f"SelectorDiscovery: {hasattr(analyzer, 'selector_discovery')}")
    print(f"APIInterceptor: {hasattr(analyzer, 'api_interceptor')}")
    print(f"DataCollector: {hasattr(analyzer, 'data_collector')}")
    print(f"TestGenerator: {hasattr(analyzer, 'test_generator')}")

except ImportError as e:
    print(f"Ошибка импорта: {e}")
except Exception as e:
    print(f"Ошибка: {e}")
