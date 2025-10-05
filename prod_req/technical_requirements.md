# Технические требования для автоматизации тестирования сайта nkiyashko.ru

## Архитектура тестирования

### 1. Типы тестирования

#### 1.1 Функциональное тестирование
- **E2E тесты:** Полные пользовательские сценарии
- **Интеграционные тесты:** Взаимодействие с Telegram API
- **Модульные тесты:** Отдельные компоненты и функции

#### 1.2 Нефункциональное тестирование
- **Тесты производительности:** Время загрузки, отзывчивость
- **Тесты совместимости:** Кроссбраузерное тестирование
- **Тесты безопасности:** XSS, CSRF, валидация данных
- **Тесты доступности:** WCAG 2.1 AA соответствие

### 2. Технический стек

#### 2.1 Инструменты тестирования
```yaml
Web Testing Framework:
  - Selenium WebDriver 4.x
  - Playwright (альтернатива)

Test Runner:
  - pytest (Python)
  - Jest (JavaScript)

Reporting:
  - Allure Framework
  - HTML Reports

CI/CD:
  - GitHub Actions
  - Docker containers
```

#### 2.2 Браузеры для тестирования
```yaml
Desktop:
  - Chrome (latest 2 versions)
  - Firefox (latest 2 versions)
  - Safari (latest 2 versions)
  - Edge (latest 2 versions)

Mobile:
  - Chrome Mobile
  - Safari Mobile
  - Samsung Internet

Resolutions:
  - 320px (mobile)
  - 768px (tablet)
  - 1024px (desktop)
  - 1920px (large desktop)
```

## Тестовые сценарии

### 3.1 Критические пути

#### CP001: Основной пользовательский путь
```gherkin
Scenario: HR просматривает резюме и отправляет сообщение
  Given HR открывает сайт nkiyashko.ru
  When он просматривает информацию о кандидате
  And переходит к форме обратной связи
  And заполняет валидные данные
  And отправляет сообщение
  Then сообщение успешно отправлено
  And показано подтверждение
```

#### CP002: Навигация по разделам
```gherkin
Scenario: Навигация между разделами резюме
  Given пользователь на главной странице
  When он кликает на пункт меню "Опыт работы"
  Then происходит плавная прокрутка к разделу
  And активный пункт меню подсвечивается
```

### 3.2 Тесты валидации формы

#### TV001: Валидация обязательных полей
```gherkin
Scenario: Попытка отправки формы с пустыми полями
  Given пользователь на странице с формой
  When он оставляет все поля пустыми
  And нажимает кнопку отправки
  Then показываются ошибки валидации
  And форма не отправляется
```

#### TV002: Валидация email
```gherkin
Scenario: Ввод некорректного email
  Given пользователь на странице с формой
  When он вводит некорректный email "invalid-email"
  And заполняет остальные поля
  And нажимает кнопку отправки
  Then показывается ошибка валидации email
  And форма не отправляется
```

### 3.3 Тесты адаптивности

#### TA001: Мобильная версия
```gherkin
Scenario: Просмотр на мобильном устройстве
  Given пользователь открывает сайт на мобильном (320px)
  When он просматривает содержимое
  Then все элементы корректно отображаются
  And текст читабелен без зума
  And форма работает корректно
```

#### TA002: Планшетная версия
```gherkin
Scenario: Просмотр на планшете
  Given пользователь открывает сайт на планшете (768px)
  When он просматривает содержимое
  Then элементы адаптированы под размер экрана
  And навигация удобна для touch-интерфейса
```

### 3.4 Тесты производительности

#### TP001: Время загрузки
```gherkin
Scenario: Проверка времени загрузки
  Given пользователь с быстрым интернетом
  When он открывает сайт
  Then страница загружается менее чем за 3 секунды
  And все ресурсы загружены
```

#### TP002: Lighthouse метрики
```gherkin
Scenario: Проверка Lighthouse score
  Given пользователь открывает сайт
  When запускается Lighthouse аудит
  Then Performance score > 90
  And Accessibility score > 90
  And Best Practices score > 90
  And SEO score > 90
```

### 3.5 Тесты безопасности

