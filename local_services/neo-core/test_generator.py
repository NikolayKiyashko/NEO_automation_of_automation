"""
NEO Core - Test Generator
Generates comprehensive test scenarios based on collected data
"""

import logging
from typing import Dict, List, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class TestGenerator:
    """
    Generates comprehensive test scenarios based on collected data
    Creates test cases for UI, API, performance, security, and accessibility
    """

    def __init__(self):
        self.test_scenarios = []
        self.test_templates = {
            "ui": self._generate_ui_tests,
            "api": self._generate_api_tests,
            "performance": self._generate_performance_tests,
            "security": self._generate_security_tests,
            "accessibility": self._generate_accessibility_tests,
            "e2e": self._generate_e2e_tests
        }

    async def generate_test_scenarios(self, comprehensive_data: Dict[str, Any], analysis_level: str = "comprehensive") -> List[Dict[str, Any]]:
        """
        Generate test scenarios based on comprehensive data

        Args:
            comprehensive_data: Collected data from web analysis
            analysis_level: Level of analysis (basic, medium, comprehensive)

        Returns:
            List of test scenarios
        """
        logger.info(f"Generating test scenarios for {analysis_level} analysis level")

        test_scenarios = []

        try:
            # Generate UI tests
            ui_tests = await self._generate_ui_tests(comprehensive_data)
            test_scenarios.extend(ui_tests)

            # Generate API tests
            api_tests = await self._generate_api_tests(comprehensive_data)
            test_scenarios.extend(api_tests)

            # Generate performance tests
            if analysis_level in ["medium", "comprehensive"]:
                performance_tests = await self._generate_performance_tests(comprehensive_data)
                test_scenarios.extend(performance_tests)

            # Generate security tests
            if analysis_level in ["medium", "comprehensive"]:
                security_tests = await self._generate_security_tests(comprehensive_data)
                test_scenarios.extend(security_tests)

            # Generate accessibility tests
            if analysis_level in ["medium", "comprehensive"]:
                accessibility_tests = await self._generate_accessibility_tests(comprehensive_data)
                test_scenarios.extend(accessibility_tests)

            # Generate E2E tests
            if analysis_level == "comprehensive":
                e2e_tests = await self._generate_e2e_tests(comprehensive_data)
                test_scenarios.extend(e2e_tests)

            self.test_scenarios = test_scenarios
            logger.info(f"Generated {len(test_scenarios)} test scenarios")

            return test_scenarios

        except Exception as e:
            logger.error(f"Error generating test scenarios: {e}")
            return []

    async def _generate_ui_tests(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate UI test scenarios"""
        ui_tests = []

        # Form tests
        forms = data.get("forms", [])
        for i, form in enumerate(forms):
            form_tests = [
                {
                    "name": f"test_form_{i+1}_load",
                    "description": f"Test form {i+1} loads correctly",
                    "type": "ui",
                    "category": "form",
                    "priority": "high",
                    "steps": [
                        f"Navigate to page containing form {i+1}",
                        f"Verify form {i+1} is visible",
                        f"Verify form {i+1} has action: {form.get('action', 'N/A')}",
                        f"Verify form {i+1} has method: {form.get('method', 'GET')}"
                    ],
                    "expected_elements": [f"form:has([action='{form.get('action', '')}'])"],
                    "form_data": form
                }
            ]

            # Input field tests
            inputs = form.get("inputs", [])
            for j, input_field in enumerate(inputs):
                if input_field.get("required"):
                    form_tests.append({
                        "name": f"test_form_{i+1}_input_{j+1}_required",
                        "description": f"Test required validation for input {j+1} in form {i+1}",
                        "type": "ui",
                        "category": "form_validation",
                        "priority": "high",
                        "steps": [
                            f"Navigate to form {i+1}",
                            f"Leave input {input_field.get('name', input_field.get('id', 'field'))} empty",
                            "Submit form",
                            "Verify validation error is displayed"
                        ],
                        "expected_elements": [f"input[name='{input_field.get('name', '')}']"],
                        "validation_rule": "required"
                    })

                if input_field.get("type") == "email":
                    form_tests.append({
                        "name": f"test_form_{i+1}_email_validation",
                        "description": f"Test email validation for input {j+1} in form {i+1}",
                        "type": "ui",
                        "category": "form_validation",
                        "priority": "medium",
                        "steps": [
                            f"Navigate to form {i+1}",
                            f"Enter invalid email in input {input_field.get('name', input_field.get('id', 'field'))}",
                            "Submit form",
                            "Verify email validation error is displayed"
                        ],
                        "expected_elements": [f"input[type='email']"],
                        "validation_rule": "email_format"
                    })

            ui_tests.extend(form_tests)

        # Button tests
        buttons = data.get("interactive_elements", {}).get("buttons", [])
        for i, button in enumerate(buttons):
            ui_tests.append({
                "name": f"test_button_{i+1}_click",
                "description": f"Test button {i+1} click functionality",
                "type": "ui",
                "category": "button",
                "priority": "medium",
                "steps": [
                    f"Navigate to page with button {i+1}",
                    f"Verify button {i+1} is visible and enabled",
                    f"Click button {i+1}",
                    "Verify expected action occurs"
                ],
                "expected_elements": [f"button:has-text('{button.get('text', '')}')"],
                "button_data": button
            })

        # Link tests
        links = data.get("interactive_elements", {}).get("links", [])
        for i, link in enumerate(links):
            if link.get("href") and not link.get("href").startswith("#"):
                ui_tests.append({
                    "name": f"test_link_{i+1}_navigation",
                    "description": f"Test link {i+1} navigation",
                    "type": "ui",
                    "category": "navigation",
                    "priority": "medium",
                    "steps": [
                        f"Navigate to page with link {i+1}",
                        f"Verify link {i+1} is visible",
                        f"Click link {i+1}",
                        f"Verify navigation to {link.get('href')}"
                    ],
                    "expected_elements": [f"a[href='{link.get('href', '')}']"],
                    "link_data": link
                })

        return ui_tests

    async def _generate_api_tests(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate API test scenarios"""
        api_tests = []

        # This would typically come from API interceptor data
        # For now, we'll generate basic API tests based on forms
        forms = data.get("forms", [])

        for i, form in enumerate(forms):
            if form.get("action") and form.get("method") != "GET":
                api_tests.append({
                    "name": f"test_api_form_{i+1}_submission",
                    "description": f"Test API submission for form {i+1}",
                    "type": "api",
                    "category": "form_submission",
                    "priority": "high",
                    "method": form.get("method", "POST"),
                    "url": form.get("action", ""),
                    "steps": [
                        f"Prepare test data for form {i+1}",
                        f"Send {form.get('method', 'POST')} request to {form.get('action', '')}",
                        "Verify response status is 200 or 201",
                        "Verify response contains expected data"
                    ],
                    "expected_status": 200,
                    "form_data": form
                })

        return api_tests

    async def _generate_performance_tests(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate performance test scenarios"""
        performance_tests = []

        performance_data = data.get("performance", {})

        # Page load performance test
        performance_tests.append({
            "name": "test_page_load_performance",
            "description": "Test page load performance meets requirements",
            "type": "performance",
            "category": "page_load",
            "priority": "high",
            "steps": [
                "Navigate to page",
                "Measure page load time",
                "Verify page load time is under 3 seconds",
                "Measure first contentful paint",
                "Verify first contentful paint is under 1.5 seconds"
            ],
            "performance_thresholds": {
                "page_load_time": 3000,  # 3 seconds
                "first_contentful_paint": 1500,  # 1.5 seconds
                "dom_content_loaded": 2000  # 2 seconds
            },
            "performance_data": performance_data
        })

        # Resource loading performance test
        performance_tests.append({
            "name": "test_resource_loading_performance",
            "description": "Test resource loading performance",
            "type": "performance",
            "category": "resource_loading",
            "priority": "medium",
            "steps": [
                "Navigate to page",
                "Measure resource loading times",
                "Verify no resources take longer than 5 seconds",
                "Check for slow resources",
                "Verify total page size is reasonable"
            ],
            "performance_thresholds": {
                "max_resource_time": 5000,  # 5 seconds
                "max_total_size": 5000000  # 5MB
            }
        })

        return performance_tests

    async def _generate_security_tests(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate security test scenarios"""
        security_tests = []

        security_data = data.get("security", {})

        # HTTPS test
        security_tests.append({
            "name": "test_https_enforcement",
            "description": "Test that site uses HTTPS",
            "type": "security",
            "category": "encryption",
            "priority": "high",
            "steps": [
                "Navigate to site",
                "Verify URL starts with https://",
                "Check for mixed content warnings",
                "Verify SSL certificate is valid"
            ],
            "expected_result": "HTTPS enabled",
            "security_data": security_data
        })

        # Form security test
        forms = data.get("forms", [])
        for i, form in enumerate(forms):
            if form.get("action"):
                security_tests.append({
                    "name": f"test_form_{i+1}_security",
                    "description": f"Test security of form {i+1} submission",
                    "type": "security",
                    "category": "form_security",
                    "priority": "high",
                    "steps": [
                        f"Navigate to form {i+1}",
                        f"Verify form action uses HTTPS: {form.get('action', '')}",
                        "Check for CSRF protection",
                        "Verify sensitive data is not exposed in URL"
                    ],
                    "expected_result": "Form submission is secure",
                    "form_data": form
                })

        # Input validation test
        for i, form in enumerate(forms):
            inputs = form.get("inputs", [])
            for j, input_field in enumerate(inputs):
                if input_field.get("type") in ["text", "email", "password"]:
                    security_tests.append({
                        "name": f"test_input_{i+1}_{j+1}_xss_protection",
                        "description": f"Test XSS protection for input {j+1} in form {i+1}",
                        "type": "security",
                        "category": "input_validation",
                        "priority": "high",
                        "steps": [
                            f"Navigate to form {i+1}",
                            f"Enter XSS payload in input {input_field.get('name', input_field.get('id', 'field'))}",
                            "Submit form",
                            "Verify XSS payload is not executed",
                            "Check for proper input sanitization"
                        ],
                        "test_payloads": [
                            "<script>alert('XSS')</script>",
                            "javascript:alert('XSS')",
                            "<img src=x onerror=alert('XSS')>"
                        ],
                        "expected_result": "XSS payload is sanitized"
                    })

        return security_tests

    async def _generate_accessibility_tests(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate accessibility test scenarios"""
        accessibility_tests = []

        accessibility_data = data.get("accessibility", {})

        # Image alt text test
        if accessibility_data.get("images_without_alt"):
            accessibility_tests.append({
                "name": "test_images_have_alt_text",
                "description": "Test that all images have alt text",
                "type": "accessibility",
                "category": "images",
                "priority": "high",
                "steps": [
                    "Navigate to page",
                    "Find all images",
                    "Verify each image has alt attribute",
                    "Verify alt text is descriptive"
                ],
                "expected_result": "All images have descriptive alt text",
                "accessibility_data": accessibility_data
            })

        # Form label test
        if accessibility_data.get("form_labels_missing"):
            accessibility_tests.append({
                "name": "test_form_inputs_have_labels",
                "description": "Test that all form inputs have labels",
                "type": "accessibility",
                "category": "forms",
                "priority": "high",
                "steps": [
                    "Navigate to page",
                    "Find all form inputs",
                    "Verify each input has associated label",
                    "Verify labels are properly linked"
                ],
                "expected_result": "All form inputs have proper labels",
                "accessibility_data": accessibility_data
            })

        # Keyboard navigation test
        accessibility_tests.append({
            "name": "test_keyboard_navigation",
            "description": "Test keyboard navigation works properly",
            "type": "accessibility",
            "category": "keyboard",
            "priority": "high",
            "steps": [
                "Navigate to page",
                "Use Tab key to navigate through interactive elements",
                "Verify focus is visible on each element",
                "Verify all interactive elements are reachable via keyboard",
                "Test Enter and Space key functionality"
            ],
            "expected_result": "All interactive elements are keyboard accessible"
        })

        # Heading structure test
        if accessibility_data.get("heading_structure"):
            accessibility_tests.append({
                "name": "test_heading_structure",
                "description": "Test proper heading structure",
                "type": "accessibility",
                "category": "structure",
                "priority": "medium",
                "steps": [
                    "Navigate to page",
                    "Check heading hierarchy (h1, h2, h3, etc.)",
                    "Verify headings are in logical order",
                    "Verify no heading levels are skipped"
                ],
                "expected_result": "Proper heading structure is maintained",
                "accessibility_data": accessibility_data
            })

        return accessibility_tests

    async def _generate_e2e_tests(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate end-to-end test scenarios"""
        e2e_tests = []

        # User journey tests based on forms and navigation
        forms = data.get("forms", [])
        navigation = data.get("navigation", [])

        # Login flow test (if login form exists)
        login_forms = [f for f in forms if "login" in f.get("action", "").lower() or "signin" in f.get("action", "").lower()]
        if login_forms:
            e2e_tests.append({
                "name": "test_user_login_flow",
                "description": "Test complete user login flow",
                "type": "e2e",
                "category": "user_journey",
                "priority": "high",
                "steps": [
                    "Navigate to login page",
                    "Enter valid username",
                    "Enter valid password",
                    "Click login button",
                    "Verify successful login",
                    "Verify redirect to dashboard or home page",
                    "Verify user is authenticated"
                ],
                "expected_result": "User successfully logs in",
                "form_data": login_forms[0]
            })

        # Registration flow test (if registration form exists)
        reg_forms = [f for f in forms if "register" in f.get("action", "").lower() or "signup" in f.get("action", "").lower()]
        if reg_forms:
            e2e_tests.append({
                "name": "test_user_registration_flow",
                "description": "Test complete user registration flow",
                "type": "e2e",
                "category": "user_journey",
                "priority": "high",
                "steps": [
                    "Navigate to registration page",
                    "Fill in all required fields",
                    "Enter valid email address",
                    "Enter strong password",
                    "Confirm password",
                    "Click register button",
                    "Verify successful registration",
                    "Verify confirmation message or email"
                ],
                "expected_result": "User successfully registers",
                "form_data": reg_forms[0]
            })

        # Navigation flow test
        if navigation:
            e2e_tests.append({
                "name": "test_navigation_flow",
                "description": "Test main navigation flow",
                "type": "e2e",
                "category": "user_journey",
                "priority": "medium",
                "steps": [
                    "Navigate to home page",
                    "Click on main navigation links",
                    "Verify each page loads correctly",
                    "Verify page titles are correct",
                    "Test back/forward navigation",
                    "Verify breadcrumbs work correctly"
                ],
                "expected_result": "Navigation works correctly",
                "navigation_data": navigation
            })

        # Form submission flow test
        for i, form in enumerate(forms):
            if form.get("action") and form.get("method") != "GET":
                e2e_tests.append({
                    "name": f"test_form_{i+1}_submission_flow",
                    "description": f"Test complete form {i+1} submission flow",
                    "type": "e2e",
                    "category": "user_journey",
                    "priority": "medium",
                    "steps": [
                        f"Navigate to page with form {i+1}",
                        "Fill in all required fields",
                        "Validate field inputs",
                        "Submit form",
                        "Verify form submission success",
                        "Verify redirect or success message",
                        "Verify data was processed correctly"
                    ],
                    "expected_result": "Form submission works correctly",
                    "form_data": form
                })

        return e2e_tests

    def get_test_scenarios(self) -> List[Dict[str, Any]]:
        """Get generated test scenarios"""
        return self.test_scenarios.copy()

    def get_test_scenarios_by_type(self, test_type: str) -> List[Dict[str, Any]]:
        """Get test scenarios by type"""
        return [test for test in self.test_scenarios if test.get("type") == test_type]

    def get_test_scenarios_by_priority(self, priority: str) -> List[Dict[str, Any]]:
        """Get test scenarios by priority"""
        return [test for test in self.test_scenarios if test.get("priority") == priority]

    def generate_test_code(self, framework: str = "playwright") -> Dict[str, str]:
        """Generate test code for different frameworks"""
        if framework == "playwright":
            return self._generate_playwright_code()
        elif framework == "selenium":
            return self._generate_selenium_code()
        elif framework == "pytest":
            return self._generate_pytest_code()
        else:
            raise ValueError(f"Unsupported framework: {framework}")

    def _generate_playwright_code(self) -> Dict[str, str]:
        """Generate Playwright test code"""
        code_files = {}

        for test in self.test_scenarios:
            test_name = test["name"]
            test_type = test["type"]

            code = f"""
import pytest
from playwright.async_api import Page, expect

@pytest.mark.{test_type}
async def {test_name}(page: Page):
    \"\"\"
    {test['description']}
    \"\"\"
    # Test steps
"""

            for step in test.get("steps", []):
                code += f"    # {step}\n"

            code += f"""
    # Verify expected elements
"""

            for element in test.get("expected_elements", []):
                code += f"    await expect(page.locator('{element}')).to_be_visible()\n"

            code_files[f"{test_name}.py"] = code

        return code_files

    def _generate_selenium_code(self) -> Dict[str, str]:
        """Generate Selenium test code"""
        code_files = {}

        for test in self.test_scenarios:
            test_name = test["name"]
            test_type = test["type"]

            code = f"""
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class {test_name.title().replace('_', '')}(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_{test_name}(self):
        \"\"\"
        {test['description']}
        \"\"\"
        # Test steps
"""

            for step in test.get("steps", []):
                code += f"        # {step}\n"

            code += f"""
        # Verify expected elements
"""

            for element in test.get("expected_elements", []):
                code += f"        element = WebDriverWait(self.driver, 10).until(\n"
                code += f"            EC.presence_of_element_located((By.CSS_SELECTOR, '{element}'))\n"
                code += f"        )\n"
                code += f"        self.assertTrue(element.is_displayed())\n"

            code += """
    def tearDown(self):
        self.driver.quit()

if __name__ == '__main__':
    unittest.main()
"""

            code_files[f"{test_name}.py"] = code

        return code_files

    def _generate_pytest_code(self) -> Dict[str, str]:
        """Generate pytest test code"""
        code_files = {}

        for test in self.test_scenarios:
            test_name = test["name"]
            test_type = test["type"]

            code = f"""
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.mark.{test_type}
def test_{test_name}(driver):
    \"\"\"
    {test['description']}
    \"\"\"
    # Test steps
"""

            for step in test.get("steps", []):
                code += f"    # {step}\n"

            code += f"""
    # Verify expected elements
"""

            for element in test.get("expected_elements", []):
                code += f"    element = WebDriverWait(driver, 10).until(\n"
                code += f"        EC.presence_of_element_located((By.CSS_SELECTOR, '{element}'))\n"
                code += f"    )\n"
                code += f"    assert element.is_displayed()\n"

            code_files[f"test_{test_name}.py"] = code

        return code_files

    def export_test_scenarios(self, format: str = "json") -> str:
        """Export test scenarios in specified format"""
        if format == "json":
            import json
            return json.dumps(self.test_scenarios, indent=2)
        elif format == "yaml":
            import yaml
            return yaml.dump(self.test_scenarios, default_flow_style=False)
        else:
            raise ValueError(f"Unsupported format: {format}")

    def get_test_summary(self) -> Dict[str, Any]:
        """Get summary of generated tests"""
        if not self.test_scenarios:
            return {"error": "No test scenarios generated"}

        summary = {
            "total_tests": len(self.test_scenarios),
            "tests_by_type": {},
            "tests_by_priority": {},
            "tests_by_category": {}
        }

        for test in self.test_scenarios:
            test_type = test.get("type", "unknown")
            priority = test.get("priority", "unknown")
            category = test.get("category", "unknown")

            summary["tests_by_type"][test_type] = summary["tests_by_type"].get(test_type, 0) + 1
            summary["tests_by_priority"][priority] = summary["tests_by_priority"].get(priority, 0) + 1
            summary["tests_by_category"][category] = summary["tests_by_category"].get(category, 0) + 1

        return summary
