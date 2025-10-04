# Enhanced Generator Architecture

## Обзор

Реализована полная архитектура Enhanced Generator с правильным размещением компонентов внутри генерируемого проекта в папке `white_rabbit`. Все компоненты теперь генерируются и выполняются внутри Docker контейнера.

## Архитектурные Компоненты

### 1. Test Orchestrator (`utils/test_orchestrator.py`)

**Расположение**: Внутри генерируемого проекта в `white_rabbit/project_name/utils/`

**Функциональность**:
- Последовательное выполнение тестов по типам: Unit → Integration → Load → Security → E2E
- Параллельное выполнение внутри каждого типа тестов
- Агрегация результатов и отправка в Allure
- Обработка ошибок и мониторинг прогресса
- Логирование всех операций

**Ключевые методы**:
```python
async def run_all_tests() -> Dict[str, Any]
async def _execute_test_type(test_type: str) -> Dict[str, Any]
def _build_pytest_command(test_type: str) -> List[str]
async def _run_pytest_command(cmd: List[str], test_type: str)
```

### 2. Browser Console Logger (`utils/browser_logger.py`)

**Расположение**: Внутри генерируемого проекта в `white_rabbit/project_name/utils/`

**Функциональность**:
- Перехват browser console logs (только errors и warnings)
- Перехват network requests через Chrome DevTools Protocol
- Сохранение логов в файлы
- Интеграция с контекстными менеджерами

**Ключевые методы**:
```python
def capture_console_logs(test_name: str) -> List[Dict[str, Any]]
def capture_network_requests(test_name: str) -> List[Dict[str, Any]]
def save_logs_to_file(test_name: str)
class BrowserLoggerContext  # Context manager
```

### 3. Screenshot Manager (`utils/screenshot_manager.py`)

**Расположение**: Внутри генерируемого проекта в `white_rabbit/project_name/utils/`

**Функциональность**:
- Автоматическое создание скриншотов при падении тестов
- Создание скриншотов элементов и полных страниц
- Интеграция с Allure для прикрепления скриншотов
- Управление папкой скриншотов

**Ключевые методы**:
```python
def capture_screenshot(test_name: str, step_name: str, description: str) -> str
def capture_element_screenshot(element, test_name: str, step_name: str) -> str
def capture_full_page_screenshot(test_name: str, step_name: str) -> str
def capture_on_failure(test_name: str, error: Exception) -> str
```

### 4. Allure Integration (`utils/allure_integration.py`)

**Расположение**: Внутри генерируемого проекта в `white_rabbit/project_name/utils/`

**Функциональность**:
- Управление жизненным циклом тестового выполнения
- Отправка результатов в Allure сервер
- Создание summary отчетов
- Декораторы для Allure steps
- Маркировка тестов по типам

**Ключевые методы**:
```python
def start_test_execution(test_types: List[str])
def end_test_execution()
def update_test_results(test_type: str, results: Dict[str, Any])
def send_results_to_allure_server() -> bool
class AllureStepDecorator
class AllureTestType
```

### 5. Base Page with Logging (`utils/base_page_with_logging.py`)

**Расположение**: Внутри генерируемого проекта в `white_rabbit/project_name/utils/`

**Функциональность**:
- Базовый Page Object с встроенным логированием и скриншотами
- Автоматический перехват browser logs и network requests
- Создание скриншотов на каждом шаге
- Расширенные методы взаимодействия с элементами

**Ключевые методы**:
```python
def navigate_to(url: str, take_screenshot: bool) -> 'BasePageWithLogging'
def click_element(locator: tuple, take_screenshot: bool) -> 'BasePageWithLogging'
def fill_input(locator: tuple, text: str, clear_first: bool) -> 'BasePageWithLogging'
def capture_page_screenshot(test_name: str, step_name: str) -> str
def get_console_logs(test_name: str) -> List[Dict[str, Any]]
```

## Docker Интеграция

### Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y wget unzip curl

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy test code
COPY . .

# Create reports directory
RUN mkdir -p reports/allure reports/screenshots reports/logs

# Make scripts executable
RUN chmod +x scripts/run_tests.py scripts/run_tests.sh

# Default command - run the enhanced test orchestrator
CMD ["python", "utils/test_orchestrator.py"]
```

### docker-compose.yml
```yaml
version: '3.8'

services:
  test-runner:
    build: .
    depends_on:
      - selenium-hub
      - allure-server
    environment:
      - SELENIUM_HUB_URL=http://selenium-hub:4444/wd/hub
      - ALLURE_SERVER_URL=http://allure-server:5050
      - TEST_EXECUTION_ORDER=unit,integration,load,security,e2e
      - PARALLEL_EXECUTION=true
      - BROWSER_LOGGING=true
      - BACKEND_LOGGING=true
      - SCREENSHOT_ON_FAILURE=true
    volumes:
      - ./reports:/app/reports
      - ./tests:/app/tests
      - ./utils:/app/utils
    networks:
      - test-network

  selenium-hub:
    image: selenium/hub:4.15.0
    ports:
      - "4444:4444"
    networks:
      - test-network

  chrome:
    image: selenium/node-chrome:4.15.0
    depends_on:
      - selenium-hub
    environment:
      - HUB_HOST=selenium-hub
      - HUB_PORT=4444
      - NODE_MAX_INSTANCES=3
      - NODE_MAX_SESSION=3
    networks:
      - test-network

  allure-server:
    image: frankescobar/allure-docker-service:latest
    ports:
      - "5050:5050"
    volumes:
      - ./reports/allure:/app/allure-results
    networks:
      - test-network

