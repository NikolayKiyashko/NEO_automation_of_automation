"""
Existing Framework Analyzer

Analyzes existing test automation frameworks and extracts all possible data:
- Locators and selectors
- Test cases and scenarios
- User flows and journeys
- Test data and environments
- Configurations and settings
- Page objects and components
- Utilities and helpers
- Reporting configurations
"""

import os
import json
import re
import ast
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


@dataclass
class FrameworkLocator:
    """Represents a UI locator from existing framework"""

    name: str
    selector: str
    type: str  # id, class, xpath, css, etc.
    page: str
    description: str = ""
    priority: str = "medium"


@dataclass
class FrameworkTestCase:
    """Represents a test case from existing framework"""

    name: str
    description: str
    steps: List[Dict[str, Any]]
    test_data: Dict[str, Any]
    assertions: List[str]
    tags: List[str]
    priority: str
    file_path: str
    framework_type: str  # pytest, unittest, testng, etc.


@dataclass
class FrameworkPageObject:
    """Represents a page object from existing framework"""

    name: str
    url: str
    locators: List[FrameworkLocator]
    methods: List[str]
    file_path: str
    framework_type: str


@dataclass
class FrameworkConfig:
    """Represents configuration from existing framework"""

    config_type: str  # environment, test, database, etc.
    settings: Dict[str, Any]
    file_path: str
    framework_type: str


@dataclass
class FrameworkData:
    """Represents test data from existing framework"""

    data_type: str  # users, products, test_data, etc.
    data: Dict[str, Any]
    file_path: str
    format: str  # json, csv, yaml, etc.


@dataclass
class FrameworkAnalysis:
    """Complete analysis of existing framework"""

    framework_type: str
    framework_version: str
    test_cases: List[FrameworkTestCase]
    page_objects: List[FrameworkPageObject]
    locators: List[FrameworkLocator]
    configurations: List[FrameworkConfig]
    test_data: List[FrameworkData]
    utilities: List[str]
    reporting_config: Dict[str, Any]
    dependencies: List[str]
    structure_analysis: Dict[str, Any]


