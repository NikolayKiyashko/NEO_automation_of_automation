# NEO Framework - Prompt and Documentation System

## 🧠 **СИСТЕМА АВТОМАТИЧЕСКИХ ПРОМПТОВ И ДОКУМЕНТАЦИИ**

Комплексная система для автоматического использования специализированных промптов и интеграции документации в NEO Framework.

---

## 📋 **ОБЗОР СИСТЕМЫ**

### **1. Компоненты системы:**
- **Prompt Integration System** - Автоматический выбор и применение промптов
- **Documentation Integration System** - Интеграция документации библиотек
- **Service-Specific Prompts** - Специализированные промпты для каждого сервиса
- **Context7 Integration** - Реальная документация из Context7

### **2. Покрытие сервисов:**
- ✅ **NEO-CORE**: AI анализ и стратегии (уже реализовано)
- ✅ **NEO-PARSER**: Парсинг и stealth стратегии (новое)
- ✅ **NEO-GENERATOR**: Генерация тестов и код-качество (новое)
- 🔄 **NEO-RUNNER**: Анализ выполнения (планируется)
- 🔄 **NEO-CI**: CI/CD оптимизация (планируется)

---

## 🚀 **БЫСТРЫЙ СТАРТ**

### **Автоматическое использование промптов:**

```python
# В любом сервисе NEO
from prompt_integration_system import with_prompts, ServiceType

@with_prompts(ServiceType.PARSER)
def parse_elements(data: dict, framework: str = None, ai_prompt: str = None):
    """AI prompt будет автоматически предоставлен"""
    if ai_prompt:
        # Используй AI для улучшенного парсинга
        enhanced_result = analyze_with_ai(ai_prompt, data)
    
    # Обычная логика парсинга
    return parse_result

@with_prompts(ServiceType.GENERATOR)
def generate_tests(data: dict, framework: str, ai_prompt: str = None):
    """AI prompt с документацией по framework автоматически добавляется"""
    if ai_prompt:
        # Генерируй тесты с использованием AI и best practices
        generated_code = generate_with_ai(ai_prompt, data, framework)
    
    return generated_code
```

### **Ручное использование промптов:**

```python
from prompt_integration_system import get_parser_prompt, get_generator_prompt

# Для парсера
parser_prompt = get_parser_prompt("element_analysis", {
    "elements": parsed_elements,
    "page_context": "e-commerce checkout",
    "app_type": "SPA"
})

# Для генератора
generator_prompt = get_generator_prompt("test_design", {
    "app_data": app_analysis,
    "user_flows": critical_flows,
    "requirements": business_requirements
}, framework="playwright")
```

---

## 📖 **ИНТЕГРАЦИЯ ДОКУМЕНТАЦИИ**

### **Автоматическое получение документации:**

```python
from documentation_integration_system import get_selenium_docs, enhance_prompt_with_docs

# Получить документацию
selenium_docs = await get_selenium_docs("best practices")
playwright_docs = await get_playwright_docs("locators")

# Улучшить промпт документацией
enhanced_prompt = enhance_prompt_with_docs(
    base_prompt="Generate Selenium tests",
    libraries=["selenium", "pytest"]
)
```

### **Context7 интеграция:**

```python
from documentation_integration_system import doc_system

# Получить актуальную документацию из Context7
docs = await doc_system.get_documentation(
    library="selenium",
    topic="best practices",
    doc_type=DocumentationType.BEST_PRACTICES
)
```

---

## 🔧 **ИНТЕГРАЦИЯ С СЕРВИСАМИ**

### **NEO-PARSER Integration:**

```python
# neo-parser/main.py
from parser_prompts import ParserPrompts, get_element_analysis_prompt
from prompt_integration_system import with_prompts, ServiceType

class WebParser:
    @with_prompts(ServiceType.PARSER)
    def analyze_elements(self, elements_data: dict, ai_prompt: str = None):
        if ai_prompt:
            # Используй AI для анализа элементов
            analysis = self.ai_client.analyze(ai_prompt)
            return self._apply_ai_recommendations(analysis, elements_data)
        
        return self._basic_element_analysis(elements_data)
    
    @with_prompts(ServiceType.PARSER)
    def optimize_stealth_strategy(self, website_data: dict, ai_prompt: str = None):
        if ai_prompt:
            # AI-оптимизированная stealth стратегия
            strategy = self.ai_client.analyze(ai_prompt)
            return self._apply_stealth_recommendations(strategy)
        
        return self._default_stealth_config()
```

### **NEO-GENERATOR Integration:**

```python
# neo-generator/main.py
from generator_prompts import GeneratorPrompts, get_test_design_prompt
from prompt_integration_system import with_prompts, ServiceType

class TestGenerator:
    @with_prompts(ServiceType.GENERATOR)
    def generate_test_suite(self, project_data: dict, framework: str, ai_prompt: str = None):
        if ai_prompt:
            # AI-генерация с best practices
            test_design = self.ai_client.analyze(ai_prompt)
            return self._generate_from_ai_design(test_design, framework)
        
        return self._basic_test_generation(project_data, framework)
    
    @with_prompts(ServiceType.GENERATOR)
    def optimize_page_objects(self, page_analysis: dict, framework: str, ai_prompt: str = None):
        if ai_prompt:
            # AI-оптимизированные Page Objects
            optimization = self.ai_client.analyze(ai_prompt)
            return self._apply_page_object_recommendations(optimization)
        
        return self._basic_page_objects(page_analysis)
```

---

## 📚 **СПЕЦИАЛИЗИРОВАННЫЕ ПРОМПТЫ**

