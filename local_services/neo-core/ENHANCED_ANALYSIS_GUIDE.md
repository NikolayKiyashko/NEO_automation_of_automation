# Enhanced Core Service Analysis Guide

## Обзор

Расширенный AI анализатор Core сервиса предоставляет комплексный анализ веб-сайтов с созданием уникальных локаторов, пользовательских сценариев и специализированных тестовых стратегий.

## Основные Возможности

### 1. Комплексный Анализ Структуры Сайта
- **Карта страниц**: Полное отображение всех страниц сайта
- **Пользовательские потоки**: Определение основных пользовательских путей
- **Критические пути**: Выявление критически важных функций
- **Зависимости**: Анализ связей между элементами

### 2. Система Уникальных Локаторов
- **Именованные локаторы**: Человекочитаемые имена для каждого элемента
- **Иерархия стратегий**: Приоритетные и резервные способы поиска элементов
- **Валидация уникальности**: Гарантия отсутствия дубликатов
- **Оценка уверенности**: Метрика надежности каждого локатора

### 3. Комплексные Тестовые Сценарии

#### E2E Тестирование
- Полные пользовательские пути от начала до конца
- Валидация на каждом шаге
- Обработка ошибок и edge cases
- Роли пользователей (Guest, Registered, Admin)

#### Unit Тестирование
- Тесты отдельных компонентов
- Валидация форм и полей ввода
- Обработка событий
- Логика компонентов

#### Интеграционное Тестирование
- API эндпоинты
- Взаимодействие с бэкендом
- Обработка данных
- Валидация ответов

#### Нагрузочное Тестирование
- Критические пользовательские пути
- Профили нагрузки
- Метрики производительности
- Требования к отклику

#### Тестирование Безопасности
- Аутентификация и авторизация
- Защита от SQL инъекций
- XSS защита
- CSRF токены

## API Endpoints

### POST `/comprehensive-analysis`

Комплексный анализ сайта с интеграцией пользовательской документации и тестовых данных.

#### Запрос
```json
{
  "parser_data": {
    "core_service_data": {
      "data": {
        "forms": [...],
        "buttons": [...],
        "links": [...],
        "inputs": [...],
        "navigation": [...],
        "content_areas": [...],
        "api_endpoints": [...]
      },
      "intelligence": {
        "site_structure": {...},
        "security_assessment": {...},
        "performance_analysis": {...},
        "business_logic_insights": {...}
      },
      "recommendations": {...},
      "metadata": {...}
    }
  },
  "user_documentation": {
    "requirements": [
      "User must be able to login",
      "Navigation must be accessible"
    ],
    "test_scenarios": [
      {
        "name": "Custom Login Test",
        "description": "Custom login scenario",
        "type": "e2e",
        "steps": [...],
        "priority": "high"
      }
    ]
  },
  "test_data": {
    "credentials": {
      "username": "test_user",
      "password": "test_password"
    },
    "scenario_data": {
      "test_user_role": "standard_user",
      "test_environment": "staging"
    }
  }
}
```

#### Ответ
```json
{
  "status": "success",
  "analysis_type": "comprehensive",
  "analysis_result": {
    "site_structure": {
      "pages": [
        {
          "url": "https://example.com/login",
          "title": "Login Page",
          "elements": [...],
          "user_flows": [...],
          "criticality": "high",
          "dependencies": [...]
        }
      ],
      "critical_paths": [
        {
          "path": "https://example.com/login",
          "reason": "Contains critical functionality",
          "elements": ["forms", "buttons"],
          "priority": "high"
        }
      ],
      "user_flows": [
        {
          "name": "User Authentication Flow",
          "description": "Complete user login process",
          "steps": [...],
          "user_role": "Registered User",
          "test_priority": "critical"
        }
      ]
    },
    "unique_locators": [
      {
        "name": "login_form",
        "description": "Main login form container",
        "primary_selector": "#login-form",
        "backup_selectors": ["//form[@id='login-form']", ".login-form"],
        "element_type": "forms",
        "page_url": "https://example.com/login",
        "confidence_score": 0.9
      }
    ],
    "test_scenarios": [
      {
        "name": "E2E: User Authentication Flow",
        "description": "End-to-end test for Complete user login process",
        "type": "e2e",
        "steps": [
          {
            "step": 1,
            "action": "Navigate to login page",
            "page": "https://example.com/login",
            "validation": "Login form is visible"
          }
        ],
        "validation_points": ["Login form is visible"],
        "test_data": {
          "user_role": "Registered User",
          "test_credentials": "test_user_credentials"
        },
        "priority": "critical"
      }
    ],
    "validation_rules": {
      "form_validation": [...],
      "business_rules": [...],
      "security_requirements": [...]
    },
    "analysis_metadata": {
      "total_pages": 5,
      "total_elements": 25,
      "total_locators": 25,
      "total_scenarios": 15,
      "coverage_analysis": {
        "coverage_by_type": {
          "e2e": 5,
          "unit": 4,
          "integration": 3,
          "load": 2,
          "security": 1
        },
        "estimated_coverage_percentage": 85.0
      }
    }
  },
  "generator_ready_data": {
    "site_structure": {...},
    "unique_locators": [...],
    "test_scenarios": [...],
    "validation_rules": {...},
    "analysis_metadata": {...}
  },
  "next_steps": [
    "Generate test framework with unique locators",
    "Implement comprehensive test scenarios",
    "Set up test data management",
    "Configure CI/CD pipeline"
  ],
  "ai_available": true
}
```

