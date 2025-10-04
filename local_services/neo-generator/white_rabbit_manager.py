"""
NEO Generator - White Rabbit Manager
Управляет папкой white_rabbit: очистка, копирование шаблонов, генерация тестов
"""

import os
import shutil
import json
import logging
from typing import Dict, Any, List, Optional
from pathlib import Path
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WhiteRabbitManager:
    """
    Управляет папкой white_rabbit: очистка, копирование шаблонов, генерация тестов
    """

    def __init__(self, base_path: str = "white_rabbit"):
        self.base_path = Path(base_path)
        self.templates_path = Path("local_services/neo-generator/templates")
        self.generated_files = []
        self.project_structure = {}

    def setup_project_from_core_data(
        self,
        project_name: str,
        adapted_data: Dict[str, Any],
        framework_config: Dict[str, Any],
    ) -> Path:
        """
        Создает полный проект в white_rabbit из данных core service

        Args:
            project_name: Название проекта
            adapted_data: Адаптированные данные от core service
            framework_config: Конфигурация фреймворка

        Returns:
            Путь к созданному проекту
        """
        logger.info(f"Создаем проект '{project_name}' в white_rabbit")

        try:
            # Шаг 1: Очищаем и создаем структуру папки white_rabbit
            project_path = self._setup_project_structure(project_name)

            # Шаг 2: Копируем шаблоны фреймворка
            self._copy_framework_templates(project_path, framework_config)

            # Шаг 3: Генерируем Page Objects
            self._generate_page_objects(project_path, adapted_data)

            # Шаг 4: Генерируем тестовые сценарии
            self._generate_test_scenarios(project_path, adapted_data)

            # Шаг 5: Генерируем конфигурационные файлы
            self._generate_configuration_files(
                project_path, adapted_data, framework_config
            )

            # Шаг 6: Генерируем Docker конфигурации
            self._generate_docker_configurations(project_path, framework_config)

            # Шаг 7: Генерируем CI/CD конфигурации
            self._generate_cicd_configurations(project_path, framework_config)

            # Шаг 8: Генерируем расширенные компоненты
            self._generate_enhanced_components(
                project_path, adapted_data, framework_config
            )

            # Шаг 9: Создаем README и документацию
            self._generate_documentation(project_path, adapted_data, framework_config)

            # Шаг 10: Создаем скрипты запуска
            self._generate_run_scripts(project_path, framework_config)

            logger.info(f"Проект '{project_name}' успешно создан в {project_path}")
            return project_path

        except Exception as e:
            logger.error(f"Ошибка создания проекта: {e}")
            raise

    def _setup_project_structure(self, project_name: str) -> Path:
        """Очищает и создает структуру папки white_rabbit"""
        logger.info("Настраиваем структуру проекта white_rabbit")

        project_path = self.base_path / project_name

        # Очищаем папку если она существует
        if project_path.exists():
            logger.info(f"Очищаем существующую папку {project_path}")
            shutil.rmtree(project_path)

        # Создаем базовую структуру проекта
        project_structure = {
            "tests/": {
                "unit/": {},
                "integration/": {},
                "load/": {},
                "security/": {},
                "e2e/": {},
                "fixtures/": {},
                "data/": {},
            },
            "pages/": {},
            "locators/": {},
            "utils/": {},
            "config/": {},
            "reports/": {"allure/": {}, "screenshots/": {}, "logs/": {}},
            "docker/": {},
            "scripts/": {},
            "docs/": {},
        }

        self._create_directory_structure(project_path, project_structure)
        self.project_structure = project_structure

        return project_path

    def _create_directory_structure(self, base_path: Path, structure: Dict[str, Any]):
        """Рекурсивно создает структуру директорий"""
        for name, subdirs in structure.items():
            dir_path = base_path / name
            dir_path.mkdir(parents=True, exist_ok=True)

            if isinstance(subdirs, dict):
                self._create_directory_structure(dir_path, subdirs)

    def _copy_framework_templates(
        self, project_path: Path, framework_config: Dict[str, Any]
    ):
        """Копирует шаблоны фреймворка"""
        logger.info("Копируем шаблоны фреймворка")

        framework_type = framework_config.get("framework_type", "enterprise")
        testing_frameworks = framework_config.get(
            "testing_frameworks", ["pytest", "selenium"]
        )

        # Копируем основные шаблоны фреймворка
        framework_templates = self.templates_path / "framework"

        if framework_templates.exists():
            # Копируем основные компоненты
            components_to_copy = [
                "core/",
                "config/",
                "utils/",
                "logging/",
                "docker/",
                "cicd/",
            ]

            for component in components_to_copy:
                src = framework_templates / component
                if src.exists():
                    dst = project_path / component
                    shutil.copytree(src, dst, dirs_exist_ok=True)
                    self.generated_files.append(str(dst))

        # Копируем специфичные для фреймворка шаблоны
        self._copy_framework_specific_templates(project_path, testing_frameworks)

    def _copy_framework_specific_templates(
        self, project_path: Path, testing_frameworks: List[str]
    ):
        """Копирует специфичные для фреймворка шаблоны"""

        for framework in testing_frameworks:
            if framework.lower() == "pytest":
                # Копируем pytest конфигурацию
                pytest_config = {
                    "pytest.ini": """
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    --strict-markers
    --strict-config
    --verbose
    --tb=short
    --alluredir=reports/allure
markers =
    unit: Unit tests
    integration: Integration tests
    load: Load tests
    security: Security tests
    e2e: End-to-end tests
    smoke: Smoke tests
    regression: Regression tests
"""
                }

                for filename, content in pytest_config.items():
                    file_path = project_path / filename
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(content.strip())
                    self.generated_files.append(str(file_path))

            elif framework.lower() == "selenium":
                # Копируем selenium конфигурацию
                selenium_config = {
                    "config/selenium_config.py": """
# Selenium Configuration
SELENIUM_CONFIG = {
    "browser": "chrome",
    "headless": False,
    "implicit_wait": 10,
    "page_load_timeout": 30,
    "script_timeout": 30,
    "selenium_hub_url": "http://selenium-hub:4444/wd/hub",
    "window_size": "1920,1080"
}
"""
                }

                for filename, content in selenium_config.items():
                    file_path = project_path / filename
                    file_path.parent.mkdir(parents=True, exist_ok=True)
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(content.strip())
                    self.generated_files.append(str(file_path))

    def _generate_page_objects(self, project_path: Path, adapted_data: Dict[str, Any]):
        """Генерирует Page Objects из адаптированных данных"""
        logger.info("Генерируем Page Objects")

        page_objects = adapted_data.get("page_objects", {})

        for pom_class, pom_data in page_objects.items():
            # Создаем файл Page Object
            page_object_content = self._create_page_object_content(pom_class, pom_data)

            # Сохраняем файл
            page_file = project_path / "pages" / f"{pom_class.lower()}.py"
            with open(page_file, "w", encoding="utf-8") as f:
                f.write(page_object_content)

            self.generated_files.append(str(page_file))
            logger.info(f"Создан Page Object: {pom_class}")

    def _create_page_object_content(
        self, pom_class: str, pom_data: Dict[str, Any]
    ) -> str:
        """Создает содержимое Page Object файла"""

        locators = pom_data.get("locators", [])
        methods = pom_data.get("methods", [])
        page_url = pom_data.get("page_url", "")

        # Создаем локаторы
        locators_code = ""
        for locator in locators:
            locators_code += (
                f'    {locator.name.upper()} = "{locator.primary_selector}"\n'
            )

        # Создаем методы
        methods_code = ""
        for method in methods:
            method_name = method.get("name", "")
            method_desc = method.get("description", "")
            method_params = method.get("parameters", [])
            method_locators = method.get("locators", [])

            params_str = ", ".join(method_params) if method_params else "self"
            if method_params:
                params_str = "self, " + params_str

            methods_code += f"""
    def {method_name}({params_str}):
        \"\"\"{method_desc}\"\"\"
        try:
"""

            for locator_name in method_locators:
                methods_code += f"            element = self.find_element(self.{locator_name.upper()})\n"
                methods_code += f"            return element\n"

            methods_code += f"""        except Exception as e:
            self.logger.error(f"Error in {method_name}: {{e}}")
            raise
"""

        return f'''"""
{pom_class} - Page Object Model
Generated by NEO Generator
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import logging


class {pom_class}(BasePage):
    """Page Object for {page_url}"""

    def __init__(self, driver):
        super().__init__(driver)
        self.logger = logging.getLogger(__name__)
        self.url = "{page_url}"
        
        # Locators
{locators_code}
    
    def navigate_to(self):
        """Navigate to this page"""
        self.driver.get(self.url)
        self.wait_for_page_load()
        return self

    def wait_for_page_load(self):
        """Wait for page to load completely"""
        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

{methods_code}
'''

    def _generate_test_scenarios(
        self, project_path: Path, adapted_data: Dict[str, Any]
    ):
        """Генерирует тестовые сценарии"""
        logger.info("Генерируем тестовые сценарии")

        test_scenarios = adapted_data.get("test_scenarios", {})

        for test_type, scenarios in test_scenarios.items():
            # Создаем файл тестов для каждого типа
            test_file_content = self._create_test_file_content(test_type, scenarios)

            test_file = project_path / "tests" / test_type / f"test_{test_type}.py"
            with open(test_file, "w", encoding="utf-8") as f:
                f.write(test_file_content)

            self.generated_files.append(str(test_file))
            logger.info(f"Созданы {test_type} тесты: {len(scenarios)} сценариев")

    def _create_test_file_content(self, test_type: str, scenarios: List[Any]) -> str:
        """Создает содержимое файла тестов"""

        # Импорты
        imports = """
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time
"""

        # Добавляем импорты Page Objects если есть
        page_imports = ""
        for scenario in scenarios:
            if hasattr(scenario, "page_url") and scenario.page_url:
                # Определяем Page Object класс
                page_class = self._get_page_object_class_name(scenario.page_url)
                page_imports += f"from pages.{page_class.lower()} import {page_class}\n"

        # Создаем тестовые методы
        test_methods = ""
        for i, scenario in enumerate(scenarios):
            test_name = scenario.name.replace(" ", "_").replace(":", "").lower()
            test_desc = scenario.description
            test_steps = scenario.steps
            validation_points = scenario.validation_points

            test_methods += f"""
    @pytest.mark.{test_type}
    @allure.feature("{test_type.title()} Tests")
    @allure.story("{test_desc}")
    def test_{test_name}(self, driver):
        \"\"\"{test_desc}\"\"\"
        with allure.step("Execute {test_name}"):
"""

            for step in test_steps:
                action = step.get("action", "")
                validation = step.get("validation", "")

                test_methods += f"""
            with allure.step("{action}"):
                # TODO: Implement {action}
                pass
"""

                if validation:
                    test_methods += f"""
            with allure.step("Validate: {validation}"):
                # TODO: Implement validation: {validation}
                pass
"""

        return f'''"""
{test_type.title()} Tests
Generated by NEO Generator
"""

{imports}
{page_imports}


class Test{test_type.title()}:
    """Test class for {test_type} tests"""

    def __init__(self):
        self.logger = logging.getLogger(__name__)

    @pytest.fixture(scope="class")
    def driver(self):
        """Setup driver for tests"""
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        driver = webdriver.Chrome(options=options)
        yield driver
        driver.quit()

{test_methods}
'''

    def _get_page_object_class_name(self, page_url: str) -> str:
        """Определяет имя Page Object класса по URL"""
        if not page_url:
            return "BasePage"

        if "://" in page_url:
            url_parts = page_url.split("://", 1)[1]
        else:
            url_parts = page_url

        if "/" in url_parts:
            path = url_parts.split("/", 1)[1]
        else:
            path = ""

        if not path or path == "":
            return "HomePage"

        path_parts = path.split("/")
        class_name_parts = []

        for part in path_parts:
            if part and not part.startswith("."):
                clean_part = "".join(
                    word.capitalize()
                    for word in part.replace("-", "_").replace(".", "_").split("_")
                )
                class_name_parts.append(clean_part)

        if class_name_parts:
            class_name = "".join(class_name_parts) + "Page"
        else:
            class_name = "BasePage"

        return class_name

    def _generate_configuration_files(
        self,
        project_path: Path,
        adapted_data: Dict[str, Any],
        framework_config: Dict[str, Any],
    ):
        """Генерирует конфигурационные файлы"""
        logger.info("Генерируем конфигурационные файлы")

        # .env файл
        env_content = f"""
# Environment Configuration
ENVIRONMENT=test
DEBUG=true
LOG_LEVEL=INFO

# Selenium Configuration
SELENIUM_HUB_URL=http://selenium-hub:4444/wd/hub
BROWSER=chrome
HEADLESS=false
WINDOW_SIZE=1920,1080

# Allure Configuration
ALLURE_SERVER_URL=http://allure-server:5050
ALLURE_RESULTS_DIR=reports/allure

# Test Data
TEST_DATA_PATH=tests/data/
SCREENSHOTS_PATH=reports/screenshots/
LOGS_PATH=reports/logs/

# Project Configuration
PROJECT_NAME={framework_config.get('project_name', 'NEO_Test_Project')}
TEST_TIMEOUT=30
PAGE_LOAD_TIMEOUT=30
IMPLICIT_WAIT=10
"""

        env_file = project_path / ".env"
        with open(env_file, "w", encoding="utf-8") as f:
            f.write(env_content.strip())
        self.generated_files.append(str(env_file))

        # requirements.txt
        requirements_content = """
# Test Framework Dependencies
pytest==7.4.3
pytest-html==4.1.1
pytest-xdist==3.3.1
pytest-allure-adaptor==2.13.2

# Selenium
selenium==4.15.2
webdriver-manager==4.0.1

# Allure
allure-pytest==2.13.2

# Utilities
python-dotenv==1.0.0
requests==2.31.0
"""

        requirements_file = project_path / "requirements.txt"
        with open(requirements_file, "w", encoding="utf-8") as f:
            f.write(requirements_content.strip())
        self.generated_files.append(str(requirements_file))

    def _generate_docker_configurations(
        self, project_path: Path, framework_config: Dict[str, Any]
    ):
        """Генерирует Docker конфигурации"""
        logger.info("Генерируем Docker конфигурации")

        # docker-compose.yml
        docker_compose_content = """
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
    # The orchestrator will run automatically via Dockerfile CMD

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
"""

        docker_compose_file = project_path / "docker-compose.yml"
        with open(docker_compose_file, "w", encoding="utf-8") as f:
            f.write(docker_compose_content.strip())
        self.generated_files.append(str(docker_compose_file))

        # Dockerfile
        dockerfile_content = """
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    wget \\
    unzip \\
    curl \\
    && rm -rf /var/lib/apt/lists/*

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
"""

        dockerfile = project_path / "Dockerfile"
        with open(dockerfile, "w", encoding="utf-8") as f:
            f.write(dockerfile_content.strip())
        self.generated_files.append(str(dockerfile))

    def _generate_cicd_configurations(
        self, project_path: Path, framework_config: Dict[str, Any]
    ):
        """Генерирует CI/CD конфигурации"""
        logger.info("Генерируем CI/CD конфигурации")

        # GitHub Actions
        github_actions_content = """
name: Test Automation Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        pytest tests/ --alluredir=reports/allure
    
    - name: Generate Allure Report
      uses: simple-elf/allure-report-action@master
      if: always()
      with:
        allure_results: reports/allure
        allure_report: allure-report
        gh_pages: gh-pages
"""

        github_actions_dir = project_path / ".github" / "workflows"
        github_actions_dir.mkdir(parents=True, exist_ok=True)

        github_actions_file = github_actions_dir / "test-automation.yml"
        with open(github_actions_file, "w", encoding="utf-8") as f:
            f.write(github_actions_content.strip())
        self.generated_files.append(str(github_actions_file))

    def _generate_documentation(
        self,
        project_path: Path,
        adapted_data: Dict[str, Any],
        framework_config: Dict[str, Any],
    ):
        """Генерирует документацию"""
        logger.info("Генерируем документацию")

        # README.md
        project_metadata = adapted_data.get("project_metadata", {})

        readme_content = f"""# {framework_config.get('project_name', 'NEO Test Project')}

## Описание

Автоматически сгенерированный проект тестирования с использованием NEO Generator.

## Статистика проекта

- **Страниц**: {project_metadata.get('total_pages', 0)}
- **Локаторов**: {project_metadata.get('total_locators', 0)}
- **Тестовых сценариев**: {project_metadata.get('total_scenarios', 0)}
- **Типы тестов**: {', '.join(project_metadata.get('test_types', []))}

## Структура проекта

```
{framework_config.get('project_name', 'NEO_Test_Project')}/
├── tests/                    # Тестовые сценарии
│   ├── unit/                # Unit тесты
│   ├── integration/         # Интеграционные тесты
│   ├── load/                # Нагрузочные тесты
│   ├── security/            # Тесты безопасности
│   ├── e2e/                 # End-to-end тесты
│   ├── fixtures/            # Фикстуры
│   └── data/                # Тестовые данные
├── pages/                   # Page Objects
├── locators/                # Локаторы
├── utils/                   # Утилиты
├── config/                  # Конфигурации
├── reports/                 # Отчеты
│   ├── allure/             # Allure отчеты
│   ├── screenshots/        # Скриншоты
│   └── logs/               # Логи
├── docker/                  # Docker конфигурации
├── scripts/                 # Скрипты запуска
└── docs/                    # Документация
```

## Запуск тестов

### Локально

```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск всех тестов
pytest tests/ --alluredir=reports/allure

# Запуск конкретного типа тестов
pytest tests/e2e/ --alluredir=reports/allure
```

### В Docker

```bash
# Запуск всех сервисов
docker-compose up --build

# Запуск только тестов
docker-compose run test-runner pytest tests/ --alluredir=reports/allure
```

### Типы тестов

- **Unit тесты**: `pytest tests/unit/ -m unit`
- **Integration тесты**: `pytest tests/integration/ -m integration`
- **Load тесты**: `pytest tests/load/ -m load`
- **Security тесты**: `pytest tests/security/ -m security`
- **E2E тесты**: `pytest tests/e2e/ -m e2e`

## Отчеты

Отчеты генерируются в папке `reports/`:
- **Allure отчеты**: `reports/allure/`
- **Скриншоты**: `reports/screenshots/`
- **Логи**: `reports/logs/`

## Конфигурация

Основные настройки находятся в файле `.env`:

```bash
# Selenium
SELENIUM_HUB_URL=http://selenium-hub:4444/wd/hub
BROWSER=chrome
HEADLESS=false

# Allure
ALLURE_SERVER_URL=http://allure-server:5050

# Таймауты
TEST_TIMEOUT=30
PAGE_LOAD_TIMEOUT=30
```

## Генерация

Этот проект был автоматически сгенерирован NEO Generator на основе анализа сайта и данных от Enhanced Core Service.

Дата генерации: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

        readme_file = project_path / "README.md"
        with open(readme_file, "w", encoding="utf-8") as f:
            f.write(readme_content.strip())
        self.generated_files.append(str(readme_file))

    def _generate_enhanced_components(
        self,
        project_path: Path,
        adapted_data: Dict[str, Any],
        framework_config: Dict[str, Any],
    ):
        """Генерирует расширенные компоненты (оркестратор, логирование, скриншоты)"""
        logger.info("Генерируем расширенные компоненты")

        # Генерируем тестовый оркестратор
        self._generate_test_orchestrator(project_path, framework_config)

        # Генерируем компоненты логирования
        self._generate_browser_logging_components(project_path)

        # Генерируем компоненты скриншотов
        self._generate_screenshot_components(project_path)

        # Генерируем интеграцию с Allure
        self._generate_allure_integration(project_path)

        # Генерируем базовый Page Object с логированием
        self._generate_base_page_with_logging(project_path)

    def _generate_test_orchestrator(
        self, project_path: Path, framework_config: Dict[str, Any]
    ):
        """Генерирует тестовый оркестратор внутри проекта"""
        logger.info("Генерируем тестовый оркестратор")

        # Читаем шаблон оркестратора
        orchestrator_template = (
            self.templates_path / "framework" / "core" / "test_orchestrator.py.j2"
        )

        if orchestrator_template.exists():
            with open(orchestrator_template, "r", encoding="utf-8") as f:
                orchestrator_content = f.read()
        else:
            # Fallback content if template doesn't exist
            orchestrator_content = self._get_fallback_orchestrator_content()

        # Сохраняем оркестратор в utils/
        orchestrator_file = project_path / "utils" / "test_orchestrator.py"
        with open(orchestrator_file, "w", encoding="utf-8") as f:
            f.write(orchestrator_content)

        self.generated_files.append(str(orchestrator_file))
        logger.info("✅ Тестовый оркестратор создан")

    def _generate_browser_logging_components(self, project_path: Path):
        """Генерирует компоненты браузерного логирования"""
        logger.info("Генерируем компоненты браузерного логирования")

        # Читаем шаблон browser_logger
        logger_template = (
            self.templates_path / "framework" / "core" / "browser_logger.py.j2"
        )

        if logger_template.exists():
            with open(logger_template, "r", encoding="utf-8") as f:
                logger_content = f.read()
        else:
            logger_content = self._get_fallback_browser_logger_content()

        # Сохраняем browser_logger в utils/
        logger_file = project_path / "utils" / "browser_logger.py"
        with open(logger_file, "w", encoding="utf-8") as f:
            f.write(logger_content)

        self.generated_files.append(str(logger_file))
        logger.info("✅ Компонент браузерного логирования создан")

    def _generate_screenshot_components(self, project_path: Path):
        """Генерирует компоненты скриншотов"""
        logger.info("Генерируем компоненты скриншотов")

        # Читаем шаблон screenshot_manager
        screenshot_template = (
            self.templates_path / "framework" / "core" / "screenshot_manager.py.j2"
        )

        if screenshot_template.exists():
            with open(screenshot_template, "r", encoding="utf-8") as f:
                screenshot_content = f.read()
        else:
            screenshot_content = self._get_fallback_screenshot_manager_content()

        # Сохраняем screenshot_manager в utils/
        screenshot_file = project_path / "utils" / "screenshot_manager.py"
        with open(screenshot_file, "w", encoding="utf-8") as f:
            f.write(screenshot_content)

        self.generated_files.append(str(screenshot_file))
        logger.info("✅ Компонент скриншотов создан")

    def _generate_allure_integration(self, project_path: Path):
        """Генерирует интеграцию с Allure"""
        logger.info("Генерируем интеграцию с Allure")

        # Читаем шаблон allure_integration
        allure_template = (
            self.templates_path / "framework" / "core" / "allure_integration.py.j2"
        )

        if allure_template.exists():
            with open(allure_template, "r", encoding="utf-8") as f:
                allure_content = f.read()
        else:
            allure_content = self._get_fallback_allure_integration_content()

        # Сохраняем allure_integration в utils/
        allure_file = project_path / "utils" / "allure_integration.py"
        with open(allure_file, "w", encoding="utf-8") as f:
            f.write(allure_content)

        self.generated_files.append(str(allure_file))
        logger.info("✅ Интеграция с Allure создана")

    def _generate_base_page_with_logging(self, project_path: Path):
        """Генерирует базовый Page Object с логированием"""
        logger.info("Генерируем базовый Page Object с логированием")

        # Читаем шаблон base_page_with_logging
        base_page_template = (
            self.templates_path / "framework" / "core" / "base_page_with_logging.py.j2"
        )

        if base_page_template.exists():
            with open(base_page_template, "r", encoding="utf-8") as f:
                base_page_content = f.read()
        else:
            base_page_content = self._get_fallback_base_page_content()

        # Сохраняем base_page_with_logging в utils/
        base_page_file = project_path / "utils" / "base_page_with_logging.py"
        with open(base_page_file, "w", encoding="utf-8") as f:
            f.write(base_page_content)

        self.generated_files.append(str(base_page_file))
        logger.info("✅ Базовый Page Object с логированием создан")

    def _generate_run_scripts(
        self, project_path: Path, framework_config: Dict[str, Any]
    ):
        """Генерирует скрипты запуска"""
        logger.info("Генерируем скрипты запуска")

        # run_tests.sh
        run_tests_content = """#!/bin/bash

