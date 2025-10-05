---
version: "1.2.0"
last_updated: "2024-01-15"
commit_hash: "8b7667c"
last_reviewed: "2024-01-15"
reviewer: "developer"
status: "current"
changelog:
  - version: "1.2.0"
    date: "2024-01-15"
    commit: "8b7667c"
    changes: ["Added linter integration", "Updated feature management", "Enhanced documentation versioning"]
  - version: "1.1.0"
    date: "2024-01-10"
    commit: "abc1234"
    changes: ["Added requirements evolution workflow", "Enhanced AI analyzer"]
  - version: "1.0.0"
    date: "2024-01-01"
    commit: "def5678"
    changes: ["Initial workflow documentation"]
---

# NEO Framework - Полный Workflow от А до Я

## 🎯 **Обзор системы**

NEO Framework - это универсальная платформа для автоматизации тестирования с AI-анализом, которая создает enterprise-grade тестовые фреймворки из веб-приложений.

## 🏗️ **Архитектура системы**

```
┌─────────────────────────────────────────────────────────────────┐
│                        NEO Framework                            │
│                    (Universal Testing Platform)                 │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Core Services Layer                          │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │ NEO-Core    │  │ NEO-Parser  │  │ NEO-Generator│              │
│  │ (AI Analysis)│  │ (Data Extract)│ │ (Test Gen)  │              │
│  │ Port: 8000  │  │ Port: 8001  │  │ Port: 8002  │              │
│  │ (Local)     │  │ (Docker)    │  │ (Local)     │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Execution Layer                              │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │ Selenium Hub│  │ Allure      │  │ Redis       │              │
│  │ (Test Exec) │  │ (Reports)   │  │ (Cache)     │              │
│  │ Port: 4444  │  │ Port: 5050  │  │ Port: 6379  │              │
│  │ (Docker)    │  │ (Docker)    │  │ (Docker)    │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Output Layer                                 │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │ white_rabbit│  │ test_results│  │ performance │              │
│  │ (Framework) │  │ (Reports)   │  │ _metrics.db │              │
│  │ (Generated) │  │ (Allure)    │  │ (Metrics)   │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
└─────────────────────────────────────────────────────────────────┘
```

## 🚀 **Полный Workflow - Пошаговое руководство**

### **ШАГ 1: Подготовка системы**

#### **1.1 Установка зависимостей**
```bash
# Клонирование репозитория
git clone https://github.com/your-org/neo-framework.git
cd neo-framework

# Создание виртуального окружения
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Установка зависимостей
pip install -r local_requirements.txt
```

#### **1.2 Запуск инфраструктуры**
```bash
# Запуск Docker сервисов
docker-compose up -d

# Ожидание запуска сервисов (30 секунд)
sleep 30

# Проверка здоровья сервисов
python scripts/system/quick_health_check.py
```

#### **1.3 Запуск локальных сервисов**
```bash
# Вариант 1: Запуск полной системы
python scripts/system/start_neo_system.py

# Вариант 2: Только локальные сервисы
python scripts/system/start_local.py
```

### **ШАГ 2: Сбор входных данных**

#### **2.1 Обязательные данные**
```bash
# URL целевого сайта
URL: "https://example.com"
```

#### **2.2 Опциональные данные**
```bash
# Учетные данные для тестирования
Test Credentials: {
  "username": "test@example.com",
  "password": "testpassword123",
  "login_url": "https://example.com/login"
}

# Документация
Analytical Documentation: "/path/to/analysis.pdf"
Technical Documentation: "/path/to/technical.pdf"
Test Documentation: "/path/to/tests.xlsx"

# Дизайн и данные
Design Tool URL: "https://figma.com/file/abc123"
Test Data: "/path/to/test_data.json"
```

### **ШАГ 3: Анализ веб-сайта (NEO-Parser)**

#### **3.1 Stealth Crawling**
```python
# NEO-Parser выполняет:
# - Stealth crawling с обходом bot detection
# - Извлечение всех интерактивных элементов
# - Анализ структуры страниц
# - Измерение метрик производительности
# - Создание скриншотов ключевых страниц

POST /parse-stealth
{
  "url": "https://example.com",
  "credentials": {...},
  "stealth_mode": true,
  "deep_analysis": true
}
```

#### **3.2 Извлечение данных**
```python
# Результат анализа:
{
  "crawl_results": {
    "pages_analyzed": 25,
    "elements_found": 150,
    "forms_detected": 8,
    "navigation_flows": [...],
    "performance_metrics": {...}
  },
  "parse_results": {
    "interactive_elements": [...],
    "form_fields": [...],
    "button_actions": [...],
    "api_endpoints": [...]
  }
}
```

