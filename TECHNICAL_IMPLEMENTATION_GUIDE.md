# 🔧 Technical Implementation Guide

## 📋 Детальный технический план реализации Enterprise Framework

**Связанный документ:** [ENTERPRISE_FRAMEWORK_ROADMAP.md](ENTERPRISE_FRAMEWORK_ROADMAP.md)  
**Статус:** 🟡 В разработке  
**Последнее обновление:** 2025-10-02

---

## 🏗️ АРХИТЕКТУРНЫЕ РЕШЕНИЯ

### **1. Структура проекта после генерации**
```
generated_enterprise_framework/
├── 📁 src/                          # Исходный код фреймворка
│   ├── pages/                       # Page Object Model
│   │   ├── base_page.py            # Базовый класс страниц
│   │   ├── page_factory.py         # Фабрика страниц
│   │   └── components/             # Переиспользуемые компоненты
│   ├── locators/                   # Система локаторов
│   │   ├── smart_locator_factory.py
│   │   ├── locator_strategies.py
│   │   └── element_finder.py
│   ├── utils/                      # Утилиты
│   │   ├── driver_manager.py       # Управление драйверами
│   │   ├── config_manager.py       # Конфигурация
│   │   ├── logger.py              # Логирование
│   │   ├── data_factory.py        # Генерация тестовых данных
│   │   └── helpers.py             # Вспомогательные функции
│   ├── models/                     # Модели данных
│   │   ├── user_model.py
│   │   ├── test_data_model.py
│   │   └── response_model.py
│   ├── api/                        # API клиенты
│   │   ├── base_api_client.py
│   │   ├── rest_client.py
│   │   └── graphql_client.py
│   └── email/                      # Email интеграция
│       ├── email_client.py         # Основной email клиент
│       ├── verification_handler.py # Обработка верификации
│       ├── email_parser.py         # Парсинг email контента
│       ├── temp_email_providers.py # Временные email сервисы
│       └── email_factory.py        # Фабрика email адресов
├── 📁 tests/                        # Тесты
│   ├── e2e/                        # End-to-end тесты
│   ├── api/                        # API тесты
│   ├── performance/                # Performance тесты
│   ├── security/                   # Security тесты
│   └── conftest.py                 # Pytest конфигурация
├── 📁 config/                       # Конфигурация
│   ├── environments/               # Настройки окружений
│   │   ├── dev.yaml
│   │   ├── staging.yaml
│   │   └── prod.yaml
│   ├── browsers/                   # Настройки браузеров
│   └── test_config.yaml           # Основная конфигурация
├── 📁 data/                         # Тестовые данные
│   ├── users/                      # Пользовательские данные
│   ├── scenarios/                  # Сценарии тестирования
│   └── fixtures/                   # Фикстуры
├── 📁 infrastructure/               # Инфраструктура
│   ├── docker/
│   │   ├── docker-compose.yml      # Docker Compose
│   │   ├── Dockerfile              # Docker образ
│   │   └── selenium-grid/          # Selenium Grid конфигурация
│   ├── k8s/                        # Kubernetes манифесты
│   ├── terraform/                  # Infrastructure as Code
│   └── ansible/                    # Configuration Management
├── 📁 ci_cd/                        # CI/CD пайплайны
│   ├── .github/workflows/          # GitHub Actions
│   ├── .gitlab-ci.yml             # GitLab CI
│   ├── Jenkinsfile                # Jenkins Pipeline
│   └── azure-pipelines.yml        # Azure DevOps
├── 📁 reporting/                    # Отчетность
│   ├── allure/                     # Allure конфигурация
│   ├── dashboard/                  # Custom dashboard
│   ├── templates/                  # Шаблоны отчетов
│   └── plugins/                    # Плагины для отчетов
├── 📁 monitoring/                   # Мониторинг
│   ├── health_checks/              # Health check скрипты
│   ├── performance/                # Performance мониторинг
│   └── alerts/                     # Система алертов
├── 📁 docs/                         # Документация
│   ├── README.md                   # Основная документация
│   ├── SETUP.md                    # Инструкция по установке
│   ├── API.md                      # API документация
│   ├── ARCHITECTURE.md             # Архитектура
│   ├── CONTRIBUTING.md             # Руководство для разработчиков
│   └── examples/                   # Примеры использования
├── 📁 scripts/                      # Скрипты
│   ├── setup.sh                    # Скрипт установки
│   ├── run_tests.sh               # Запуск тестов
│   ├── deploy.sh                  # Деплой
│   └── cleanup.sh                 # Очистка
├── requirements.txt                # Python зависимости
├── pytest.ini                     # Pytest конфигурация
├── setup.py                       # Установочный скрипт
├── .env.example                   # Пример переменных окружения
├── .gitignore                     # Git ignore
└── LICENSE                        # Лицензия
```

