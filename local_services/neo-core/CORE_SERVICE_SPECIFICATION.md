# NEO Core Service - Спецификация Работы

## Обзор

Core сервис является центральным компонентом системы NEO, который получает данные от парсера, анализирует их с помощью AI, и создает комплексные планы тестирования для генератора.

## Входные Данные

### 1. Данные от Парсера
- **Расположение**: `data/parsing_results/latest_adapted_data_{url}.json`
- **Содержимое**:
  ```json
  {
    "data": {
      "forms": [...],           // Все формы сайта с валидацией
      "buttons": [...],         // Все кнопки и интерактивные элементы
      "links": [...],           // Навигационные ссылки
      "inputs": [...],          // Поля ввода
      "navigation": [...],      // Структура навигации
      "content_areas": [...],   // Области контента
      "api_endpoints": [...]    // API эндпоинты
    },
    "intelligence": {
      "site_structure": {...},      // Структура сайта
      "security_assessment": {...}, // Анализ безопасности
      "performance_analysis": {...}, // Анализ производительности
      "business_logic_insights": {...} // Бизнес-логика
    },
    "recommendations": {...},
    "metadata": {...}
  }
  ```

### 2. Документация от Пользователя
- **Расположение**: `docs/` или пользовательские пути
- **Типы**: API документация, пользовательские сценарии, требования

### 3. Тестовые Данные от Пользователя
- **Расположение**: `test_data/` или пользовательские пути
- **Содержимое**: Учетные данные, тестовые данные, конфигурации

## Процесс Анализа

### Этап 1: Извлечение и Анализ Данных
```python
def analyze_comprehensive_data(self, parser_data, user_docs, test_data):
    """
    1. Загружает данные от парсера
    2. Анализирует документацию пользователя
    3. Обрабатывает тестовые данные
    4. Создает единую модель сайта
    """
```

### Этап 2: Построение Структуры Сайта
```python
def build_site_structure(self, parsed_elements):
    """
    1. Создает карту всех страниц
    2. Определяет пользовательские потоки
    3. Выявляет критические пути
    4. Анализирует зависимости между элементами
    """
```

### Этап 3: Создание Уникальных Локаторов
```python
def generate_unique_locators(self, elements):
    """
    1. Анализирует каждый элемент
    2. Создает уникальные именованные локаторы
    3. Определяет приоритеты локаторов
    4. Создает резервные стратегии поиска
    """
```

### Этап 4: Генерация Пользовательских Сценариев
```python
def generate_user_scenarios(self, site_structure, business_logic):
    """
    1. Определяет основные пользовательские пути
    2. Создает сценарии для каждой роли пользователя
    3. Выявляет edge cases и граничные условия
    4. Определяет точки валидации
    """
```

## Выходные Данные для Генератора

### 1. Структура Сайта
```json
{
  "site_structure": {
    "pages": [
      {
        "url": "https://example.com/login",
        "title": "Login Page",
        "elements": [...],
        "user_flows": [...],
        "criticality": "high"
      }
    ],
    "user_flows": [
      {
        "name": "User Authentication",
        "steps": [...],
        "validation_points": [...],
        "test_priority": "critical"
      }
    ]
  }
}
```

### 2. Уникальные Локаторы
```json
{
  "locators": {
    "login_form": {
      "primary": "#login-form",
      "backup": "//form[@id='login-form']",
      "description": "Main login form container",
      "page": "login"
    },
    "login_button": {
      "primary": "#login-btn",
      "backup": "//button[contains(@class, 'login-btn')]",
      "description": "Submit login credentials",
      "page": "login"
    }
  }
}
```

### 3. Пользовательские Сценарии
```json
{
  "user_scenarios": {
    "e2e_scenarios": [
      {
        "name": "Complete User Registration Flow",
        "description": "New user registration with email verification",
        "steps": [...],
        "expected_results": [...],
        "test_data": {...}
      }
    ],
    "api_scenarios": [
      {
        "name": "User Authentication API",
        "endpoint": "/api/auth/login",
        "test_cases": [...],
        "validation_rules": [...]
      }
    ]
  }
}
```