### **ШАГ 4: AI-анализ (NEO-Core)**

#### **4.1 Комплексный анализ**
```python
# NEO-Core выполняет:
# - Анализ структуры сайта
# - Создание пользовательских сценариев
# - Генерацию уникальных локаторов
# - Планирование тестовой стратегии
# - Интеграцию с документацией пользователя

POST /comprehensive-analysis
{
  "website_data": {...},
  "user_documentation": {...},
  "test_requirements": {...}
}
```

#### **4.2 Генерация тестовой стратегии**
```python
# Результат анализа:
{
  "site_structure": {
    "pages": [...],
    "user_flows": [...],
    "critical_paths": [...]
  },
  "test_strategy": {
    "e2e_scenarios": [...],
    "api_tests": [...],
    "unit_tests": [...],
    "load_tests": [...],
    "security_tests": [...]
  },
  "locators": {
    "unique_selectors": [...],
    "named_locators": [...]
  }
}
```

### **ШАГ 5: Генерация фреймворка (NEO-Generator)**

#### **5.1 Создание структуры проекта**
```python
# NEO-Generator создает:
# - Полную структуру проекта в white_rabbit/
# - Page Object Model
# - Test suites и scenarios
# - Utilities и helpers
# - CI/CD конфигурации

POST /generate-enterprise-framework
{
  "analysis_data": {...},
  "framework_type": "python_selenium",
  "target_directory": "white_rabbit/project_name"
}
```

#### **5.2 Генерация компонентов**
```python
# Структура генерируемого проекта:
white_rabbit/project_name/
├── src/                          # Source code
│   ├── pages/                    # Page Objects
│   ├── tests/                    # Test suites
│   │   ├── e2e/                  # E2E tests
│   │   ├── api/                  # API tests
│   │   ├── unit/                 # Unit tests
│   │   ├── load/                 # Load tests
│   │   └── security/             # Security tests
│   ├── utils/                    # Utilities
│   │   ├── test_orchestrator.py  # Test execution
│   │   ├── browser_logger.py     # Browser logging
│   │   ├── screenshot_manager.py # Screenshot management
│   │   └── allure_integration.py # Allure integration
│   └── config/                   # Configuration
├── docker/                       # Docker files
├── reports/                      # Test reports
│   ├── allure/                   # Allure reports
│   ├── screenshots/              # Screenshots
│   └── logs/                     # Logs
└── scripts/                      # Helper scripts
```

### **ШАГ 6: Обработка изменений требований (НОВОЕ)**

#### **6.1 Requirements Evolution Workflow**
```python
# Полный воркфлоу обработки изменений требований:
# - Анализ новых требований против предыдущей версии
# - Определение необходимости парсера
# - Парсинг приложения (если нужен)
# - Сравнение данных с предыдущей версией
# - Генерация недостающих тестов
# - Backup существующего фреймворка
# - Обогащение фреймворка новыми тестами

POST /requirements-evolution-workflow
{
  "new_requirements": {
    "design_docs": {
      "ui_components": [
        {
          "name": "express_checkout_button",
          "selector": "#express-checkout-btn",
          "properties": ["blue", "large", "animated"]
        }
      ]
    },
    "analytical_docs": {
      "business_rules": [
        "Express checkout available for verified users",
        "Auto-fill shipping information from profile"
      ]
    }
  },
  "change_description": "Added express checkout functionality",
  "target_url": "https://example.com",
  "white_rabbit_path": "white_rabbit",
  "backup_enabled": true
}
```

#### **6.2 Миграция существующих фреймворков**
```python
# Анализ и миграция существующих фреймворков:
# - Извлечение всех данных (тесты, локаторы, конфигурации)
# - Конвертация в NEO формат
# - Интеграция с AI-генерированными тестами
# - Обогащение существующих тестов

POST /comprehensive-analysis
{
  "parser_data": {...},
  "user_documentation": {...},
  "existing_framework_path": "/path/to/existing/framework"
}
```

### **ШАГ 7: Выполнение тестов**

#### **7.1 Запуск тестового оркестратора**
```python
# TestOrchestrator выполняет:
# - Последовательное выполнение по типам
# - Параллельное выполнение внутри типа
# - Сбор результатов
# - Отправку в Allure

# Последовательность выполнения:
# Unit Tests → Integration Tests → Load Tests → Security Tests → E2E Tests
```

