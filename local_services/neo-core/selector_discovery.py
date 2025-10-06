"""
NEO Core - Selector Discovery
Intelligent selector discovery and mapping for web elements
"""

import logging
import re
from typing import Dict, List, Any, Optional, Tuple
from playwright.async_api import Page

logger = logging.getLogger(__name__)


class SelectorDiscovery:
    """
    Intelligent selector discovery and mapping
    Finds the best selectors for web elements using multiple strategies
    """

    def __init__(self):
        self.selectors_map = {}
        self.selector_priority = [
            "data-testid",
            "data-test",
            "id",
            "name",
            "aria-label",
            "title",
            "class",
            "text",
            "xpath"
        ]

    async def discover_selectors(self, page: Page) -> Dict[str, Dict[str, Any]]:
        """
        Discover all possible selectors for elements on the page
        """
        logger.info("Discovering selectors...")

        # Get all interactive elements
        elements = await self._get_all_interactive_elements(page)

        selectors_map = {}

        for element in elements:
            element_id = element.get("id") or element.get("tagName", "unknown")
            selectors = await self._generate_selectors_for_element(page, element)

            if selectors:
                selectors_map[element_id] = {
                    "element": element,
                    "selectors": selectors,
                    "best_selector": self._choose_best_selector(selectors),
                    "confidence": self._calculate_confidence(selectors)
                }

        self.selectors_map.update(selectors_map)
        logger.info(f"Discovered selectors for {len(selectors_map)} elements")

        return selectors_map

    async def _get_all_interactive_elements(self, page: Page) -> List[Dict[str, Any]]:
        """Get all interactive elements from the page"""
        elements = await page.evaluate("""
            () => {
                const selectors = [
                    'button', 'input', 'select', 'textarea', 'a[href]',
                    '[onclick]', '[role="button"]', '[tabindex]',
                    'form', '[data-testid]', '[data-test]'
                ];

                const elements = [];
                selectors.forEach(selector => {
                    const found = document.querySelectorAll(selector);
                    found.forEach(el => {
                        elements.push({
                            tagName: el.tagName.toLowerCase(),
                            id: el.id || null,
                            className: el.className || '',
                            name: el.name || null,
                            type: el.type || null,
                            text: el.textContent?.trim() || '',
                            href: el.href || null,
                            role: el.getAttribute('role') || null,
                            dataTestId: el.getAttribute('data-testid') || null,
                            dataTest: el.getAttribute('data-test') || null,
                            ariaLabel: el.getAttribute('aria-label') || null,
                            title: el.getAttribute('title') || null,
                            onclick: el.getAttribute('onclick') || null,
                            tabindex: el.getAttribute('tabindex') || null,
                            boundingRect: el.getBoundingClientRect()
                        });
                    });
                });

                return elements;
            }
        """)

        return elements

    async def _generate_selectors_for_element(self, page: Page, element: Dict[str, Any]) -> Dict[str, str]:
        """Generate all possible selectors for a single element"""
        selectors = {}

        # ID selector
        if element.get("id"):
            selectors["id"] = f"#{element['id']}"

        # Data attributes (highest priority)
        if element.get("dataTestId"):
            selectors["data-testid"] = f"[data-testid='{element['dataTestId']}']"

        if element.get("dataTest"):
            selectors["data-test"] = f"[data-test='{element['dataTest']}']"

        # Name attribute
        if element.get("name"):
            selectors["name"] = f"[name='{element['name']}']"

        # Aria-label
        if element.get("ariaLabel"):
            selectors["aria-label"] = f"[aria-label='{element['ariaLabel']}']"

        # Title attribute
        if element.get("title"):
            selectors["title"] = f"[title='{element['title']}']"

        # Class selectors
        if element.get("className"):
            classes = element["className"].split()
            for i, class_name in enumerate(classes):
                if class_name.strip():
                    selectors[f"class_{i}"] = f".{class_name}"

        # Text-based selectors
        if element.get("text") and len(element["text"]) < 50:
            text = element["text"].replace("'", "\\'")
            selectors["text"] = f"text='{text}'"

        # XPath selectors
        xpath_selectors = await self._generate_xpath_selectors(page, element)
        selectors.update(xpath_selectors)

        # CSS selectors based on element structure
        css_selectors = await self._generate_css_selectors(page, element)
        selectors.update(css_selectors)

        return selectors

    async def _generate_xpath_selectors(self, page: Page, element: Dict[str, Any]) -> Dict[str, str]:
        """Generate XPath selectors for the element"""
        xpath_selectors = {}

        try:
            # Basic XPath by tag and attributes
            tag = element.get("tagName", "div")

            if element.get("id"):
                xpath_selectors["xpath_id"] = f"//{tag}[@id='{element['id']}']"

            if element.get("name"):
                xpath_selectors["xpath_name"] = f"//{tag}[@name='{element['name']}']"

            if element.get("dataTestId"):
                xpath_selectors["xpath_data_testid"] = f"//{tag}[@data-testid='{element['dataTestId']}']"

            if element.get("ariaLabel"):
                xpath_selectors["xpath_aria_label"] = f"//{tag}[@aria-label='{element['ariaLabel']}']"

            if element.get("text"):
                text = element["text"].replace("'", "\\'")
                xpath_selectors["xpath_text"] = f"//{tag}[text()='{text}']"

            # XPath by position
            if element.get("tagName"):
                xpath_selectors["xpath_tag"] = f"//{tag}"

        except Exception as e:
            logger.error(f"Error generating XPath selectors: {e}")

        return xpath_selectors

    async def _generate_css_selectors(self, page: Page, element: Dict[str, Any]) -> Dict[str, str]:
        """Generate CSS selectors based on element structure"""
        css_selectors = {}

        try:
            tag = element.get("tagName", "div")

            # Tag + ID
            if element.get("id"):
                css_selectors["css_tag_id"] = f"{tag}#{element['id']}"

            # Tag + class combinations
            if element.get("className"):
                classes = element["className"].split()
                for class_name in classes:
                    if class_name.strip():
                        css_selectors[f"css_tag_class"] = f"{tag}.{class_name}"

            # Attribute selectors
            if element.get("type"):
                css_selectors["css_type"] = f"{tag}[type='{element['type']}']"

            if element.get("role"):
                css_selectors["css_role"] = f"{tag}[role='{element['role']}']"

            # Complex selectors
            if element.get("className") and element.get("type"):
                classes = element["className"].split()
                for class_name in classes:
                    if class_name.strip():
                        css_selectors["css_complex"] = f"{tag}.{class_name}[type='{element['type']}']"

        except Exception as e:
            logger.error(f"Error generating CSS selectors: {e}")

        return css_selectors

    def _choose_best_selector(self, selectors: Dict[str, str]) -> str:
        """Choose the best selector based on priority and reliability"""
        if not selectors:
            return ""

        # Check selectors in priority order
        for priority in self.selector_priority:
            for key, selector in selectors.items():
                if priority in key.lower():
                    return selector

        # If no priority match, return the first available
        return list(selectors.values())[0] if selectors else ""

    def _calculate_confidence(self, selectors: Dict[str, str]) -> float:
        """Calculate confidence score for the selectors"""
        if not selectors:
            return 0.0

        confidence = 0.0

        # High confidence for data attributes
        if any("data-test" in key for key in selectors.keys()):
            confidence += 0.4

        # Medium confidence for ID
        if "id" in selectors:
            confidence += 0.3

        # Medium confidence for name
        if "name" in selectors:
            confidence += 0.2

        # Low confidence for class
        if any("class" in key for key in selectors.keys()):
            confidence += 0.1

        # Low confidence for text
        if "text" in selectors:
            confidence += 0.1

        return min(confidence, 1.0)

    async def validate_selectors(self, page: Page, selectors_map: Dict[str, Dict[str, Any]]) -> Dict[str, bool]:
        """Validate that selectors actually work on the page"""
        validation_results = {}

        for element_id, data in selectors_map.items():
            selectors = data.get("selectors", {})
            validation_results[element_id] = {}

            for selector_name, selector in selectors.items():
                try:
                    # Test if selector finds exactly one element
                    count = await page.evaluate(f"""
                        () => {{
                            try {{
                                const elements = document.querySelectorAll('{selector}');
                                return elements.length;
                            }} catch (e) {{
                                return 0;
                            }}
                        }}
                    """)

                    validation_results[element_id][selector_name] = count == 1

                except Exception as e:
                    logger.error(f"Error validating selector {selector_name}: {e}")
                    validation_results[element_id][selector_name] = False

        return validation_results

    def get_selectors_map(self) -> Dict[str, Dict[str, Any]]:
        """Get the current selectors map"""
        return self.selectors_map

    def get_selectors_for_element(self, element_id: str) -> Optional[Dict[str, Any]]:
        """Get selectors for a specific element"""
        return self.selectors_map.get(element_id)

    def get_best_selector_for_element(self, element_id: str) -> Optional[str]:
        """Get the best selector for a specific element"""
        element_data = self.selectors_map.get(element_id)
        if element_data:
            return element_data.get("best_selector")
        return None

    def generate_locator_factory_code(self, framework: str = "playwright") -> str:
        """Generate locator factory code for the discovered selectors"""
        if framework == "playwright":
            return self._generate_playwright_locator_factory()
        elif framework == "selenium":
            return self._generate_selenium_locator_factory()
        else:
            raise ValueError(f"Unsupported framework: {framework}")

    def _generate_playwright_locator_factory(self) -> str:
        """Generate Playwright locator factory code"""
        code = """
class LocatorFactory:
    def __init__(self, page):
        self.page = page

    def get_locator(self, element_name: str, fallback_selectors: list = None):
        \"\"\"Get locator for element with fallback options\"\"\"
        selectors = fallback_selectors or []

        for selector in selectors:
            try:
                locator = self.page.locator(selector)
                if locator.count() > 0:
                    return locator
            except:
                continue

        raise Exception(f"Element {element_name} not found with any selector")
"""

        # Add specific locators
        for element_id, data in self.selectors_map.items():
            best_selector = data.get("best_selector", "")
            if best_selector:
                method_name = self._sanitize_method_name(element_id)
                code += f"""
    def {method_name}(self):
        \"\"\"Locator for {element_id}\"\"\"
        return self.page.locator('{best_selector}')
"""

        return code

    def _generate_selenium_locator_factory(self) -> str:
        """Generate Selenium locator factory code"""
        code = """
class LocatorFactory:
    def __init__(self, driver):
        self.driver = driver

    def get_locator(self, element_name: str, fallback_selectors: list = None):
        \"\"\"Get locator for element with fallback options\"\"\"
        selectors = fallback_selectors or []

        for selector in selectors:
            try:
                if selector.startswith('//'):
                    element = self.driver.find_element(By.XPATH, selector)
                elif selector.startswith('#'):
                    element = self.driver.find_element(By.ID, selector[1:])
                elif selector.startswith('.'):
                    element = self.driver.find_element(By.CLASS_NAME, selector[1:])
                else:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)

                if element:
                    return element
            except:
                continue

        raise Exception(f"Element {element_name} not found with any selector")
"""

        # Add specific locators
        for element_id, data in self.selectors_map.items():
            best_selector = data.get("best_selector", "")
            if best_selector:
                method_name = self._sanitize_method_name(element_id)
                code += f"""
    def {method_name}(self):
        \"\"\"Locator for {element_id}\"\"\"
        return self.driver.find_element(By.CSS_SELECTOR, '{best_selector}')
"""

        return code

    def _sanitize_method_name(self, name: str) -> str:
        """Sanitize element name for method name"""
        # Remove special characters and convert to snake_case
        sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', name)
        sanitized = re.sub(r'_+', '_', sanitized)
        sanitized = sanitized.strip('_').lower()

        # Ensure it starts with a letter
        if sanitized and not sanitized[0].isalpha():
            sanitized = 'element_' + sanitized

        return sanitized or 'unknown_element'

    def export_selectors(self, format: str = "json") -> str:
        """Export selectors in specified format"""
        if format == "json":
            import json
            return json.dumps(self.selectors_map, indent=2)
        elif format == "yaml":
            import yaml
            return yaml.dump(self.selectors_map, default_flow_style=False)
        else:
            raise ValueError(f"Unsupported format: {format}")

    def import_selectors(self, data: str, format: str = "json"):
        """Import selectors from specified format"""
        if format == "json":
            import json
            self.selectors_map = json.loads(data)
        elif format == "yaml":
            import yaml
            self.selectors_map = yaml.safe_load(data)
        else:
            raise ValueError(f"Unsupported format: {format}")