### 4. Сценарии Тестирования по Типам

#### E2E Тестирование
```json
{
  "e2e_test_scenarios": [
    {
      "name": "User Journey - Product Purchase",
      "priority": "high",
      "user_role": "customer",
      "steps": [
        "Navigate to product page",
        "Add product to cart",
        "Proceed to checkout",
        "Complete payment"
      ],
      "validation_points": [
        "Product added to cart successfully",
        "Payment processed correctly",
        "Order confirmation displayed"
      ]
    }
  ]
}
```

#### Unit Тестирование
```json
{
  "unit_test_scenarios": [
    {
      "component": "Login Form Validation",
      "functions": [
        {
          "name": "validateEmail",
          "test_cases": [
            "Valid email format",
            "Invalid email format",
            "Empty email field"
          ]
        }
      ]
    }
  ]
}
```

#### Интеграционное Тестирование
```json
{
  "integration_test_scenarios": [
    {
      "name": "User Authentication Integration",
      "components": ["Frontend", "Auth API", "Database"],
      "test_cases": [
        "Login with valid credentials",
        "Login with invalid credentials",
        "Token refresh mechanism"
      ]
    }
  ]
}
```

#### Нагрузочное Тестирование
```json
{
  "load_test_scenarios": [
    {
      "name": "Concurrent User Login",
      "load_profile": {
        "users": 1000,
        "ramp_up": "5 minutes",
        "duration": "10 minutes"
      },
      "endpoints": ["/api/auth/login", "/api/user/profile"],
      "performance_requirements": {
        "response_time": "< 2 seconds",
        "error_rate": "< 1%"
      }
    }
  ]
}
```

#### Тестирование Безопасности
```json
{
  "security_test_scenarios": [
    {
      "name": "Authentication Security Tests",
      "test_types": [
        "SQL Injection on login form",
        "XSS in user input fields",
        "CSRF token validation",
        "Session management security"
      ],
      "vulnerability_checks": [...]
    }
  ]
}
```

## Текущее Состояние vs Требования

### ✅ Что Уже Реализовано
- Базовый анализ данных от парсера
- Создание простых тестовых сценариев
- Интеграция с генератором
- Обработка форм, кнопок, ссылок

### ❌ Что Нужно Доработать
- **Детальное построение структуры сайта**
- **Создание уникальных именованных локаторов**
- **Комплексные пользовательские сценарии**
- **Специализированные сценарии по типам тестирования**
- **Интеграция с пользовательской документацией**
- **Обработка тестовых данных пользователя**

## План Доработки

### Фаза 1: Улучшение Анализа Структуры
1. Расширить анализ элементов сайта
2. Создать карту пользовательских потоков
3. Определить критические пути

### Фаза 2: Система Локаторов
1. Создать генератор уникальных локаторов
2. Реализовать стратегии поиска элементов
3. Добавить валидацию локаторов

### Фаза 3: Сценарии Тестирования
1. E2E сценарии на основе пользовательских потоков
2. Unit тесты для отдельных компонентов
3. Интеграционные тесты для API
4. Нагрузочные тесты для критических путей
5. Тесты безопасности для уязвимых мест

### Фаза 4: Интеграция с Документацией
1. Парсинг пользовательской документации
2. Извлечение требований и бизнес-правил
3. Интеграция с тестовыми данными

## Метрики Успеха

- **Покрытие элементов**: 95% всех интерактивных элементов
- **Уникальность локаторов**: 100% уникальных именованных локаторов
- **Полнота сценариев**: Покрытие всех критических пользовательских путей
- **Качество тестов**: Валидные, исполняемые тестовые сценарии
- **Интеграция**: Бесшовная передача данных в генератор
