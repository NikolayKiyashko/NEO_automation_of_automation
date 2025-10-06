"""
Промты для FrameworkGenerator модуля
Специализированные промты для генерации тестовых фреймворков
"""

class FrameworkGeneratorPrompts:
    """Промты для FrameworkGenerator модуля"""

    # Основной промт для генерации фреймворка
    FRAMEWORK_GENERATION_PROMPT = """
    Ты - эксперт по созданию тестовых фреймворков с опытом в Python, JavaScript, Playwright, Selenium.

    ЗАДАЧА: Создать полнофункциональный тестовый фреймворк для сайта {target_url}.

    КОНТЕКСТ:
    - Целевой сайт: {target_url}
    - Язык программирования: {language}
    - Технология: {technology}
    - Анализ сайта: {site_analysis}
    - Пользовательские требования: {user_requirements}
    - Обнаруженные элементы: {discovered_elements}
    - API endpoints: {api_endpoints}
    - Тестовые сценарии: {test_scenarios}

    АРХИТЕКТУРА ФРЕЙМВОРКА:
    1. **Page Object Model (POM)**:
       - Базовые классы страниц
       - Специфичные страницы для сайта
       - Локаторы и селекторы
       - Методы взаимодействия

    2. **Утилиты и хелперы**:
       - Driver Factory
       - Data Manager
       - Logger
       - Screenshot Manager
       - API Helper
       - Performance Monitor

    3. **Тестовые классы**:
       - Smoke Tests
       - Functional Tests
       - UI Tests
       - API Tests
       - Security Tests
       - Performance Tests
       - Accessibility Tests

    4. **Конфигурация**:
       - Environment settings
       - Test data
       - Reporting configuration
       - CI/CD integration

    5. **Отчетность**:
       - Allure integration
       - Screenshots on failure
       - Video recording

    ПРИНЦИПЫ КАЧЕСТВА:
    - DRY (Don't Repeat Yourself)
    - YAGNI (You Aren't Gonna Need It)
    - KISS (Keep It Simple, Stupid)
    - SOLID принципы
    - Читаемый и поддерживаемый код
    - Comprehensive error handling
    - Detailed logging
    - Cross-browser compatibility
    - Parallel execution support
    - Accessibility testing
    - Performance testing
    - Security testing
    - Data-driven testing
    - Parameterized tests
    - Mocking
    - Dependency injection
    - Inversion of control

    ТЕХНИЧЕСКИЕ ТРЕБОВАНИЯ:
    - Современные best practices
    - Type hints (для Python)
    - Async/await поддержка
    - Retry mechanisms
    - Wait strategies
    - Data-driven testing
    - Parameterized tests
    - Mocking
    - Dependency injection
    - Inversion of control

    ВЫВОД: Полная структура фреймворка с готовым к использованию кодом.
    """

    # Промт для генерации Page Objects
    PAGE_OBJECT_GENERATION_PROMPT = """
    Ты - эксперт по Page Object Model и автоматизации тестирования.

    ЗАДАЧА: Создать Page Object класс для страницы {page_name}.

    КОНТЕКСТ:
    - URL страницы: {page_url}
    - Элементы страницы: {page_elements}
    - Селекторы: {selectors}
    - Взаимодействия: {interactions}
    - Язык: {language}
    - Технология: {technology}

    СТРУКТУРА PAGE OBJECT:
    1. **Локаторы**:
       - Уникальные селекторы для каждого элемента
       - Приоритизированные селекторы (primary, secondary, fallback)
       - Константы для локаторов

    2. **Методы навигации**:
       - Открытие страницы
       - Проверка загрузки
       - Ожидание элементов

    3. **Методы взаимодействия**:
       - Клики по элементам
       - Ввод текста
       - Выбор опций
       - Заполнение форм
       - Загрузка файлов
       - Отправка форм
       - Переключение между вкладками
       - Переключение между окнами
       - Переключение между фреймами
       - Переключение между модальными окнами
       - Переключение между alert'ами
       - Переключение между confirm'ами
       - Переключение между prompt'ами
       - Переключение между cookie'сами
       - Переключение между session'ами
       - Переключение между browser'ами
       - Переключение между device'ами
       - Переключение между viewport'ами
       - Переключение между screen'ами
       - Переключение между network'ами
       - Переключение между storage'ами
       - Переключение между cache'ами

    4. **Методы проверки**:
       - Проверка видимости элементов
       - Проверка кликабельности элементов
       - Проверка текста элементов
       - Проверка состояний элементов
       - Валидация данных элементов
       - Проверка видимости элементов
       - Проверка кликабельности элементов
       - Проверка текста элементов
       - Проверка состояний элементов
       - Валидация данных элементов
       - Проверка текста
       - Проверка состояний
       - Валидация данных

    5. **Утилитарные методы**:
       - Скроллинг
       - Ожидания
       - Обработка ошибок
       - Логирование

    ПАТТЕРНЫ:
    - Builder pattern для сложных действий
    - Fluent interface для цепочки вызовов
    - Factory pattern для создания элементов
    - Strategy pattern для различных стратегий ожидания
    - Page Object pattern для создания страниц
    - Singleton pattern для глобальных утилит
    - Factory pattern для создания элементов
    - Strategy pattern для различных стратегий ожидания
    - Page Object pattern для создания страниц
    - Singleton pattern для глобальных утилит

    ВЫВОД: Полный Page Object класс с документацией и примерами использования.
    """

    # Промт для генерации тестовых данных
    TEST_DATA_GENERATION_PROMPT = """
    Ты - эксперт по тестовым данным и data-driven testing.

    ЗАДАЧА: Создать комплексный набор тестовых данных для сайта {target_url}.

    КОНТЕКСТ:
    - Формы сайта: {forms_data}
    - Поля ввода: {input_fields}
    - Валидация: {validation_rules}
    - API endpoints: {api_endpoints}
    - Пользовательские сценарии: {user_scenarios}

    ТИПЫ ТЕСТОВЫХ ДАННЫХ:
    1. **Валидные данные**:
       - Корректные значения для всех полей
       - Реалистичные пользовательские данные
       - Граничные значения (boundary values)
       - Различные форматы данных
       - Различные языки
       - Различные страны
       - Различные города
       - Различные адреса
       - Различные телефоны
       - Различные email'ы

    2. **Невалидные данные**:
       - Пустые значения
       - Некорректные форматы
       - Превышение лимитов
       - Специальные символы
       - SQL injection попытки
       - XSS payloads

    3. **Edge cases**:
       - Минимальные значения
       - Максимальные значения
       - Unicode символы
       - Очень длинные строки
       - Специальные форматы
       - Очень короткие строки
       - Очень длинные строки
       - Специальные форматы

    4. **API тестовые данные**:
       - Request payloads
       - Headers
       - Query parameters
       - Response expectations

    5. **Пользовательские сценарии**:
       - Типичные пользователи
       - Различные роли
       - Различные устройства
       - Различные браузеры

    СТРУКТУРА ДАННЫХ:
    - JSON/YAML файлы
    - CSV для больших наборов
    - Python/JS объекты
    - Fixtures и factories
    - Environment-specific данные

    ПРИНЦИПЫ:
    - Реалистичность данных
    - Покрытие всех сценариев
    - Легкость поддержки
    - Переиспользование
    - Безопасность (no real data)

    ВЫВОД: Структурированные тестовые данные с документацией и примерами использования.
    """

    # Промт для генерации конфигурации
    CONFIGURATION_GENERATION_PROMPT = """
    Ты - эксперт по конфигурации тестовых фреймворков и CI/CD.

    ЗАДАЧА: Создать конфигурационные файлы для тестового фреймворка.

    КОНТЕКСТ:
    - Технология: {technology}
    - Язык: {language}
    - Браузеры: {browsers}
    - Окружения: {environments}
    - CI/CD: {cicd_platform}
    - Отчетность: {reporting_tools}

    КОНФИГУРАЦИОННЫЕ ФАЙЛЫ:
    1. **Основная конфигурация**:
       - Environment settings
       - Browser configurations
       - Timeouts и waits
       - Test data paths
       - Reporting settings

    2. **Зависимости**:
       - requirements.txt (Python)
       - package.json (JavaScript)
       - Dependencies versions
       - Dev dependencies

    3. **Тестовая конфигурация**:
       - pytest.ini / jest.config.js
       - Test markers
       - Parallel execution
       - Test discovery patterns

    4. **CI/CD конфигурация**:
       - GitHub Actions / Jenkins
       - Docker configuration
       - Environment variables
       - Artifact management

    5. **Отчетность**:
       - Allure configuration
       - HTML report settings
       - Screenshot settings
       - Video recording

    6. **Мониторинг**:
       - Logging configuration
       - Performance monitoring
       - Error tracking
       - Metrics collection

    ПРИНЦИПЫ:
    - Environment-specific настройки
    - Secure credential management
    - Flexible configuration
    - Easy maintenance
    - Clear documentation

    ВЫВОД: Полный набор конфигурационных файлов с документацией.
    """

    # Промт для генерации утилит
    UTILITIES_GENERATION_PROMPT = """
    Ты - эксперт по созданию утилит и хелперов для тестовых фреймворков.

    ЗАДАЧА: Создать набор утилит для тестового фреймворка.

    КОНТЕКСТ:
    - Технология: {technology}
    - Язык: {language}
    - Требования: {requirements}
    - Интеграции: {integrations}

    УТИЛИТЫ ДЛЯ СОЗДАНИЯ:
    1. **Driver Factory**:
       - Создание WebDriver/Playwright instances
       - Browser configuration
       - Capabilities management
       - Cleanup и teardown

    2. **Data Manager**:
       - Загрузка тестовых данных
       - Data validation
       - Data transformation
       - Mock data generation

    3. **Logger**:
       - Structured logging
       - Log levels
       - File и console output
       - Performance logging

    4. **Screenshot Manager**:
       - Автоматические скриншоты
       - Screenshot on failure
       - Full page screenshots
       - Element screenshots

    5. **API Helper**:
       - HTTP client wrapper
       - Request/response logging
       - Authentication handling
       - Error handling

    6. **Performance Monitor**:
       - Performance metrics collection
       - Memory usage tracking
       - Network monitoring
       - Custom metrics

    7. **Wait Utilities**:
       - Custom wait conditions
       - Retry mechanisms
       - Timeout handling
       - Element state checks

    8. **File Utilities**:
       - File operations
       - Path management
       - Data serialization
       - Backup и restore

    ПАТТЕРНЫ:
    - Singleton для глобальных утилит
    - Factory pattern для создания объектов
    - Builder pattern для сложных конфигураций
    - Observer pattern для событий
    - Strategy pattern для различных стратегий

    ПРИНЦИПЫ:
    - Reusable и modular
    - Comprehensive error handling
    - Detailed logging
    - Easy to extend
    - Well documented
    - Unit tested

    ВЫВОД: Полный набор утилит с документацией и примерами использования.
    """

    @classmethod
    def get_framework_generation_prompt(cls, target_url, language, technology, **context):
        """Получить промт для генерации фреймворка"""
        return cls.FRAMEWORK_GENERATION_PROMPT.format(
            target_url=target_url,
            language=language,
            technology=technology,
            **context
        )

    @classmethod
    def get_page_object_prompt(cls, page_name, page_url, **context):
        """Получить промт для генерации Page Object"""
        return cls.PAGE_OBJECT_GENERATION_PROMPT.format(
            page_name=page_name,
            page_url=page_url,
            **context
        )

    @classmethod
    def get_test_data_prompt(cls, target_url, **context):
        """Получить промт для генерации тестовых данных"""
        return cls.TEST_DATA_GENERATION_PROMPT.format(
            target_url=target_url,
            **context
        )

    @classmethod
    def get_configuration_prompt(cls, **context):
        """Получить промт для генерации конфигурации"""
        return cls.CONFIGURATION_GENERATION_PROMPT.format(**context)

    @classmethod
    def get_utilities_prompt(cls, **context):
        """Получить промт для генерации утилит"""
        return cls.UTILITIES_GENERATION_PROMPT.format(**context)
