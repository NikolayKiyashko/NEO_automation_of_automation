"""
NEO Core - Enhanced AI Analyzer Module
Расширенный AI анализатор для комплексного анализа сайта и создания тестовых сценариев
"""

import os
import json
import logging
from typing import Dict, Any, List, Optional, Tuple
from pathlib import Path
from .existing_framework_analyzer import ExistingFrameworkAnalyzer, FrameworkAnalysis
from .requirements_version_manager import RequirementsVersionManager, ChangeImpact
from datetime import datetime
from dataclasses import dataclass, asdict

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class PageStructure:
    """Структура страницы"""

    url: str
    title: str
    elements: List[Dict[str, Any]]
    user_flows: List[str]
    criticality: str
    dependencies: List[str]


@dataclass
class UserFlow:
    """Пользовательский поток"""

    name: str
    description: str
    steps: List[Dict[str, Any]]
    validation_points: List[str]
    test_priority: str
    user_role: str


@dataclass
class UniqueLocator:
    """Уникальный локатор"""

    name: str
    description: str
    primary_selector: str
    backup_selectors: List[str]
    element_type: str
    page_url: str
    confidence_score: float


@dataclass
class TestScenario:
    """Тестовый сценарий"""

    name: str
    description: str
    type: str  # e2e, unit, integration, load, security
    steps: List[Dict[str, Any]]
    validation_points: List[str]
    test_data: Dict[str, Any]
    priority: str


