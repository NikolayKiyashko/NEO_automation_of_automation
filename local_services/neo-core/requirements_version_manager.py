"""
Requirements Version Manager

Управляет версиями требований и отслеживает изменения:
- Версионирование документации
- Детекция изменений
- Анализ влияния на тесты
- Обновление фреймворков
"""

import os
import json
import hashlib
import logging
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
from enum import Enum
from pathlib import Path

logger = logging.getLogger(__name__)


class ChangeType(Enum):
    """Типы изменений в требованиях"""

    ADDED = "added"  # Новые требования
    MODIFIED = "modified"  # Измененные требования
    REMOVED = "removed"  # Удаленные требования
    DEPRECATED = "deprecated"  # Устаревшие требования


class ImpactLevel(Enum):
    """Уровни влияния изменений"""

    LOW = "low"  # Незначительные изменения
    MEDIUM = "medium"  # Средние изменения
    HIGH = "high"  # Критические изменения
    BREAKING = "breaking"  # Ломающие изменения


@dataclass
class RequirementChange:
    """Представляет изменение в требовании"""

    requirement_id: str
    change_type: ChangeType
    old_value: Optional[Any]
    new_value: Optional[Any]
    impact_level: ImpactLevel
    affected_tests: List[str]
    description: str
    timestamp: str
    source: str


@dataclass
class DocumentationVersion:
    """Версия документации"""

    version_id: str
    timestamp: str
    documents: Dict[str, Any]
    checksum: str
    change_summary: List[RequirementChange]
    metadata: Dict[str, Any]


@dataclass
class ChangeImpact:
    """Анализ влияния изменений"""

    total_changes: int
    breaking_changes: int
    affected_tests: List[str]
    new_tests_needed: List[str]
    deprecated_tests: List[str]
    migration_required: bool
    estimated_effort: str