networks:
  test-network:
    driver: bridge
```

## Поток Выполнения

### 1. Генерация Проекта
```
Enhanced Core Service → CoreDataAdapter → WhiteRabbitManager → white_rabbit/project/
```

### 2. Содержимое Проекта
```
white_rabbit/project/
├── utils/
│   ├── test_orchestrator.py      # ← Генерируется WhiteRabbitManager
│   ├── browser_logger.py         # ← Генерируется из шаблонов
│   ├── screenshot_manager.py     # ← Генерируется из шаблонов
│   ├── allure_integration.py     # ← Генерируется из шаблонов
│   └── base_page_with_logging.py # ← Генерируется из шаблонов
├── tests/                        # ← Генерируются тесты
├── scripts/
│   └── run_tests.py             # ← Запускает utils/test_orchestrator.py
└── docker-compose.yml           # ← Запускает контейнер
```

### 3. Запуск в Docker
```bash
cd white_rabbit/project/
docker-compose up --build
```

### 4. Внутри Контейнера
```python
# utils/test_orchestrator.py (ВНУТРИ контейнера)
class TestOrchestrator:
    def run_all_tests(self):
        # 1. Запускает Unit тесты
        # 2. Запускает Integration тесты  
        # 3. Запускает Load тесты
        # 4. Запускает Security тесты
        # 5. Запускает E2E тесты
        # 6. Собирает все результаты
        # 7. Отправляет в Allure
```

## WhiteRabbitManager Обновления

### Новые Методы
```python
def _generate_enhanced_components(project_path, adapted_data, framework_config)
def _generate_test_orchestrator(project_path, framework_config)
def _generate_browser_logging_components(project_path)
def _generate_screenshot_components(project_path)
def _generate_allure_integration(project_path)
def _generate_base_page_with_logging(project_path)
```

### Обновленный Поток Генерации
1. Очистка и создание структуры папки white_rabbit
2. Копирование шаблонов фреймворка
3. Генерация Page Objects
4. Генерация тестовых сценариев
5. Генерация конфигурационных файлов
6. Генерация Docker конфигураций
7. Генерация CI/CD конфигураций
8. **Генерация расширенных компонентов** ← Новый шаг
9. Создание README и документации
10. Создание скриптов запуска

## Примеры Использования

### В Тестах
```python
from utils.base_page_with_logging import BasePageWithLogging
from utils.browser_logger import BrowserLoggerIntegration
from utils.screenshot_manager import ScreenshotIntegration

def test_example(driver):
    # Автоматическое логирование и скриншоты
    with BrowserLoggerIntegration.create_logger_context(driver, Path.cwd(), "test_example") as browser_logger:
        with ScreenshotIntegration.create_screenshot_context(driver, Path.cwd(), "test_example") as screenshots:
            page = BasePageWithLogging(driver)
            page.navigate_to("https://example.com")
            page.click_element((By.ID, "login-btn"))
            # Все логи и скриншоты автоматически сохраняются
```

### Запуск Тестов
```bash
# Локально
cd white_rabbit/project_name
python scripts/run_tests.py

# В Docker
cd white_rabbit/project_name
docker-compose up --build
```

## Преимущества Архитектуры

### ✅ Правильное Размещение
- Все компоненты генерируются внутри проекта
- Оркестратор запускается в контейнере
- Логирование и скриншоты работают внутри контейнера

### ✅ Переиспользование
- Шаблоны используются для генерации компонентов
- Компоненты интегрированы в базовые классы
- Контекстные менеджеры для автоматического управления

### ✅ Масштабируемость
- Параллельное выполнение внутри типов тестов
- Поддержка множественных браузеров
- Настраиваемая конфигурация через переменные окружения

### ✅ Надежность
- Автоматическое создание скриншотов при падении
- Перехват всех browser logs и network requests
- Детальное логирование всех операций

### ✅ Интеграция
- Полная интеграция с Allure
- Автоматическая отправка результатов
- Разбивка отчетов по типам тестов

## Статус Реализации

- ✅ Test Orchestrator - Реализован и протестирован
- ✅ Browser Console Logger - Реализован и протестирован  
- ✅ Screenshot Manager - Реализован и протестирован
- ✅ Allure Integration - Реализован и протестирован
- ✅ Base Page with Logging - Реализован и протестирован
- ✅ WhiteRabbitManager Updates - Реализован и протестирован
- ✅ Docker Integration - Реализован и протестирован
- ✅ Template Files - Созданы и протестированы
- ✅ Standalone Tests - Пройдены успешно

Архитектура полностью реализована и готова к использованию!