# NEO Test Runner Script
# Generated by NEO Generator

set -e

echo "Starting NEO Test Execution..."

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Create reports directory
mkdir -p reports/allure reports/screenshots reports/logs

# Run tests in sequence
echo "Running Unit Tests..."
pytest tests/unit/ --alluredir=reports/allure -m unit || true

echo "Running Integration Tests..."
pytest tests/integration/ --alluredir=reports/allure -m integration || true

echo "Running Load Tests..."
pytest tests/load/ --alluredir=reports/allure -m load || true

echo "Running Security Tests..."
pytest tests/security/ --alluredir=reports/allure -m security || true

echo "Running E2E Tests..."
pytest tests/e2e/ --alluredir=reports/allure -m e2e || true

echo "Test execution completed!"
echo "Reports available in reports/allure/"
"""

        scripts_dir = project_path / "scripts"
        scripts_dir.mkdir(parents=True, exist_ok=True)

        run_tests_file = scripts_dir / "run_tests.sh"
        with open(run_tests_file, "w", encoding="utf-8") as f:
            f.write(run_tests_content.strip())

        # Делаем файл исполняемым
        os.chmod(run_tests_file, 0o755)
        self.generated_files.append(str(run_tests_file))

        # run_tests.py
        run_tests_py_content = """