### **2. Ключевые технические компоненты**

#### **2.1 Enhanced NEO Generator Architecture**
```python
# neo-generator/enterprise_generator.py
class EnterpriseFrameworkGenerator:
    def __init__(self):
        self.template_engine = EnhancedJinja2Engine()
        self.ai_integration = NEOCoreIntegration()
        self.component_factory = ComponentFactory()
        self.architecture_designer = ArchitectureDesigner()
        
    def generate_enterprise_framework(self, requirements):
        """Generate complete enterprise framework"""
        # 1. Analyze requirements and design architecture
        architecture = self.architecture_designer.design(requirements)
        
        # 2. Generate core components
        core_components = self.component_factory.create_core_components(architecture)
        
        # 3. Generate infrastructure components
        infra_components = self.component_factory.create_infrastructure(architecture)
        
        # 4. Generate CI/CD pipelines
        cicd_components = self.component_factory.create_cicd_pipelines(architecture)
        
        # 5. Generate documentation
        docs = self.component_factory.create_documentation(architecture)
        
        # 6. Assemble complete framework
        framework = self.assemble_framework(
            core_components, infra_components, cicd_components, docs
        )
        
        return framework
```

#### **2.2 Component Factory Pattern**
```python
# neo-generator/component_factory.py
class ComponentFactory:
    def __init__(self):
        self.template_resolver = TemplateResolver()
        self.dependency_manager = DependencyManager()
        
    def create_page_object_system(self, parsed_data):
        """Create Page Object Model system"""
        pages = []
        
        # Generate base page
        base_page = self.template_resolver.render(
            'framework/pages/base_page.py.j2',
            context={'project_data': parsed_data}
        )
        
        # Generate specific pages based on parsed data
        for page_info in parsed_data.get('pages', []):
            page = self.template_resolver.render(
                'framework/pages/specific_page.py.j2',
                context={'page_info': page_info, 'project_data': parsed_data}
            )
            pages.append(page)
            
        # Generate page factory
        page_factory = self.template_resolver.render(
            'framework/pages/page_factory.py.j2',
            context={'pages': pages, 'project_data': parsed_data}
        )
        
        return {
            'base_page': base_page,
            'pages': pages,
            'page_factory': page_factory
        }
```

#### **2.3 Smart Template Resolution**
```python
# neo-generator/template_resolver.py
class TemplateResolver:
    def __init__(self):
        self.jinja_env = self._setup_jinja_environment()
        self.ai_enhancer = AITemplateEnhancer()
        
    def render(self, template_path, context, enhance_with_ai=True):
        """Render template with optional AI enhancement"""
        # Load base template
        template = self.jinja_env.get_template(template_path)
        
        # Enhance context with AI if requested
        if enhance_with_ai:
            context = self.ai_enhancer.enhance_context(context, template_path)
            
        # Render template
        rendered_content = template.render(**context)
        
        # Post-process with AI optimizations
        if enhance_with_ai:
            rendered_content = self.ai_enhancer.optimize_code(rendered_content)
            
        return rendered_content
```

---

## 🎨 ШАБЛОНЫ И ГЕНЕРАЦИЯ

### **3. Расширенная система шаблонов**