class EnhancedAIAnalyzer:
    """Расширенный AI анализатор для комплексного анализа сайта"""

    def __init__(self):
        self.analysis_cache = {}
        self.analysis_rules = self._load_enhanced_analysis_rules()
        self.locator_counter = 0

    def _load_enhanced_analysis_rules(self) -> Dict[str, Any]:
        """Загружает расширенные правила анализа"""
        return {
            "critical_paths": [
                "User Authentication",
                "User Registration",
                "Main Navigation",
                "Core Functionality",
                "Data Input/Output",
                "Search and Filter",
                "User Profile Management",
                "Payment Processing",
                "File Upload/Download",
                "User Communication",
            ],
            "user_roles": [
                "Guest User",
                "Registered User",
                "Admin User",
                "Moderator",
                "Premium User",
                "Business User",
            ],
            "element_priorities": {
                "forms": "high",
                "buttons": "high",
                "inputs": "high",
                "links": "medium",
                "navigation": "high",
                "content_areas": "medium",
                "api_endpoints": "high",
            },
            "test_scenario_types": {
                "e2e": {
                    "description": "End-to-End user journey tests",
                    "priority": "high",
                    "coverage_target": 0.9,
                },
                "unit": {
                    "description": "Individual component tests",
                    "priority": "medium",
                    "coverage_target": 0.8,
                },
                "integration": {
                    "description": "API and component integration tests",
                    "priority": "high",
                    "coverage_target": 0.95,
                },
                "load": {
                    "description": "Performance and load tests",
                    "priority": "medium",
                    "coverage_target": 0.7,
                },
                "security": {
                    "description": "Security vulnerability tests",
                    "priority": "high",
                    "coverage_target": 0.9,
                },
            },
            "locator_strategies": [
                "id",
                "name",
                "css_class",
                "xpath",
                "text_content",
                "data_attributes",
                "role",
                "aria_labels",
            ],
        }

    def analyze_comprehensive_site_data(
        self,
        parser_data: Dict[str, Any],
        user_documentation: Optional[Dict[str, Any]] = None,
        test_data: Optional[Dict[str, Any]] = None,
        existing_framework_path: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Комплексный анализ данных сайта

        Args:
            parser_data: Данные от парсера
            user_documentation: Документация пользователя
            test_data: Тестовые данные пользователя
            existing_framework_path: Путь к существующему фреймворку для анализа

        Returns:
            Полный анализ сайта с тестовыми сценариями
        """
        logger.info("Начинаем комплексный анализ сайта")

        try:
            # Этап 1: Анализ структуры сайта
            site_structure = self._build_comprehensive_site_structure(parser_data)

            # Этап 2: Создание пользовательских потоков
            user_flows = self._generate_user_flows(site_structure, parser_data)

            # Этап 3: Создание уникальных локаторов
            unique_locators = self._generate_unique_locators(parser_data)

            # Этап 4: Генерация тестовых сценариев
            test_scenarios = self._generate_comprehensive_test_scenarios(
                site_structure, user_flows, unique_locators, parser_data
            )

            # Этап 5: Создание правил валидации
            validation_rules = self._extract_validation_rules(parser_data)

            # Этап 6: Анализ существующего фреймворка (если предоставлен)
            existing_framework_data = None
            if existing_framework_path:
                existing_framework_data = self._analyze_existing_framework(
                    existing_framework_path
                )
                if existing_framework_data:
                    self._integrate_existing_framework(
                        test_scenarios,
                        validation_rules,
                        unique_locators,
                        existing_framework_data,
                    )

            # Этап 7: Интеграция с документацией пользователя
            if user_documentation:
                self._integrate_user_documentation(
                    test_scenarios, validation_rules, user_documentation
                )

            # Этап 8: Интеграция с тестовыми данными
            if test_data:
                self._integrate_test_data(test_scenarios, test_data)

            # Подсчитываем статистику дедупликации
            deduplication_stats = self._calculate_deduplication_stats(test_scenarios)

            result = {
                "status": "success",
                "analysis_timestamp": datetime.now().isoformat(),
                "site_structure": asdict(site_structure),
                "user_flows": [asdict(flow) for flow in user_flows],
                "unique_locators": [asdict(locator) for locator in unique_locators],
                "test_scenarios": [asdict(scenario) for scenario in test_scenarios],
                "validation_rules": validation_rules,
                "existing_framework_data": existing_framework_data,
                "analysis_metadata": {
                    "total_pages": len(site_structure.pages),
                    "total_elements": sum(
                        len(page.elements) for page in site_structure.pages
                    ),
                    "total_locators": len(unique_locators),
                    "total_scenarios": len(test_scenarios),
                    "coverage_analysis": self._calculate_coverage_metrics(
                        site_structure, test_scenarios
                    ),
                    "deduplication_stats": deduplication_stats,
                    "existing_framework_analyzed": existing_framework_data is not None,
                },
            }

            logger.info(
                f"Комплексный анализ завершен: {len(test_scenarios)} сценариев создано"
            )
            return result

        except Exception as e:
            logger.error(f"Ошибка комплексного анализа: {e}")
            return self._create_fallback_analysis(parser_data, str(e))

    def _build_comprehensive_site_structure(
        self, parser_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Создает комплексную структуру сайта"""
        logger.info("Строим комплексную структуру сайта")

        data = parser_data.get("data", {})

        # Группируем элементы по страницам
        pages = {}
        for element_type, elements in data.items():
            for element in elements:
                page_url = element.get("url", "unknown")
                if page_url not in pages:
                    pages[page_url] = {
                        "url": page_url,
                        "title": element.get("page_title", "Unknown Page"),
                        "elements": [],
                        "user_flows": [],
                        "criticality": "medium",
                        "dependencies": [],
                    }

                # Добавляем элемент с типом
                element_with_type = element.copy()
                element_with_type["element_type"] = element_type
                pages[page_url]["elements"].append(element_with_type)

        # Определяем критические пути
        critical_paths = self._identify_critical_paths(pages)

        # Определяем пользовательские потоки
        user_flows = self._identify_user_flows(pages, data)

        return {
            "pages": list(pages.values()),
            "critical_paths": critical_paths,
            "user_flows": user_flows,
            "site_metadata": {
                "total_pages": len(pages),
                "total_elements": sum(len(page["elements"]) for page in pages.values()),
                "critical_pages": len(
                    [p for p in pages.values() if p["criticality"] == "high"]
                ),
            },
        }

    def _identify_critical_paths(self, pages: Dict[str, Any]) -> List[str]:
        """Определяет критические пути на сайте"""
        critical_paths = []

        # Анализируем страницы на предмет критичности
        for page_url, page_data in pages.items():
            elements = page_data["elements"]

            # Проверяем наличие критических элементов
            has_login_form = any(
                elem.get("element_type") == "forms"
                and "login" in elem.get("text_content", "").lower()
                for elem in elements
            )

            has_payment_form = any(
                elem.get("element_type") == "forms"
                and any(
                    keyword in elem.get("text_content", "").lower()
                    for keyword in ["payment", "checkout", "buy", "purchase"]
                )
                for elem in elements
            )

            has_registration = any(
                elem.get("element_type") == "forms"
                and "register" in elem.get("text_content", "").lower()
                for elem in elements
            )

            # Определяем критичность
            if has_login_form or has_payment_form or has_registration:
                critical_paths.append(
                    {
                        "path": page_url,
                        "reason": "Contains critical functionality",
                        "elements": [
                            elem["element_type"]
                            for elem in elements
                            if elem.get("element_type") in ["forms", "buttons"]
                        ],
                        "priority": "high",
                    }
                )
                pages[page_url]["criticality"] = "high"

        return critical_paths

    def _identify_user_flows(
        self, pages: Dict[str, Any], data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Определяет пользовательские потоки"""
        user_flows = []

        # Поток аутентификации
        auth_flow = self._create_authentication_flow(pages, data)
        if auth_flow:
            user_flows.append(auth_flow)

        # Поток регистрации
        registration_flow = self._create_registration_flow(pages, data)
        if registration_flow:
            user_flows.append(registration_flow)

        # Основной пользовательский поток
        main_flow = self._create_main_user_flow(pages, data)
        if main_flow:
            user_flows.append(main_flow)

        return user_flows

    def _create_authentication_flow(
        self, pages: Dict[str, Any], data: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Создает поток аутентификации"""
        login_forms = []
        for page_url, page_data in pages.items():
            for element in page_data["elements"]:
                if element.get("element_type") == "forms" and any(
                    keyword in element.get("text_content", "").lower()
                    for keyword in ["login", "sign in", "authenticate"]
                ):
                    login_forms.append({"page": page_url, "element": element})

        if login_forms:
            return {
                "name": "User Authentication Flow",
                "description": "Complete user login process",
                "steps": [
                    {
                        "step": 1,
                        "action": "Navigate to login page",
                        "page": login_forms[0]["page"],
                        "validation": "Login form is visible",
                    },
                    {
                        "step": 2,
                        "action": "Enter credentials",
                        "elements": ["username_input", "password_input"],
                        "validation": "Fields accept input",
                    },
                    {
                        "step": 3,
                        "action": "Submit login form",
                        "elements": ["login_button"],
                        "validation": "Form submission successful",
                    },
                    {
                        "step": 4,
                        "action": "Verify successful login",
                        "validation": "User redirected to dashboard",
                    },
                ],
                "user_role": "Registered User",
                "test_priority": "critical",
            }
        return None

    def _create_registration_flow(
        self, pages: Dict[str, Any], data: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Создает поток регистрации"""
        registration_forms = []
        for page_url, page_data in pages.items():
            for element in page_data["elements"]:
                if element.get("element_type") == "forms" and any(
                    keyword in element.get("text_content", "").lower()
                    for keyword in ["register", "sign up", "create account"]
                ):
                    registration_forms.append({"page": page_url, "element": element})

        if registration_forms:
            return {
                "name": "User Registration Flow",
                "description": "New user account creation process",
                "steps": [
                    {
                        "step": 1,
                        "action": "Navigate to registration page",
                        "page": registration_forms[0]["page"],
                        "validation": "Registration form is visible",
                    },
                    {
                        "step": 2,
                        "action": "Fill registration form",
                        "elements": [
                            "email_input",
                            "password_input",
                            "confirm_password_input",
                        ],
                        "validation": "Form validation works correctly",
                    },
                    {
                        "step": 3,
                        "action": "Submit registration form",
                        "elements": ["register_button"],
                        "validation": "Account creation successful",
                    },
                    {
                        "step": 4,
                        "action": "Verify account creation",
                        "validation": "User receives confirmation",
                    },
                ],
                "user_role": "Guest User",
                "test_priority": "high",
            }
        return None

    def _create_main_user_flow(
        self, pages: Dict[str, Any], data: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Создает основной пользовательский поток"""
        # Определяем главную страницу и основные функции
        main_pages = [page for page in pages.values() if page["criticality"] == "high"]

        if main_pages:
            return {
                "name": "Main User Journey",
                "description": "Primary user interaction flow",
                "steps": [
                    {
                        "step": 1,
                        "action": "Navigate to main page",
                        "page": main_pages[0]["url"],
                        "validation": "Main page loads correctly",
                    },
                    {
                        "step": 2,
                        "action": "Explore main navigation",
                        "elements": ["main_navigation"],
                        "validation": "Navigation works correctly",
                    },
                    {
                        "step": 3,
                        "action": "Interact with main functionality",
                        "elements": ["primary_buttons", "main_forms"],
                        "validation": "Core features are accessible",
                    },
                ],
                "user_role": "All Users",
                "test_priority": "high",
            }
        return None

    def _generate_unique_locators(
        self, parser_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Генерирует уникальные именованные локаторы"""
        logger.info("Генерируем уникальные локаторы")

        locators = []
        data = parser_data.get("data", {})

        for element_type, elements in data.items():
            for element in elements:
                locator = self._create_unique_locator(element, element_type)
                if locator:
                    locators.append(locator)

        # Удаляем дубликаты и проверяем уникальность
        unique_locators = self._ensure_locator_uniqueness(locators)

        logger.info(f"Создано {len(unique_locators)} уникальных локаторов")
        return unique_locators

    def _create_unique_locator(
        self, element: Dict[str, Any], element_type: str
    ) -> Optional[Dict[str, Any]]:
        """Создает уникальный локатор для элемента"""
        # Генерируем имя локатора на основе элемента
        locator_name = self._generate_locator_name(element, element_type)

        if not locator_name:
            return None

        # Создаем иерархию локаторов
        selectors = self._create_locator_hierarchy(element)

        if not selectors:
            return None

        return {
            "name": locator_name,
            "description": self._generate_locator_description(element),
            "primary_selector": selectors[0],
            "backup_selectors": selectors[1:],
            "element_type": element_type,
            "page_url": element.get("url", "unknown"),
            "confidence_score": self._calculate_locator_confidence(element, selectors),
        }

    def _generate_locator_name(self, element: Dict[str, Any], element_type: str) -> str:
        """Генерирует имя локатора"""
        # Используем ID если есть
        if element.get("attributes", {}).get("id"):
            return element["attributes"]["id"].replace("-", "_").replace(" ", "_")

        # Используем name если есть
        if element.get("attributes", {}).get("name"):
            return element["attributes"]["name"].replace("-", "_").replace(" ", "_")

        # Используем текст содержимого
        text_content = element.get("text_content", "").strip()
        if text_content:
            # Очищаем текст и создаем имя
            clean_text = "".join(c for c in text_content if c.isalnum() or c.isspace())
            words = clean_text.split()[:3]  # Берем первые 3 слова
            name = "_".join(words).lower()
            if name:
                return f"{element_type}_{name}"

        # Используем тип элемента с счетчиком
        self.locator_counter += 1
        return f"{element_type}_{self.locator_counter}"

    def _create_locator_hierarchy(self, element: Dict[str, Any]) -> List[str]:
        """Создает иерархию локаторов для элемента"""
        selectors = []
        attributes = element.get("attributes", {})

        # 1. ID (высший приоритет)
        if attributes.get("id"):
            selectors.append(f"#{attributes['id']}")

        # 2. Name
        if attributes.get("name"):
            element_type = element.get("element_type", "div")
            selectors.append(f"{element_type}[name='{attributes['name']}']")

        # 3. CSS классы
        if attributes.get("class"):
            classes = (
                " ".join(attributes["class"])
                if isinstance(attributes["class"], list)
                else attributes["class"]
            )
            selectors.append(f".{classes}")

        # 4. XPath (из данных парсера)
        if element.get("xpath"):
            selectors.append(element["xpath"])

        # 5. Текстовое содержимое
        text_content = element.get("text_content", "").strip()
        if text_content and len(text_content) < 50:  # Только для короткого текста
            element_type = element.get("element_type", "div")
            selectors.append(f"//{element_type}[contains(text(), '{text_content}')]")

        return selectors

    def _generate_locator_description(self, element: Dict[str, Any]) -> str:
        """Генерирует описание локатора"""
        text_content = element.get("text_content", "").strip()
        element_type = element.get("element_type", "element")

        if text_content:
            return f"{element_type} with text: {text_content[:50]}..."

        attributes = element.get("attributes", {})
        if attributes.get("id"):
            return f"{element_type} with id: {attributes['id']}"
        if attributes.get("name"):
            return f"{element_type} with name: {attributes['name']}"

        return f"{element_type} element"

    def _calculate_locator_confidence(
        self, element: Dict[str, Any], selectors: List[str]
    ) -> float:
        """Вычисляет уверенность в локаторе"""
        confidence = 0.0

        # ID дает высокую уверенность
        if element.get("attributes", {}).get("id"):
            confidence += 0.4

        # Name дает среднюю уверенность
        if element.get("attributes", {}).get("name"):
            confidence += 0.3

        # CSS классы дают среднюю уверенность
        if element.get("attributes", {}).get("class"):
            confidence += 0.2

        # Текстовое содержимое дает низкую уверенность
        if element.get("text_content", "").strip():
            confidence += 0.1

        return min(confidence, 1.0)

    def _ensure_locator_uniqueness(
        self, locators: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Обеспечивает уникальность имен локаторов"""
        unique_locators = []
        used_names = set()

        for locator in locators:
            original_name = locator["name"]
            name = original_name
            counter = 1

            while name in used_names:
                name = f"{original_name}_{counter}"
                counter += 1

            locator["name"] = name
            used_names.add(name)
            unique_locators.append(locator)

        return unique_locators

    def _generate_comprehensive_test_scenarios(
        self,
        site_structure: Dict[str, Any],
        user_flows: List[Dict[str, Any]],
        unique_locators: List[Dict[str, Any]],
        parser_data: Dict[str, Any],
    ) -> List[Dict[str, Any]]:
        """Генерирует комплексные тестовые сценарии"""
        logger.info("Генерируем комплексные тестовые сценарии")

        scenarios = []

        # E2E сценарии
        e2e_scenarios = self._generate_e2e_scenarios(user_flows, unique_locators)
        scenarios.extend(e2e_scenarios)

        # Unit тесты
        unit_scenarios = self._generate_unit_scenarios(parser_data, unique_locators)
        scenarios.extend(unit_scenarios)

        # Интеграционные тесты
        integration_scenarios = self._generate_integration_scenarios(parser_data)
        scenarios.extend(integration_scenarios)

        # Нагрузочные тесты
        load_scenarios = self._generate_load_scenarios(site_structure)
        scenarios.extend(load_scenarios)

        # Тесты безопасности
        security_scenarios = self._generate_security_scenarios(parser_data)
        scenarios.extend(security_scenarios)

        logger.info(f"Создано {len(scenarios)} тестовых сценариев")
        return scenarios

    def _generate_e2e_scenarios(
        self, user_flows: List[Dict[str, Any]], unique_locators: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Генерирует E2E сценарии"""
        scenarios = []

        for flow in user_flows:
            scenario = {
                "name": f"E2E: {flow['name']}",
                "description": f"End-to-end test for {flow['description']}",
                "type": "e2e",
                "steps": flow["steps"],
                "validation_points": [
                    step["validation"] for step in flow["steps"] if "validation" in step
                ],
                "test_data": {
                    "user_role": flow["user_role"],
                    "test_credentials": "test_user_credentials",
                },
                "priority": flow["test_priority"],
            }
            scenarios.append(scenario)

        return scenarios

    def _generate_unit_scenarios(
        self, parser_data: Dict[str, Any], unique_locators: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Генерирует Unit тесты"""
        scenarios = []
        data = parser_data.get("data", {})

        # Тесты для форм
        for form in data.get("forms", []):
            scenario = {
                "name": f"Unit: Form Validation - {form.get('id', 'form')}",
                "description": f"Unit tests for form validation on {form.get('url', 'unknown page')}",
                "type": "unit",
                "steps": [
                    {
                        "step": 1,
                        "action": "Test required field validation",
                        "element": f"{form.get('id', 'form')}_validation",
                        "validation": "Required fields show error when empty",
                    },
                    {
                        "step": 2,
                        "action": "Test input format validation",
                        "element": f"{form.get('id', 'form')}_format",
                        "validation": "Invalid formats are rejected",
                    },
                ],
                "validation_points": ["Form validation rules work correctly"],
                "test_data": {"form_data": "test_form_data"},
                "priority": "medium",
            }
            scenarios.append(scenario)

        return scenarios

    def _generate_integration_scenarios(
        self, parser_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Генерирует интеграционные тесты"""
        scenarios = []
        data = parser_data.get("data", {})

        # Тесты для API эндпоинтов
        for endpoint in data.get("api_endpoints", []):
            scenario = {
                "name": f"Integration: API Test - {endpoint.get('url', 'endpoint')}",
                "description": f"Integration test for API endpoint {endpoint.get('method', 'GET')} {endpoint.get('url', '')}",
                "type": "integration",
                "steps": [
                    {
                        "step": 1,
                        "action": f"Send {endpoint.get('method', 'GET')} request",
                        "endpoint": endpoint.get("url", ""),
                        "validation": "Response status is 200",
                    },
                    {
                        "step": 2,
                        "action": "Validate response format",
                        "validation": "Response matches expected schema",
                    },
                ],
                "validation_points": ["API responds correctly", "Data format is valid"],
                "test_data": {"api_data": "test_api_data"},
                "priority": "high",
            }
            scenarios.append(scenario)

        return scenarios

    def _generate_load_scenarios(
        self, site_structure: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Генерирует нагрузочные тесты"""
        scenarios = []

        # Нагрузочный тест для критических путей
        for path in site_structure.get("critical_paths", []):
            scenario = {
                "name": f"Load Test: {path.get('path', 'Critical Path')}",
                "description": f"Load testing for critical path: {path.get('reason', '')}",
                "type": "load",
                "steps": [
                    {
                        "step": 1,
                        "action": "Simulate concurrent users",
                        "load_profile": "1000 users over 5 minutes",
                        "validation": "Response time < 2 seconds",
                    }
                ],
                "validation_points": [
                    "Response time remains acceptable",
                    "Error rate stays below 1%",
                    "System remains stable",
                ],
                "test_data": {"load_profile": "standard_load_profile"},
                "priority": "medium",
            }
            scenarios.append(scenario)

        return scenarios

    def _generate_security_scenarios(
        self, parser_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Генерирует тесты безопасности"""
        scenarios = []
        data = parser_data.get("data", {})

        # Тесты безопасности для форм
        for form in data.get("forms", []):
            if "login" in form.get("text_content", "").lower():
                scenario = {
                    "name": f"Security: Login Form Security - {form.get('id', 'login_form')}",
                    "description": f"Security tests for login form on {form.get('url', 'unknown page')}",
                    "type": "security",
                    "steps": [
                        {
                            "step": 1,
                            "action": "Test SQL injection",
                            "element": f"{form.get('id', 'form')}_sql_injection",
                            "validation": "SQL injection attempts are blocked",
                        },
                        {
                            "step": 2,
                            "action": "Test XSS protection",
                            "element": f"{form.get('id', 'form')}_xss",
                            "validation": "XSS attempts are sanitized",
                        },
                    ],
                    "validation_points": [
                        "Form is protected against common attacks",
                        "Input sanitization works correctly",
                    ],
                    "test_data": {"security_test_data": "malicious_inputs"},
                    "priority": "high",
                }
                scenarios.append(scenario)

        return scenarios

    def _extract_validation_rules(self, parser_data: Dict[str, Any]) -> Dict[str, Any]:
        """Извлекает правила валидации из данных парсера"""
        validation_rules = {
            "form_validation": [],
            "business_rules": [],
            "technical_requirements": [],
            "analyst_requirements": [],
            "testing_requirements": [],
            "security_requirements": [],
            "compliance_requirements": [],
            "performance_requirements": [],
        }

        data = parser_data.get("data", {})

        # Правила валидации для форм
        for form in data.get("forms", []):
            if form.get("validation_rules"):
                validation_rules["form_validation"].append(
                    {
                        "form_id": form.get("id", "unknown"),
                        "rules": form["validation_rules"],
                        "page": form.get("url", "unknown"),
                    }
                )

        # Бизнес-правила из интеллектуального анализа
        intelligence = parser_data.get("intelligence", {})
        if intelligence.get("business_logic_insights"):
            validation_rules["business_rules"].extend(
                intelligence["business_logic_insights"].get("rules", [])
            )

        # Требования безопасности
        if intelligence.get("security_assessment"):
            security_assessment = intelligence["security_assessment"]
            validation_rules["security_requirements"].append(
                {
                    "authentication_required": security_assessment.get(
                        "authentication_forms", []
                    ),
                    "csrf_protection": security_assessment.get(
                        "csrf_protection", False
                    ),
                    "security_headers": security_assessment.get("security_headers", {}),
                }
            )

        return validation_rules

    def _integrate_user_documentation(
        self,
        test_scenarios: List[Dict[str, Any]],
        validation_rules: Dict[str, Any],
        user_documentation: Dict[str, Any],
    ):
        """Интегрирует пользовательскую документацию с сохранением всех требований"""
        logger.info(
            "Интегрируем пользовательскую документацию с сохранением требований"
        )

        # Обрабатываем разные типы документов
        self._process_analytical_docs(user_documentation, validation_rules)
        self._process_technical_docs(user_documentation, validation_rules)
        self._process_test_docs(user_documentation, validation_rules)

        # Обрабатываем общие требования (для обратной совместимости)
        if user_documentation.get("requirements"):
            validation_rules["business_rules"].extend(
                user_documentation["requirements"]
            )

        # Обновляем тестовые сценарии на основе документации
        if user_documentation.get("test_scenarios"):
            for doc_scenario in user_documentation["test_scenarios"]:
                # Проверяем на точное дублирование (100% совпадение шагов)
                exact_duplicate_info = self._check_exact_scenario_duplicate(
                    doc_scenario, test_scenarios
                )

                if exact_duplicate_info["is_exact_duplicate"]:
                    # Обогащаем AI-сценарий дополнительными проверками от пользователя
                    self._enrich_ai_scenario_with_user_requirements(
                        test_scenarios[exact_duplicate_info["index"]], doc_scenario
                    )
                    logger.info(
                        f"Обогащен AI-сценарий пользовательскими требованиями: {doc_scenario.get('name', 'Unknown')}"
                    )
                else:
                    # Проверяем на совпадение нейминга
                    naming_conflict_info = self._check_naming_conflict(
                        doc_scenario, test_scenarios
                    )

                    if naming_conflict_info["has_naming_conflict"]:
                        # Переименовываем AI-сценарии с конфликтующими именами
                        self._rename_ai_scenarios_with_conflicts(
                            test_scenarios, doc_scenario.get("name", "")
                        )
                        logger.info(
                            f"Переименованы AI-сценарии из-за конфликта с: {doc_scenario.get('name', 'Unknown')}"
                        )

                    # Добавляем пользовательский сценарий БЕЗ ИЗМЕНЕНИЙ (с оригинальным именем)
                    test_scenarios.append(
                        {
                            "name": doc_scenario.get(
                                "name", "Unknown"
                            ),  # Оригинальное имя пользователя
                            "description": doc_scenario.get("description", ""),
                            "type": doc_scenario.get("type", "e2e"),
                            "steps": doc_scenario.get(
                                "steps", []
                            ),  # 100% сохранение шагов
                            "validation_points": doc_scenario.get(
                                "validation_points", []
                            ),  # 100% сохранение валидаций
                            "test_data": doc_scenario.get(
                                "test_data", {}
                            ),  # 100% сохранение данных
                            "priority": doc_scenario.get(
                                "priority", "medium"
                            ),  # 100% сохранение приоритета
                            "source": "user_documentation",
                            "user_requirements_preserved": True,
                            "original_user_name": True,  # Флаг оригинального пользовательского имени
                        }
                    )
                    logger.info(
                        f"Добавлен пользовательский сценарий (100% сохранение): {doc_scenario.get('name', 'Unknown')}"
                    )

    def _check_exact_scenario_duplicate(
        self, doc_scenario: Dict[str, Any], existing_scenarios: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Проверяет точное дублирование сценария (100% совпадение шагов)"""
        doc_steps = doc_scenario.get("steps", [])

        for i, existing_scenario in enumerate(existing_scenarios):
            existing_steps = existing_scenario.get("steps", [])

            # Проверяем точное совпадение шагов (100% идентичность)
            if self._are_steps_identical(doc_steps, existing_steps):
                return {
                    "is_exact_duplicate": True,
                    "index": i,
                    "match_type": "identical_steps",
                }

        return {"is_exact_duplicate": False, "index": -1, "match_type": "no_match"}

    def _are_steps_identical(
        self, steps1: List[Dict[str, Any]], steps2: List[Dict[str, Any]]
    ) -> bool:
        """Проверяет точную идентичность шагов"""
        if len(steps1) != len(steps2):
            return False

        for step1, step2 in zip(steps1, steps2):
            # Сравниваем действия (без учета регистра и пробелов)
            action1 = step1.get("action", "").lower().strip()
            action2 = step2.get("action", "").lower().strip()

            # Сравниваем валидации (без учета регистра и пробелов)
            validation1 = step1.get("validation", "").lower().strip()
            validation2 = step2.get("validation", "").lower().strip()

            if action1 != action2 or validation1 != validation2:
                return False

        return True

    def _check_naming_conflict(
        self, doc_scenario: Dict[str, Any], existing_scenarios: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Проверяет конфликт нейминга с существующими сценариями"""
        doc_name = doc_scenario.get("name", "").lower().strip()

        conflicting_indices = []
        for i, existing_scenario in enumerate(existing_scenarios):
            existing_name = existing_scenario.get("name", "").lower().strip()

            # Проверяем точное совпадение имен
            if doc_name == existing_name:
                conflicting_indices.append(i)

        return {
            "has_naming_conflict": len(conflicting_indices) > 0,
            "conflicting_indices": conflicting_indices,
            "user_name": doc_scenario.get("name", ""),
            "conflict_count": len(conflicting_indices),
        }

    def _rename_ai_scenarios_with_conflicts(
        self, test_scenarios: List[Dict[str, Any]], user_name: str
    ):
        """Переименовывает AI-сценарии с конфликтующими именами"""
        user_name_lower = user_name.lower().strip()

        for scenario in test_scenarios:
            existing_name = scenario.get("name", "").lower().strip()

            # Если имя совпадает и это AI-сценарий (не пользовательский)
            if (
                existing_name == user_name_lower
                and scenario.get("source") != "user_documentation"
                and not scenario.get("original_user_name", False)
            ):

                # Сохраняем оригинальное имя
                original_name = scenario.get("name", "Unknown")
                scenario["original_ai_name"] = original_name

                # Переименовываем с приставкой AI
                new_name = f"AI Generated: {original_name}"

                # Проверяем, что новое имя уникально
                counter = 1
                while self._name_exists_in_scenarios(new_name, test_scenarios):
                    new_name = f"AI Generated ({counter}): {original_name}"
                    counter += 1

                scenario["name"] = new_name
                scenario["ai_generated_name"] = True
                scenario["renamed_due_to_conflict"] = True
                scenario["conflict_with_user_name"] = user_name
                scenario["rename_timestamp"] = datetime.now().isoformat()

                logger.info(
                    f"AI-сценарий переименован: '{original_name}' -> '{new_name}'"
                )

    def _name_exists_in_scenarios(
        self, name: str, scenarios: List[Dict[str, Any]]
    ) -> bool:
        """Проверяет, существует ли имя в списке сценариев"""
        name_lower = name.lower().strip()
        for scenario in scenarios:
            existing_name = scenario.get("name", "").lower().strip()
            if existing_name == name_lower:
                return True
        return False

    def _process_analytical_docs(
        self, user_documentation: Dict[str, Any], validation_rules: Dict[str, Any]
    ):
        """Обрабатывает аналитические документы (бизнес-требования от аналитиков)"""
        analytical_docs = user_documentation.get("analytical_docs")
        if not analytical_docs:
            return

        logger.info("Обрабатываем аналитические документы (бизнес-требования)")

        # Извлекаем бизнес-требования из аналитических документов
        if isinstance(analytical_docs, str):
            # Путь к файлу - в реальной реализации здесь будет парсинг файла
            logger.info(f"Аналитический документ: {analytical_docs}")
        elif isinstance(analytical_docs, list):
            # Список требований
            for requirement in analytical_docs:
                validation_rules["analyst_requirements"].append(
                    {
                        "requirement": requirement,
                        "source": "analytical_docs",
                        "type": "business_requirement",
                        "priority": "high",  # Аналитические требования обычно высокого приоритета
                    }
                )
        elif isinstance(analytical_docs, dict):
            # Структурированные требования
            if analytical_docs.get("business_rules"):
                for rule in analytical_docs["business_rules"]:
                    validation_rules["analyst_requirements"].append(
                        {
                            "requirement": rule,
                            "source": "analytical_docs",
                            "type": "business_rule",
                            "category": analytical_docs.get("category", "general"),
                        }
                    )

            if analytical_docs.get("compliance_requirements"):
                validation_rules["compliance_requirements"].extend(
                    analytical_docs["compliance_requirements"]
                )

    def _process_technical_docs(
        self, user_documentation: Dict[str, Any], validation_rules: Dict[str, Any]
    ):
        """Обрабатывает технические документы (технические требования)"""
        technical_docs = user_documentation.get("technical_docs")
        if not technical_docs:
            return

        logger.info("Обрабатываем технические документы")

        if isinstance(technical_docs, str):
            logger.info(f"Технический документ: {technical_docs}")
        elif isinstance(technical_docs, list):
            for requirement in technical_docs:
                validation_rules["technical_requirements"].append(
                    {
                        "requirement": requirement,
                        "source": "technical_docs",
                        "type": "technical_requirement",
                        "priority": "medium",
                    }
                )
        elif isinstance(technical_docs, dict):
            if technical_docs.get("api_requirements"):
                validation_rules["technical_requirements"].extend(
                    technical_docs["api_requirements"]
                )

            if technical_docs.get("performance_requirements"):
                validation_rules["performance_requirements"].extend(
                    technical_docs["performance_requirements"]
                )

            if technical_docs.get("security_requirements"):
                validation_rules["security_requirements"].extend(
                    technical_docs["security_requirements"]
                )

    def _process_test_docs(
        self, user_documentation: Dict[str, Any], validation_rules: Dict[str, Any]
    ):
        """Обрабатывает тестовые документы (требования к тестированию)"""
        test_docs = user_documentation.get("test_docs")
        if not test_docs:
            return

        logger.info("Обрабатываем тестовые документы")

        if isinstance(test_docs, str):
            logger.info(f"Тестовый документ: {test_docs}")
        elif isinstance(test_docs, list):
            for requirement in test_docs:
                validation_rules["testing_requirements"].append(
                    {
                        "requirement": requirement,
                        "source": "test_docs",
                        "type": "testing_requirement",
                        "priority": "high",
                    }
                )
        elif isinstance(test_docs, dict):
            if test_docs.get("test_scenarios"):
                # Обрабатываем тестовые сценарии отдельно
                pass  # Они обрабатываются в основной логике

            if test_docs.get("coverage_requirements"):
                validation_rules["testing_requirements"].extend(
                    test_docs["coverage_requirements"]
                )

            if test_docs.get("quality_gates"):
                validation_rules["testing_requirements"].append(
                    {
                        "requirement": test_docs["quality_gates"],
                        "source": "test_docs",
                        "type": "quality_gate",
                        "category": "testing_standards",
                    }
                )

    def process_requirements_changes(
        self,
        new_documentation: Dict[str, Any],
        change_description: str,
        existing_framework_path: Optional[str] = None,
        update_mode: str = "incremental",  # incremental, full_regeneration, migration_only
    ) -> Dict[str, Any]:
        """
        Обрабатывает изменения в требованиях и обновляет фреймворк

        Args:
            new_documentation: Новая документация с изменениями
            change_description: Описание изменений
            existing_framework_path: Путь к существующему фреймворку (для обновления)
            update_mode: Режим обновления

        Returns:
            Результат обработки изменений
        """
        logger.info("Начинаем обработку изменений требований")

        try:
            # Инициализируем менеджер версий
            version_manager = RequirementsVersionManager()

            # Подаем новую документацию для анализа
            new_version = version_manager.submit_new_documentation(
                new_documentation, change_description
            )

            # Анализируем влияние изменений
            existing_tests = []
            if existing_framework_path:
                # Анализируем существующий фреймворк для определения влияния
                framework_analyzer = ExistingFrameworkAnalyzer()
                existing_framework = framework_analyzer.analyze_framework(
                    existing_framework_path
                )
                existing_tests = [asdict(tc) for tc in existing_framework.test_cases]

            change_impact = version_manager.analyze_change_impact(
                new_version.change_summary, existing_tests
            )

            # Выбираем стратегию обновления
            if update_mode == "incremental":
                result = self._process_incremental_update(
                    new_version, change_impact, existing_framework_path
                )
            elif update_mode == "full_regeneration":
                result = self._process_full_regeneration(
                    new_version, existing_framework_path
                )
            elif update_mode == "migration_only":
                result = self._process_migration_only(
                    new_version, change_impact, existing_framework_path
                )
            else:
                raise ValueError(f"Неизвестный режим обновления: {update_mode}")

            # Добавляем информацию о версионировании
            result["versioning_info"] = {
                "new_version": new_version.version_id,
                "changes_count": len(new_version.change_summary),
                "change_impact": asdict(change_impact),
                "update_mode": update_mode,
                "change_description": change_description,
            }

            logger.info(f"Обработка изменений завершена. Режим: {update_mode}")
            return result

        except Exception as e:
            logger.error(f"Ошибка обработки изменений требований: {e}")
            return {
                "status": "error",
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
            }

    def _process_incremental_update(
        self,
        new_version,
        change_impact: ChangeImpact,
        existing_framework_path: Optional[str],
    ) -> Dict[str, Any]:
        """Обрабатывает инкрементальное обновление"""
        logger.info("Выполняем инкрементальное обновление")

        result = {
            "status": "success",
            "update_type": "incremental",
            "changes_applied": [],
            "tests_to_update": [],
            "tests_to_add": [],
            "tests_to_remove": [],
            "warnings": [],
        }

        # Анализируем изменения и применяем их
        for change in new_version.change_summary:
            if change.change_type.value == "added":
                # Добавляем новые тесты/требования
                result["tests_to_add"].append(
                    {
                        "requirement_id": change.requirement_id,
                        "description": change.description,
                        "impact_level": change.impact_level.value,
                    }
                )
                result["changes_applied"].append(f"Добавлено: {change.description}")

            elif change.change_type.value == "modified":
                # Обновляем существующие тесты
                result["tests_to_update"].append(
                    {
                        "requirement_id": change.requirement_id,
                        "old_value": change.old_value,
                        "new_value": change.new_value,
                        "impact_level": change.impact_level.value,
                    }
                )
                result["changes_applied"].append(f"Изменено: {change.description}")

            elif change.change_type.value == "removed":
                # Помечаем тесты для удаления
                result["tests_to_remove"].append(
                    {
                        "requirement_id": change.requirement_id,
                        "description": change.description,
                        "impact_level": change.impact_level.value,
                    }
                )
                result["changes_applied"].append(f"Удалено: {change.description}")

        # Предупреждения
        if change_impact.breaking_changes > 0:
            result["warnings"].append(
                f"Обнаружено {change_impact.breaking_changes} критических изменений"
            )

        if change_impact.migration_required:
            result["warnings"].append("Требуется миграция существующих тестов")

        return result

    def _process_full_regeneration(
        self, new_version, existing_framework_path: Optional[str]
    ) -> Dict[str, Any]:
        """Обрабатывает полную регенерацию фреймворка"""
        logger.info("Выполняем полную регенерацию фреймворка")

        # Сохраняем существующий фреймворк как backup
        backup_info = None
        if existing_framework_path:
            backup_info = {
                "original_path": existing_framework_path,
                "backup_path": f"{existing_framework_path}_backup_{new_version.version_id}",
                "backup_timestamp": datetime.now().isoformat(),
            }

        # Выполняем полный анализ с новыми требованиями
        # Здесь мы бы вызвали обычный analyze_comprehensive_site_data
        # но с новой документацией

        return {
            "status": "success",
            "update_type": "full_regeneration",
            "new_framework_generated": True,
            "backup_info": backup_info,
            "changes_summary": [
                change.description for change in new_version.change_summary
            ],
            "regeneration_reason": "Полная регенерация из-за критических изменений",
        }

    def _process_migration_only(
        self,
        new_version,
        change_impact: ChangeImpact,
        existing_framework_path: Optional[str],
    ) -> Dict[str, Any]:
        """Обрабатывает только миграцию существующего фреймворка"""
        logger.info("Выполняем миграцию существующего фреймворка")

        if not existing_framework_path:
            return {
                "status": "error",
                "error": "Режим миграции требует указания пути к существующему фреймворку",
            }

        # Анализируем существующий фреймворк
        framework_analyzer = ExistingFrameworkAnalyzer()
        existing_framework = framework_analyzer.analyze_framework(
            existing_framework_path
        )

        # Создаем план миграции
        migration_plan = {
            "existing_tests_count": len(existing_framework.test_cases),
            "existing_locators_count": len(existing_framework.locators),
            "migration_steps": [],
            "compatibility_issues": [],
            "estimated_time": "2-4 часа",
        }

        # Определяем шаги миграции на основе изменений
        for change in new_version.change_summary:
            if change.impact_level.value in ["high", "breaking"]:
                migration_plan["migration_steps"].append(
                    {
                        "action": "update_test",
                        "requirement_id": change.requirement_id,
                        "description": f"Обновить тест: {change.description}",
                        "priority": "high",
                    }
                )
            elif change.change_type.value == "removed":
                migration_plan["migration_steps"].append(
                    {
                        "action": "deprecate_test",
                        "requirement_id": change.requirement_id,
                        "description": f"Пометить как устаревший: {change.description}",
                        "priority": "medium",
                    }
                )

        return {
            "status": "success",
            "update_type": "migration_only",
            "migration_plan": migration_plan,
            "change_impact": asdict(change_impact),
            "migration_required": change_impact.migration_required,
        }

    def _analyze_existing_framework(
        self, framework_path: str
    ) -> Optional[Dict[str, Any]]:
        """Анализирует существующий фреймворк автоматизации"""
        try:
            logger.info(f"Анализируем существующий фреймворк: {framework_path}")

            analyzer = ExistingFrameworkAnalyzer()
            analysis = analyzer.analyze_framework(framework_path)

            # Конвертируем в формат NEO
            neo_format = analyzer.convert_to_neo_format(analysis)

            logger.info(
                f"Фреймворк проанализирован: {len(analysis.test_cases)} тестов, {len(analysis.locators)} локаторов"
            )

            return neo_format

        except Exception as e:
            logger.error(f"Ошибка анализа существующего фреймворка: {e}")
            return None

    def _integrate_existing_framework(
        self,
        test_scenarios: List[Dict[str, Any]],
        validation_rules: Dict[str, Any],
        unique_locators: List[Dict[str, Any]],
        existing_framework_data: Dict[str, Any],
    ):
        """Интегрирует данные существующего фреймворка"""
        logger.info("Интегрируем данные существующего фреймворка")

        # Интегрируем тестовые сценарии
        if existing_framework_data.get("test_scenarios"):
            self._integrate_existing_test_scenarios(
                test_scenarios, existing_framework_data["test_scenarios"]
            )

        # Интегрируем локаторы
        if existing_framework_data.get("locators"):
            self._integrate_existing_locators(
                unique_locators, existing_framework_data["locators"]
            )

        # Интегрируем конфигурации
        if existing_framework_data.get("configurations"):
            self._integrate_existing_configurations(
                validation_rules, existing_framework_data["configurations"]
            )

        # Интегрируем тестовые данные
        if existing_framework_data.get("test_data"):
            self._integrate_existing_test_data(
                validation_rules, existing_framework_data["test_data"]
            )

    def _integrate_existing_test_scenarios(
        self,
        ai_scenarios: List[Dict[str, Any]],
        existing_scenarios: List[Dict[str, Any]],
    ):
        """Интегрирует тестовые сценарии из существующего фреймворка"""
        logger.info(
            f"Интегрируем {len(existing_scenarios)} существующих тестовых сценариев"
        )

        for existing_scenario in existing_scenarios:
            # Проверяем на дублирование с AI-сценариями
            duplicate_info = self._check_exact_scenario_duplicate(
                existing_scenario, ai_scenarios
            )

            if duplicate_info["is_exact_duplicate"]:
                # Обогащаем AI-сценарий данными из существующего
                self._enrich_ai_scenario_with_existing_framework(
                    ai_scenarios[duplicate_info["index"]], existing_scenario
                )
                logger.info(
                    f"Обогащен AI-сценарий данными из существующего фреймворка: {existing_scenario.get('name', 'Unknown')}"
                )
            else:
                # Проверяем конфликты нейминга
                naming_conflict_info = self._check_naming_conflict(
                    existing_scenario, ai_scenarios
                )

                if naming_conflict_info["has_naming_conflict"]:
                    # Переименовываем AI-сценарии с конфликтующими именами
                    self._rename_ai_scenarios_with_conflicts(
                        ai_scenarios, existing_scenario.get("name", "")
                    )
                    logger.info(
                        f"Переименованы AI-сценарии из-за конфликта с существующим: {existing_scenario.get('name', 'Unknown')}"
                    )

                # Добавляем существующий сценарий как есть
                ai_scenarios.append(
                    {
                        "name": existing_scenario.get("name", "Unknown"),
                        "description": existing_scenario.get("description", ""),
                        "type": existing_scenario.get("type", "e2e"),
                        "steps": existing_scenario.get("steps", []),
                        "validation_points": existing_scenario.get(
                            "validation_points", []
                        ),
                        "test_data": existing_scenario.get("test_data", {}),
                        "priority": existing_scenario.get("priority", "medium"),
                        "tags": existing_scenario.get("tags", []),
                        "source": "existing_framework",
                        "original_framework": existing_scenario.get(
                            "original_framework", "unknown"
                        ),
                        "original_file": existing_scenario.get(
                            "original_file", "unknown"
                        ),
                        "framework_migrated": True,
                    }
                )
                logger.info(
                    f"Добавлен сценарий из существующего фреймворка: {existing_scenario.get('name', 'Unknown')}"
                )

    def _enrich_ai_scenario_with_existing_framework(
        self, ai_scenario: Dict[str, Any], existing_scenario: Dict[str, Any]
    ):
        """Обогащает AI-сценарий данными из существующего фреймворка"""
        # Добавляем информацию о существующем фреймворке
        ai_scenario["enriched_with_existing_framework"] = True
        ai_scenario["original_framework"] = existing_scenario.get(
            "original_framework", "unknown"
        )
        ai_scenario["original_file"] = existing_scenario.get("original_file", "unknown")

        # Объединяем тестовые данные
        ai_test_data = ai_scenario.get("test_data", {})
        existing_test_data = existing_scenario.get("test_data", {})

        for key, value in existing_test_data.items():
            if key not in ai_test_data:
                ai_test_data[f"existing_{key}"] = value

        # Объединяем теги
        ai_tags = ai_scenario.get("tags", [])
        existing_tags = existing_scenario.get("tags", [])

        for tag in existing_tags:
            if tag not in ai_tags:
                ai_tags.append(tag)

        # Добавляем информацию о миграции
        ai_scenario["migration_timestamp"] = datetime.now().isoformat()
        ai_scenario["migration_source"] = "existing_framework_integration"

    def _integrate_existing_locators(
        self, ai_locators: List[Dict[str, Any]], existing_locators: List[Dict[str, Any]]
    ):
        """Интегрирует локаторы из существующего фреймворка"""
        logger.info(f"Интегрируем {len(existing_locators)} существующих локаторов")

        for existing_locator in existing_locators:
            # Проверяем, есть ли уже такой локатор
            existing_selector = existing_locator.get("selector", "").lower().strip()

            duplicate_found = False
            for ai_locator in ai_locators:
                ai_selector = ai_locator.get("selector", "").lower().strip()
                if existing_selector == ai_selector:
                    # Обогащаем AI-локатор
                    ai_locator["enriched_with_existing"] = True
                    ai_locator["original_framework"] = existing_locator.get(
                        "original_framework", "unknown"
                    )
                    duplicate_found = True
                    break

            if not duplicate_found:
                # Добавляем новый локатор
                ai_locators.append(
                    {
                        "name": existing_locator.get("name", "unknown"),
                        "selector": existing_locator.get("selector", ""),
                        "type": existing_locator.get("type", "css"),
                        "page": existing_locator.get("page", "unknown"),
                        "description": existing_locator.get("description", ""),
                        "priority": existing_locator.get("priority", "medium"),
                        "source": "existing_framework",
                        "original_framework": existing_locator.get(
                            "original_framework", "unknown"
                        ),
                        "framework_migrated": True,
                    }
                )

    def _integrate_existing_configurations(
        self, validation_rules: Dict[str, Any], existing_configs: List[Dict[str, Any]]
    ):
        """Интегрирует конфигурации из существующего фреймворка"""
        logger.info(f"Интегрируем {len(existing_configs)} существующих конфигураций")

        for config in existing_configs:
            config_type = config.get("type", "general")

            if config_type not in validation_rules:
                validation_rules[config_type] = []

            validation_rules[config_type].append(
                {
                    "config": config.get("settings", {}),
                    "source": "existing_framework",
                    "original_framework": config.get("original_framework", "unknown"),
                    "original_file": config.get("original_file", "unknown"),
                    "migration_timestamp": datetime.now().isoformat(),
                }
            )

    def _integrate_existing_test_data(
        self, validation_rules: Dict[str, Any], existing_test_data: List[Dict[str, Any]]
    ):
        """Интегрирует тестовые данные из существующего фреймворка"""
        logger.info(
            f"Интегрируем {len(existing_test_data)} существующих наборов тестовых данных"
        )

        for data in existing_test_data:
            data_type = data.get("type", "general")

            if "existing_framework_data" not in validation_rules:
                validation_rules["existing_framework_data"] = []

            validation_rules["existing_framework_data"].append(
                {
                    "type": data_type,
                    "data": data.get("data", {}),
                    "format": data.get("format", "unknown"),
                    "source": "existing_framework",
                    "original_file": data.get("original_file", "unknown"),
                    "migration_timestamp": datetime.now().isoformat(),
                }
            )

    def _calculate_scenario_similarity(
        self, steps1: List[Dict[str, Any]], steps2: List[Dict[str, Any]]
    ) -> float:
        """Вычисляет семантическое сходство между сценариями"""
        if not steps1 or not steps2:
            return 0.0

        # Извлекаем ключевые слова из действий
        actions1 = [step.get("action", "").lower() for step in steps1]
        actions2 = [step.get("action", "").lower() for step in steps2]

        # Извлекаем ключевые слова из валидаций
        validations1 = [step.get("validation", "").lower() for step in steps1]
        validations2 = [step.get("validation", "").lower() for step in steps2]

        # Подсчитываем совпадения
        action_matches = len(set(actions1) & set(actions2))
        validation_matches = len(set(validations1) & set(validations2))

        # Вычисляем коэффициент схожести
        total_actions = max(len(set(actions1)), len(set(actions2)), 1)
        total_validations = max(len(set(validations1)), len(set(validations2)), 1)

        similarity = (action_matches / total_actions) * 0.7 + (
            validation_matches / total_validations
        ) * 0.3

        return similarity

    def _enrich_ai_scenario_with_user_requirements(
        self, ai_scenario: Dict[str, Any], user_scenario: Dict[str, Any]
    ):
        """Обогащает AI-сценарий дополнительными проверками от пользователя"""
        # Добавляем описание пользователя как дополнительную информацию
        ai_desc = ai_scenario.get("description", "")
        user_desc = user_scenario.get("description", "")
        if user_desc and user_desc not in ai_desc:
            ai_scenario["description"] = f"{ai_desc}\n\nUser Requirements: {user_desc}"

        # Добавляем дополнительные валидационные точки от пользователя
        ai_validation = ai_scenario.get("validation_points", [])
        user_validation = user_scenario.get("validation_points", [])

        # Добавляем только новые валидации
        for validation in user_validation:
            if validation not in ai_validation:
                ai_validation.append(
                    {
                        "validation": validation,
                        "source": "user_requirement",
                        "added_timestamp": datetime.now().isoformat(),
                    }
                )

        # Добавляем дополнительные тестовые данные от пользователя
        ai_test_data = ai_scenario.get("test_data", {})
        user_test_data = user_scenario.get("test_data", {})

        # Добавляем только новые тестовые данные (не перезаписываем существующие)
        for key, value in user_test_data.items():
            if key not in ai_test_data:
                ai_test_data[f"user_{key}"] = value

        # Повышаем приоритет если пользовательский сценарий имеет более высокий приоритет
        ai_priority = ai_scenario.get("priority", "medium")
        user_priority = user_scenario.get("priority", "medium")

        priority_order = {"low": 1, "medium": 2, "high": 3, "critical": 4}
        if priority_order.get(user_priority, 2) > priority_order.get(ai_priority, 2):
            ai_scenario["priority"] = user_priority
            ai_scenario["priority_upgraded_by_user"] = True

        # Добавляем метку об обогащении
        ai_scenario["enriched_with_user_requirements"] = True
        ai_scenario["enrichment_timestamp"] = datetime.now().isoformat()
        ai_scenario["user_scenario_name"] = user_scenario.get("name", "Unknown")

    def _calculate_deduplication_stats(
        self, test_scenarios: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Подсчитывает статистику обработки пользовательских требований"""
        total_scenarios = len(test_scenarios)
        ai_generated = len(
            [s for s in test_scenarios if s.get("source") != "user_documentation"]
        )
        user_documentation = len(
            [s for s in test_scenarios if s.get("source") == "user_documentation"]
        )
        enriched_scenarios = len(
            [
                s
                for s in test_scenarios
                if s.get("enriched_with_user_requirements", False)
            ]
        )
        preserved_user_scenarios = len(
            [s for s in test_scenarios if s.get("user_requirements_preserved", False)]
        )
        renamed_ai_scenarios = len(
            [s for s in test_scenarios if s.get("renamed_due_to_conflict", False)]
        )
        original_user_names = len(
            [s for s in test_scenarios if s.get("original_user_name", False)]
        )

        return {
            "total_scenarios": total_scenarios,
            "ai_generated_scenarios": ai_generated,
            "user_documentation_scenarios": user_documentation,
            "enriched_ai_scenarios": enriched_scenarios,
            "preserved_user_scenarios": preserved_user_scenarios,
            "renamed_ai_scenarios": renamed_ai_scenarios,
            "original_user_names": original_user_names,
            "user_requirements_coverage": f"{(user_documentation / max(total_scenarios, 1)) * 100:.1f}%",
            "ai_enrichment_rate": f"{(enriched_scenarios / max(ai_generated, 1)) * 100:.1f}%",
            "naming_conflicts_resolved": renamed_ai_scenarios,
        }

    def _integrate_test_data(
        self, test_scenarios: List[Dict[str, Any]], test_data: Dict[str, Any]
    ):
        """Интегрирует тестовые данные пользователя"""
        logger.info("Интегрируем тестовые данные пользователя")

        # Обновляем тестовые данные в сценариях
        for scenario in test_scenarios:
            if "test_data" not in scenario:
                scenario["test_data"] = {}

            # Добавляем пользовательские тестовые данные
            scenario["test_data"].update(test_data.get("scenario_data", {}))

            # Добавляем учетные данные если есть
            if test_data.get("credentials"):
                scenario["test_data"]["user_credentials"] = test_data["credentials"]

    def _calculate_coverage_metrics(
        self, site_structure: Dict[str, Any], test_scenarios: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Вычисляет метрики покрытия тестами"""
        total_elements = site_structure.get("site_metadata", {}).get(
            "total_elements", 0
        )
        total_pages = site_structure.get("site_metadata", {}).get("total_pages", 0)

        # Подсчитываем покрытие по типам тестов
        coverage_by_type = {}
        for scenario in test_scenarios:
            scenario_type = scenario.get("type", "unknown")
            if scenario_type not in coverage_by_type:
                coverage_by_type[scenario_type] = 0
            coverage_by_type[scenario_type] += 1

        return {
            "total_elements": total_elements,
            "total_pages": total_pages,
            "total_scenarios": len(test_scenarios),
            "coverage_by_type": coverage_by_type,
            "estimated_coverage_percentage": min(
                100, (len(test_scenarios) / max(total_elements, 1)) * 100
            ),
        }

    def _create_fallback_analysis(
        self, parser_data: Dict[str, Any], error_message: str
    ) -> Dict[str, Any]:
        """Создает резервный анализ при ошибке"""
        return {
            "status": "error",
            "error": error_message,
            "analysis_timestamp": datetime.now().isoformat(),
            "fallback_analysis": {
                "basic_scenarios": [
                    {
                        "name": "Basic Page Load Test",
                        "description": "Basic page loading verification",
                        "type": "e2e",
                        "steps": [
                            {
                                "step": 1,
                                "action": "Load main page",
                                "validation": "Page loads successfully",
                            }
                        ],
                        "priority": "high",
                    }
                ],
                "basic_locators": [
                    {
                        "name": "main_page",
                        "description": "Main page element",
                        "primary_selector": "body",
                        "element_type": "page",
                        "confidence_score": 0.5,
                    }
                ],
            },
        }


# Пример использования
if __name__ == "__main__":
    # Тестируем расширенный анализатор
    analyzer = EnhancedAIAnalyzer()

    # Пример данных от парсера
    sample_parser_data = {
        "data": {
            "forms": [
                {
                    "id": "login-form",
                    "selector": "#login-form",
                    "xpath": "//form[@id='login-form']",
                    "attributes": {
                        "id": "login-form",
                        "action": "/login",
                        "method": "POST",
                    },
                    "text_content": "Login Form",
                    "url": "https://example.com/login",
                    "page_title": "Login - Example",
                    "validation_rules": ["required", "email"],
                    "interactable": True,
                    "visibility": True,
                }
            ],
            "buttons": [
                {
                    "id": "login-btn",
                    "selector": "#login-btn",
                    "xpath": "//button[@id='login-btn']",
                    "attributes": {"id": "login-btn", "type": "submit"},
                    "text_content": "Login",
                    "url": "https://example.com/login",
                    "page_title": "Login - Example",
                    "interactable": True,
                    "visibility": True,
                }
            ],
            "links": [],
            "inputs": [],
            "navigation": [],
            "content_areas": [],
            "api_endpoints": [],
        },
        "intelligence": {
            "site_structure": {},
            "security_assessment": {"authentication_forms": ["login-form"]},
            "performance_analysis": {},
            "business_logic_insights": {},
        },
        "recommendations": {},
        "metadata": {},
    }

    # Запускаем анализ
    result = analyzer.analyze_comprehensive_site_data(sample_parser_data)

    print("Расширенный анализ завершен:")
    print(f"Статус: {result['status']}")
    if result["status"] == "success":
        print(f"Страниц: {result['analysis_metadata']['total_pages']}")
        print(f"Элементов: {result['analysis_metadata']['total_elements']}")
        print(f"Локаторов: {result['analysis_metadata']['total_locators']}")
        print(f"Сценариев: {result['analysis_metadata']['total_scenarios']}")