class RequirementsVersionManager:
    """Менеджер версий требований"""

    def __init__(self, storage_path: str = "data/requirements_versions"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)
        self.current_version = None
        self.version_history = []

    def submit_new_documentation(
        self,
        documentation: Dict[str, Any],
        change_description: str,
        source: str = "user_input",
    ) -> DocumentationVersion:
        """
        Подача новой документации для анализа изменений

        Args:
            documentation: Новая документация
            change_description: Описание изменений
            source: Источник изменений

        Returns:
            Новая версия документации
        """
        logger.info("Получена новая документация для анализа изменений")

        # Создаем новую версию
        new_version = self._create_new_version(
            documentation, change_description, source
        )

        # Анализируем изменения
        if self.current_version:
            changes = self._analyze_changes(self.current_version, new_version)
            new_version.change_summary = changes
        else:
            # Первая версия - все требования новые
            new_version.change_summary = self._mark_all_as_new(documentation)

        # Сохраняем версию
        self._save_version(new_version)
        self.current_version = new_version

        logger.info(
            f"Создана версия {new_version.version_id} с {len(new_version.change_summary)} изменениями"
        )

        return new_version

    def _create_new_version(
        self, documentation: Dict[str, Any], change_description: str, source: str
    ) -> DocumentationVersion:
        """Создает новую версию документации"""
        timestamp = datetime.now().isoformat()
        version_id = f"v{int(datetime.now().timestamp())}"

        # Создаем чексумму для отслеживания изменений
        docs_json = json.dumps(documentation, sort_keys=True)
        checksum = hashlib.sha256(docs_json.encode()).hexdigest()

        return DocumentationVersion(
            version_id=version_id,
            timestamp=timestamp,
            documents=documentation,
            checksum=checksum,
            change_summary=[],
            metadata={
                "change_description": change_description,
                "source": source,
                "total_documents": len(documentation),
                "document_types": list(documentation.keys()),
            },
        )

    def _analyze_changes(
        self, old_version: DocumentationVersion, new_version: DocumentationVersion
    ) -> List[RequirementChange]:
        """Анализирует изменения между версиями"""
        changes = []

        # Анализируем изменения по типам документов
        for doc_type in new_version.documents:
            if doc_type in old_version.documents:
                # Документ существует - проверяем изменения
                doc_changes = self._compare_documents(
                    old_version.documents[doc_type],
                    new_version.documents[doc_type],
                    doc_type,
                    new_version.timestamp,
                )
                changes.extend(doc_changes)
            else:
                # Новый тип документа
                changes.append(
                    RequirementChange(
                        requirement_id=f"{doc_type}_new",
                        change_type=ChangeType.ADDED,
                        old_value=None,
                        new_value=new_version.documents[doc_type],
                        impact_level=ImpactLevel.MEDIUM,
                        affected_tests=[],
                        description=f"Добавлен новый тип документа: {doc_type}",
                        timestamp=new_version.timestamp,
                        source=new_version.metadata["source"],
                    )
                )

        # Проверяем удаленные документы
        for doc_type in old_version.documents:
            if doc_type not in new_version.documents:
                changes.append(
                    RequirementChange(
                        requirement_id=f"{doc_type}_removed",
                        change_type=ChangeType.REMOVED,
                        old_value=old_version.documents[doc_type],
                        new_value=None,
                        impact_level=ImpactLevel.HIGH,
                        affected_tests=[],
                        description=f"Удален тип документа: {doc_type}",
                        timestamp=new_version.timestamp,
                        source=new_version.metadata["source"],
                    )
                )

        return changes

    def _compare_documents(
        self, old_doc: Any, new_doc: Any, doc_type: str, timestamp: str
    ) -> List[RequirementChange]:
        """Сравнивает два документа и возвращает изменения"""
        changes = []

        if doc_type == "analytical_docs":
            changes.extend(self._compare_analytical_docs(old_doc, new_doc, timestamp))
        elif doc_type == "technical_docs":
            changes.extend(self._compare_technical_docs(old_doc, new_doc, timestamp))
        elif doc_type == "test_docs":
            changes.extend(self._compare_test_docs(old_doc, new_doc, timestamp))
        elif doc_type == "design_docs":
            changes.extend(self._compare_design_docs(old_doc, new_doc, timestamp))
        else:
            # Общее сравнение
            changes.extend(
                self._compare_generic_docs(old_doc, new_doc, doc_type, timestamp)
            )

        return changes

    def _compare_analytical_docs(
        self, old_docs: Any, new_docs: Any, timestamp: str
    ) -> List[RequirementChange]:
        """Сравнивает аналитические документы"""
        changes = []

        if isinstance(old_docs, dict) and isinstance(new_docs, dict):
            # Сравниваем бизнес-правила
            old_rules = old_docs.get("business_rules", [])
            new_rules = new_docs.get("business_rules", [])

            rule_changes = self._compare_lists(
                old_rules, new_rules, "business_rule", timestamp
            )
            changes.extend(rule_changes)

            # Сравниваем требования соответствия
            old_compliance = old_docs.get("compliance_requirements", [])
            new_compliance = new_docs.get("compliance_requirements", [])

            compliance_changes = self._compare_lists(
                old_compliance, new_compliance, "compliance_requirement", timestamp
            )
            changes.extend(compliance_changes)

        elif isinstance(old_docs, list) and isinstance(new_docs, list):
            # Простое сравнение списков
            changes.extend(
                self._compare_lists(
                    old_docs, new_docs, "analytical_requirement", timestamp
                )
            )

        return changes

    def _compare_technical_docs(
        self, old_docs: Any, new_docs: Any, timestamp: str
    ) -> List[RequirementChange]:
        """Сравнивает технические документы"""
        changes = []

        if isinstance(old_docs, dict) and isinstance(new_docs, dict):
            # API требования
            old_api = old_docs.get("api_requirements", [])
            new_api = new_docs.get("api_requirements", [])

            api_changes = self._compare_lists(
                old_api, new_api, "api_requirement", timestamp
            )
            changes.extend(api_changes)

            # Требования производительности
            old_perf = old_docs.get("performance_requirements", [])
            new_perf = new_docs.get("performance_requirements", [])

            perf_changes = self._compare_lists(
                old_perf, new_perf, "performance_requirement", timestamp
            )
            changes.extend(perf_changes)

            # Требования безопасности
            old_security = old_docs.get("security_requirements", [])
            new_security = new_docs.get("security_requirements", [])

            security_changes = self._compare_lists(
                old_security, new_security, "security_requirement", timestamp
            )
            changes.extend(security_changes)

        return changes

    def _compare_test_docs(
        self, old_docs: Any, new_docs: Any, timestamp: str
    ) -> List[RequirementChange]:
        """Сравнивает тестовые документы"""
        changes = []

        if isinstance(old_docs, dict) and isinstance(new_docs, dict):
            # Тестовые сценарии
            old_scenarios = old_docs.get("test_scenarios", [])
            new_scenarios = new_docs.get("test_scenarios", [])

            scenario_changes = self._compare_test_scenarios(
                old_scenarios, new_scenarios, timestamp
            )
            changes.extend(scenario_changes)

            # Требования покрытия
            old_coverage = old_docs.get("coverage_requirements", [])
            new_coverage = new_docs.get("coverage_requirements", [])

            coverage_changes = self._compare_lists(
                old_coverage, new_coverage, "coverage_requirement", timestamp
            )
            changes.extend(coverage_changes)

        return changes

    def _compare_design_docs(
        self, old_docs: Any, new_docs: Any, timestamp: str
    ) -> List[RequirementChange]:
        """Сравнивает дизайн-документы"""
        changes = []

        if isinstance(old_docs, dict) and isinstance(new_docs, dict):
            # UI компоненты
            old_components = old_docs.get("ui_components", [])
            new_components = new_docs.get("ui_components", [])

            component_changes = self._compare_lists(
                old_components, new_components, "ui_component", timestamp
            )
            changes.extend(component_changes)

            # Пользовательские потоки
            old_flows = old_docs.get("user_flows", [])
            new_flows = new_docs.get("user_flows", [])

            flow_changes = self._compare_user_flows(old_flows, new_flows, timestamp)
            changes.extend(flow_changes)

        return changes

    def _compare_lists(
        self, old_list: List[Any], new_list: List[Any], item_type: str, timestamp: str
    ) -> List[RequirementChange]:
        """Сравнивает два списка и возвращает изменения"""
        changes = []

        # Создаем словари для быстрого поиска
        old_dict = {str(item): item for item in old_list}
        new_dict = {str(item): item for item in new_list}

        # Находим добавленные элементы
        for key, item in new_dict.items():
            if key not in old_dict:
                changes.append(
                    RequirementChange(
                        requirement_id=f"{item_type}_{len(changes)}",
                        change_type=ChangeType.ADDED,
                        old_value=None,
                        new_value=item,
                        impact_level=ImpactLevel.MEDIUM,
                        affected_tests=[],
                        description=f"Добавлено новое {item_type}",
                        timestamp=timestamp,
                        source="documentation_update",
                    )
                )

        # Находим удаленные элементы
        for key, item in old_dict.items():
            if key not in new_dict:
                changes.append(
                    RequirementChange(
                        requirement_id=f"{item_type}_{len(changes)}",
                        change_type=ChangeType.REMOVED,
                        old_value=item,
                        new_value=None,
                        impact_level=ImpactLevel.HIGH,
                        affected_tests=[],
                        description=f"Удалено {item_type}",
                        timestamp=timestamp,
                        source="documentation_update",
                    )
                )

        # Находим измененные элементы
        for key in old_dict:
            if key in new_dict and old_dict[key] != new_dict[key]:
                changes.append(
                    RequirementChange(
                        requirement_id=f"{item_type}_{len(changes)}",
                        change_type=ChangeType.MODIFIED,
                        old_value=old_dict[key],
                        new_value=new_dict[key],
                        impact_level=ImpactLevel.MEDIUM,
                        affected_tests=[],
                        description=f"Изменено {item_type}",
                        timestamp=timestamp,
                        source="documentation_update",
                    )
                )

        return changes

    def _compare_test_scenarios(
        self,
        old_scenarios: List[Dict[str, Any]],
        new_scenarios: List[Dict[str, Any]],
        timestamp: str,
    ) -> List[RequirementChange]:
        """Сравнивает тестовые сценарии"""
        changes = []

        old_dict = {scenario.get("name", ""): scenario for scenario in old_scenarios}
        new_dict = {scenario.get("name", ""): scenario for scenario in new_scenarios}

        for name in new_dict:
            if name not in old_dict:
                # Новый сценарий
                changes.append(
                    RequirementChange(
                        requirement_id=f"test_scenario_{name}",
                        change_type=ChangeType.ADDED,
                        old_value=None,
                        new_value=new_dict[name],
                        impact_level=ImpactLevel.LOW,
                        affected_tests=[name],
                        description=f"Добавлен новый тестовый сценарий: {name}",
                        timestamp=timestamp,
                        source="documentation_update",
                    )
                )
            else:
                # Проверяем изменения в существующем сценарии
                old_scenario = old_dict[name]
                new_scenario = new_dict[name]

                if old_scenario != new_scenario:
                    # Анализируем детальные изменения
                    scenario_changes = self._analyze_scenario_changes(
                        old_scenario, new_scenario, name, timestamp
                    )
                    changes.extend(scenario_changes)

        # Удаленные сценарии
        for name in old_dict:
            if name not in new_dict:
                changes.append(
                    RequirementChange(
                        requirement_id=f"test_scenario_{name}",
                        change_type=ChangeType.REMOVED,
                        old_value=old_dict[name],
                        new_value=None,
                        impact_level=ImpactLevel.HIGH,
                        affected_tests=[name],
                        description=f"Удален тестовый сценарий: {name}",
                        timestamp=timestamp,
                        source="documentation_update",
                    )
                )

        return changes

    def _compare_user_flows(
        self,
        old_flows: List[Dict[str, Any]],
        new_flows: List[Dict[str, Any]],
        timestamp: str,
    ) -> List[RequirementChange]:
        """Сравнивает пользовательские потоки"""
        changes = []

        old_dict = {flow.get("name", ""): flow for flow in old_flows}
        new_dict = {flow.get("name", ""): flow for flow in new_flows}

        for name in new_dict:
            if name not in old_dict:
                changes.append(
                    RequirementChange(
                        requirement_id=f"user_flow_{name}",
                        change_type=ChangeType.ADDED,
                        old_value=None,
                        new_value=new_dict[name],
                        impact_level=ImpactLevel.HIGH,
                        affected_tests=[],
                        description=f"Добавлен новый пользовательский поток: {name}",
                        timestamp=timestamp,
                        source="documentation_update",
                    )
                )

        for name in old_dict:
            if name not in new_dict:
                changes.append(
                    RequirementChange(
                        requirement_id=f"user_flow_{name}",
                        change_type=ChangeType.REMOVED,
                        old_value=old_dict[name],
                        new_value=None,
                        impact_level=ImpactLevel.HIGH,
                        affected_tests=[],
                        description=f"Удален пользовательский поток: {name}",
                        timestamp=timestamp,
                        source="documentation_update",
                    )
                )

        return changes

    def _analyze_scenario_changes(
        self,
        old_scenario: Dict[str, Any],
        new_scenario: Dict[str, Any],
        scenario_name: str,
        timestamp: str,
    ) -> List[RequirementChange]:
        """Анализирует изменения в тестовом сценарии"""
        changes = []

        # Сравниваем шаги
        old_steps = old_scenario.get("steps", [])
        new_steps = new_scenario.get("steps", [])

        if old_steps != new_steps:
            changes.append(
                RequirementChange(
                    requirement_id=f"scenario_steps_{scenario_name}",
                    change_type=ChangeType.MODIFIED,
                    old_value=old_steps,
                    new_value=new_steps,
                    impact_level=ImpactLevel.HIGH,
                    affected_tests=[scenario_name],
                    description=f"Изменены шаги в сценарии: {scenario_name}",
                    timestamp=timestamp,
                    source="documentation_update",
                )
            )

        # Сравниваем проверки
        old_validations = old_scenario.get("validations", [])
        new_validations = new_scenario.get("validations", [])

        if old_validations != new_validations:
            changes.append(
                RequirementChange(
                    requirement_id=f"scenario_validations_{scenario_name}",
                    change_type=ChangeType.MODIFIED,
                    old_value=old_validations,
                    new_value=new_validations,
                    impact_level=ImpactLevel.MEDIUM,
                    affected_tests=[scenario_name],
                    description=f"Изменены проверки в сценарии: {scenario_name}",
                    timestamp=timestamp,
                    source="documentation_update",
                )
            )

        return changes

    def _compare_generic_docs(
        self, old_doc: Any, new_doc: Any, doc_type: str, timestamp: str
    ) -> List[RequirementChange]:
        """Общее сравнение документов"""
        changes = []

        if old_doc != new_doc:
            changes.append(
                RequirementChange(
                    requirement_id=f"generic_{doc_type}",
                    change_type=ChangeType.MODIFIED,
                    old_value=old_doc,
                    new_value=new_doc,
                    impact_level=ImpactLevel.MEDIUM,
                    affected_tests=[],
                    description=f"Изменен документ типа: {doc_type}",
                    timestamp=timestamp,
                    source="documentation_update",
                )
            )

        return changes

    def _mark_all_as_new(
        self, documentation: Dict[str, Any]
    ) -> List[RequirementChange]:
        """Отмечает все требования как новые (для первой версии)"""
        changes = []

        for doc_type, content in documentation.items():
            changes.append(
                RequirementChange(
                    requirement_id=f"initial_{doc_type}",
                    change_type=ChangeType.ADDED,
                    old_value=None,
                    new_value=content,
                    impact_level=ImpactLevel.MEDIUM,
                    affected_tests=[],
                    description=f"Инициализация документации: {doc_type}",
                    timestamp=datetime.now().isoformat(),
                    source="initial_setup",
                )
            )

        return changes

    def analyze_change_impact(
        self, changes: List[RequirementChange], existing_tests: List[Dict[str, Any]]
    ) -> ChangeImpact:
        """Анализирует влияние изменений на существующие тесты"""
        logger.info(
            f"Анализируем влияние {len(changes)} изменений на {len(existing_tests)} тестов"
        )

        affected_tests = set()
        new_tests_needed = []
        deprecated_tests = []

        for change in changes:
            # Определяем затронутые тесты
            if change.change_type == ChangeType.ADDED:
                new_tests_needed.append(change.requirement_id)
            elif change.change_type == ChangeType.REMOVED:
                deprecated_tests.append(change.requirement_id)
                affected_tests.update(change.affected_tests)
            elif change.change_type == ChangeType.MODIFIED:
                affected_tests.update(change.affected_tests)

        # Определяем критичность изменений
        breaking_changes = sum(
            1 for change in changes if change.impact_level == ImpactLevel.BREAKING
        )

        # Оцениваем необходимость миграции
        migration_required = (
            breaking_changes > 0
            or len(deprecated_tests) > 0
            or any(change.impact_level == ImpactLevel.HIGH for change in changes)
        )

        # Оцениваем усилия
        effort_score = (
            len(changes) * 0.1
            + breaking_changes * 2.0
            + len(affected_tests) * 0.5
            + len(deprecated_tests) * 1.0
        )

        if effort_score < 2:
            estimated_effort = "Низкие"
        elif effort_score < 5:
            estimated_effort = "Средние"
        elif effort_score < 10:
            estimated_effort = "Высокие"
        else:
            estimated_effort = "Критические"

        return ChangeImpact(
            total_changes=len(changes),
            breaking_changes=breaking_changes,
            affected_tests=list(affected_tests),
            new_tests_needed=new_tests_needed,
            deprecated_tests=deprecated_tests,
            migration_required=migration_required,
            estimated_effort=estimated_effort,
        )

    def _save_version(self, version: DocumentationVersion):
        """Сохраняет версию документации"""
        version_file = self.storage_path / f"{version.version_id}.json"

        with open(version_file, "w", encoding="utf-8") as f:
            json.dump(asdict(version), f, indent=2, ensure_ascii=False)

        # Обновляем историю версий
        self.version_history.append(version.version_id)

        # Сохраняем индекс версий
        index_file = self.storage_path / "versions_index.json"
        with open(index_file, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "current_version": version.version_id,
                    "version_history": self.version_history,
                    "last_updated": datetime.now().isoformat(),
                },
                f,
                indent=2,
                ensure_ascii=False,
            )

    def get_version_history(self) -> List[DocumentationVersion]:
        """Возвращает историю версий"""
        versions = []

        for version_id in self.version_history:
            version_file = self.storage_path / f"{version_id}.json"
            if version_file.exists():
                with open(version_file, "r", encoding="utf-8") as f:
                    version_data = json.load(f)
                    versions.append(DocumentationVersion(**version_data))

        return versions

    def get_current_version(self) -> Optional[DocumentationVersion]:
        """Возвращает текущую версию"""
        return self.current_version