### **NEO-PARSER Prompts:**
- `ELEMENT_ANALYSIS` - Анализ элементов и стратегии локаторов
- `STEALTH_STRATEGY` - Оптимизация stealth парсинга
- `PAGE_STRUCTURE_ANALYSIS` - Анализ структуры страницы
- `CONTENT_EXTRACTION` - Стратегии извлечения контента
- `ERROR_HANDLING` - Обработка ошибок и восстановление
- `PERFORMANCE_OPTIMIZATION` - Оптимизация производительности

### **NEO-GENERATOR Prompts:**
- `TEST_CASE_DESIGN` - Дизайн тест-кейсов
- `FRAMEWORK_CODE_GENERATION` - Генерация кода для фреймворков
- `PAGE_OBJECT_DESIGN` - Дизайн Page Object Model
- `TEST_DATA_STRATEGY` - Стратегии тестовых данных
- `CODE_QUALITY_REVIEW` - Ревью качества кода
- `API_TEST_GENERATION` - Генерация API тестов
- `MOBILE_TEST_GENERATION` - Генерация мобильных тестов

### **NEO-CORE Prompts (существующие):**
- `WEB_APP_ANALYSIS` - Анализ веб-приложений
- `TEST_STRATEGY` - Стратегии тестирования
- `SECURITY_ANALYSIS` - Анализ безопасности
- `FRAMEWORK_RECOMMENDATION` - Рекомендации фреймворков

---

## 🎯 **АВТОМАТИЧЕСКОЕ ПРИМЕНЕНИЕ**

### **Система автоматически:**

1. **Определяет контекст** на основе сервиса и операции
2. **Выбирает подходящий промпт** из специализированной коллекции
3. **Добавляет документацию** для используемых библиотек
4. **Форматирует промпт** с предоставленными данными
5. **Кэширует результаты** для повышения производительности

### **Пример автоматической работы:**

```python
# Когда вызывается метод с декоратором @with_prompts
@with_prompts(ServiceType.GENERATOR)
def generate_playwright_tests(data, framework="playwright"):
    # Система автоматически:
    # 1. Определяет: service=GENERATOR, operation=generate_playwright_tests
    # 2. Выбирает: FRAMEWORK_CODE_GENERATION промпт
    # 3. Добавляет: Playwright документацию и best practices
    # 4. Форматирует: промпт с data и framework
    # 5. Передает: ai_prompt в функцию
    pass
```

---

## 📊 **КАЧЕСТВЕННЫЕ ПОКАЗАТЕЛИ**

### **Система контролирует качество:**

```python
# Автоматическая валидация промптов
quality_check = ParserRules.validate_locator_strategy(strategy)
# Результат: {"score": 0.9, "grade": "excellent", "recommendations": [...]}

# Оценка stealth требований
stealth_assessment = ParserRules.assess_stealth_requirements(website_data)
# Результат: {"risk_level": "high", "recommended_methods": [...]}

# Валидация качества сгенерированного кода
code_quality = GeneratorRules.validate_test_quality(test_code, "playwright")
# Результат: {"quality_score": 0.8, "grade": "good", "issues": [...]}
```

---

## 🔮 **ПЛАНЫ РАЗВИТИЯ**

### **Следующие этапы:**

1. **NEO-RUNNER Prompts** - Анализ выполнения и оптимизация
2. **NEO-CI Prompts** - CI/CD стратегии и pipeline оптимизация
3. **Context7 Real Integration** - Реальная интеграция с Context7 API
4. **Machine Learning Enhancement** - Обучение на результатах для улучшения промптов
5. **Custom Prompts** - Пользовательские промпты для специфичных задач

### **Расширенные возможности:**
- **Adaptive Prompts** - Промпты, адаптирующиеся под результаты
- **Multi-language Support** - Поддержка различных языков программирования
- **Performance Analytics** - Аналитика эффективности промптов
- **A/B Testing** - Тестирование различных промпт-стратегий

---

## ⚡ **ПРЕИМУЩЕСТВА СИСТЕМЫ**

### **🎯 Для разработчиков:**
- **Автоматическое применение** - Не нужно помнить все промпты
- **Контекстная документация** - Актуальная информация по библиотекам
- **Качественные рекомендации** - AI с best practices
- **Единообразность** - Стандартизированный подход

### **🚀 Для проекта:**
- **Повышение качества** - Лучшие промпты = лучшие результаты
- **Ускорение разработки** - Автоматизация рутинных задач
- **Масштабируемость** - Легко добавлять новые промпты и документацию
- **Поддерживаемость** - Централизованная система управления

### **🔧 Для AI:**
- **Специализация** - Разные промпты для разных задач
- **Контекст** - Полная информация для принятия решений
- **Актуальность** - Свежая документация из Context7
- **Эффективность** - Оптимизированные промпты для конкретных задач

---

## 🛠️ **НАСТРОЙКА И КОНФИГУРАЦИЯ**

### **Переменные окружения:**
```bash
# Context7 API (если доступно)
CONTEXT7_API_KEY=your_api_key
CONTEXT7_BASE_URL=https://api.context7.ai

# AI Provider
OPENAI_API_KEY=your_openai_key

# Кэширование
PROMPT_CACHE_DURATION=3600
DOC_CACHE_DURATION=86400
```

### **Конфигурация в коде:**
```python
# Настройка системы промптов
prompt_system.configure({
    "default_temperature": 0.1,
    "max_tokens": 2000,
    "cache_enabled": True,
    "fallback_enabled": True
})

# Настройка документации
doc_system.configure({
    "context7_enabled": True,
    "fallback_docs_enabled": True,
    "cache_duration": 3600
})
```

---

**Система промптов и документации NEO Framework обеспечивает автоматическое улучшение качества AI-ассистирования на всех уровнях разработки и тестирования!** 🎉