class ExistingFrameworkAnalyzer:
    """Analyzes existing test automation frameworks and extracts all data"""

    def __init__(self):
        self.supported_frameworks = {
            "python": ["pytest", "unittest", "robot", "behave"],
            "javascript": ["jest", "mocha", "cypress", "playwright", "webdriverio"],
            "java": ["testng", "junit", "selenium"],
            "csharp": ["nunit", "mstest", "xunit"],
        }

        self.locator_patterns = {
            "id": r'id\s*=\s*["\']([^"\']+)["\']',
            "class": r'class\s*=\s*["\']([^"\']+)["\']',
            "xpath": r'xpath\s*=\s*["\']([^"\']+)["\']',
            "css": r'css\s*=\s*["\']([^"\']+)["\']',
            "name": r'name\s*=\s*["\']([^"\']+)["\']',
        }

    def analyze_framework(self, framework_path: str) -> FrameworkAnalysis:
        """
        Main method to analyze existing framework

        Args:
            framework_path: Path to existing framework directory

        Returns:
            Complete framework analysis
        """
        logger.info(f"Analyzing existing framework at: {framework_path}")

        if not os.path.exists(framework_path):
            raise ValueError(f"Framework path does not exist: {framework_path}")

        # Detect framework type
        framework_type = self._detect_framework_type(framework_path)
        logger.info(f"Detected framework type: {framework_type}")

        # Extract all data
        test_cases = self._extract_test_cases(framework_path, framework_type)
        page_objects = self._extract_page_objects(framework_path, framework_type)
        locators = self._extract_locators(framework_path, framework_type)
        configurations = self._extract_configurations(framework_path, framework_type)
        test_data = self._extract_test_data(framework_path, framework_type)
        utilities = self._extract_utilities(framework_path, framework_type)
        reporting_config = self._extract_reporting_config(
            framework_path, framework_type
        )
        dependencies = self._extract_dependencies(framework_path, framework_type)
        structure_analysis = self._analyze_structure(framework_path)

        return FrameworkAnalysis(
            framework_type=framework_type,
            framework_version=self._detect_framework_version(
                framework_path, framework_type
            ),
            test_cases=test_cases,
            page_objects=page_objects,
            locators=locators,
            configurations=configurations,
            test_data=test_data,
            utilities=utilities,
            reporting_config=reporting_config,
            dependencies=dependencies,
            structure_analysis=structure_analysis,
        )

    def _detect_framework_type(self, framework_path: str) -> str:
        """Detect the type of test automation framework"""
        files = os.listdir(framework_path)

        # Check for Python frameworks
        if any(f.endswith(".py") for f in files):
            if "pytest.ini" in files or "pyproject.toml" in files:
                return "pytest"
            elif "requirements.txt" in files:
                # Check for specific imports
                return self._detect_python_framework_type(framework_path)
            else:
                return "python_unittest"

        # Check for JavaScript frameworks
        if "package.json" in files:
            return self._detect_javascript_framework_type(framework_path)

        # Check for Java frameworks
        if any(f.endswith(".java") for f in files):
            return self._detect_java_framework_type(framework_path)

        # Check for C# frameworks
        if any(f.endswith(".cs") for f in files):
            return "csharp"

        return "unknown"

    def _detect_python_framework_type(self, framework_path: str) -> str:
        """Detect specific Python framework type"""
        # Check requirements.txt
        requirements_file = os.path.join(framework_path, "requirements.txt")
        if os.path.exists(requirements_file):
            with open(requirements_file, "r", encoding="utf-8") as f:
                content = f.read()
                if "pytest" in content:
                    return "pytest"
                elif "behave" in content:
                    return "behave"
                elif "robotframework" in content:
                    return "robot"

        # Check for test files
        for root, dirs, files in os.walk(framework_path):
            for file in files:
                if file.endswith(".py"):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            content = f.read()
                            if (
                                "import pytest" in content
                                or "@pytest.fixture" in content
                            ):
                                return "pytest"
                            elif "import unittest" in content or "TestCase" in content:
                                return "unittest"
                    except:
                        continue

        return "python"

    def _detect_javascript_framework_type(self, framework_path: str) -> str:
        """Detect specific JavaScript framework type"""
        package_json = os.path.join(framework_path, "package.json")
        if os.path.exists(package_json):
            try:
                with open(package_json, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    dependencies = data.get("dependencies", {})
                    dev_dependencies = data.get("devDependencies", {})
                    all_deps = {**dependencies, **dev_dependencies}

                    if "playwright" in all_deps:
                        return "playwright"
                    elif "cypress" in all_deps:
                        return "cypress"
                    elif "jest" in all_deps:
                        return "jest"
                    elif "mocha" in all_deps:
                        return "mocha"
                    elif "webdriverio" in all_deps:
                        return "webdriverio"
            except:
                pass

        return "javascript"

    def _detect_java_framework_type(self, framework_path: str) -> str:
        """Detect specific Java framework type"""
        # Check for Maven pom.xml
        if os.path.exists(os.path.join(framework_path, "pom.xml")):
            return "testng"

        # Check for Gradle build.gradle
        if os.path.exists(os.path.join(framework_path, "build.gradle")):
            return "junit"

        return "java"

    def _detect_framework_version(
        self, framework_path: str, framework_type: str
    ) -> str:
        """Detect framework version"""
        if framework_type == "pytest":
            # Check requirements.txt
            requirements_file = os.path.join(framework_path, "requirements.txt")
            if os.path.exists(requirements_file):
                with open(requirements_file, "r", encoding="utf-8") as f:
                    content = f.read()
                    match = re.search(r"pytest==([\d.]+)", content)
                    if match:
                        return match.group(1)

        elif framework_type in ["playwright", "cypress", "jest"]:
            package_json = os.path.join(framework_path, "package.json")
            if os.path.exists(package_json):
                try:
                    with open(package_json, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        dependencies = data.get("dependencies", {})
                        dev_dependencies = data.get("devDependencies", {})
                        all_deps = {**dependencies, **dev_dependencies}

                        for dep_name in all_deps:
                            if framework_type in dep_name:
                                version = all_deps[dep_name]
                                return version.replace("^", "").replace("~", "")
                except:
                    pass

        return "unknown"

    def _extract_test_cases(
        self, framework_path: str, framework_type: str
    ) -> List[FrameworkTestCase]:
        """Extract test cases from framework"""
        test_cases = []

        if framework_type == "pytest":
            test_cases = self._extract_pytest_tests(framework_path)
        elif framework_type == "playwright":
            test_cases = self._extract_playwright_tests(framework_path)
        elif framework_type == "cypress":
            test_cases = self._extract_cypress_tests(framework_path)
        elif framework_type == "testng":
            test_cases = self._extract_testng_tests(framework_path)
        elif framework_type == "unittest":
            test_cases = self._extract_unittest_tests(framework_path)

        return test_cases

    def _extract_pytest_tests(self, framework_path: str) -> List[FrameworkTestCase]:
        """Extract pytest test cases"""
        test_cases = []

        for root, dirs, files in os.walk(framework_path):
            for file in files:
                if file.startswith("test_") and file.endswith(".py"):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            content = f.read()
                            tree = ast.parse(content)

                            for node in ast.walk(tree):
                                if isinstance(
                                    node, ast.FunctionDef
                                ) and node.name.startswith("test_"):
                                    test_case = self._parse_pytest_test_function(
                                        node, file_path, content
                                    )
                                    test_cases.append(test_case)
                    except Exception as e:
                        logger.warning(f"Error parsing {file_path}: {e}")
                        continue

        return test_cases

    def _parse_pytest_test_function(
        self, node: ast.FunctionDef, file_path: str, content: str
    ) -> FrameworkTestCase:
        """Parse individual pytest test function"""
        # Extract test name and description
        test_name = node.name
        description = ast.get_docstring(node) or ""

        # Extract steps (method calls)
        steps = []
        for stmt in node.body:
            if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
                step = self._extract_step_from_call(stmt.value, content)
                if step:
                    steps.append(step)

        # Extract assertions
        assertions = []
        for stmt in node.body:
            if isinstance(stmt, ast.Assert):
                assertions.append(ast.unparse(stmt))
            elif isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
                if hasattr(stmt.value.func, "attr") and stmt.value.func.attr in [
                    "assert",
                    "assert_equals",
                    "assert_true",
                ]:
                    assertions.append(ast.unparse(stmt))

        # Extract test data (fixtures and parameters)
        test_data = {}
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Call) and isinstance(decorator.func, ast.Name):
                if decorator.func.id == "pytest.mark.parametrize":
                    # Extract parametrized test data
                    test_data = self._extract_parametrize_data(decorator)

        # Extract tags/markers
        tags = []
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Attribute) and isinstance(
                decorator.value, ast.Name
            ):
                if decorator.value.id == "pytest" and decorator.attr == "mark":
                    tags.append("pytest_mark")
            elif isinstance(decorator, ast.Call) and isinstance(
                decorator.func, ast.Attribute
            ):
                if (
                    hasattr(decorator.func.value, "id")
                    and decorator.func.value.id == "pytest"
                ):
                    tags.append(decorator.func.attr)

        return FrameworkTestCase(
            name=test_name,
            description=description,
            steps=steps,
            test_data=test_data,
            assertions=assertions,
            tags=tags,
            priority=self._extract_priority_from_tags(tags),
            file_path=file_path,
            framework_type="pytest",
        )

    def _extract_step_from_call(
        self, call_node: ast.Call, content: str
    ) -> Optional[Dict[str, Any]]:
        """Extract step information from method call"""
        if isinstance(call_node.func, ast.Attribute):
            method_name = call_node.func.attr
            args = [ast.unparse(arg) for arg in call_node.args]
            kwargs = {
                kw.arg: ast.unparse(kw.value) for kw in call_node.keywords if kw.arg
            }

            return {
                "action": method_name,
                "args": args,
                "kwargs": kwargs,
                "line": call_node.lineno,
            }
        return None

    def _extract_parametrize_data(self, decorator: ast.Call) -> Dict[str, Any]:
        """Extract parametrize test data"""
        test_data = {}

        if len(decorator.args) >= 2:
            param_name = ast.unparse(decorator.args[0])
            param_values = []

            if isinstance(decorator.args[1], ast.List):
                for item in decorator.args[1].elts:
                    if isinstance(item, ast.Tuple):
                        # Multiple parameters
                        values = [ast.unparse(v) for v in item.elts]
                        param_values.append(values)
                    else:
                        # Single parameter
                        param_values.append(ast.unparse(item))

            test_data[param_name] = param_values

        return test_data

    def _extract_priority_from_tags(self, tags: List[str]) -> str:
        """Extract priority from test tags"""
        priority_map = {
            "smoke": "high",
            "critical": "high",
            "regression": "medium",
            "integration": "medium",
            "unit": "low",
        }

        for tag in tags:
            if tag in priority_map:
                return priority_map[tag]

        return "medium"

    def _extract_playwright_tests(self, framework_path: str) -> List[FrameworkTestCase]:
        """Extract Playwright test cases"""
        test_cases = []

        for root, dirs, files in os.walk(framework_path):
            for file in files:
                if file.endswith(".spec.js") or file.endswith(".test.js"):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            content = f.read()
                            # Parse JavaScript test file
                            test_case = self._parse_playwright_test_file(
                                content, file_path
                            )
                            test_cases.extend(test_case)
                    except Exception as e:
                        logger.warning(f"Error parsing {file_path}: {e}")
                        continue

        return test_cases

    def _parse_playwright_test_file(
        self, content: str, file_path: str
    ) -> List[FrameworkTestCase]:
        """Parse Playwright test file"""
        test_cases = []

        # Extract test functions using regex
        test_pattern = r'test\s*\(\s*["\']([^"\']+)["\']\s*,\s*async\s*\(\s*page\s*\)\s*=>\s*\{([^}]+)\}'
        matches = re.findall(test_pattern, content, re.DOTALL)

        for match in matches:
            test_name, test_body = match

            # Extract steps from test body
            steps = self._extract_playwright_steps(test_body)

            # Extract assertions
            assertions = self._extract_playwright_assertions(test_body)

            test_case = FrameworkTestCase(
                name=test_name,
                description="",
                steps=steps,
                test_data={},
                assertions=assertions,
                tags=["playwright"],
                priority="medium",
                file_path=file_path,
                framework_type="playwright",
            )
            test_cases.append(test_case)

        return test_cases

    def _extract_playwright_steps(self, test_body: str) -> List[Dict[str, Any]]:
        """Extract steps from Playwright test body"""
        steps = []

        # Common Playwright actions
        action_patterns = {
            "click": r'page\.click\(["\']([^"\']+)["\']\)',
            "fill": r'page\.fill\(["\']([^"\']+)["\']\s*,\s*["\']([^"\']+)["\']\)',
            "goto": r'page\.goto\(["\']([^"\']+)["\']\)',
            "wait": r'page\.waitFor\(["\']([^"\']+)["\']\)',
        }

        for action_type, pattern in action_patterns.items():
            matches = re.findall(pattern, test_body)
            for match in matches:
                if isinstance(match, tuple):
                    args = list(match)
                else:
                    args = [match]

                steps.append(
                    {
                        "action": action_type,
                        "args": args,
                        "line": 0,  # Line number would need more complex parsing
                    }
                )

        return steps

    def _extract_playwright_assertions(self, test_body: str) -> List[str]:
        """Extract assertions from Playwright test body"""
        assertions = []

        # Common assertion patterns
        assertion_patterns = [
            r"expect\([^)]+\)\.toBe\([^)]+\)",
            r"expect\([^)]+\)\.toContain\([^)]+\)",
            r"expect\([^)]+\)\.toBeVisible\(\)",
            r"assert\([^)]+\)",
        ]

        for pattern in assertion_patterns:
            matches = re.findall(pattern, test_body)
            assertions.extend(matches)

        return assertions

    def _extract_cypress_tests(self, framework_path: str) -> List[FrameworkTestCase]:
        """Extract Cypress test cases"""
        # Similar to Playwright but for Cypress
        return []

    def _extract_testng_tests(self, framework_path: str) -> List[FrameworkTestCase]:
        """Extract TestNG test cases"""
        # Parse Java TestNG files
        return []

    def _extract_unittest_tests(self, framework_path: str) -> List[FrameworkTestCase]:
        """Extract unittest test cases"""
        # Parse Python unittest files
        return []

    def _extract_page_objects(
        self, framework_path: str, framework_type: str
    ) -> List[FrameworkPageObject]:
        """Extract page objects from framework"""
        page_objects = []

        # Look for page object files
        page_patterns = {
            "python": ["*page*.py", "*Page*.py"],
            "javascript": ["*Page.js", "*page.js", "*PageObject.js"],
            "java": ["*Page.java", "*PageObject.java"],
        }

        patterns = page_patterns.get(framework_type, [])

        for root, dirs, files in os.walk(framework_path):
            for file in files:
                for pattern in patterns:
                    if self._matches_pattern(file, pattern):
                        file_path = os.path.join(root, file)
                        page_object = self._parse_page_object(file_path, framework_type)
                        if page_object:
                            page_objects.append(page_object)

        return page_objects

    def _matches_pattern(self, filename: str, pattern: str) -> bool:
        """Check if filename matches pattern"""
        if "*" in pattern:
            prefix, suffix = pattern.split("*")
            return filename.startswith(prefix) and filename.endswith(suffix)
        return filename == pattern

    def _parse_page_object(
        self, file_path: str, framework_type: str
    ) -> Optional[FrameworkPageObject]:
        """Parse individual page object file"""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            if framework_type in ["pytest", "python"]:
                return self._parse_python_page_object(content, file_path)
            elif framework_type == "playwright":
                return self._parse_javascript_page_object(content, file_path)

        except Exception as e:
            logger.warning(f"Error parsing page object {file_path}: {e}")

        return None

    def _parse_python_page_object(
        self, content: str, file_path: str
    ) -> Optional[FrameworkPageObject]:
        """Parse Python page object"""
        try:
            tree = ast.parse(content)

            class_name = None
            url = ""
            locators = []
            methods = []

            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    class_name = node.name

                    # Extract URL
                    for stmt in node.body:
                        if isinstance(stmt, ast.Assign):
                            for target in stmt.targets:
                                if isinstance(target, ast.Name) and target.id == "url":
                                    if isinstance(stmt.value, ast.Constant):
                                        url = stmt.value.value

                    # Extract locators and methods
                    for stmt in node.body:
                        if isinstance(stmt, ast.Assign):
                            # Locator definitions
                            for target in stmt.targets:
                                if isinstance(target, ast.Name):
                                    locator = self._parse_locator_assignment(
                                        target.id, stmt.value
                                    )
                                    if locator:
                                        locators.append(locator)

                        elif isinstance(stmt, ast.FunctionDef):
                            methods.append(stmt.name)

            if class_name:
                return FrameworkPageObject(
                    name=class_name,
                    url=url,
                    locators=locators,
                    methods=methods,
                    file_path=file_path,
                    framework_type="python",
                )

        except Exception as e:
            logger.warning(f"Error parsing Python page object: {e}")

        return None

    def _parse_locator_assignment(
        self, name: str, value: ast.expr
    ) -> Optional[FrameworkLocator]:
        """Parse locator assignment"""
        if isinstance(value, ast.Constant):
            selector = value.value
            locator_type = self._detect_locator_type(selector)

            return FrameworkLocator(
                name=name,
                selector=selector,
                type=locator_type,
                page="unknown",
                description="",
            )

        return None

    def _detect_locator_type(self, selector: str) -> str:
        """Detect locator type from selector"""
        if selector.startswith("#"):
            return "id"
        elif selector.startswith("."):
            return "class"
        elif selector.startswith("/") or selector.startswith("//"):
            return "xpath"
        elif selector.startswith("[") and selector.endswith("]"):
            return "css"
        else:
            return "css"

    def _parse_javascript_page_object(
        self, content: str, file_path: str
    ) -> Optional[FrameworkPageObject]:
        """Parse JavaScript page object"""
        # Extract class name
        class_match = re.search(r"class\s+(\w+)", content)
        if not class_match:
            return None

        class_name = class_match.group(1)

        # Extract URL
        url_match = re.search(r'url\s*=\s*["\']([^"\']+)["\']', content)
        url = url_match.group(1) if url_match else ""

        # Extract locators
        locators = []
        locator_patterns = {
            "get": r'get\s*\(\s*["\']([^"\']+)["\']\s*\)',
            "locator": r'locator\s*\(\s*["\']([^"\']+)["\']\s*\)',
        }

        for method_name, pattern in locator_patterns.items():
            matches = re.findall(pattern, content)
            for i, selector in enumerate(matches):
                locator_type = self._detect_locator_type(selector)
                locators.append(
                    FrameworkLocator(
                        name=f"{method_name}_{i}",
                        selector=selector,
                        type=locator_type,
                        page=class_name,
                        description="",
                    )
                )

        # Extract methods
        methods = []
        method_matches = re.findall(r"(\w+)\s*\(\s*[^)]*\s*\)\s*\{", content)
        methods.extend(method_matches)

        return FrameworkPageObject(
            name=class_name,
            url=url,
            locators=locators,
            methods=methods,
            file_path=file_path,
            framework_type="javascript",
        )

    def _extract_locators(
        self, framework_path: str, framework_type: str
    ) -> List[FrameworkLocator]:
        """Extract all locators from framework"""
        locators = []

        # Extract from page objects
        page_objects = self._extract_page_objects(framework_path, framework_type)
        for page_object in page_objects:
            locators.extend(page_object.locators)

        # Extract from test files
        test_cases = self._extract_test_cases(framework_path, framework_type)
        for test_case in test_cases:
            for step in test_case.steps:
                if step.get("action") in ["click", "fill", "select"]:
                    # Extract locator from step
                    locator = self._extract_locator_from_step(step, test_case.name)
                    if locator:
                        locators.append(locator)

        return locators

    def _extract_locator_from_step(
        self, step: Dict[str, Any], test_name: str
    ) -> Optional[FrameworkLocator]:
        """Extract locator from test step"""
        args = step.get("args", [])
        if args:
            selector = args[0]
            locator_type = self._detect_locator_type(selector)

            return FrameworkLocator(
                name=f"step_locator_{test_name}",
                selector=selector,
                type=locator_type,
                page="test",
                description=f"Extracted from test step in {test_name}",
            )

        return None

    def _extract_configurations(
        self, framework_path: str, framework_type: str
    ) -> List[FrameworkConfig]:
        """Extract configurations from framework"""
        configurations = []

        config_files = {
            "pytest": ["pytest.ini", "conftest.py", "pyproject.toml"],
            "playwright": ["playwright.config.js", "playwright.config.ts"],
            "cypress": ["cypress.json", "cypress.config.js"],
            "testng": ["testng.xml"],
            "java": ["pom.xml", "build.gradle"],
        }

        files_to_check = config_files.get(framework_type, [])

        for config_file in files_to_check:
            config_path = os.path.join(framework_path, config_file)
            if os.path.exists(config_path):
                config = self._parse_config_file(config_path, framework_type)
                if config:
                    configurations.append(config)

        return configurations

    def _parse_config_file(
        self, config_path: str, framework_type: str
    ) -> Optional[FrameworkConfig]:
        """Parse configuration file"""
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                content = f.read()

            config_name = os.path.basename(config_path)

            if config_name.endswith(".ini"):
                return self._parse_ini_config(content, config_path, framework_type)
            elif config_name.endswith(".json"):
                return self._parse_json_config(content, config_path, framework_type)
            elif config_name.endswith(".js") or config_name.endswith(".ts"):
                return self._parse_js_config(content, config_path, framework_type)
            elif config_name.endswith(".xml"):
                return self._parse_xml_config(content, config_path, framework_type)

        except Exception as e:
            logger.warning(f"Error parsing config file {config_path}: {e}")

        return None

    def _parse_ini_config(
        self, content: str, file_path: str, framework_type: str
    ) -> FrameworkConfig:
        """Parse INI configuration file"""
        settings = {}

        for line in content.split("\n"):
            if "=" in line and not line.strip().startswith("#"):
                key, value = line.split("=", 1)
                settings[key.strip()] = value.strip()

        return FrameworkConfig(
            config_type="test_configuration",
            settings=settings,
            file_path=file_path,
            framework_type=framework_type,
        )

    def _parse_json_config(
        self, content: str, file_path: str, framework_type: str
    ) -> FrameworkConfig:
        """Parse JSON configuration file"""
        try:
            settings = json.loads(content)
            return FrameworkConfig(
                config_type="test_configuration",
                settings=settings,
                file_path=file_path,
                framework_type=framework_type,
            )
        except:
            return FrameworkConfig(
                config_type="test_configuration",
                settings={},
                file_path=file_path,
                framework_type=framework_type,
            )

    def _parse_js_config(
        self, content: str, file_path: str, framework_type: str
    ) -> FrameworkConfig:
        """Parse JavaScript configuration file"""
        settings = {}

        # Extract configuration objects (simplified parsing)
        config_patterns = {
            "use": r"use:\s*\{([^}]+)\}",
            "projects": r"projects:\s*\[([^\]]+)\]",
            "timeout": r"timeout:\s*(\d+)",
            "retries": r"retries:\s*(\d+)",
        }

        for key, pattern in config_patterns.items():
            matches = re.findall(pattern, content, re.DOTALL)
            if matches:
                settings[key] = matches[0] if len(matches) == 1 else matches

        return FrameworkConfig(
            config_type="test_configuration",
            settings=settings,
            file_path=file_path,
            framework_type=framework_type,
        )

    def _parse_xml_config(
        self, content: str, file_path: str, framework_type: str
    ) -> FrameworkConfig:
        """Parse XML configuration file"""
        # Simplified XML parsing
        settings = {}

        # Extract key attributes and values
        param_pattern = r'<parameter\s+name="([^"]+)"\s+value="([^"]+)"'
        matches = re.findall(param_pattern, content)

        for name, value in matches:
            settings[name] = value

        return FrameworkConfig(
            config_type="test_configuration",
            settings=settings,
            file_path=file_path,
            framework_type=framework_type,
        )

    def _extract_test_data(
        self, framework_path: str, framework_type: str
    ) -> List[FrameworkData]:
        """Extract test data from framework"""
        test_data = []

        data_extensions = [".json", ".csv", ".yaml", ".yml", ".xlsx", ".xls"]

        for root, dirs, files in os.walk(framework_path):
            for file in files:
                if any(file.endswith(ext) for ext in data_extensions):
                    file_path = os.path.join(root, file)
                    data = self._parse_test_data_file(file_path)
                    if data:
                        test_data.append(data)

        return test_data

    def _parse_test_data_file(self, file_path: str) -> Optional[FrameworkData]:
        """Parse test data file"""
        try:
            file_name = os.path.basename(file_path)
            data_type = self._determine_data_type(file_name)
            file_format = os.path.splitext(file_path)[1][1:]  # Remove dot

            if file_format == "json":
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
            elif file_format in ["yaml", "yml"]:
                # Would need yaml library
                data = {"content": "yaml_file_detected"}
            else:
                data = {"content": f"{file_format}_file_detected"}

            return FrameworkData(
                data_type=data_type, data=data, file_path=file_path, format=file_format
            )

        except Exception as e:
            logger.warning(f"Error parsing test data file {file_path}: {e}")
            return None

    def _determine_data_type(self, filename: str) -> str:
        """Determine data type from filename"""
        filename_lower = filename.lower()

        if "user" in filename_lower:
            return "users"
        elif "product" in filename_lower:
            return "products"
        elif "test" in filename_lower:
            return "test_data"
        elif "config" in filename_lower:
            return "configuration"
        else:
            return "general"

    def _extract_utilities(self, framework_path: str, framework_type: str) -> List[str]:
        """Extract utility files and functions"""
        utilities = []

        utility_patterns = {
            "python": ["*util*.py", "*helper*.py", "*common*.py"],
            "javascript": ["*util*.js", "*helper*.js", "*common*.js"],
            "java": ["*Util.java", "*Helper.java", "*Common.java"],
        }

        patterns = utility_patterns.get(framework_type, [])

        for root, dirs, files in os.walk(framework_path):
            for file in files:
                for pattern in patterns:
                    if self._matches_pattern(file, pattern):
                        utilities.append(os.path.join(root, file))

        return utilities

    def _extract_reporting_config(
        self, framework_path: str, framework_type: str
    ) -> Dict[str, Any]:
        """Extract reporting configuration"""
        reporting_config = {}

        # Look for reporting configurations
        if framework_type == "pytest":
            # Check pytest.ini for reporting options
            pytest_ini = os.path.join(framework_path, "pytest.ini")
            if os.path.exists(pytest_ini):
                with open(pytest_ini, "r", encoding="utf-8") as f:
                    content = f.read()
                    if "allure" in content:
                        reporting_config["allure"] = True
                    if "html" in content:
                        reporting_config["html"] = True

        elif framework_type == "playwright":
            # Check playwright.config.js for reporting
            config_file = os.path.join(framework_path, "playwright.config.js")
            if os.path.exists(config_file):
                with open(config_file, "r", encoding="utf-8") as f:
                    content = f.read()
                    if "reporter" in content:
                        reporting_config["reporter"] = True

        return reporting_config

    def _extract_dependencies(
        self, framework_path: str, framework_type: str
    ) -> List[str]:
        """Extract framework dependencies"""
        dependencies = []

        if framework_type in ["pytest", "python"]:
            requirements_file = os.path.join(framework_path, "requirements.txt")
            if os.path.exists(requirements_file):
                with open(requirements_file, "r", encoding="utf-8") as f:
                    dependencies = [
                        line.strip() for line in f.readlines() if line.strip()
                    ]

        elif framework_type in ["playwright", "cypress", "jest"]:
            package_json = os.path.join(framework_path, "package.json")
            if os.path.exists(package_json):
                try:
                    with open(package_json, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        deps = data.get("dependencies", {})
                        dev_deps = data.get("devDependencies", {})
                        all_deps = {**deps, **dev_deps}
                        dependencies = [
                            f"{name}@{version}" for name, version in all_deps.items()
                        ]
                except:
                    pass

        return dependencies

    def _analyze_structure(self, framework_path: str) -> Dict[str, Any]:
        """Analyze framework structure"""
        structure = {
            "total_files": 0,
            "test_files": 0,
            "page_object_files": 0,
            "config_files": 0,
            "data_files": 0,
            "directory_structure": {},
            "file_types": {},
        }

        for root, dirs, files in os.walk(framework_path):
            relative_root = os.path.relpath(root, framework_path)

            structure["directory_structure"][relative_root] = {
                "directories": dirs,
                "files": files,
            }

            structure["total_files"] += len(files)

            for file in files:
                file_ext = os.path.splitext(file)[1]
                structure["file_types"][file_ext] = (
                    structure["file_types"].get(file_ext, 0) + 1
                )

                if file.startswith("test_") or file.endswith(".spec.js"):
                    structure["test_files"] += 1
                elif "page" in file.lower() or "Page" in file:
                    structure["page_object_files"] += 1
                elif file.endswith((".ini", ".json", ".config.js")):
                    structure["config_files"] += 1
                elif file.endswith((".json", ".csv", ".yaml")):
                    structure["data_files"] += 1

        return structure

    def convert_to_neo_format(self, analysis: FrameworkAnalysis) -> Dict[str, Any]:
        """Convert framework analysis to NEO format"""
        return {
            "framework_info": {
                "type": analysis.framework_type,
                "version": analysis.framework_version,
                "dependencies": analysis.dependencies,
            },
            "test_scenarios": [
                self._convert_test_case(tc) for tc in analysis.test_cases
            ],
            "page_objects": [
                self._convert_page_object(po) for po in analysis.page_objects
            ],
            "locators": [self._convert_locator(loc) for loc in analysis.locators],
            "configurations": [
                self._convert_config(config) for config in analysis.configurations
            ],
            "test_data": [self._convert_test_data(td) for td in analysis.test_data],
            "utilities": analysis.utilities,
            "reporting_config": analysis.reporting_config,
            "structure_analysis": analysis.structure_analysis,
        }

    def _convert_test_case(self, test_case: FrameworkTestCase) -> Dict[str, Any]:
        """Convert framework test case to NEO format"""
        return {
            "name": test_case.name,
            "description": test_case.description,
            "type": "e2e",  # Default type
            "steps": test_case.steps,
            "validation_points": test_case.assertions,
            "test_data": test_case.test_data,
            "priority": test_case.priority,
            "tags": test_case.tags,
            "source": "existing_framework",
            "original_framework": test_case.framework_type,
            "original_file": test_case.file_path,
        }

    def _convert_page_object(self, page_object: FrameworkPageObject) -> Dict[str, Any]:
        """Convert framework page object to NEO format"""
        return {
            "name": page_object.name,
            "url": page_object.url,
            "locators": [self._convert_locator(loc) for loc in page_object.locators],
            "methods": page_object.methods,
            "source": "existing_framework",
            "original_framework": page_object.framework_type,
            "original_file": page_object.file_path,
        }

    def _convert_locator(self, locator: FrameworkLocator) -> Dict[str, Any]:
        """Convert framework locator to NEO format"""
        return {
            "name": locator.name,
            "selector": locator.selector,
            "type": locator.type,
            "page": locator.page,
            "description": locator.description,
            "priority": locator.priority,
            "source": "existing_framework",
        }

    def _convert_config(self, config: FrameworkConfig) -> Dict[str, Any]:
        """Convert framework config to NEO format"""
        return {
            "type": config.config_type,
            "settings": config.settings,
            "source": "existing_framework",
            "original_framework": config.framework_type,
            "original_file": config.file_path,
        }

    def _convert_test_data(self, test_data: FrameworkData) -> Dict[str, Any]:
        """Convert framework test data to NEO format"""
        return {
            "type": test_data.data_type,
            "data": test_data.data,
            "format": test_data.format,
            "source": "existing_framework",
            "original_file": test_data.file_path,
        }
