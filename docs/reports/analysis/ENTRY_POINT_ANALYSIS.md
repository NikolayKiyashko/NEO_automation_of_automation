# Входная точка архитектуры NEO Framework - Анализ

## 🎯 **Главная входная точка:**

### **NEO-Core Service (Port 8000)**
**NEO-Core** является **центральным оркестратором** и **главной входной точкой** в архитектуру NEO Framework.

## 📍 **Расположение и структура:**

### **Основной файл:**
```
local_services/neo-core/main.py
```

### **Ключевые компоненты:**
- **FastAPI приложение** - основной веб-сервис
- **AI Analyzers** - AI анализ и рекомендации
- **Security Middleware** - безопасность и rate limiting
- **Orchestration Logic** - координация между сервисами

## 🔄 **Роль NEO-Core как входной точки:**

### **1. Центральный оркестратор:**
```python
# NEO-Core координирует весь workflow:
# 1. Принимает входные данные от пользователя
# 2. Отправляет запросы в NEO-Parser для анализа сайта
# 3. Получает данные от NEO-Parser
# 4. Выполняет AI-анализ
# 5. Отправляет результаты в NEO-Generator
# 6. Координирует выполнение тестов
```

### **2. Главный API endpoint:**
```python
@app.post("/comprehensive-analysis")
async def comprehensive_analysis(
    parser_data: Dict[str, Any],
    user_documentation: Optional[Dict[str, Any]] = None,
    test_data: Optional[Dict[str, Any]] = None,
):
    """
    Comprehensive site analysis using enhanced AI analyzer
    
    This endpoint performs deep analysis of the site structure, creates unique locators,
    generates comprehensive test scenarios, and integrates user documentation and test data.
    """
```

### **3. Интеграция с другими сервисами:**
```python
# NEO-Core взаимодействует с:
# - NEO-Parser (Port 8001) - для анализа сайта
# - NEO-Generator (Port 8002) - для генерации фреймворка
# - Selenium Hub (Port 4444) - для выполнения тестов
# - Allure (Port 5050) - для отчетов
```

## 🚀 **Workflow через NEO-Core:**

### **Шаг 1: Инициализация**
```bash
# Запуск NEO-Core
python scripts/system/start_local.py
# или
python scripts/system/start_neo_system.py
```

### **Шаг 2: Входные данные**
```python
# Пользователь отправляет данные в NEO-Core
POST http://localhost:8000/comprehensive-analysis
{
    "parser_data": {...},           # Данные от NEO-Parser
    "user_documentation": {...},    # Документация пользователя
    "test_data": {...}              # Тестовые данные
}
```

### **Шаг 3: Обработка в NEO-Core**
```python
# NEO-Core выполняет:
1. Валидацию входных данных
2. Security checks (rate limiting, etc.)
3. AI-анализ с помощью EnhancedAIAnalyzer
4. Создание тестовой стратегии
5. Генерацию уникальных локаторов
6. Подготовку данных для генератора
```

### **Шаг 4: Результат**
```python
# NEO-Core возвращает:
{
    "status": "success",
    "analysis_type": "comprehensive",
    "analysis_result": {...},
    "generator_ready_data": {
        "site_structure": {...},
        "unique_locators": {...},
        "test_scenarios": {...},
        "test_strategy": {...}
    }
}
```

## 🏗️ **Архитектурная роль:**

### **NEO-Core как центральный хаб:**
```
┌─────────────────────────────────────────────────────────────────┐
│                        NEO-Core                                │
│                    (Central Orchestrator)                      │
│                         Port 8000                              │
└─────────────────────────────────────────────────────────────────┘
                                │
                ┌───────────────┼───────────────┐
                │               │               │
                ▼               ▼               ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│   NEO-Parser    │  │ NEO-Generator   │  │   Test Exec     │
│    Port 8001    │  │    Port 8002    │  │   Port 4444     │
│   (Analysis)    │  │  (Generation)   │  │  (Execution)    │
└─────────────────┘  └─────────────────┘  └─────────────────┘
```

### **Основные функции NEO-Core:**
1. **Orchestration** - координация между сервисами
2. **AI Analysis** - интеллектуальный анализ данных
3. **Data Integration** - объединение данных от разных источников
4. **Security** - обеспечение безопасности
5. **Error Handling** - обработка ошибок
6. **Health Monitoring** - мониторинг здоровья сервисов

## 🔧 **Технические детали:**

### **FastAPI приложение:**
```python
app = FastAPI(
    title="NEO Core Service",
    description="AI-powered test generation core service",
    version="0.1.0",
)
```

### **AI Analyzers:**
```python
# Базовый AI Analyzer
ai_analyzer = AIAnalyzer()

# Расширенный AI Analyzer
enhanced_ai_analyzer = EnhancedAIAnalyzer()
```

### **Security Middleware:**
```python
# Rate limiting
# Security headers
# Request validation
# Error handling
```

## 📊 **Взаимодействие с другими сервисами:**

### **NEO-Parser → NEO-Core:**
```python
# NEO-Parser отправляет данные анализа сайта
POST /comprehensive-analysis
{
    "parser_data": {
        "crawl_results": {...},
        "parse_results": {...},
        "core_service_data": {...}
    }
}
```

### **NEO-Core → NEO-Generator:**
```python
# NEO-Core отправляет готовые данные для генерации
{
    "generator_ready_data": {
        "site_structure": {...},
        "unique_locators": {...},
        "test_scenarios": {...},
        "test_strategy": {...}
    }
}
```

## 🎯 **Ключевые особенности входной точки:**

### **1. Единая точка входа:**
- Все запросы проходят через NEO-Core
- Централизованная валидация данных
- Единая система безопасности

### **2. Интеллектуальная обработка:**
- AI-анализ входящих данных
- Интеграция пользовательской документации
- Генерация тестовой стратегии

### **3. Координация сервисов:**
- Управление workflow между сервисами
- Обработка ошибок и fallback
- Мониторинг состояния системы

### **4. Готовность к продакшену:**
- Security middleware
- Rate limiting
- Comprehensive error handling
- Health monitoring

## 🎉 **Заключение:**

**NEO-Core (Port 8000)** является **главной входной точкой** в архитектуру NEO Framework. Он выполняет роль центрального оркестратора, который:

1. **Принимает** все входные данные от пользователя
2. **Координирует** работу всех остальных сервисов
3. **Выполняет** AI-анализ и создает тестовую стратегию
4. **Управляет** всем workflow от анализа до генерации
5. **Обеспечивает** безопасность и мониторинг

Все остальные сервисы (NEO-Parser, NEO-Generator, Selenium Hub, Allure) работают **под управлением NEO-Core**, что делает его единственной точкой входа в систему для пользователей.
