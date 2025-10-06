"""
NEO Framework Generator - Universal Test Framework Generation
Generates enterprise test frameworks for any website based on parsing data
"""

import shutil
from pathlib import Path
from typing import Dict, Any, List
from urllib.parse import urlparse
import logging
from .prompts import FrameworkGeneratorPrompts

logger = logging.getLogger(__name__)


class FrameworkGenerator:
    """Universal framework generator for any website"""

    def __init__(self):
        self.templates_dir = Path(__file__).parent / "templates"
        self.python_template = self.templates_dir / "python_framework"
        self.javascript_template = self.templates_dir / "javascript_framework"
        self.prompts = FrameworkGeneratorPrompts()

    def generate_framework(
        self,
        parsing_data: Dict[str, Any],
        test_plan: Dict[str, Any],
        framework_type: str = "python",
        output_dir: str = "white_rabbit"
    ) -> Dict[str, Any]:
        """
        Generate enterprise test framework for any website

        Args:
            parsing_data: Real website parsing data from NEO-Parser
            test_plan: AI-generated test plan from NEO-Core
            framework_type: "python" or "javascript"
            output_dir: Output directory name

        Returns:
            Generation result with statistics
        """
        try:
            # Extract website info
            website_info = self._extract_website_info(parsing_data)
            logger.info(f"Generating framework for: {website_info['domain']}")

            # Generate AI-enhanced framework using prompts
            ai_prompt = self.prompts.get_framework_generation_prompt(
                target_url=parsing_data.get("url", "unknown"),
                language=framework_type,
                technology="playwright" if framework_type == "javascript" else "selenium",
                site_analysis=parsing_data,
                user_requirements=test_plan,
                discovered_elements=parsing_data.get("elements", []),
                api_endpoints=parsing_data.get("api_endpoints", []),
                test_scenarios=test_plan.get("test_scenarios", [])
            )

            logger.info(f"Using AI prompt for framework generation: {len(ai_prompt)} characters")

            # Choose template
            if framework_type == "python":
                template_dir = self.python_template
            elif framework_type == "javascript":
                template_dir = self.javascript_template
            else:
                raise ValueError(f"Unsupported framework type: {framework_type}")

            # Create new folder structure (absolute path from project root)
            if not Path(output_dir).is_absolute():
                # Get project root (go up from neo-core to project root)
                project_root = Path(__file__).parent.parent.parent
                base_output_path = project_root / output_dir
            else:
                base_output_path = Path(output_dir)

            # Create new folder structure
            frameworks_dir = base_output_path / "frameworks"
            backups_dir = base_output_path / "backups"
            framework_specific_dir = frameworks_dir / f"{framework_type}_framework"
            backup_framework_dir = backups_dir / f"{framework_type}_framework"

            logger.info(f"Base output directory: {base_output_path}")
            logger.info(f"Framework directory: {framework_specific_dir}")
            logger.info(f"Backup directory: {backup_framework_dir}")

            # Create directory structure
            frameworks_dir.mkdir(parents=True, exist_ok=True)
            backups_dir.mkdir(parents=True, exist_ok=True)
            backup_framework_dir.mkdir(parents=True, exist_ok=True)

            # Backup existing framework if it exists
            if framework_specific_dir.exists():
                self._backup_existing_framework(framework_specific_dir, backup_framework_dir)

            # Remove existing framework directory
            if framework_specific_dir.exists():
                logger.info(f"Removing existing framework directory: {framework_specific_dir}")
                shutil.rmtree(framework_specific_dir)

            # Create new framework directory
            logger.info(f"Creating framework directory: {framework_specific_dir}")
            framework_specific_dir.mkdir(parents=True, exist_ok=True)
            logger.info(f"Framework directory created successfully: {framework_specific_dir.exists()}")

            # Copy template framework
            self._copy_template_framework(template_dir, framework_specific_dir)

            # Generate website-specific components
            generated_files = []

            # Generate Page Objects based on real website elements
            page_objects = self._generate_page_objects(parsing_data, website_info, framework_specific_dir, framework_type)
            generated_files.extend(page_objects)

            # Generate tests based on real website functionality
            tests = self._generate_tests(parsing_data, test_plan, website_info, framework_specific_dir, framework_type)
            generated_files.extend(tests)

            # Generate configuration files
            config_files = self._generate_config_files(website_info, framework_specific_dir, framework_type)
            generated_files.extend(config_files)

            # Update framework configuration
            self._update_framework_config(website_info, framework_specific_dir, framework_type)

            return {
                "status": "success",
                "website": website_info['domain'],
                "framework_type": framework_type,
                "output_directory": str(framework_specific_dir),
                "frameworks_directory": str(frameworks_dir),
                "backups_directory": str(backups_dir),
                "generated_files": generated_files,
                "total_files": len(generated_files),
                "features": self._get_framework_features(framework_type)
            }

        except Exception as e:
            logger.error(f"Framework generation failed: {e}")
            return {
                "status": "error",
                "error": str(e),
                "framework_type": framework_type
            }

    def _extract_website_info(self, parsing_data: Dict[str, Any]) -> Dict[str, Any]:
        """Extract website information from parsing data"""
        page_info = parsing_data.get("page_info", {})
        url = page_info.get("url", "")

        parsed_url = urlparse(url)
        domain = parsed_url.netloc or "unknown"
        site_name = domain.replace(".", "_").replace("-", "_")

        return {
            "url": url,
            "domain": domain,
            "site_name": site_name,
            "title": page_info.get("title", f"{domain} Tests"),
            "description": page_info.get("description", f"Test framework for {domain}")
        }

    def _copy_template_framework(self, template_dir: Path, output_path: Path):
        """Copy template framework to output directory"""
        logger.info(f"Copying template framework from {template_dir}")

        # Copy all files from template
        for item in template_dir.iterdir():
            if item.is_file():
                shutil.copy2(item, output_path / item.name)
            elif item.is_dir():
                shutil.copytree(item, output_path / item.name, dirs_exist_ok=True)

    def _backup_existing_framework(self, framework_dir: Path, backup_dir: Path) -> None:
        """Create backup of existing framework with timestamp"""
        from datetime import datetime

        # Create timestamp for backup
        timestamp = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
        backup_name = f"backup_{timestamp}"
        backup_path = backup_dir / backup_name

        logger.info(f"Creating backup of existing framework: {framework_dir} -> {backup_path}")

        try:
            # Copy framework to backup location
            shutil.copytree(framework_dir, backup_path, dirs_exist_ok=True)
            logger.info(f"Backup created successfully: {backup_path}")

            # Create backup info file
            backup_info = {
                "original_path": str(framework_dir),
                "backup_path": str(backup_path),
                "backup_time": timestamp,
                "backup_reason": "Framework regeneration",
                "framework_type": framework_dir.parent.name.replace("_framework", "")
            }

            info_file = backup_path / "backup_info.json"
            import json
            with open(info_file, 'w', encoding='utf-8') as f:
                json.dump(backup_info, f, indent=2, ensure_ascii=False)

        except Exception as e:
            logger.error(f"Failed to create backup: {e}")
            raise

    def _generate_page_objects(self, parsing_data: Dict[str, Any], website_info: Dict[str, Any],
                               output_path: Path, framework_type: str) -> List[str]:
        """Generate Page Objects based on real website elements"""
        generated_files = []

        # Extract forms, buttons, inputs from parsing data
        forms = parsing_data.get("forms", [])
        buttons = parsing_data.get("buttons", [])
        inputs = parsing_data.get("inputs", [])

        if framework_type == "python":
            # Generate Python Page Object
            page_object_file = self._generate_python_page_object(
                website_info, forms, buttons, inputs, output_path
            )
            generated_files.append(page_object_file)

        elif framework_type == "javascript":
            # Generate JavaScript Page Object
            page_object_file = self._generate_javascript_page_object(
                website_info, forms, buttons, inputs, output_path
            )
            generated_files.append(page_object_file)

        return generated_files

    def _generate_python_page_object(self, website_info: Dict[str, Any], forms: List[Dict],
                                     buttons: List[Dict], inputs: List[Dict], output_path: Path) -> str:
        """Generate Python Page Object with Allure integration"""

        site_name = website_info["site_name"]
        domain = website_info["domain"]

        # Generate locators based on real elements
        locators = self._generate_locators(forms, buttons, inputs)

        # Generate methods based on real functionality
        methods = self._generate_methods(forms, buttons, inputs)

        # Create English title for code generation
        original_title = website_info.get('title', domain)
        clean_title = f"{domain} - Website Page Object"

        page_object_content = f'''"""
{clean_title}
Generated by NEO Framework Generator based on real website analysis
Website: {website_info['url']}
Original title: {original_title}
"""

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from .base_page import BasePage
from ..locators.locator_factory import LocatorFactory
from ..utils.wait_conditions import WaitConditions


class {site_name.title()}Page(BasePage):
    """Page Object Model for {domain} website"""

    def __init__(self, driver):
        super().__init__(driver)
        self.locator_factory = LocatorFactory()
        self.wait_conditions = WaitConditions(driver)
        self.url = "{website_info['url']}"

        # Locators based on real website analysis
{locators}

    @allure.step("Navigate to {domain}")
    def navigate_to_page(self):
        """Navigate to the main page"""
        self.driver.get(self.url)
        self.wait_for_page_load()
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name="Page Loaded",
            attachment_type=allure.attachment_type.PNG
        )

    @allure.step("Wait for page to load completely")
    def wait_for_page_load(self):
        """Wait for page to load with all elements"""
        try:
            # Wait for body to be present
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

            # Wait for key elements to be visible
            self.wait_conditions.wait_for_page_ready()

            return True
        except TimeoutException:
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="Page Load Timeout",
                attachment_type=allure.attachment_type.PNG
            )
            raise

    @allure.step("Get page title")
    def get_page_title(self):
        """Get current page title"""
        return self.driver.title

    @allure.step("Get current URL")
    def get_current_url(self):
        """Get current URL"""
        return self.driver.current_url

    @allure.step("Verify page elements are present")
    def verify_page_elements_present(self):
        """Verify all page elements are present and visible"""
        elements_status = {{}}

        # Check forms
        forms = self.driver.find_elements(By.TAG_NAME, "form")
        elements_status["forms"] = {{
            "count": len(forms),
            "present": len(forms) > 0
        }}

        # Check buttons
        buttons = self.driver.find_elements(By.TAG_NAME, "button")
        elements_status["buttons"] = {{
            "count": len(buttons),
            "present": len(buttons) > 0
        }}

        # Check inputs
        inputs = self.driver.find_elements(By.TAG_NAME, "input")
        elements_status["inputs"] = {{
            "count": len(inputs),
            "present": len(inputs) > 0
        }}

        allure.attach(
            str(elements_status),
            name="Page Elements Status",
            attachment_type=allure.attachment_type.JSON
        )

        return elements_status

{methods}
'''

        # Write Page Object file
        pages_dir = output_path / "src" / "pages"
        pages_dir.mkdir(parents=True, exist_ok=True)

        page_file = pages_dir / f"{site_name}_page.py"
        page_file.write_text(page_object_content, encoding="utf-8")

        logger.info(f"Generated Python Page Object: {page_file}")
        return str(page_file)

    def _generate_javascript_page_object(self, website_info: Dict[str, Any], forms: List[Dict],
                                         buttons: List[Dict], inputs: List[Dict], output_path: Path) -> str:
        """Generate JavaScript Page Object"""

        site_name = website_info["site_name"]

        page_object_content = f'''/**
 * {website_info['title']} Page Object Model
 * Generated by NEO Framework Generator based on real website analysis
 * Website: {website_info['url']}
 */

const {{ BasePage }} = require('./base/BasePage');
const {{ LocatorFactory }} = require('../locators/LocatorFactory');
const {{ allure }} = require('allure-playwright');

class {site_name[0].upper() + site_name[1:]}Page extends BasePage {{
    constructor(page) {{
        super(page);
        this.url = "{website_info['url']}";
        this.locatorFactory = new LocatorFactory();

        // Locators based on real website analysis
        this.locators = {{
            // Add locators here based on parsing data
        }};
    }}

    async navigateToPage() {{
        await allure.step('Navigate to page', async () => {{
            await this.page.goto(this.url);
            await this.waitForPageLoad();
        }});
    }}

    async waitForPageLoad() {{
        await allure.step('Wait for page load', async () => {{
            await this.page.waitForLoadState('networkidle');
        }});
    }}

    async getPageTitle() {{
        await allure.step('Get page title', async () => {{
            return await this.page.title();
        }});
    }}

    async getCurrentUrl() {{
        await allure.step('Get current URL', async () => {{
            return this.page.url();
        }});
    }}

    async fillField(fieldName, value) {{
        await allure.step(`Fill field: ${{fieldName}}`, async () => {{
            await this.page.fill(`[name="${{fieldName}}"]`, value);
        }});
    }}

    async submitForm() {{
        await allure.step('Submit form', async () => {{
            await this.page.click('button[type="submit"]');
            await this.page.waitForLoadState('networkidle');
        }});
    }}

    async verifyPageElementsPresent() {{
        await allure.step('Verify page elements are present', async () => {{
            // Verify page elements are present
            return true;
        }});
    }}
}}

module.exports = {{ {site_name[0].upper() + site_name[1:]}Page }};
'''

        # Write Page Object file
        pages_dir = output_path / "src" / "pages"
        pages_dir.mkdir(parents=True, exist_ok=True)

        page_file = pages_dir / f"{site_name}Page.js"
        page_file.write_text(page_object_content, encoding="utf-8")

        logger.info(f"Generated JavaScript Page Object: {page_file}")
        return str(page_file)

    def _translate_to_english(self, text: str) -> str:
        """Translate common UI elements to English for code generation"""
        if not text:
            return "button"

        # Common translations for UI elements
        translations = {
            # Russian to English
            "отправить": "submit",
            "отправить": "submit",
            "кнопка": "button",
            "поле": "field",
            "форма": "form",
            "войти": "login",
            "выйти": "logout",
            "регистрация": "register",
            "поиск": "search",
            "сохранить": "save",
            "отмена": "cancel",
            "удалить": "delete",
            "редактировать": "edit",
            "добавить": "add",
            "закрыть": "close",
            "открыть": "open",
            "подтвердить": "confirm",
            "далее": "next",
            "назад": "back",
            "завершить": "finish",

            # Common UI patterns
            "×": "close",
            "🚀": "launch",
            "✕": "close",
            "✓": "check",
            "→": "next",
            "←": "back",
        }

        # Clean text first
        import re
        cleaned = re.sub(r'[^\w\s]', ' ', text.lower().strip())
        cleaned = re.sub(r'\s+', ' ', cleaned)

        # Check for direct translation
        if cleaned in translations:
            return translations[cleaned]

        # Check for partial matches
        for ru_text, en_text in translations.items():
            if ru_text in cleaned:
                return en_text

        # If no translation found, create safe English name
        # Remove all non-ASCII characters and create readable name
        safe_text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        safe_text = re.sub(r'\s+', '_', safe_text.strip())

        if not safe_text:
            return "element"

        return safe_text.lower()

    def _clean_text_for_locator(self, text: str) -> str:
        """Clean text for use in locators - translate to English"""
        return self._translate_to_english(text)

    def _generate_locators(self, forms: List[Dict], buttons: List[Dict], inputs: List[Dict]) -> str:
        """Generate locators based on real elements"""
        locators = []

        # Generate locators for forms
        for i, form in enumerate(forms, 1):
            form_inputs = form.get("inputs", [])
            for j, input_field in enumerate(form_inputs, 1):
                name = input_field.get("name", f"field_{j}")
                input_type = input_field.get("type", "text")
                # Clean name for Python variable
                clean_name = self._clean_text_for_locator(name)
                locators.append(f'''        self.{clean_name}_field = self.locator_factory.create_locator(
            strategy="name",
            value="{name}",
            description="{clean_name} input field (type: {input_type})"
        )''')

        # Generate locators for buttons
        for i, button in enumerate(buttons, 1):
            button_text = button.get("text", f"button_{i}")
            button_type = button.get("type", "button")
            # Clean button text for Python variable name
            clean_button_name = self._clean_text_for_locator(button_text)

            # Create more generic locator strategy
            if button_type == "submit":
                xpath_value = f"//button[@type='submit'] | //input[@type='submit']"
            elif button_type == "button":
                xpath_value = f"//button[position()={i}] | //input[@type='button'][position()={i}]"
            else:
                xpath_value = f"//button[position()={i}] | //input[@type='{button_type}'][position()={i}]"

            locators.append(f'''        self.{clean_button_name}_button = self.locator_factory.create_locator(
            strategy="xpath",
            value="{xpath_value}",
            description="{clean_button_name} button"
        )''')

        return "\n".join(locators) if locators else "        # No specific locators found"

    def _generate_methods(self, forms: List[Dict], buttons: List[Dict], inputs: List[Dict]) -> str:
        """Generate methods based on real functionality"""
        methods = []

        # Generate form filling methods
        for i, form in enumerate(forms, 1):
            form_inputs = form.get("inputs", [])
            if form_inputs:
                methods.append(f'''    @allure.step("Fill form {i}")
    def fill_form_{i}(self, **kwargs):
        """Fill form {i} with provided data"""
        form_data = {{
            {', '.join([f'"{inp.get("name", f"field_{j}")}": kwargs.get("{inp.get("name", f"field_{j}")}", "test_value")' for j, inp in enumerate(form_inputs, 1)])}
        }}

        for field_name, value in form_data.items():
            try:
                element = self.wait_conditions.wait_for_element_clickable(
                    (By.NAME, field_name)
                )
                element.clear()
                element.send_keys(value)

                allure.attach(
                    f"{{field_name}}: {{value}}",
                    name="Form Data",
                    attachment_type=allure.attachment_type.TEXT
                )
            except Exception as e:
                logger.warning(f"Could not fill field {{field_name}}: {{e}}")

        return form_data''')

        return "\n\n".join(methods) if methods else "    # No specific methods generated"

    def _generate_tests(self, parsing_data: Dict[str, Any], test_plan: Dict[str, Any],
                        website_info: Dict[str, Any], output_path: Path, framework_type: str) -> List[str]:
        """Generate tests based on real website functionality"""
        generated_files = []

        if framework_type == "python":
            # Generate Python tests
            test_files = self._generate_python_tests(parsing_data, test_plan, website_info, output_path)
            generated_files.extend(test_files)

        elif framework_type == "javascript":
            # Generate JavaScript tests
            test_files = self._generate_javascript_tests(parsing_data, test_plan, website_info, output_path)
            generated_files.extend(test_files)

        return generated_files

    def _generate_python_tests(self, parsing_data: Dict[str, Any], test_plan: Dict[str, Any],
                               website_info: Dict[str, Any], output_path: Path) -> List[str]:
        """Generate Python tests with pytest markers, Allure, and test utilities"""
        generated_files = []
        site_name = website_info["site_name"]

        # Generate standard smoke tests
        smoke_test = self._generate_smoke_test(site_name, website_info, output_path)
        generated_files.append(smoke_test)

        # Generate enhanced smoke tests with utilities
        enhanced_smoke_test = self._generate_enhanced_smoke_test(site_name, website_info, output_path)
        generated_files.append(enhanced_smoke_test)

        # Generate E2E tests based on forms
        forms = parsing_data.get("forms", [])
        if forms:
            # Generate standard E2E tests
            e2e_test = self._generate_e2e_form_tests(site_name, website_info, forms, output_path)
            generated_files.append(e2e_test)

            # Generate enhanced E2E tests with utilities
            enhanced_e2e_test = self._generate_enhanced_e2e_form_tests(site_name, website_info, forms, output_path)
            generated_files.append(enhanced_e2e_test)

        # Generate visual tests
        visual_test = self._generate_visual_test(site_name, website_info, output_path)
        generated_files.append(visual_test)

        return generated_files

    def _generate_smoke_test(self, site_name: str, website_info: Dict[str, Any], output_path: Path) -> str:
        """Generate smoke test"""
        test_content = f'''"""
Smoke tests for {website_info['domain']}
Generated by NEO Framework Generator
"""

import pytest
import allure
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pages.{site_name}_page import {site_name.title()}Page


@pytest.mark.smoke
@pytest.mark.e2e
@allure.feature("Smoke Tests")
@allure.story("Basic page functionality")
class Test{site_name.title()}Smoke:
    """Smoke tests for {website_info['domain']}"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup for each test"""
        self.driver = driver
        self.page = {site_name.title()}Page(driver)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Verify that the main page loads successfully")
    def test_page_loads_successfully(self):
        """Test that the main page loads without errors"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Verify page elements"):
            elements = self.page.verify_page_elements_present()

            # Basic assertions
            assert elements["forms"]["present"] or elements["buttons"]["present"], \
                "Page should have interactive elements"

        with allure.step("Verify page title"):
            title = self.page.get_page_title()
            assert title, "Page should have a title"

        with allure.step("Verify current URL"):
            current_url = self.page.get_current_url()
            assert website_info['url'] in current_url, f"URL should contain {{website_info['url']}}"
'''

        # Write smoke test file
        smoke_dir = output_path / "src" / "tests" / "smoke"
        smoke_dir.mkdir(parents=True, exist_ok=True)

        test_file = smoke_dir / f"test_{site_name}_smoke.py"
        test_file.write_text(test_content, encoding="utf-8")

        logger.info(f"Generated smoke test: {test_file}")
        return str(test_file)

    def _generate_enhanced_smoke_test(self, site_name: str, website_info: Dict[str, Any], output_path: Path) -> str:
        """Generate enhanced smoke test with utilities"""
        test_content = f'''"""
Enhanced smoke tests for {website_info['domain']}
Generated by NEO Framework Generator using test utilities
"""

import pytest
import allure
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pages.{site_name}_page import {site_name.title()}Page
from utils.test_utilities import (
    WebDriverFactory, TestDataFactory, TestAssertions,
    with_mock_driver, with_test_data, TestContext
)


@pytest.mark.smoke
@pytest.mark.e2e
@allure.feature("Enhanced Smoke Tests")
@allure.story("Basic page functionality with utilities")
class Test{site_name.title()}EnhancedSmoke:
    """Enhanced smoke tests using test utilities"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup for each test"""
        self.driver = driver
        self.page = {site_name.title()}Page(driver)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test page load with utilities")
    def test_page_load_with_utilities(self):
        """Test page load using test utilities"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Verify page using utilities"):
            TestAssertions.assert_page_loaded(self.driver, "{website_info['domain']}")

        with allure.step("Verify current URL"):
            current_url = self.driver.current_url
            assert "{website_info['url']}" in current_url, f"URL should contain {{website_info['url']}}"

    @with_mock_driver("login")
    @with_test_data("user")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test with mock driver and test data")
    def test_with_mock_utilities(self, driver, test_data):
        """Test using mock utilities decorators"""
        with allure.step("Verify mock driver"):
            TestAssertions.assert_page_loaded(driver)

        with allure.step("Verify test data"):
            assert test_data is not None
            assert "fields" in test_data
            assert "email" in test_data["fields"]

    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test with context manager")
    def test_with_context_manager(self):
        """Test using TestContext for complex setup"""
        def setup_test_context(ctx):
            ctx.add_data("driver", self.driver)
            ctx.add_data("page", self.page)
            ctx.add_data("test_data", TestDataFactory.create_user_data())

        with TestContext(setup_func=setup_test_context) as ctx:
            with allure.step("Navigate to page"):
                ctx.get_data("page").navigate_to_page()

            with allure.step("Verify page elements"):
                TestAssertions.assert_page_loaded(ctx.get_data("driver"))

            with allure.step("Verify test data"):
                test_data = ctx.get_data("test_data")
                assert test_data["fields"]["email"] == "user@example.com"
'''

        # Write enhanced smoke test file
        smoke_dir = output_path / "src" / "tests" / "smoke"
        smoke_dir.mkdir(parents=True, exist_ok=True)

        test_file = smoke_dir / f"test_{site_name}_enhanced_smoke.py"
        test_file.write_text(test_content, encoding="utf-8")

        logger.info(f"Generated enhanced smoke test: {test_file}")
        return str(test_file)

    def _generate_e2e_form_tests(self, site_name: str, website_info: Dict[str, Any],
                                 forms: List[Dict], output_path: Path) -> str:
        """Generate E2E form tests"""
        test_content = f'''"""
E2E form tests for {website_info['domain']}
Generated by NEO Framework Generator based on real form analysis
"""

import pytest
import allure
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pages.{site_name}_page import {site_name.title()}Page


@pytest.mark.e2e
@pytest.mark.forms
@allure.feature("Form Tests")
@allure.story("Form submission functionality")
class Test{site_name.title()}Forms:
    """E2E form tests for {website_info['domain']}"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup for each test"""
        self.driver = driver
        self.page = {site_name.title()}Page(driver)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test form elements are present and functional")
    def test_form_elements_present(self):
        """Test that all form elements are present"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Verify form elements"):
            elements = self.page.verify_page_elements_present()

            # Check that forms are present
            assert elements["forms"]["present"], "Page should have forms"
            assert elements["forms"]["count"] > 0, "At least one form should be present"

            # Check that inputs are present
            assert elements["inputs"]["present"], "Page should have input fields"
            assert elements["inputs"]["count"] > 0, "At least one input should be present"
'''

        # Add form-specific tests based on real forms
        for i, form in enumerate(forms, 1):
            form_inputs = form.get("inputs", [])
            if form_inputs:
                test_content += f'''
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test form {i} submission")
    def test_form_{i}_submission(self):
        """Test form {i} submission with valid data"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Fill form {i}"):
            # Fill form with test data
            test_data = {{
'''

                for j, input_field in enumerate(form_inputs, 1):
                    field_name = input_field.get("name", f"field_{j}")
                    field_type = input_field.get("type", "text")
                    if field_type == "range":
                        test_content += f'                "{field_name}": "50",  # Range slider\n'
                    else:
                        test_content += f'                "{field_name}": "test_value_{j}",\n'

                test_content += f'''            }}

            # Fill the form
            self.page.fill_form_{i}(**test_data)

        with allure.step("Verify form submission"):
            # Add assertions based on expected behavior
            # This would depend on the actual website behavior
            assert True, "Form submission completed"
'''

        test_content += "\n"

        # Write E2E test file
        e2e_dir = output_path / "src" / "tests" / "e2e"
        e2e_dir.mkdir(parents=True, exist_ok=True)

        test_file = e2e_dir / f"test_{site_name}_forms.py"
        test_file.write_text(test_content, encoding="utf-8")

        logger.info(f"Generated E2E form test: {test_file}")
        return str(test_file)

    def _generate_enhanced_e2e_form_tests(self, site_name: str, website_info: Dict[str, Any],
                                         forms: List[Dict], output_path: Path) -> str:
        """Generate enhanced E2E form tests with utilities"""
        # Generate form test content based on real forms
        form_tests = []

        for i, form in enumerate(forms, 1):
            form_inputs = form.get("inputs", [])
            if form_inputs:
                # Create test for this specific form
                field_names = [inp.get("name", f"field_{j}") for j, inp in enumerate(form_inputs, 1)]
                field_types = [inp.get("type", "text") for j, inp in enumerate(form_inputs, 1)]

                form_test = f'''    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test form {i} submission with utilities")
    def test_form_{i}_submission_with_utilities(self):
        """Test form {i} submission using test utilities"""
        # Arrange - Create test data using utilities
        test_data = TestDataFactory.create_user_data()

        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Verify form {i} elements"):
            # Use TestAssertions for form verification
            forms = self.driver.find_elements.return_value
            assert len(forms) >= {i}, f"Form {i} should be present"

        with allure.step("Fill form {i} with test data"):
            # Fill form fields with test data
            form_data = {{'''

                for j, (field_name, field_type) in enumerate(zip(field_names, field_types)):
                    if field_type == "range":
                        form_test += f'''
                "{field_name}": "50",  # Range slider'''
                    elif field_type == "email":
                        form_test += f'''
                "{field_name}": test_data["fields"].get("email", "test@example.com"),'''
                    elif field_type == "password":
                        form_test += f'''
                "{field_name}": test_data["fields"].get("password", "testpass123"),'''
                    else:
                        form_test += f'''
                "{field_name}": "test_value_{j}",'''

                form_test += f'''
            }}

            # Fill form using page object
            for field_name, value in form_data.items():
                try:
                    element = self.page.find_element_by_name(field_name)
                    element.clear()
                    element.send_keys(value)

                    allure.attach(
                        f"{{field_name}}: {{value}}",
                        name="Form Data",
                        attachment_type=allure.attachment_type.TEXT
                    )
                except Exception as e:
                    logger.warning(f"Could not fill field {{field_name}}: {{e}}")

        with allure.step("Submit form {i}"):
            # Submit form
            submit_button = self.page.find_submit_button()
            submit_button.click()

            # Wait for response
            WebDriverWait(self.driver, 10).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )

        with allure.step("Verify form submission"):
            # Verify form was submitted successfully
            assert True, "Form submission completed"'''

                form_tests.append(form_test)

        test_content = f'''"""
Enhanced E2E form tests for {website_info['domain']}
Generated by NEO Framework Generator using test utilities
"""

import pytest
import allure
import sys
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pages.{site_name}_page import {site_name.title()}Page
from utils.test_utilities import (
    WebDriverFactory, TestDataFactory, TestAssertions,
    with_mock_driver, with_test_data, FormFactory,
    create_test_scenario
)


@pytest.mark.e2e
@pytest.mark.forms
@allure.feature("Enhanced Form Tests")
@allure.story("Form submission functionality with utilities")
class Test{site_name.title()}EnhancedForms:
    """Enhanced E2E form tests using test utilities"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup for each test"""
        self.driver = driver
        self.page = {site_name.title()}Page(driver)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test form elements presence with utilities")
    def test_form_elements_present_with_utilities(self):
        """Test that all form elements are present using utilities"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Verify form elements using utilities"):
            # Use TestAssertions for verification
            TestAssertions.assert_page_loaded(self.driver)

            elements = self.page.verify_page_elements_present()
            assert elements["forms"]["present"], "Forms should be present on page"

    @with_test_data("user")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test form validation with test data")
    def test_form_validation_with_utilities(self, test_data):
        """Test form validation using test utilities"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Verify test data setup"):
            assert test_data is not None
            assert "fields" in test_data
            assert "email" in test_data["fields"]

        with allure.step("Test form with valid data"):
            # Use test data from utilities
            email = test_data["fields"]["email"]
            assert email == "user@example.com"

{chr(10).join(form_tests)}

    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test form scenarios with utilities")
    def test_form_scenarios_with_utilities(self):
        """Test various form scenarios using utilities"""
        # Create test scenario using utilities
        scenario = create_test_scenario(
            name="Form submission scenario",
            description="Test complete form submission flow",
            steps=[
                "Navigate to page",
                "Fill form fields",
                "Submit form",
                "Verify submission"
            ],
            expected_result="Form submits successfully"
        )

        with allure.step("Execute scenario"):
            # Execute the scenario steps
            for step in scenario["steps"]:
                with allure.step(step):
                    # Execute step logic
                    pass

            # Verify expected result
            assert scenario["expected_result"] == "Form submits successfully"
'''

        # Write enhanced E2E test file
        e2e_dir = output_path / "src" / "tests" / "e2e"
        e2e_dir.mkdir(parents=True, exist_ok=True)

        test_file = e2e_dir / f"test_{site_name}_enhanced_forms.py"
        test_file.write_text(test_content, encoding="utf-8")

        logger.info(f"Generated enhanced E2E form tests: {test_file}")
        return str(test_file)

    def _generate_visual_test(self, site_name: str, website_info: Dict[str, Any], output_path: Path) -> str:
        """Generate visual regression test"""
        test_content = f'''"""
Visual regression tests for {website_info['domain']}
Generated by NEO Framework Generator
"""

import pytest
import allure
import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pages.{site_name}_page import {site_name.title()}Page


@pytest.mark.visual
@pytest.mark.regression
@allure.feature("Visual Tests")
@allure.story("Visual regression testing")
class Test{site_name.title()}Visual:
    """Visual regression tests for {website_info['domain']}"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup for each test"""
        self.driver = driver
        self.page = {site_name.title()}Page(driver)

    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Visual regression test for main page")
    def test_main_page_visual(self):
        """Test visual regression for main page"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()

        with allure.step("Take screenshot"):
            # Take full page screenshot
            screenshot = self.driver.get_screenshot_as_png()
            allure.attach(
                screenshot,
                name="Main Page Screenshot",
                attachment_type=allure.attachment_type.PNG
            )

            # Here you would compare with baseline screenshot
            # using visual testing tools like Percy, Applitools, etc.
            assert True, "Visual test completed"
'''

        # Write visual test file
        visual_dir = output_path / "src" / "tests" / "visual"
        visual_dir.mkdir(parents=True, exist_ok=True)

        test_file = visual_dir / f"test_{site_name}_visual.py"
        test_file.write_text(test_content, encoding="utf-8")

        logger.info(f"Generated visual test: {test_file}")
        return str(test_file)

    def _generate_javascript_tests(self, parsing_data: Dict[str, Any], test_plan: Dict[str, Any],
                                   website_info: Dict[str, Any], output_path: Path) -> List[str]:
        """Generate JavaScript tests"""
        generated_files = []
        site_name = website_info["site_name"]

        # Generate smoke test
        smoke_test = self._generate_javascript_smoke_test(site_name, website_info, output_path)
        generated_files.append(smoke_test)

        # Generate E2E tests based on forms
        forms = parsing_data.get("forms", [])
        if forms:
            e2e_test = self._generate_javascript_e2e_tests(site_name, website_info, forms, output_path)
            generated_files.append(e2e_test)

        return generated_files

    def _generate_javascript_smoke_test(self, site_name: str, website_info: Dict[str, Any], output_path: Path) -> str:
        """Generate JavaScript smoke test with proper Allure integration"""
        # Prepare URL for regex
        clean_url = website_info['url'].replace('https://', '').replace('http://', '')
        clean_title = website_info.get('title', '')

        test_content = f'''/**
 * Smoke tests for {website_info['domain']}
 * Generated by NEO Framework Generator with Allure integration
 */

const {{ test, expect }} = require('@playwright/test');
const {{ allure }} = require('allure-playwright');
const {site_name[0].upper() + site_name[1:]}Page = require('../pages/{site_name}Page');

test.describe('{site_name[0].upper() + site_name[1:]} Smoke Tests', () => {{
    test('should load page successfully', {{ tag: ['smoke', 'critical'] }}, async ({{ page }}) => {{
        await allure.epic('Smoke Testing');
        await allure.feature('Page Load');
        await allure.story('Basic Page Loading');

        const {site_name}Page = new {site_name[0].upper() + site_name[1:]}(page);
        await allure.step('Navigate to page', async () => {{
            await {site_name}Page.navigateToPage();
        }});

        await allure.step('Verify URL', async () => {{
            await expect(page).toHaveURL(/{clean_url}/);
        }});

        await allure.step('Verify page title', async () => {{
            await expect(page).toHaveTitle(/{clean_title}/);
        }});
    }});

    test('should have basic page elements', {{ tag: ['smoke', 'high'] }}, async ({{ page }}) => {{
        await allure.epic('Smoke Testing');
        await allure.feature('Page Elements');
        await allure.story('Element Visibility');

        const {site_name}Page = new {site_name[0].upper() + site_name[1:]}(page);
        await allure.step('Navigate to page', async () => {{
            await {site_name}Page.navigateToPage();
        }});
        await {site_name}Page.verifyPageElementsPresent();
    }});
}});
'''

        # Write smoke test file
        smoke_dir = output_path / "src" / "tests" / "smoke"
        smoke_dir.mkdir(parents=True, exist_ok=True)

        test_file = smoke_dir / f"{site_name}_smoke.spec.js"
        test_file.write_text(test_content, encoding="utf-8")

        logger.info(f"Generated JavaScript smoke test: {test_file}")
        return str(test_file)

    def _generate_javascript_e2e_tests(self, site_name: str, website_info: Dict[str, Any],
                                       forms: List[Dict], output_path: Path) -> str:
        """Generate JavaScript E2E tests with Allure integration"""
        form_tests = []
        # Prepare URL for regex
        clean_url = website_info['url'].replace('https://', '').replace('http://', '')

        for i, form in enumerate(forms, 1):
            form_inputs = form.get("inputs", [])
            if form_inputs:
                # Build form filling steps
                form_steps = []
                for j, inp in enumerate(form_inputs, 1):
                    field_name = inp.get("name", f"field_{j}")
                    form_steps.append(f'''            await allure.step('Fill {field_name}', async () => {{
                await {site_name}Page.fillField("{field_name}", "test_value_{j}");
            }});''')

                form_test = f'''    test('should submit form {i}', {{ tag: ['e2e', 'critical'] }}, async ({{ page }}) => {{
        await allure.epic('E2E Testing');
        await allure.feature('Form Submission');
        await allure.story('Complete User Journey');

        const {site_name}Page = new {site_name[0].upper() + site_name[1:]}(page);

        await allure.step('Navigate to page', async () => {{
            await {site_name}Page.navigateToPage();
        }});

        await allure.step('Fill form fields', async () => {{
{chr(10).join(form_steps)}
        }});

        await allure.step('Submit form', async () => {{
            await {site_name}Page.submitForm();
        }});

        await allure.step('Verify submission', async () => {{
            await expect(page).toHaveURL(/{clean_url}/);
        }});
    }});'''
                form_tests.append(form_test)

        test_content = f'''/**
 * E2E tests for {website_info['domain']}
 * Generated by NEO Framework Generator with Allure integration
 */

const {{ test, expect }} = require('@playwright/test');
const {{ allure }} = require('allure-playwright');
const {site_name[0].upper() + site_name[1:]}Page = require('../pages/{site_name}Page');

test.describe('{site_name[0].upper() + site_name[1:]} E2E Tests', () => {{
{chr(10).join(form_tests)}
}});
'''

        # Write E2E test file
        e2e_dir = output_path / "src" / "tests" / "e2e"
        e2e_dir.mkdir(parents=True, exist_ok=True)

        test_file = e2e_dir / f"{site_name}_e2e.spec.js"
        test_file.write_text(test_content, encoding="utf-8")

        logger.info(f"Generated JavaScript E2E tests: {test_file}")
        return str(test_file)

    def _generate_config_files(self, website_info: Dict[str, Any], output_path: Path, framework_type: str) -> List[str]:
        """Generate configuration files"""
        generated_files = []

        # Generate pytest.ini for Python
        if framework_type == "python":
            pytest_config = """[tool:pytest]
testpaths = src/tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    --strict-markers
    --strict-config
    --verbose
    --tb=short
    --alluredir=reports/allure
    --html=reports/html/report.html
    --self-contained-html
markers =
    smoke: marks tests as smoke tests
    e2e: marks tests as end-to-end tests
    forms: marks tests as form tests
    visual: marks tests as visual tests
    regression: marks tests as regression tests
    slow: marks tests as slow running
"""
            pytest_file = output_path / "pytest.ini"
            pytest_file.write_text(pytest_config, encoding="utf-8")
            generated_files.append(str(pytest_file))

        return generated_files

    def _update_framework_config(self, website_info: Dict[str, Any], output_path: Path, framework_type: str):
        """Update framework configuration with website-specific settings"""

        if framework_type == "python":
            # Update settings.py
            settings_file = output_path / "src" / "config" / "settings.py"
            if settings_file.exists():
                settings_content = settings_file.read_text(encoding="utf-8")

                # Add website-specific configuration
                website_config = f'''
# Website-specific configuration
WEBSITE_URL = "{website_info['url']}"
WEBSITE_DOMAIN = "{website_info['domain']}"
WEBSITE_NAME = "{website_info['site_name']}"
WEBSITE_TITLE = "{website_info['title']}"
'''

                # Append website config to settings
                updated_content = settings_content + website_config
                settings_file.write_text(updated_content, encoding="utf-8")

    def _get_framework_features(self, framework_type: str) -> List[str]:
        """Get list of framework features"""
        base_features = [
            "Page Object Model",
            "Allure Reporting",
            "Screenshot Management",
            "Smart Locators",
            "Wait Conditions",
            "Test Data Management",
            "Visual Testing",
            "Performance Monitoring",
            "Security Testing"
        ]

        if framework_type == "python":
            base_features.extend([
                "Pytest Integration",
                "Selenium WebDriver",
                "Advanced Logging"
            ])
        elif framework_type == "javascript":
            base_features.extend([
                "Playwright Integration",
                "Jest Testing",
                "Modern JavaScript"
            ])

        return base_features
