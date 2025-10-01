"""
NEO Generator - Test Generation Module
"""

import os
from typing import Dict, Any, List, Optional
from jinja2 import Environment, FileSystemLoader, Template
import json
import yaml
from pathlib import Path


class TestGenerator:
    """Advanced test generator for multiple frameworks"""

    def __init__(self, templates_dir: str = "templates"):
        """Initialize test generator"""
        self.templates_dir = templates_dir
        self.env = Environment(
            loader=FileSystemLoader(templates_dir), trim_blocks=True, lstrip_blocks=True
        )

        # Test frameworks supported
        self.frameworks = {
            "python_selenium": {
                "name": "Python + Selenium",
                "extension": ".py",
                "template": "python_e2e_test.py.j2",
            },
            "javascript_playwright": {
                "name": "JavaScript + Playwright",
                "extension": ".js",
                "template": "javascript_e2e_test.js.j2",
            },
            "python_pytest": {
                "name": "Python + Pytest",
                "extension": ".py",
                "template": "python_pytest_test.py.j2",
            },
            "javascript_jest": {
                "name": "JavaScript + Jest",
                "extension": ".js",
                "template": "javascript_jest_test.js.j2",
            },
        }

    def generate_tests(
        self,
        project_data: Dict[str, Any],
        test_plan: Dict[str, Any],
        framework: str = "python_selenium",
        output_dir: str = "generated_tests",
    ) -> Dict[str, Any]:
        """
        Generate tests based on project data and test plan
        """
        try:
            # Validate framework
            if framework not in self.frameworks:
                return {
                    "status": "error",
                    "error": f"Unsupported framework: {framework}",
                    "supported_frameworks": list(self.frameworks.keys()),
                }

            # Create output directory
            output_path = Path(output_dir)
            output_path.mkdir(exist_ok=True)

            # Generate test files
            generated_files = []

            # Generate E2E tests
            if "e2e" in test_plan.get("test_types", []):
                e2e_files = self._generate_e2e_tests(
                    project_data, test_plan, framework, output_path
                )
                generated_files.extend(e2e_files)

            # Generate API tests
            if "api" in test_plan.get("test_types", []):
                api_files = self._generate_api_tests(
                    project_data, test_plan, framework, output_path
                )
                generated_files.extend(api_files)

            # Generate configuration files
            config_files = self._generate_config_files(
                project_data, test_plan, framework, output_path
            )
            generated_files.extend(config_files)

            # Generate README
            readme_file = self._generate_readme(
                project_data, test_plan, framework, output_path
            )
            generated_files.append(readme_file)

            return {
                "status": "success",
                "framework": framework,
                "output_directory": str(output_path),
                "generated_files": generated_files,
                "total_files": len(generated_files),
            }

        except Exception as e:
            return {"status": "error", "error": str(e), "framework": framework}

    def _generate_e2e_tests(
        self,
        project_data: Dict[str, Any],
        test_plan: Dict[str, Any],
        framework: str,
        output_path: Path,
    ) -> List[Dict[str, Any]]:
        """Generate E2E test files"""
        generated_files = []

        # Get test scenarios from test plan
        test_scenarios = test_plan.get("test_scenarios", [])

        if not test_scenarios:
            # Generate basic test scenarios from project data
            test_scenarios = self._generate_basic_scenarios(project_data)

        # Group scenarios by functionality
        scenario_groups = self._group_scenarios_by_functionality(test_scenarios)

        for group_name, scenarios in scenario_groups.items():
            # Generate test file for each group
            test_file = self._generate_test_file(
                project_data=project_data,
                test_plan=test_plan,
                framework=framework,
                test_type="e2e",
                group_name=group_name,
                scenarios=scenarios,
                output_path=output_path,
            )

            if test_file:
                generated_files.append(test_file)

        return generated_files

    def _generate_api_tests(
        self,
        project_data: Dict[str, Any],
        test_plan: Dict[str, Any],
        framework: str,
        output_path: Path,
    ) -> List[Dict[str, Any]]:
        """Generate API test files"""
        generated_files = []

        # Get API endpoints from project data
        api_endpoints = project_data.get("api_endpoints", [])

        if not api_endpoints:
            return generated_files

        # Group endpoints by functionality
        endpoint_groups = self._group_endpoints_by_functionality(api_endpoints)

        for group_name, endpoints in endpoint_groups.items():
            # Generate API test file for each group
            test_file = self._generate_test_file(
                project_data=project_data,
                test_plan=test_plan,
                framework=framework,
                test_type="api",
                group_name=group_name,
                scenarios=endpoints,
                output_path=output_path,
            )

            if test_file:
                generated_files.append(test_file)

        return generated_files

    def _generate_test_file(
        self,
        project_data: Dict[str, Any],
        test_plan: Dict[str, Any],
        framework: str,
        test_type: str,
        group_name: str,
        scenarios: List[Any],
        output_path: Path,
    ) -> Optional[Dict[str, Any]]:
        """Generate a single test file"""
        try:
            # Get framework info
            framework_info = self.frameworks[framework]
            template_name = framework_info["template"]

            # Create test data for template
            test_data = {
                "project_name": project_data.get("name", "Test Project"),
                "project_url": project_data.get("url", ""),
                "test_type": test_type,
                "group_name": group_name,
                "scenarios": scenarios,
                "framework": framework_info["name"],
                "timestamp": "2024-01-01T00:00:00Z",
                "test_plan": test_plan,
            }

            # Load and render template
            template = self.env.get_template(template_name)
            test_content = template.render(**test_data)

            # Create file path
            file_name = f"test_{test_type}_{group_name.lower().replace(' ', '_')}{framework_info['extension']}"
            file_path = output_path / file_name

            # Write test file
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(test_content)

            return {
                "file_name": file_name,
                "file_path": str(file_path),
                "test_type": test_type,
                "group_name": group_name,
                "framework": framework,
                "scenarios_count": len(scenarios),
            }

        except Exception as e:
            print(f"Error generating test file: {e}")
            return None

    def _generate_basic_scenarios(
        self, project_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Generate basic test scenarios from project data"""
        scenarios = []

        # Basic navigation scenario
        scenarios.append(
            {
                "name": "Homepage Navigation",
                "description": "Verify homepage loads correctly",
                "steps": [
                    "Navigate to homepage",
                    "Verify page title",
                    "Verify main elements are present",
                ],
                "expected_result": "Homepage loads successfully",
            }
        )

        # Form submission scenario (if forms exist)
        elements = project_data.get("elements", {})
        forms = elements.get("forms", [])

        if forms:
            scenarios.append(
                {
                    "name": "Form Submission",
                    "description": "Test form submission functionality",
                    "steps": [
                        "Fill out form fields",
                        "Submit form",
                        "Verify submission response",
                    ],
                    "expected_result": "Form submits successfully",
                }
            )

        # Link navigation scenario
        links = elements.get("links", [])
        if links:
            scenarios.append(
                {
                    "name": "Link Navigation",
                    "description": "Test link navigation",
                    "steps": [
                        "Click on navigation links",
                        "Verify page loads",
                        "Verify correct content",
                    ],
                    "expected_result": "Links navigate correctly",
                }
            )

        return scenarios

    def _group_scenarios_by_functionality(
        self, scenarios: List[Dict[str, Any]]
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Group test scenarios by functionality"""
        groups = {"Navigation": [], "Forms": [], "Authentication": [], "General": []}

        for scenario in scenarios:
            name = scenario.get("name", "").lower()

            if "login" in name or "auth" in name or "sign" in name:
                groups["Authentication"].append(scenario)
            elif "form" in name or "submit" in name:
                groups["Forms"].append(scenario)
            elif "nav" in name or "link" in name or "page" in name:
                groups["Navigation"].append(scenario)
            else:
                groups["General"].append(scenario)

        # Remove empty groups
        return {k: v for k, v in groups.items() if v}

    def _group_endpoints_by_functionality(
        self, endpoints: List[Dict[str, Any]]
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Group API endpoints by functionality"""
        groups = {
            "Authentication": [],
            "User Management": [],
            "Data Operations": [],
            "General": [],
        }

        for endpoint in endpoints:
            url = endpoint.get("url", "").lower()
            method = endpoint.get("method", "").upper()

            if "auth" in url or "login" in url or "token" in url:
                groups["Authentication"].append(endpoint)
            elif "user" in url or "profile" in url or "account" in url:
                groups["User Management"].append(endpoint)
            elif method in ["POST", "PUT", "DELETE"] or "data" in url:
                groups["Data Operations"].append(endpoint)
            else:
                groups["General"].append(endpoint)

        # Remove empty groups
        return {k: v for k, v in groups.items() if v}

    def _generate_config_files(
        self,
        project_data: Dict[str, Any],
        test_plan: Dict[str, Any],
        framework: str,
        output_path: Path,
    ) -> List[Dict[str, Any]]:
        """Generate configuration files"""
        config_files = []

        # Generate pytest.ini for Python tests
        if framework.startswith("python"):
            pytest_config = self._generate_pytest_config(project_data, test_plan)
            pytest_file = output_path / "pytest.ini"
            with open(pytest_file, "w", encoding="utf-8") as f:
                f.write(pytest_config)

            config_files.append(
                {
                    "file_name": "pytest.ini",
                    "file_path": str(pytest_file),
                    "type": "configuration",
                }
            )

        # Generate package.json for JavaScript tests
        if framework.startswith("javascript"):
            package_json = self._generate_package_json(
                project_data, test_plan, framework
            )
            package_file = output_path / "package.json"
            with open(package_file, "w", encoding="utf-8") as f:
                json.dump(package_json, f, indent=2)

            config_files.append(
                {
                    "file_name": "package.json",
                    "file_path": str(package_file),
                    "type": "configuration",
                }
            )

        # Generate requirements.txt for Python
        if framework.startswith("python"):
            requirements = self._generate_requirements(
                project_data, test_plan, framework
            )
            req_file = output_path / "requirements.txt"
            with open(req_file, "w", encoding="utf-8") as f:
                f.write(requirements)

            config_files.append(
                {
                    "file_name": "requirements.txt",
                    "file_path": str(req_file),
                    "type": "configuration",
                }
            )

        return config_files

    def _generate_pytest_config(
        self, project_data: Dict[str, Any], test_plan: Dict[str, Any]
    ) -> str:
        """Generate pytest.ini configuration"""
        return f"""[tool:pytest]
testpaths = .
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    --verbose
    --tb=short
    --strict-markers
    --disable-warnings
    --html=reports/report.html
    --self-contained-html
markers =
    smoke: Smoke tests
    regression: Regression tests
    e2e: End-to-end tests
    api: API tests
"""

    def _generate_package_json(
        self, project_data: Dict[str, Any], test_plan: Dict[str, Any], framework: str
    ) -> Dict[str, Any]:
        """Generate package.json for JavaScript tests"""
        scripts = {
            "test": "jest",
            "test:watch": "jest --watch",
            "test:coverage": "jest --coverage",
        }

        if framework == "javascript_playwright":
            scripts.update(
                {
                    "test:e2e": "playwright test",
                    "test:e2e:ui": "playwright test --ui",
                    "test:e2e:headed": "playwright test --headed",
                }
            )

        return {
            "name": project_data.get("name", "test-project").lower().replace(" ", "-"),
            "version": "1.0.0",
            "description": f"Generated tests for {project_data.get('name', 'Test Project')}",
            "scripts": scripts,
            "devDependencies": {"jest": "^29.0.0", "@playwright/test": "^1.40.0"},
        }

    def _generate_requirements(
        self, project_data: Dict[str, Any], test_plan: Dict[str, Any], framework: str
    ) -> str:
        """Generate requirements.txt for Python tests"""
        requirements = [
            "pytest>=7.0.0",
            "pytest-html>=3.0.0",
            "pytest-cov>=4.0.0",
            "pytest-xdist>=3.0.0",
        ]

        if framework == "python_selenium":
            requirements.extend(["selenium>=4.0.0", "webdriver-manager>=3.8.0"])

        return "\n".join(requirements)

    def _generate_readme(
        self,
        project_data: Dict[str, Any],
        test_plan: Dict[str, Any],
        framework: str,
        output_path: Path,
    ) -> Dict[str, Any]:
        """Generate README.md file"""
        framework_info = self.frameworks[framework]

        readme_content = f"""# {project_data.get('name', 'Test Project')} - Generated Tests

## Overview

This directory contains automatically generated test files for {project_data.get('name', 'Test Project')}.

**Framework**: {framework_info['name']}
**Generated**: {test_plan.get('timestamp', '2024-01-01T00:00:00Z')}
**Test Types**: {', '.join(test_plan.get('test_types', []))}

## Project Information

- **URL**: {project_data.get('url', 'N/A')}
- **Domain**: {project_data.get('basic_info', {}).get('domain', 'N/A')}
- **Parse Level**: {project_data.get('metadata', {}).get('parse_level', 'N/A')}

## Test Structure

```
generated_tests/
├── test_e2e_*.py/js    # End-to-end tests
├── test_api_*.py/js    # API tests
├── requirements.txt    # Python dependencies
├── package.json        # JavaScript dependencies
└── README.md          # This file
```

## Running Tests

### Python + Selenium
```bash
pip install -r requirements.txt
pytest test_e2e_*.py -v
```

### JavaScript + Playwright
```bash
npm install
npm run test:e2e
```

## Test Scenarios

{self._format_test_scenarios(test_plan.get('test_scenarios', []))}

## Configuration

The tests are configured to run against: {project_data.get('url', 'N/A')}

Make sure to update the base URL in the test files if needed.

## Generated by NEO Framework

This test suite was automatically generated by the NEO Universal Testing Framework.
"""

        readme_file = output_path / "README.md"
        with open(readme_file, "w", encoding="utf-8") as f:
            f.write(readme_content)

        return {
            "file_name": "README.md",
            "file_path": str(readme_file),
            "type": "documentation",
        }

    def _format_test_scenarios(self, scenarios: List[Dict[str, Any]]) -> str:
        """Format test scenarios for README"""
        if not scenarios:
            return "No specific test scenarios provided."

        formatted = []
        for i, scenario in enumerate(scenarios, 1):
            name = scenario.get("name", f"Scenario {i}")
            description = scenario.get("description", "No description")
            formatted.append(f"{i}. **{name}**: {description}")

        return "\n".join(formatted)