#### TS001: XSS защита
```gherkin
Scenario: Попытка XSS атаки через форму
  Given пользователь на странице с формой
  When он вводит XSS payload "<script>alert('XSS')</script>"
  And отправляет форму
  Then скрипт не выполняется
  And данные корректно экранируются
```

#### TS002: CSRF защита
```gherkin
Scenario: Проверка CSRF защиты
  Given пользователь на странице с формой
  When он пытается отправить форму без CSRF токена
  Then запрос отклоняется
  And показывается ошибка безопасности
```

## Техническая реализация

### 4.1 Структура тестов

```
tests/
├── e2e/
│   ├── test_main_flow.py
│   ├── test_form_validation.py
│   ├── test_navigation.py
│   └── test_responsive.py
├── integration/
│   ├── test_telegram_api.py
│   └── test_form_submission.py
├── unit/
│   ├── test_validation.py
│   └── test_utils.py
├── performance/
│   ├── test_load_time.py
│   └── test_lighthouse.py
└── security/
    ├── test_xss.py
    └── test_csrf.py
```

### 4.2 Конфигурация тестов

#### pytest.ini
```ini
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    --strict-markers
    --strict-config
    --html=reports/report.html
    --self-contained-html
    --alluredir=reports/allure-results
markers =
    smoke: Smoke tests
    regression: Regression tests
    performance: Performance tests
    security: Security tests
    mobile: Mobile specific tests
```

#### conftest.py
```python
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def base_url():
    return "https://nkiyashko.ru"
```

### 4.3 Page Object Model

#### pages/main_page.py
```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    NAME_LOCATOR = (By.CSS_SELECTOR, "h1")
    NAVIGATION_MENU = (By.CSS_SELECTOR, ".nav-menu")
    CONTACT_FORM = (By.ID, "contact-form")

    def get_candidate_name(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.NAME_LOCATOR)
        ).text

    def click_navigation_item(self, item_text):
        item = self.driver.find_element(
            By.XPATH, f"//a[contains(text(), '{item_text}')]"
        )
        item.click()

    def fill_contact_form(self, name, email, message):
        form = self.driver.find_element(*self.CONTACT_FORM)
        form.find_element(By.NAME, "name").send_keys(name)
        form.find_element(By.NAME, "email").send_keys(email)
        form.find_element(By.NAME, "message").send_keys(message)

    def submit_contact_form(self):
        form = self.driver.find_element(*self.CONTACT_FORM)
        form.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
```

### 4.4 Тестовые данные

#### test_data.py
```python
class TestData:
    VALID_DATA = {
        "name": "Тест Тестов",
        "email": "test@example.com",
        "message": "Тестовое сообщение"
    }

    INVALID_DATA = {
        "empty_name": {"name": "", "email": "test@example.com", "message": "Test"},
        "invalid_email": {"name": "Test", "email": "invalid-email", "message": "Test"},
        "empty_message": {"name": "Test", "email": "test@example.com", "message": ""}
    }

    XSS_PAYLOADS = [
        "<script>alert('XSS')</script>",
        "<img src=x onerror=alert('XSS')>",
        "javascript:alert('XSS')"
    ]
```

### 4.5 CI/CD конфигурация

#### .github/workflows/test.yml
```yaml
name: Automated Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    strategy:
      matrix:
        browser: [chrome, firefox, safari]

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'

    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        playwright install

    - name: Run tests
      run: |
        pytest tests/ -v --browser=${{ matrix.browser }}

    - name: Upload test results
      uses: actions/upload-artifact@v3
      if: always()
      with:
        name: test-results-${{ matrix.browser }}
        path: reports/
```

## Критерии качества

### 5.1 Метрики покрытия
- **Функциональное покрытие:** 100% критических путей
- **Покрытие кода:** 80%+ для тестовых утилит
- **Покрытие браузеров:** 95%+ пользователей

### 5.2 SLA тестирования
- **Время выполнения тестов:** < 15 минут
- **Стабильность тестов:** 95%+ success rate
- **Время обнаружения дефектов:** < 1 час после деплоя

### 5.3 Отчетность
- **Allure отчеты:** Детальные результаты с скриншотами
- **HTML отчеты:** Быстрый обзор результатов
- **Slack уведомления:** Уведомления о результатах тестов

---

**Версия документа:** 1.0
**Дата создания:** 2024-01-15
**Статус:** Готово к реализации