#### **3.1 Base Page Object Template**
```python
# templates/framework/pages/base_page.py.j2
"""
{{ project_name }} - Base Page Object
Generated by NEO Enterprise Framework Generator
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import Optional, List, Dict, Any
import allure
from utils.logger import get_logger
from utils.config_manager import Config
from utils.screenshot_manager import ScreenshotManager
from locators.smart_locator_factory import SmartLocatorFactory

class BasePage:
    """Base page object with enterprise-grade functionality"""
    
    def __init__(self, driver, page_name: str = None):
        self.driver = driver
        self.page_name = page_name or self.__class__.__name__
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
        self.logger = get_logger(self.page_name)
        self.screenshot_manager = ScreenshotManager(driver)
        self.locator_factory = SmartLocatorFactory()
        
        # Page-specific configuration
        self.page_load_timeout = Config.PAGE_LOAD_TIMEOUT
        self.element_timeout = Config.ELEMENT_TIMEOUT
        
        # Initialize page
        self._initialize_page()
        
    def _initialize_page(self):
        """Initialize page-specific settings"""
        self.logger.info(f"Initializing {self.page_name}")
        self._wait_for_page_load()
        self._verify_page_loaded()
        
    @allure.step("Wait for page to load")
    def _wait_for_page_load(self):
        """Wait for page to be fully loaded"""
        try:
            # Wait for document ready state
            self.wait.until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            
            # Wait for jQuery if present
            self.wait.until(
                lambda driver: driver.execute_script("return typeof jQuery === 'undefined' || jQuery.active === 0")
            )
            
            self.logger.info(f"{self.page_name} loaded successfully")
            
        except TimeoutException:
            self.logger.error(f"Page load timeout for {self.page_name}")
            self.screenshot_manager.take_screenshot(f"{self.page_name}_load_timeout")
            raise
            
    def _verify_page_loaded(self):
        """Verify that the correct page is loaded"""
        if hasattr(self, 'page_identifier'):
            try:
                self.wait_for_element(self.page_identifier)
                self.logger.info(f"{self.page_name} verification successful")
            except TimeoutException:
                self.logger.error(f"{self.page_name} verification failed")
                raise
                
    @allure.step("Find element: {locator}")
    def find_element(self, locator, timeout: Optional[int] = None) -> Any:
        """Find element with enhanced error handling"""
        timeout = timeout or self.element_timeout
        
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            self.logger.debug(f"Element found: {locator}")
            return element
            
        except TimeoutException:
            self.logger.error(f"Element not found: {locator}")
            self.screenshot_manager.take_screenshot(f"element_not_found_{locator[1]}")
            
            # Try alternative locators
            alternative_locator = self.locator_factory.get_alternative_locator(locator)
            if alternative_locator:
                self.logger.info(f"Trying alternative locator: {alternative_locator}")
                return self.find_element(alternative_locator, timeout)
                
            raise
            
    @allure.step("Click element: {locator}")
    def click_element(self, locator, timeout: Optional[int] = None):
        """Click element with enhanced reliability"""
        element = self.find_element(locator, timeout)
        
        try:
            # Wait for element to be clickable
            WebDriverWait(self.driver, timeout or self.element_timeout).until(
                EC.element_to_be_clickable(locator)
            )
            
            # Scroll element into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            
            # Click with JavaScript fallback
            try:
                element.click()
            except Exception:
                self.logger.warning(f"Standard click failed for {locator}, using JavaScript")
                self.driver.execute_script("arguments[0].click();", element)
                
            self.logger.info(f"Successfully clicked: {locator}")
            
        except Exception as e:
            self.logger.error(f"Failed to click {locator}: {str(e)}")
            self.screenshot_manager.take_screenshot(f"click_failed_{locator[1]}")
            raise
            
    @allure.step("Enter text: {text}")
    def enter_text(self, locator, text: str, clear_first: bool = True, timeout: Optional[int] = None):
        """Enter text with enhanced reliability"""
        element = self.find_element(locator, timeout)
        
        try:
            if clear_first:
                element.clear()
                
            element.send_keys(text)
            
            # Verify text was entered
            entered_text = element.get_attribute('value')
            if entered_text != text:
                self.logger.warning(f"Text verification failed. Expected: {text}, Got: {entered_text}")
                
            self.logger.info(f"Successfully entered text in {locator}")
            
        except Exception as e:
            self.logger.error(f"Failed to enter text in {locator}: {str(e)}")
            self.screenshot_manager.take_screenshot(f"text_entry_failed_{locator[1]}")
            raise
            
    @allure.step("Get element text: {locator}")
    def get_element_text(self, locator, timeout: Optional[int] = None) -> str:
        """Get element text with error handling"""
        element = self.find_element(locator, timeout)
        
        try:
            text = element.text
            self.logger.debug(f"Got text from {locator}: {text}")
            return text
            
        except Exception as e:
            self.logger.error(f"Failed to get text from {locator}: {str(e)}")
            raise
            
    @allure.step("Wait for element to be visible: {locator}")
    def wait_for_element_visible(self, locator, timeout: Optional[int] = None):
        """Wait for element to be visible"""
        timeout = timeout or self.element_timeout
        
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            self.logger.debug(f"Element visible: {locator}")
            
        except TimeoutException:
            self.logger.error(f"Element not visible: {locator}")
            self.screenshot_manager.take_screenshot(f"element_not_visible_{locator[1]}")
            raise
            
    @allure.step("Wait for element to disappear: {locator}")
    def wait_for_element_to_disappear(self, locator, timeout: Optional[int] = None):
        """Wait for element to disappear"""
        timeout = timeout or self.element_timeout
        
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            self.logger.debug(f"Element disappeared: {locator}")
            
        except TimeoutException:
            self.logger.error(f"Element still visible: {locator}")
            self.screenshot_manager.take_screenshot(f"element_still_visible_{locator[1]}")
            raise
            
    def take_screenshot(self, name: str = None):
        """Take screenshot with automatic naming"""
        screenshot_name = name or f"{self.page_name}_screenshot"
        return self.screenshot_manager.take_screenshot(screenshot_name)
        
    def get_page_title(self) -> str:
        """Get current page title"""
        return self.driver.title
        
    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.driver.current_url
        
    def refresh_page(self):
        """Refresh current page"""
        self.logger.info(f"Refreshing {self.page_name}")
        self.driver.refresh()
        self._wait_for_page_load()
        
    def navigate_back(self):
        """Navigate back in browser history"""
        self.logger.info("Navigating back")
        self.driver.back()
        self._wait_for_page_load()
        
    def navigate_forward(self):
        """Navigate forward in browser history"""
        self.logger.info("Navigating forward")
        self.driver.forward()
        self._wait_for_page_load()
        
    def execute_javascript(self, script: str, *args):
        """Execute JavaScript with error handling"""
        try:
            result = self.driver.execute_script(script, *args)
            self.logger.debug(f"JavaScript executed successfully: {script[:50]}...")
            return result
            
        except Exception as e:
            self.logger.error(f"JavaScript execution failed: {str(e)}")
            raise
            
    def scroll_to_element(self, locator):
        """Scroll element into view"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.logger.debug(f"Scrolled to element: {locator}")
        
    def hover_over_element(self, locator):
        """Hover over element"""
        from selenium.webdriver.common.action_chains import ActionChains
        
        element = self.find_element(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        self.logger.debug(f"Hovered over element: {locator}")
        
    def double_click_element(self, locator):
        """Double click element"""
        from selenium.webdriver.common.action_chains import ActionChains
        
        element = self.find_element(locator)
        ActionChains(self.driver).double_click(element).perform()
        self.logger.debug(f"Double clicked element: {locator}")
        
    def right_click_element(self, locator):
        """Right click element"""
        from selenium.webdriver.common.action_chains import ActionChains
        
        element = self.find_element(locator)
        ActionChains(self.driver).context_click(element).perform()
        self.logger.debug(f"Right clicked element: {locator}")
        
    def drag_and_drop(self, source_locator, target_locator):
        """Drag and drop from source to target"""
        from selenium.webdriver.common.action_chains import ActionChains
        
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        
        ActionChains(self.driver).drag_and_drop(source, target).perform()
        self.logger.info(f"Dragged from {source_locator} to {target_locator}")
        
    def select_dropdown_by_text(self, locator, text: str):
        """Select dropdown option by visible text"""
        from selenium.webdriver.support.ui import Select
        
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)
        self.logger.info(f"Selected dropdown option: {text}")
        
    def select_dropdown_by_value(self, locator, value: str):
        """Select dropdown option by value"""
        from selenium.webdriver.support.ui import Select
        
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_value(value)
        self.logger.info(f"Selected dropdown value: {value}")
        
    def get_all_dropdown_options(self, locator) -> List[str]:
        """Get all dropdown options"""
        from selenium.webdriver.support.ui import Select
        
        element = self.find_element(locator)
        select = Select(element)
        options = [option.text for option in select.options]
        self.logger.debug(f"Dropdown options: {options}")
        return options
        
    def switch_to_frame(self, frame_locator):
        """Switch to iframe"""
        frame = self.find_element(frame_locator)
        self.driver.switch_to.frame(frame)
        self.logger.info(f"Switched to frame: {frame_locator}")
        
    def switch_to_default_content(self):
        """Switch back to default content"""
        self.driver.switch_to.default_content()
        self.logger.info("Switched to default content")
        
    def switch_to_window(self, window_handle: str):
        """Switch to specific window"""
        self.driver.switch_to.window(window_handle)
        self.logger.info(f"Switched to window: {window_handle}")
        
    def get_all_window_handles(self) -> List[str]:
        """Get all window handles"""
        handles = self.driver.window_handles
        self.logger.debug(f"Window handles: {handles}")
        return handles
        
    def close_current_window(self):
        """Close current window"""
        self.driver.close()
        self.logger.info("Closed current window")
        
    def accept_alert(self):
        """Accept JavaScript alert"""
        alert = self.driver.switch_to.alert
        alert.accept()
        self.logger.info("Accepted alert")
        
    def dismiss_alert(self):
        """Dismiss JavaScript alert"""
        alert = self.driver.switch_to.alert
        alert.dismiss()
        self.logger.info("Dismissed alert")
        
    def get_alert_text(self) -> str:
        """Get alert text"""
        alert = self.driver.switch_to.alert
        text = alert.text
        self.logger.debug(f"Alert text: {text}")
        return text
        
    def wait_for_alert(self, timeout: Optional[int] = None):
        """Wait for alert to appear"""
        timeout = timeout or self.element_timeout
        WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
        self.logger.info("Alert appeared")
        
    def is_element_present(self, locator) -> bool:
        """Check if element is present"""
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
            
    def is_element_visible(self, locator) -> bool:
        """Check if element is visible"""
        try:
            element = self.driver.find_element(*locator)
            return element.is_displayed()
        except NoSuchElementException:
            return False
            
    def is_element_enabled(self, locator) -> bool:
        """Check if element is enabled"""
        try:
            element = self.driver.find_element(*locator)
            return element.is_enabled()
        except NoSuchElementException:
            return False
            
    def get_element_attribute(self, locator, attribute: str) -> str:
        """Get element attribute value"""
        element = self.find_element(locator)
        value = element.get_attribute(attribute)
        self.logger.debug(f"Attribute {attribute} value: {value}")
        return value
        
    def get_css_property(self, locator, property_name: str) -> str:
        """Get CSS property value"""
        element = self.find_element(locator)
        value = element.value_of_css_property(property_name)
        self.logger.debug(f"CSS property {property_name} value: {value}")
        return value
        
    def highlight_element(self, locator):
        """Highlight element for debugging"""
        element = self.find_element(locator)
        original_style = element.get_attribute('style')
        
        # Highlight element
        self.driver.execute_script(
            "arguments[0].style.border='3px solid red';", element
        )
        
        # Wait a moment
        import time
        time.sleep(1)
        
        # Restore original style
        self.driver.execute_script(
            f"arguments[0].style.border='{original_style}';", element
        )
        
    def capture_network_logs(self) -> List[Dict]:
        """Capture network logs"""
        logs = self.driver.get_log('performance')
        network_logs = []
        
        for log in logs:
            message = json.loads(log['message'])
            if message['message']['method'] in ['Network.responseReceived', 'Network.requestWillBeSent']:
                network_logs.append(message)
                
        return network_logs
        
    def capture_console_logs(self) -> List[Dict]:
        """Capture browser console logs"""
        logs = self.driver.get_log('browser')
        return [{'level': log['level'], 'message': log['message'], 'timestamp': log['timestamp']} for log in logs]
        
    def __enter__(self):
        """Context manager entry"""
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit with cleanup"""
        if exc_type:
            self.logger.error(f"Exception in {self.page_name}: {exc_val}")
            self.take_screenshot(f"{self.page_name}_exception")
```

