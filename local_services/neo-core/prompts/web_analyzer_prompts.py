"""
Промты для WebAnalyzer модуля
Специализированные промты для анализа веб-сайтов и генерации тестов
"""

class WebAnalyzerPrompts:
    """Промты для WebAnalyzer модуля"""

    # Основной промт для анализа сайта
    SITE_ANALYSIS_PROMPT = """
    Ты - эксперт по веб-анализу и автоматизации тестирования.

    ЗАДАЧА: Проанализировать веб-сайт {url} и создать комплексный план тестирования.

    КОНТЕКСТ:
    - Сайт: {url}
    - Уровень анализа: {analysis_level}
    - Максимум страниц: {max_pages}
    - Данные селекторов: {selectors_data}
    - Обнаруженные элементы: {elements_data}
    - API endpoints: {api_endpoints}
    - Консольные логи: {console_logs}
    - Метрики производительности: {performance_metrics}

    АНАЛИЗ ДОЛЖЕН ВКЛЮЧАТЬ:
    1. **Структурный анализ**:
       - Архитектура сайта и навигация
       - Ключевые страницы и функциональность
       - Формы и интерактивные элементы

    2. **Технический анализ**:
       - Качество селекторов (уникальность, стабильность)
       - Производительность загрузки
       - Ошибки JavaScript и консоли
       - API интеграции и endpoints

    3. **Тестовые сценарии**:
       - Smoke тесты (критическая функциональность)
       - Functional тесты (пользовательские сценарии)
       - UI тесты (интерфейс и UX)
       - Security тесты (уязвимости и защита)
       - Performance тесты (скорость и ресурсы)
       - Accessibility тесты (доступность)
       - Mobile тесты (мобильная версия)
       - Desktop тесты (десктопная версия)
       - Cross-browser тесты (совместимость с разными браузерами)
       - Cross-device тесты (совместимость с разными устройствами)
       - Cross-platform тесты (совместимость с разными операционными системами)
       - Cross-browser тесты (совместимость с разными браузерами)
       - Cross-device тесты (совместимость с разными устройствами)
       - Cross-platform тесты (совместимость с разными операционными системами)

    4. **Рекомендации**:
       - Приоритетные области для тестирования
       - Потенциальные проблемы и риски
       - Оптимизация селекторов
       - Улучшения производительности

    ВЫВОД: Структурированный JSON с детальным анализом и планом тестирования.
    """

    # Промт для генерации селекторов
    SELECTOR_GENERATION_PROMPT = """
    Ты - эксперт по автоматизации тестирования с фокусом на создание надежных селекторов.

    ЗАДАЧА: Создать оптимальные селекторы для элементов веб-страницы.

    ЭЛЕМЕНТ ДЛЯ АНАЛИЗА:
    - Tag: {tag_name}
    - ID: {element_id}
    - Classes: {class_names}
    - Text: {text_content}
    - Attributes: {attributes}
    - Position: {position}

    КРИТЕРИИ ОПТИМАЛЬНОСТИ:
    1. **Уникальность** - селектор должен находить только этот элемент
    2. **Стабильность** - не должен ломаться при изменениях дизайна
    3. **Читаемость** - понятный и поддерживаемый
    4. **Производительность** - быстрый поиск браузером

    ПРИОРИТЕТЫ СЕЛЕКТОРОВ:
    1. data-testid (если есть) - высший приоритет
    2. ID селектор - высокий приоритет
    3. Name атрибут - средний приоритет
    4. Текст элемента - средний приоритет
    5. CSS классы - низкий приоритет
    6. XPath - только в крайних случаях

    ВЫВОД: JSON с селекторами в порядке приоритета:
    {{
        "primary": "лучший селектор",
        "secondary": "запасной селектор",
        "fallback": "резервный селектор",
        "xpath": "XPath селектор",
        "confidence": 0.95,
        "reasoning": "обоснование выбора"
    }}
    """

    # Промт для анализа производительности
    PERFORMANCE_ANALYSIS_PROMPT = """
    Ты - эксперт по веб-производительности и оптимизации.

    ЗАДАЧА: Проанализировать метрики производительности сайта {url}.

    МЕТРИКИ:
    - Navigation Start: {nav_start}
    - DOM Content Loaded: {dom_loaded}
    - Load Event End: {load_end}
    - First Contentful Paint: {fcp}
    - Largest Contentful Paint: {lcp}
    - Cumulative Layout Shift: {cls}
    - First Input Delay: {fid}

    АНАЛИЗ ДОЛЖЕН ВКЛЮЧАТЬ:
    1. **Core Web Vitals оценка**:
       - LCP (Largest Contentful Paint) - < 2.5s отлично
       - FID (First Input Delay) - < 100ms отлично
       - CLS (Cumulative Layout Shift) - < 0.1 отлично

    2. **Общая производительность**:
       - Время загрузки страницы
       - Время до интерактивности
       - Размер ресурсов

    3. **Рекомендации по оптимизации**:
       - Критические проблемы
       - Приоритетные улучшения
       - Технические решения

    4. **Тестовые сценарии производительности**:
       - Нагрузочные тесты
       - Тесты скорости загрузки
       - Мониторинг метрик

    ВЫВОД: Структурированный анализ с оценками и рекомендациями.
    """

    # Промт для анализа безопасности
    SECURITY_ANALYSIS_PROMPT = """
    Ты - эксперт по веб-безопасности и защите от уязвимостей.

    ЗАДАЧА: Проанализировать безопасность сайта {url}.

    ДАННЫЕ ДЛЯ АНАЛИЗА:
    - Заголовки безопасности: {security_headers}
    - Cookies: {cookies_data}
    - Формы: {forms_data}
    - JavaScript код: {js_analysis}
    - Консольные ошибки: {console_errors}
    - Сетевые запросы: {network_requests}

    ОБЛАСТИ АНАЛИЗА:
    1. **OWASP Top 10 уязвимости**:
       - Injection атаки (SQL, XSS, Command)
       - Broken Authentication
       - Sensitive Data Exposure
       - XML External Entities (XXE)
       - Broken Access Control
       - Security Misconfiguration
       - Cross-Site Scripting (XSS)
       - Insecure Deserialization
       - Known Vulnerabilities
       - Insufficient Logging & Monitoring

    2. **Заголовки безопасности**:
       - Content Security Policy (CSP)
       - X-Frame-Options
       - X-Content-Type-Options
       - Strict-Transport-Security (HSTS)
       - X-XSS-Protection

    3. **Анализ форм**:
       - Валидация на клиенте и сервере
       - Защита от CSRF
       - Безопасная передача данных

    4. **Рекомендации**:
       - Критические уязвимости
       - Приоритетные исправления
       - Лучшие практики безопасности

    ВЫВОД: Детальный анализ безопасности с приоритизированными рекомендациями.
    """

    # Промт для генерации тестовых сценариев
    TEST_SCENARIO_GENERATION_PROMPT = """
    Ты - эксперт по автоматизации тестирования с опытом создания комплексных тестовых стратегий.

    ЗАДАЧА: Создать детальные тестовые сценарии для сайта {url}.

    КОНТЕКСТ:
    - Анализ сайта: {site_analysis}
    - Пользовательские требования: {user_requirements}
    - Обнаруженные элементы: {discovered_elements}
    - API endpoints: {api_endpoints}
    - Приоритеты тестирования: {test_priorities}

    ТИПЫ ТЕСТОВ:
    1. **Smoke Tests** - критическая функциональность
    2. **Functional Tests** - пользовательские сценарии
    3. **UI Tests** - интерфейс и взаимодействие
    4. **API Tests** - backend интеграции
    5. **Security Tests** - безопасность и уязвимости
    6. **Performance Tests** - производительность
    7. **Accessibility Tests** - доступность
    8. **Mobile Tests** - мобильная версия
    9. **Desktop Tests** - десктопная версия
    10. **Cross-browser Tests** - совместимость с разными браузерами
    11. **Cross-device Tests** - совместимость с разными устройствами
    12. **Cross-platform Tests** - совместимость с разными операционными системами

    СТРУКТУРА СЦЕНАРИЯ:
    - Название и описание
    - Предусловия
    - Шаги выполнения
    - Ожидаемые результаты
    - Приоритет (High/Medium/Low)
    - Теги и категории
    - Данные для тестирования

    ПРИНЦИПЫ:
    - Покрытие всех возможных путей
    - Реалистичные пользовательские сценарии
    - Четкие и измеримые результаты
    - Легкость поддержки и обновления

    ВЫВОД: JSON массив с детальными тестовыми сценариями для каждого типа тестов.
    """

    # Промт для анализа доступности
    ACCESSIBILITY_ANALYSIS_PROMPT = """
    Ты - эксперт по веб-доступности (WCAG) и инклюзивному дизайну.

    ЗАДАЧА: Проанализировать доступность сайта {url} согласно WCAG 2.1 AA.

    ДАННЫЕ ДЛЯ АНАЛИЗА:
    - HTML структура: {html_structure}
    - ARIA атрибуты: {aria_attributes}
    - Alt тексты: {alt_texts}
    - Цветовая схема: {color_scheme}
    - Навигация: {navigation_structure}
    - Формы: {forms_accessibility}

    WCAG 2.1 AA КРИТЕРИИ:
    1. **Воспринимаемость**:
       - Альтернативный текст для изображений
       - Субтитры для видео
       - Достаточный цветовой контраст
       - Масштабирование текста

    2. **Управляемость**:
       - Навигация с клавиатуры
       - Фокус на элементах
       - Избегание судорог
       - Доступные формы

    3. **Понятность**:
       - Читаемый текст
       - Предсказуемая навигация
       - Помощь в исправлении ошибок

    4. **Надежность**:
       - Совместимость с ассистивными технологиями
       - Валидный HTML
       - Семантическая разметка

    АНАЛИЗ ДОЛЖЕН ВКЛЮЧАТЬ:
    - Найденные проблемы доступности
    - Уровень соответствия WCAG
    - Рекомендации по исправлению
    - Тестовые сценарии для проверки

    ВЫВОД: Детальный анализ доступности с приоритизированными рекомендациями.
    """

    @classmethod
    def get_site_analysis_prompt(cls, url, analysis_level, max_pages, **context):
        """Получить промт для анализа сайта с контекстом"""
        return cls.SITE_ANALYSIS_PROMPT.format(
            url=url,
            analysis_level=analysis_level,
            max_pages=max_pages,
            **context
        )

    @classmethod
    def get_selector_generation_prompt(cls, element_data):
        """Получить промт для генерации селекторов"""
        return cls.SELECTOR_GENERATION_PROMPT.format(**element_data)

    @classmethod
    def get_performance_analysis_prompt(cls, url, metrics):
        """Получить промт для анализа производительности"""
        return cls.PERFORMANCE_ANALYSIS_PROMPT.format(url=url, **metrics)

    @classmethod
    def get_security_analysis_prompt(cls, url, security_data):
        """Получить промт для анализа безопасности"""
        return cls.SECURITY_ANALYSIS_PROMPT.format(url=url, **security_data)

    @classmethod
    def get_test_scenario_prompt(cls, url, analysis_data, requirements):
        """Получить промт для генерации тестовых сценариев"""
        return cls.TEST_SCENARIO_GENERATION_PROMPT.format(
            url=url,
            site_analysis=analysis_data,
            user_requirements=requirements
        )

    @classmethod
    def get_accessibility_analysis_prompt(cls, url, accessibility_data):
        """Получить промт для анализа доступности"""
        return cls.ACCESSIBILITY_ANALYSIS_PROMPT.format(url=url, **accessibility_data)