#### **6.2 Выполнение в контейнере**
```bash
# Сборка и запуск тестов
cd white_rabbit/project_name
docker-compose up --build

# Или прямое выполнение
python src/utils/test_orchestrator.py
```

#### **6.3 Мониторинг выполнения**
```python
# Во время выполнения:
# - Логирование в консоль
# - Сбор метрик производительности
# - Создание скриншотов при ошибках
# - Перехват ответов API
# - Отправка результатов в Allure
```

### **ШАГ 7: Анализ результатов**

#### **7.1 Allure отчеты**
```bash
# Доступ к отчетам
http://localhost:5050

# Структура отчетов:
# - Общий отчет по всем тестам
# - Разбивка по типам тестов
# - Детализация по каждому тесту
# - Скриншоты и логи
# - Метрики производительности
```

#### **7.2 Анализ результатов**
```python
# Результаты включают:
{
  "execution_summary": {
    "total_tests": 150,
    "passed": 142,
    "failed": 8,
    "duration": "25m 30s"
  },
  "test_breakdown": {
    "unit_tests": {"passed": 45, "failed": 0},
    "integration_tests": {"passed": 32, "failed": 2},
    "load_tests": {"passed": 8, "failed": 1},
    "security_tests": {"passed": 12, "failed": 0},
    "e2e_tests": {"passed": 45, "failed": 5}
  },
  "performance_metrics": {...},
  "allure_report_url": "http://localhost:5050/..."
}
```

## 🔄 **Детальный процесс выполнения**

### **Фаза 1: Инициализация**
1. **Проверка системы** - health checks всех сервисов
2. **Валидация входных данных** - проверка URL, файлов, учетных данных
3. **Подготовка окружения** - создание временных директорий

### **Фаза 2: Анализ**
1. **Stealth Crawling** - обход защиты, извлечение элементов
2. **AI Analysis** - анализ структуры, создание сценариев
3. **Data Integration** - объединение данных сайта и документации

### **Фаза 3: Генерация**
1. **Template Selection** - выбор подходящих шаблонов
2. **Code Generation** - создание кода с помощью Jinja2
3. **Configuration Setup** - настройка CI/CD, Docker, Allure

### **Фаза 4: Выполнение**
1. **Test Orchestration** - последовательное выполнение по типам
2. **Parallel Execution** - параллельное выполнение внутри типа
3. **Result Collection** - сбор результатов, скриншотов, логов

### **Фаза 5: Отчетность**
1. **Report Generation** - создание Allure отчетов
2. **Data Analysis** - анализ метрик и производительности
3. **Delivery** - предоставление результатов пользователю

## 🎯 **Ключевые особенности**

### **Stealth Technology**
- Обход Cloudflare и других защит
- Имитация человеческого поведения
- Динамические User-Agent и заголовки
- Прокси-поддержка

### **AI-Powered Analysis**
- Интеллектуальный анализ структуры сайта
- Автоматическое создание тестовых сценариев
- Генерация уникальных локаторов
- Интеграция пользовательской документации

### **Enterprise-Grade Output**
- Готовые к продакшену фреймворки
- Полная CI/CD интеграция
- Docker containerization
- Comprehensive documentation

### **Multi-Framework Support**
- Python + Selenium
- JavaScript + Playwright
- Расширяемая архитектура

## 🚨 **Обработка ошибок**

### **На уровне сервисов**
- Автоматические retry с exponential backoff
- Fallback стратегии
- Graceful degradation
- Comprehensive logging

### **На уровне тестов**
- Screenshot on failure
- Browser console logging
- API response interception
- Performance monitoring

### **На уровне системы**
- Health monitoring
- Resource management
- Error recovery
- Status reporting

## 📈 **Метрики и мониторинг**

### **Performance Metrics**
- Время выполнения тестов
- Скорость загрузки страниц
- Использование ресурсов
- Метрики браузера

### **Test Metrics**
- Покрытие тестами
- Успешность выполнения
- Время выполнения по типам
- Тренды качества

### **System Metrics**
- Использование CPU/Memory
- Сетевая активность
- Docker container metrics
- Service health status

## 🎉 **Результат работы**

После завершения workflow пользователь получает:

1. **Готовый тестовый фреймворк** в папке `white_rabbit/project_name/`
2. **Comprehensive Allure отчеты** с детализацией по типам тестов
3. **Performance metrics** и анализ производительности
4. **Screenshots и logs** для отладки
5. **CI/CD конфигурации** для автоматизации
6. **Полную документацию** проекта

Фреймворк готов к использованию в продакшене и может быть интегрирован в существующие CI/CD пайплайны.