#### **3.2 Smart Locator Factory Template**
```python
# templates/framework/locators/smart_locator_factory.py.j2
"""
{{ project_name }} - Smart Locator Factory
AI-Powered Locator Generation and Management
"""

from selenium.webdriver.common.by import By
from typing import Tuple, List, Optional, Dict, Any
import re
import json
from utils.logger import get_logger
from utils.config_manager import Config

class SmartLocatorFactory:
    """AI-powered smart locator factory"""
    
    def __init__(self):
        self.logger = get_logger(self.__class__.__name__)
        self.locator_strategies = [
            self._by_id,
            self._by_data_testid,
            self._by_aria_label,
            self._by_name,
            self._by_class_name,
            self._by_tag_name,
            self._by_link_text,
            self._by_partial_link_text,
            self._by_css_selector,
            self._by_xpath
        ]
        
        # Load parsed application data for intelligent locator generation
        self.app_data = self._load_application_data()
        
    def _load_application_data(self) -> Dict[str, Any]:
        """Load parsed application data from NEO Parser"""
        try:
            # This would be populated from NEO Parser results
            return {
                'elements': {{ parsed_elements | tojson }},
                'forms': {{ parsed_forms | tojson }},
                'buttons': {{ parsed_buttons | tojson }},
                'links': {{ parsed_links | tojson }}
            }
        except Exception as e:
            self.logger.warning(f"Could not load application data: {e}")
            return {}
            
    def generate_locator(self, element_description: str, context: Optional[Dict] = None) -> Tuple[By, str]:
        """Generate optimal locator for element description"""
        self.logger.info(f"Generating locator for: {element_description}")
        
        # Try to find element in parsed data
        parsed_element = self._find_in_parsed_data(element_description)
        if parsed_element:
            return self._generate_from_parsed_data(parsed_element)
            
        # Use AI-powered generation
        return self._generate_with_ai(element_description, context)
        
    def _find_in_parsed_data(self, description: str) -> Optional[Dict]:
        """Find element in parsed application data"""
        description_lower = description.lower()
        
        # Search in buttons
        for button in self.app_data.get('buttons', []):
            if (description_lower in button.get('text', '').lower() or 
                description_lower in button.get('id', '').lower()):
                return {'type': 'button', 'data': button}
                
        # Search in forms
        for form in self.app_data.get('forms', []):
            for input_field in form.get('inputs', []):
                if (description_lower in input_field.get('name', '').lower() or
                    description_lower in input_field.get('placeholder', '').lower()):
                    return {'type': 'input', 'data': input_field}
                    
        # Search in links
        for link in self.app_data.get('links', []):
            if description_lower in link.get('text', '').lower():
                return {'type': 'link', 'data': link}
                
        return None
        
    def _generate_from_parsed_data(self, parsed_element: Dict) -> Tuple[By, str]:
        """Generate locator from parsed element data"""
        element_type = parsed_element['type']
        element_data = parsed_element['data']
        
        # Priority order for locator strategies
        if element_data.get('id'):
            return (By.ID, element_data['id'])
            
        if element_data.get('data-testid'):
            return (By.CSS_SELECTOR, f"[data-testid='{element_data['data-testid']}']")
            
        if element_data.get('name'):
            return (By.NAME, element_data['name'])
            
        if element_type == 'button' and element_data.get('text'):
            return (By.XPATH, f"//button[contains(text(), '{element_data['text']}')]")
            
        if element_type == 'link' and element_data.get('text'):
            return (By.LINK_TEXT, element_data['text'])
            
        if element_data.get('class'):
            classes = ' '.join(element_data['class']) if isinstance(element_data['class'], list) else element_data['class']
            return (By.CSS_SELECTOR, f".{classes.replace(' ', '.')}")
            
        # Fallback to XPath
        return self._generate_xpath_fallback(element_data)
        
    def _generate_with_ai(self, description: str, context: Optional[Dict] = None) -> Tuple[By, str]:
        """Generate locator using AI analysis"""
        # This would integrate with NEO Core AI for intelligent locator generation
        # For now, use rule-based approach
        
        description_lower = description.lower()
        
        # Common patterns
        if 'login' in description_lower and 'button' in description_lower:
            return (By.CSS_SELECTOR, "button[type='submit'], input[type='submit'], .login-btn, #login-btn")
            
        if 'username' in description_lower or 'email' in description_lower:
            return (By.CSS_SELECTOR, "input[name*='user'], input[name*='email'], input[type='email'], #username, #email")
            
        if 'password' in description_lower:
            return (By.CSS_SELECTOR, "input[type='password'], input[name*='password'], #password")
            
        if 'submit' in description_lower and 'button' in description_lower:
            return (By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
            
        # Generic fallback
        return (By.XPATH, f"//*[contains(text(), '{description}')]")
        
    def _generate_xpath_fallback(self, element_data: Dict) -> Tuple[By, str]:
        """Generate XPath as fallback locator"""
        xpath_parts = []
        
        if element_data.get('tag'):
            xpath_parts.append(element_data['tag'])
        else:
            xpath_parts.append('*')
            
        conditions = []
        
        if element_data.get('id'):
            conditions.append(f"@id='{element_data['id']}'")
            
        if element_data.get('class'):
            classes = element_data['class'] if isinstance(element_data['class'], list) else [element_data['class']]
            for cls in classes:
                conditions.append(f"contains(@class, '{cls}')")
                
        if element_data.get('text'):
            conditions.append(f"contains(text(), '{element_data['text']}')")
            
        if conditions:
            xpath = f"//{xpath_parts[0]}[{' and '.join(conditions)}]"
        else:
            xpath = f"//{xpath_parts[0]}"
            
        return (By.XPATH, xpath)
        
    def get_alternative_locator(self, failed_locator: Tuple[By, str]) -> Optional[Tuple[By, str]]:
        """Get alternative locator when primary fails"""
        by_type, locator_value = failed_locator
        
        # Try different strategies based on failed locator type
        if by_type == By.ID:
            # Try CSS selector
            return (By.CSS_SELECTOR, f"#{locator_value}")
            
        elif by_type == By.CSS_SELECTOR:
            # Try XPath
            if locator_value.startswith('#'):
                return (By.XPATH, f"//*[@id='{locator_value[1:]}']")
            elif locator_value.startswith('.'):
                return (By.XPATH, f"//*[contains(@class, '{locator_value[1:]}')]")
                
        elif by_type == By.XPATH:
            # Try to extract ID or class from XPath
            id_match = re.search(r"@id='([^']+)'", locator_value)
            if id_match:
                return (By.ID, id_match.group(1))
                
            class_match = re.search(r"contains\(@class,\s*'([^']+)'\)", locator_value)
            if class_match:
                return (By.CSS_SELECTOR, f".{class_match.group(1)}")
                
        return None
        
    def validate_locator(self, locator: Tuple[By, str], driver) -> bool:
        """Validate locator against current page"""
        try:
            elements = driver.find_elements(*locator)
            return len(elements) > 0
        except Exception:
            return False
            
    def optimize_locator(self, locator: Tuple[By, str], driver) -> Tuple[By, str]:
        """Optimize locator for better performance and reliability"""
        by_type, locator_value = locator
        
        # Find all matching elements
        try:
            elements = driver.find_elements(*locator)
            
            # If multiple elements found, try to make locator more specific
            if len(elements) > 1:
                return self._make_locator_more_specific(locator, driver)
                
            # If single element found, check if we can make it simpler
            elif len(elements) == 1:
                return self._simplify_locator(locator, driver)
                
        except Exception:
            pass
            
        return locator
        
    def _make_locator_more_specific(self, locator: Tuple[By, str], driver) -> Tuple[By, str]:
        """Make locator more specific to target single element"""
        by_type, locator_value = locator
        
        if by_type == By.CSS_SELECTOR:
            # Add :first-child or :nth-child
            return (By.CSS_SELECTOR, f"{locator_value}:first-child")
            
        elif by_type == By.XPATH:
            # Add position predicate
            return (By.XPATH, f"({locator_value})[1]")
            
        return locator
        
    def _simplify_locator(self, locator: Tuple[By, str], driver) -> Tuple[By, str]:
        """Simplify locator while maintaining uniqueness"""
        by_type, locator_value = locator
        
        if by_type == By.XPATH:
            # Try to convert complex XPath to simpler CSS selector
            if "@id=" in locator_value:
                id_match = re.search(r"@id='([^']+)'", locator_value)
                if id_match:
                    simple_locator = (By.ID, id_match.group(1))
                    if self.validate_locator(simple_locator, driver):
                        return simple_locator
                        
        return locator
        
    def get_locator_performance_score(self, locator: Tuple[By, str]) -> int:
        """Get performance score for locator (1-10, higher is better)"""
        by_type, locator_value = locator
        
        # ID is fastest
        if by_type == By.ID:
            return 10
            
        # Name is also fast
        elif by_type == By.NAME:
            return 9
            
        # CSS selectors are generally fast
        elif by_type == By.CSS_SELECTOR:
            if locator_value.startswith('#'):  # ID selector
                return 10
            elif locator_value.startswith('.') and '.' not in locator_value[1:]:  # Single class
                return 8
            else:
                return 7
                
        # Link text is fast for links
        elif by_type == By.LINK_TEXT:
            return 8
            
        # Partial link text is slower
        elif by_type == By.PARTIAL_LINK_TEXT:
            return 6
            
        # Tag name is slow if not specific
        elif by_type == By.TAG_NAME:
            return 4
            
        # XPath can be slow depending on complexity
        elif by_type == By.XPATH:
            if locator_value.startswith('//') and '//' in locator_value[2:]:
                return 3  # Complex XPath
            else:
                return 5  # Simple XPath
                
        return 1
        
    def get_locator_reliability_score(self, locator: Tuple[By, str]) -> int:
        """Get reliability score for locator (1-10, higher is better)"""
        by_type, locator_value = locator
        
        # Data attributes are most reliable
        if by_type == By.CSS_SELECTOR and 'data-testid' in locator_value:
            return 10
            
        # ID is very reliable if not auto-generated
        elif by_type == By.ID:
            if re.search(r'\d{3,}', locator_value):  # Contains long numbers (likely auto-generated)
                return 6
            else:
                return 9
                
        # Name attribute is reliable
        elif by_type == By.NAME:
            return 8
            
        # ARIA labels are reliable
        elif by_type == By.CSS_SELECTOR and 'aria-label' in locator_value:
            return 9
            
        # Link text is reliable but can change
        elif by_type == By.LINK_TEXT:
            return 7
            
        # Class names can change frequently
        elif by_type == By.CSS_SELECTOR and locator_value.startswith('.'):
            return 5
            
        # XPath with text is unreliable due to text changes
        elif by_type == By.XPATH and 'text()' in locator_value:
            return 4
            
        # Complex XPath is generally unreliable
        elif by_type == By.XPATH:
            complexity = locator_value.count('//') + locator_value.count('[')
            return max(1, 8 - complexity)
            
        return 5
        
    def suggest_best_locator(self, element_description: str, available_locators: List[Tuple[By, str]]) -> Tuple[By, str]:
        """Suggest best locator from available options"""
        if not available_locators:
            return self.generate_locator(element_description)
            
        # Score each locator
        scored_locators = []
        for locator in available_locators:
            performance_score = self.get_locator_performance_score(locator)
            reliability_score = self.get_locator_reliability_score(locator)
            total_score = (performance_score + reliability_score * 2) / 3  # Weight reliability higher
            scored_locators.append((locator, total_score))
            
        # Return best scoring locator
        best_locator = max(scored_locators, key=lambda x: x[1])
        self.logger.info(f"Best locator for '{element_description}': {best_locator[0]} (score: {best_locator[1]:.2f})")
        
        return best_locator[0]
        
    def generate_multiple_locators(self, element_description: str, count: int = 3) -> List[Tuple[By, str]]:
        """Generate multiple locator options for element"""
        locators = []
        
        # Primary locator
        primary = self.generate_locator(element_description)
        locators.append(primary)
        
        # Generate alternatives using different strategies
        for strategy in self.locator_strategies[:count-1]:
            try:
                alternative = strategy(element_description)
                if alternative and alternative not in locators:
                    locators.append(alternative)
            except Exception:
                continue
                
        return locators[:count]
        
    # Individual locator strategy methods
    def _by_id(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate ID-based locator"""
        # Extract potential ID from description
        words = description.lower().replace(' ', '_').replace('-', '_')
        return (By.ID, words)
        
    def _by_data_testid(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate data-testid locator"""
        test_id = description.lower().replace(' ', '-').replace('_', '-')
        return (By.CSS_SELECTOR, f"[data-testid='{test_id}']")
        
    def _by_aria_label(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate ARIA label locator"""
        return (By.CSS_SELECTOR, f"[aria-label*='{description}']")
        
    def _by_name(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate name attribute locator"""
        name = description.lower().replace(' ', '_')
        return (By.NAME, name)
        
    def _by_class_name(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate class name locator"""
        class_name = description.lower().replace(' ', '-')
        return (By.CSS_SELECTOR, f".{class_name}")
        
    def _by_tag_name(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate tag name locator"""
        if 'button' in description.lower():
            return (By.TAG_NAME, "button")
        elif 'input' in description.lower():
            return (By.TAG_NAME, "input")
        elif 'link' in description.lower():
            return (By.TAG_NAME, "a")
        return None
        
    def _by_link_text(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate link text locator"""
        return (By.LINK_TEXT, description)
        
    def _by_partial_link_text(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate partial link text locator"""
        return (By.PARTIAL_LINK_TEXT, description)
        
    def _by_css_selector(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate CSS selector locator"""
        # Create generic CSS selector
        selector_parts = []
        
        if 'button' in description.lower():
            selector_parts.append('button')
        elif 'input' in description.lower():
            selector_parts.append('input')
        elif 'link' in description.lower():
            selector_parts.append('a')
            
        # Add attribute selectors
        words = description.lower().split()
        for word in words:
            if word not in ['button', 'input', 'link', 'field', 'element']:
                selector_parts.append(f"[class*='{word}'], [id*='{word}'], [name*='{word}']")
                
        if selector_parts:
            return (By.CSS_SELECTOR, ', '.join(selector_parts))
            
        return None
        
    def _by_xpath(self, description: str) -> Optional[Tuple[By, str]]:
        """Generate XPath locator"""
        return (By.XPATH, f"//*[contains(text(), '{description}') or contains(@title, '{description}') or contains(@alt, '{description}')]")
```