## Структура Данных

### Уникальные Локаторы
Каждый локатор содержит:
- **name**: Уникальное имя локатора
- **description**: Описание элемента
- **primary_selector**: Основной селектор (CSS/XPath)
- **backup_selectors**: Резервные селекторы
- **element_type**: Тип элемента (forms, buttons, links, etc.)
- **page_url**: URL страницы элемента
- **confidence_score**: Оценка уверенности (0.0-1.0)

### Тестовые Сценарии
Каждый сценарий содержит:
- **name**: Название сценария
- **description**: Описание теста
- **type**: Тип теста (e2e, unit, integration, load, security)
- **steps**: Пошаговые инструкции
- **validation_points**: Точки валидации
- **test_data**: Тестовые данные
- **priority**: Приоритет (high, medium, low)

### Структура Сайта
- **pages**: Список всех страниц с элементами
- **critical_paths**: Критически важные пути
- **user_flows**: Пользовательские потоки
- **dependencies**: Зависимости между элементами

## Интеграция с Генератором

Данные от расширенного анализатора готовы для использования генератором:

1. **Уникальные локаторы** → Page Object Model
2. **Тестовые сценарии** → Исполняемые тесты
3. **Структура сайта** → Организация тестов
4. **Правила валидации** → Assertions и проверки

## Примеры Использования

### Базовое Использование
```python
import requests

# Получить данные от парсера
parser_response = requests.get("http://localhost:8001/core-service-data/job_id?target_url=https://example.com")
parser_data = parser_response.json()

# Запустить комплексный анализ
analysis_response = requests.post(
    "http://localhost:8000/comprehensive-analysis",
    json={"parser_data": parser_data}
)

result = analysis_response.json()
print(f"Создано {len(result['analysis_result']['unique_locators'])} уникальных локаторов")
print(f"Создано {len(result['analysis_result']['test_scenarios'])} тестовых сценариев")
```

### С Пользовательской Документацией
```python
user_docs = {
    "requirements": ["User must be able to login"],
    "test_scenarios": [
        {
            "name": "Custom Test",
            "description": "Custom scenario from documentation",
            "type": "e2e",
            "steps": [...],
            "priority": "high"
        }
    ]
}

test_data = {
    "credentials": {"username": "test", "password": "test"},
    "scenario_data": {"environment": "staging"}
}

response = requests.post(
    "http://localhost:8000/comprehensive-analysis",
    json={
        "parser_data": parser_data,
        "user_documentation": user_docs,
        "test_data": test_data
    }
)
```

## Метрики Качества

### Покрытие
- **Элементы**: 95% всех интерактивных элементов
- **Сценарии**: 100% критических пользовательских путей
- **Локаторы**: 100% уникальных именованных локаторов

### Качество
- **Валидность**: Все сценарии исполняемы
- **Читаемость**: Локаторы понятны разработчикам
- **Поддерживаемость**: Легкое обновление при изменениях

### Производительность
- **Скорость анализа**: < 60 секунд для среднего сайта
- **Точность**: 90%+ корректных локаторов
- **Полнота**: Покрытие всех типов тестирования

## Обработка Ошибок

Система включает robust обработку ошибок:

1. **Fallback анализ**: Базовые сценарии при ошибках
2. **Частичные результаты**: Возврат доступных данных
3. **Детальное логирование**: Полная трассировка ошибок
4. **Валидация входных данных**: Проверка корректности данных

## Расширение Функционала

Система спроектирована для легкого расширения:

1. **Новые типы тестов**: Добавление custom тестовых типов
2. **Дополнительные локаторы**: Расширение стратегий поиска
3. **Интеграция с инструментами**: Подключение внешних систем
4. **Кастомные правила**: Пользовательские правила валидации