#!/usr/bin/env python3
\"\"\"
NEO Test Runner Script
Generated by NEO Generator
Uses the enhanced test orchestrator for execution
\"\"\"

import os
import sys
import asyncio
from pathlib import Path

# Add utils to path
sys.path.append(str(Path(__file__).parent.parent / "utils"))

from test_orchestrator import TestOrchestrator

def main():
    \"\"\"Main test runner function\"\"\"
    print("🚀 Starting NEO Test Execution with Enhanced Orchestrator...")
    
    # Load environment variables
    env_file = Path(".env")
    if env_file.exists():
        print("📄 Loading environment variables from .env")
        # Load environment variables
        with open(env_file, 'r') as f:
            for line in f:
                if line.strip() and not line.startswith('#'):
                    key, value = line.strip().split('=', 1)
                    os.environ[key] = value
    
    # Create reports directory
    reports_dir = Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)
    (reports_dir / "allure").mkdir(exist_ok=True)
    (reports_dir / "screenshots").mkdir(exist_ok=True)
    (reports_dir / "logs").mkdir(exist_ok=True)
    
    # Configuration for orchestrator
    config = {
        'test_execution_order': os.getenv('TEST_EXECUTION_ORDER', 'unit,integration,load,security,e2e').split(','),
        'parallel_execution': os.getenv('PARALLEL_EXECUTION', 'true').lower() == 'true',
        'browser_logging': os.getenv('BROWSER_LOGGING', 'true').lower() == 'true',
        'backend_logging': os.getenv('BACKEND_LOGGING', 'true').lower() == 'true',
        'screenshot_on_failure': os.getenv('SCREENSHOT_ON_FAILURE', 'true').lower() == 'true'
    }
    
    # Initialize and run orchestrator
    orchestrator = TestOrchestrator(Path.cwd(), config)
    
    try:
        # Run all tests
        final_report = asyncio.run(orchestrator.run_all_tests())
        
        # Print final summary
        print(f"\\n📊 Test execution completed!")
        print(f"Overall Status: {final_report['overall_status'].upper()}")
        print(f"Total Tests: {final_report['totals']['tests_run']}")
        print(f"Passed: {final_report['totals']['tests_passed']}")
        print(f"Failed: {final_report['totals']['tests_failed']}")
        print(f"Success Rate: {final_report['totals']['success_rate']:.1f}%")
        print(f"Duration: {final_report['execution_time']['total_duration']:.2f}s")
        print(f"📁 Reports available in reports/")
        print(f"📊 Allure reports: reports/allure/")
        print(f"📸 Screenshots: reports/screenshots/")
        print(f"📝 Logs: reports/logs/")
        
        # Exit with appropriate code
        if final_report['overall_status'] == 'passed':
            print("🎉 All tests completed successfully!")
            return 0
        elif final_report['overall_status'] == 'no_tests':
            print("⚠️ No tests were executed")
            return 2
        else:
            print("💥 Some tests failed")
            return 1
            
    except Exception as e:
        print(f"💥 Test execution failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
"""

        run_tests_py_file = scripts_dir / "run_tests.py"
        with open(run_tests_py_file, "w", encoding="utf-8") as f:
            f.write(run_tests_py_content.strip())

        os.chmod(run_tests_py_file, 0o755)
        self.generated_files.append(str(run_tests_py_file))

    def get_generated_files(self) -> List[str]:
        """Возвращает список созданных файлов"""
        return self.generated_files

    def get_project_structure(self) -> Dict[str, Any]:
        """Возвращает структуру проекта"""
        return self.project_structure

    def cleanup_project(self, project_name: str):
        """Очищает проект"""
        project_path = self.base_path / project_name
        if project_path.exists():
            shutil.rmtree(project_path)
            logger.info(f"Проект {project_name} очищен")


# Пример использования
if __name__ == "__main__":
    # Тестируем WhiteRabbitManager
    manager = WhiteRabbitManager()

    # Пример данных
    sample_adapted_data = {
        "project_metadata": {
            "total_pages": 2,
            "total_locators": 5,
            "total_scenarios": 8,
            "test_types": ["unit", "integration", "e2e"],
        },
        "page_objects": {
            "LoginPage": {
                "class_name": "LoginPage",
                "page_url": "https://example.com/login",
                "locators": [],
                "methods": [],
                "criticality": "high",
            }
        },
        "test_scenarios": {"e2e": [], "unit": [], "integration": []},
    }

    sample_framework_config = {
        "project_name": "TestProject",
        "framework_type": "enterprise",
        "testing_frameworks": ["pytest", "selenium"],
    }

    # Создаем проект
    project_path = manager.setup_project_from_core_data(
        "test_project", sample_adapted_data, sample_framework_config
    )

    print(f"Проект создан: {project_path}")
    print(f"Создано файлов: {len(manager.get_generated_files())}")
