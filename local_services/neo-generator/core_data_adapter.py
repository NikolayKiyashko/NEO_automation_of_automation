"""
NEO Generator - Core Data Adapter
Адаптирует данные от enhanced core service для генератора тестов
"""

import json
import logging
from typing import Dict, Any, List, Optional
from pathlib import Path
from dataclasses import dataclass

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class AdaptedTestScenario:
    """Адаптированный тестовый сценарий"""

    name: str
    description: str
    test_type: str  # unit, integration, load, security, e2e
    priority: str  # high, medium, low
    steps: List[Dict[str, Any]]
    validation_points: List[str]
    test_data: Dict[str, Any]
    locators_used: List[str]
    page_url: Optional[str] = None


@dataclass
class AdaptedLocator:
    """Адаптированный локатор для Page Object Model"""

    name: str
    description: str
    primary_selector: str
    backup_selectors: List[str]
    element_type: str
    page_url: str
    confidence_score: float
    pom_class: str  # Название класса Page Object


@dataclass
class AdaptedPageStructure:
    """Адаптированная структура страницы"""

    url: str
    title: str
    elements: List[Dict[str, Any]]
    user_flows: List[str]
    criticality: str
    page_object_class: str
    locators: List[AdaptedLocator]


class CoreDataAdapter:
    """
    Адаптирует данные от enhanced core service для генератора тестов
    """

    def __init__(self):
        self.adapted_data = {}
        self.page_objects = {}
        self.test_scenarios = {}
        self.locators_map = {}

    def adapt_core_service_data(
        self, generator_ready_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Адаптирует данные от enhanced core service для генератора

        Args:
            generator_ready_data: Данные от enhanced core service

        Returns:
            Адаптированные данные для генератора
        """
        logger.info("Начинаем адаптацию данных от enhanced core service")

        try:
            # Адаптируем структуру сайта
            adapted_site_structure = self._adapt_site_structure(
                generator_ready_data.get("site_structure", {})
            )

            # Адаптируем уникальные локаторы
            adapted_locators = self._adapt_unique_locators(
                generator_ready_data.get("unique_locators", [])
            )

            # Адаптируем тестовые сценарии
            adapted_scenarios = self._adapt_test_scenarios(
                generator_ready_data.get("test_scenarios", [])
            )

            # Создаем Page Object Model структуру
            page_objects = self._create_page_objects_structure(
                adapted_site_structure, adapted_locators
            )

            # Группируем сценарии по типам тестов
            grouped_scenarios = self._group_scenarios_by_type(adapted_scenarios)

            # Создаем финальную структуру данных
            adapted_data = {
                "project_metadata": {
                    "total_pages": len(adapted_site_structure.get("pages", [])),
                    "total_locators": len(adapted_locators),
                    "total_scenarios": len(adapted_scenarios),
                    "test_types": list(grouped_scenarios.keys()),
                },
                "site_structure": adapted_site_structure,
                "page_objects": page_objects,
                "locators": adapted_locators,
                "test_scenarios": grouped_scenarios,
                "validation_rules": generator_ready_data.get("validation_rules", {}),
                "analysis_metadata": generator_ready_data.get("analysis_metadata", {}),
            }

            logger.info(
                f"Адаптация завершена: {len(adapted_scenarios)} сценариев, {len(adapted_locators)} локаторов"
            )
            return adapted_data

        except Exception as e:
            logger.error(f"Ошибка адаптации данных: {e}")
            raise

    def _adapt_site_structure(self, site_structure: Dict[str, Any]) -> Dict[str, Any]:
        """Адаптирует структуру сайта для генератора"""
        logger.info("Адаптируем структуру сайта")

        adapted_pages = []
        pages = site_structure.get("pages", [])

        for page in pages:
            adapted_page = AdaptedPageStructure(
                url=page.get("url", ""),
                title=page.get("title", "Unknown Page"),
                elements=page.get("elements", []),
                user_flows=page.get("user_flows", []),
                criticality=page.get("criticality", "medium"),
                page_object_class=self._generate_page_object_class_name(
                    page.get("url", "")
                ),
                locators=[],
            )
            adapted_pages.append(adapted_page)

        return {
            "pages": adapted_pages,
            "critical_paths": site_structure.get("critical_paths", []),
            "user_flows": site_structure.get("user_flows", []),
            "site_metadata": site_structure.get("site_metadata", {}),
        }

    def _adapt_unique_locators(
        self, unique_locators: List[Dict[str, Any]]
    ) -> List[AdaptedLocator]:
        """Адаптирует уникальные локаторы для Page Object Model"""
        logger.info(f"Адаптируем {len(unique_locators)} уникальных локаторов")

        adapted_locators = []

        for locator_data in unique_locators:
            # Определяем Page Object класс для локатора
            page_url = locator_data.get("page_url", "")
            pom_class = self._generate_page_object_class_name(page_url)

            adapted_locator = AdaptedLocator(
                name=locator_data.get("name", ""),
                description=locator_data.get("description", ""),
                primary_selector=locator_data.get("primary_selector", ""),
                backup_selectors=locator_data.get("backup_selectors", []),
                element_type=locator_data.get("element_type", ""),
                page_url=page_url,
                confidence_score=locator_data.get("confidence_score", 0.0),
                pom_class=pom_class,
            )

            adapted_locators.append(adapted_locator)
            self.locators_map[locator_data.get("name", "")] = adapted_locator

        return adapted_locators

    def _adapt_test_scenarios(
        self, test_scenarios: List[Dict[str, Any]]
    ) -> List[AdaptedTestScenario]:
        """Адаптирует тестовые сценарии для генератора"""
        logger.info(f"Адаптируем {len(test_scenarios)} тестовых сценариев")

        adapted_scenarios = []

        for scenario_data in test_scenarios:
            # Определяем локаторы, используемые в сценарии
            locators_used = self._extract_locators_from_scenario(scenario_data)

            # Определяем URL страницы для сценария
            page_url = self._extract_page_url_from_scenario(scenario_data)

            adapted_scenario = AdaptedTestScenario(
                name=scenario_data.get("name", ""),
                description=scenario_data.get("description", ""),
                test_type=scenario_data.get("type", "e2e"),
                priority=scenario_data.get("priority", "medium"),
                steps=scenario_data.get("steps", []),
                validation_points=scenario_data.get("validation_points", []),
                test_data=scenario_data.get("test_data", {}),
                locators_used=locators_used,
                page_url=page_url,
            )

            adapted_scenarios.append(adapted_scenario)

        return adapted_scenarios

    def _create_page_objects_structure(
        self, site_structure: Dict[str, Any], locators: List[AdaptedLocator]
    ) -> Dict[str, Any]:
        """Создает структуру Page Objects"""
        logger.info("Создаем структуру Page Objects")

        page_objects = {}

        # Группируем локаторы по Page Object классам
        for locator in locators:
            pom_class = locator.pom_class
            if pom_class not in page_objects:
                page_objects[pom_class] = {
                    "class_name": pom_class,
                    "page_url": locator.page_url,
                    "locators": [],
                    "methods": [],
                    "criticality": "medium",
                }

            page_objects[pom_class]["locators"].append(locator)

        # Добавляем методы для каждого Page Object
        for pom_class, pom_data in page_objects.items():
            pom_data["methods"] = self._generate_page_object_methods(
                pom_data["locators"]
            )

            # Определяем критичность Page Object
            pom_data["criticality"] = self._determine_page_criticality(
                pom_data["page_url"], site_structure
            )

        return page_objects

    def _group_scenarios_by_type(
        self, scenarios: List[AdaptedTestScenario]
    ) -> Dict[str, List[AdaptedTestScenario]]:
        """Группирует сценарии по типам тестов"""
        logger.info("Группируем сценарии по типам тестов")

        grouped = {"unit": [], "integration": [], "load": [], "security": [], "e2e": []}

        for scenario in scenarios:
            test_type = scenario.test_type.lower()
            if test_type in grouped:
                grouped[test_type].append(scenario)
            else:
                # Если тип неизвестен, добавляем в E2E
                grouped["e2e"].append(scenario)

        # Удаляем пустые группы
        grouped = {k: v for k, v in grouped.items() if v}

        logger.info(
            f"Сценарии сгруппированы: {[(k, len(v)) for k, v in grouped.items()]}"
        )
        return grouped

    def _generate_page_object_class_name(self, page_url: str) -> str:
        """Генерирует имя класса Page Object на основе URL"""
        if not page_url:
            return "BasePage"

        # Извлекаем домен и путь
        if "://" in page_url:
            url_parts = page_url.split("://", 1)[1]
        else:
            url_parts = page_url

        # Убираем домен, оставляем путь
        if "/" in url_parts:
            path = url_parts.split("/", 1)[1]
        else:
            path = ""

        # Создаем имя класса
        if not path or path == "":
            return "HomePage"

        # Разбиваем путь и создаем имя класса
        path_parts = path.split("/")
        class_name_parts = []

        for part in path_parts:
            if part and not part.startswith("."):
                # Очищаем и приводим к PascalCase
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

    def _extract_locators_from_scenario(
        self, scenario_data: Dict[str, Any]
    ) -> List[str]:
        """Извлекает используемые локаторы из сценария"""
        locators_used = []

        steps = scenario_data.get("steps", [])
        for step in steps:
            # Ищем локаторы в элементах шага
            if "elements" in step:
                elements = step["elements"]
                if isinstance(elements, list):
                    locators_used.extend(elements)
                elif isinstance(elements, str):
                    locators_used.append(elements)

            # Ищем локаторы в других полях
            for key, value in step.items():
                if "locator" in key.lower() and isinstance(value, str):
                    locators_used.append(value)

        return list(set(locators_used))  # Убираем дубликаты

    def _extract_page_url_from_scenario(
        self, scenario_data: Dict[str, Any]
    ) -> Optional[str]:
        """Извлекает URL страницы из сценария"""
        steps = scenario_data.get("steps", [])
        for step in steps:
            if "page" in step:
                return step["page"]
        return None

    def _generate_page_object_methods(
        self, locators: List[AdaptedLocator]
    ) -> List[Dict[str, Any]]:
        """Генерирует методы для Page Object на основе локаторов"""
        methods = []

        # Группируем локаторы по типам для создания методов
        locators_by_type = {}
        for locator in locators:
            element_type = locator.element_type
            if element_type not in locators_by_type:
                locators_by_type[element_type] = []
            locators_by_type[element_type].append(locator)

        # Создаем методы для каждого типа элементов
        for element_type, type_locators in locators_by_type.items():
            if element_type == "forms":
                methods.append(
                    {
                        "name": f"fill_{element_type}",
                        "description": f"Fill {element_type} with data",
                        "parameters": ["data"],
                        "locators": [loc.name for loc in type_locators],
                    }
                )
                methods.append(
                    {
                        "name": f"submit_{element_type}",
                        "description": f"Submit {element_type}",
                        "parameters": [],
                        "locators": [loc.name for loc in type_locators],
                    }
                )
            elif element_type == "buttons":
                methods.append(
                    {
                        "name": f"click_{element_type}",
                        "description": f"Click {element_type}",
                        "parameters": [],
                        "locators": [loc.name for loc in type_locators],
                    }
                )
            elif element_type == "inputs":
                methods.append(
                    {
                        "name": f"fill_{element_type}",
                        "description": f"Fill {element_type} with text",
                        "parameters": ["text"],
                        "locators": [loc.name for loc in type_locators],
                    }
                )
            elif element_type == "links":
                methods.append(
                    {
                        "name": f"click_{element_type}",
                        "description": f"Click {element_type}",
                        "parameters": [],
                        "locators": [loc.name for loc in type_locators],
                    }
                )

        return methods

    def _determine_page_criticality(
        self, page_url: str, site_structure: Dict[str, Any]
    ) -> str:
        """Определяет критичность страницы"""
        critical_paths = site_structure.get("critical_paths", [])

        for path in critical_paths:
            if isinstance(path, dict) and path.get("path") == page_url:
                return path.get("priority", "high")
            elif isinstance(path, str) and path == page_url:
                return "high"

        # Проверяем по ключевым словам в URL
        critical_keywords = ["login", "register", "checkout", "payment", "admin"]
        for keyword in critical_keywords:
            if keyword in page_url.lower():
                return "high"

        return "medium"

    def get_adapted_data(self) -> Dict[str, Any]:
        """Возвращает адаптированные данные"""
        return self.adapted_data

    def get_page_objects(self) -> Dict[str, Any]:
        """Возвращает структуру Page Objects"""
        return self.page_objects

    def get_test_scenarios_by_type(self, test_type: str) -> List[AdaptedTestScenario]:
        """Возвращает тестовые сценарии по типу"""
        return self.adapted_data.get("test_scenarios", {}).get(test_type, [])

    def get_locators_for_page(self, page_url: str) -> List[AdaptedLocator]:
        """Возвращает локаторы для конкретной страницы"""
        return [
            loc
            for loc in self.adapted_data.get("locators", [])
            if loc.page_url == page_url
        ]


# Пример использования
if __name__ == "__main__":
    # Тестируем адаптер
    adapter = CoreDataAdapter()

    # Пример данных от enhanced core service
    sample_data = {
        "site_structure": {
            "pages": [
                {
                    "url": "https://example.com/login",
                    "title": "Login Page",
                    "elements": [],
                    "user_flows": ["User Authentication"],
                    "criticality": "high",
                }
            ],
            "critical_paths": [
                {"path": "https://example.com/login", "priority": "high"}
            ],
            "user_flows": [],
            "site_metadata": {},
        },
        "unique_locators": [
            {
                "name": "login_form",
                "description": "Login form container",
                "primary_selector": "#login-form",
                "backup_selectors": ["//form[@id='login-form']"],
                "element_type": "forms",
                "page_url": "https://example.com/login",
                "confidence_score": 0.9,
            }
        ],
        "test_scenarios": [
            {
                "name": "E2E: User Authentication Flow",
                "description": "Complete user login process",
                "type": "e2e",
                "steps": [
                    {
                        "step": 1,
                        "action": "Navigate to login page",
                        "page": "https://example.com/login",
                        "validation": "Login form is visible",
                    }
                ],
                "validation_points": ["Login form is visible"],
                "test_data": {"user_role": "Registered User"},
                "priority": "critical",
            }
        ],
        "validation_rules": {},
        "analysis_metadata": {},
    }

    # Адаптируем данные
    adapted_data = adapter.adapt_core_service_data(sample_data)

    print("Адаптация завершена:")
    print(f"Page Objects: {len(adapted_data.get('page_objects', {}))}")
    print(f"Локаторы: {len(adapted_data.get('locators', []))}")
    print(f"Сценарии: {adapted_data.get('project_metadata', {}).get('test_types', [])}")