---

## 📊 ПРОГРЕСС И МЕТРИКИ

### **4. Система отслеживания прогресса**

#### **4.1 Автоматическое обновление прогресса**
```python
# progress_tracker.py
class ProgressTracker:
    def __init__(self, roadmap_file="ENTERPRISE_FRAMEWORK_ROADMAP.md"):
        self.roadmap_file = roadmap_file
        self.todo_file = "TODO_LIST.json"
        
    def update_task_status(self, task_id: str, status: str, notes: str = None):
        """Update task status in roadmap and TODO list"""
        # Update roadmap file
        self._update_roadmap_status(task_id, status, notes)
        
        # Update TODO list
        self._update_todo_status(task_id, status)
        
        # Generate progress report
        self._generate_progress_report()
        
    def _update_roadmap_status(self, task_id: str, status: str, notes: str):
        """Update status in roadmap markdown file"""
        # Implementation for updating markdown checkboxes
        pass
        
    def _generate_progress_report(self):
        """Generate current progress report"""
        # Calculate completion percentages
        # Generate visual progress indicators
        # Update milestone status
        pass
```

#### **4.2 Критерии готовности для каждой недели**
```yaml
# week_completion_criteria.yaml
weeks:
  week_1:
    name: "Page Object Model Foundation"
    criteria:
      - "All Page Object templates created and tested"
      - "Smart Locator system functional"
      - "Integration with existing templates complete"
      - "Example project successfully generated"
    deliverables:
      - "base_page.py.j2"
      - "page_factory.py.j2" 
      - "smart_locator_factory.py.j2"
      - "locator_strategies.py.j2"
    tests:
      - "test_page_object_generation.py"
      - "test_locator_factory.py"
      
  week_2:
    name: "Driver Management & Configuration"
    criteria:
      - "Multi-browser support implemented"
      - "Selenium Grid integration working"
      - "Configuration system flexible and extensible"
      - "Docker integration functional"
    deliverables:
      - "driver_manager.py.j2"
      - "config_manager.py.j2"
      - "test_config.yaml.j2"
    tests:
      - "test_driver_manager.py"
      - "test_config_manager.py"
```

---

## 🎯 СЛЕДУЮЩИЕ ШАГИ

### **5. Готовность к началу реализации**

Теперь у нас есть:
- ✅ **Детальный roadmap** с 16-недельным планом
- ✅ **Техническая спецификация** всех компонентов
- ✅ **TODO список** для отслеживания прогресса
- ✅ **Критерии готовности** для каждого этапа
- ✅ **Архитектурные решения** и паттерны
- ✅ **Примеры шаблонов** для ключевых компонентов

**Готов начать реализацию Phase 1, Week 1!** 🚀

Хотите, чтобы я начал с создания базовых Page Object шаблонов или предпочитаете другой компонент?
