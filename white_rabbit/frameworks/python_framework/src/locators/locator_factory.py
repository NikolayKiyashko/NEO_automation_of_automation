"""
Locator Factory for Ultimate Test Framework
Provides centralized locator management and creation
"""

from selenium.webdriver.common.by import By
from typing import Tuple, Union, Dict, Any
import re


class LocatorFactory:
    """
    Factory class for creating and managing Selenium locators
    Provides type-safe locator creation and validation
    """

    # Locator types
    LOCATOR_TYPES = {
        "id": By.ID,
        "class_name": By.CLASS_NAME,
        "css": By.CSS_SELECTOR,
        "xpath": By.XPATH,
        "name": By.NAME,
        "tag": By.TAG_NAME,
        "link_text": By.LINK_TEXT,
        "partial_link_text": By.PARTIAL_LINK_TEXT,
    }

    @staticmethod
    def id(element_id: str) -> Tuple[str, str]:
        """
        Create ID locator

        Args:
            element_id: Element ID

        Returns:
            Tuple: (By.ID, element_id)
        """
        if not element_id:
            raise ValueError("Element ID cannot be empty")
        return (By.ID, element_id)

    @staticmethod
    def class_name(class_name: str) -> Tuple[str, str]:
        """
        Create class name locator

        Args:
            class_name: CSS class name

        Returns:
            Tuple: (By.CLASS_NAME, class_name)
        """
        if not class_name:
            raise ValueError("Class name cannot be empty")
        return (By.CLASS_NAME, class_name)

    @staticmethod
    def css(css_selector: str) -> Tuple[str, str]:
        """
        Create CSS selector locator

        Args:
            css_selector: CSS selector string

        Returns:
            Tuple: (By.CSS_SELECTOR, css_selector)
        """
        if not css_selector:
            raise ValueError("CSS selector cannot be empty")
        return (By.CSS_SELECTOR, css_selector)

    @staticmethod
    def xpath(xpath: str) -> Tuple[str, str]:
        """
        Create XPath locator

        Args:
            xpath: XPath expression

        Returns:
            Tuple: (By.XPATH, xpath)
        """
        if not xpath:
            raise ValueError("XPath cannot be empty")
        return (By.XPATH, xpath)

    @staticmethod
    def name(name: str) -> Tuple[str, str]:
        """
        Create name attribute locator

        Args:
            name: Name attribute value

        Returns:
            Tuple: (By.NAME, name)
        """
        if not name:
            raise ValueError("Name cannot be empty")
        return (By.NAME, name)

    @staticmethod
    def tag_name(tag: str) -> Tuple[str, str]:
        """
        Create tag name locator

        Args:
            tag: HTML tag name

        Returns:
            Tuple: (By.TAG_NAME, tag)
        """
        if not tag:
            raise ValueError("Tag name cannot be empty")
        return (By.TAG_NAME, tag)

    @staticmethod
    def link_text(text: str) -> Tuple[str, str]:
        """
        Create link text locator

        Args:
            text: Exact link text

        Returns:
            Tuple: (By.LINK_TEXT, text)
        """
        if not text:
            raise ValueError("Link text cannot be empty")
        return (By.LINK_TEXT, text)

    @staticmethod
    def partial_link_text(text: str) -> Tuple[str, str]:
        """
        Create partial link text locator

        Args:
            text: Partial link text

        Returns:
            Tuple: (By.PARTIAL_LINK_TEXT, text)
        """
        if not text:
            raise ValueError("Partial link text cannot be empty")
        return (By.PARTIAL_LINK_TEXT, text)

    @staticmethod
    def contains_text(text: str, tag: str = "*") -> Tuple[str, str]:
        """
        Create locator for element containing specific text

        Args:
            text: Text to search for
            tag: HTML tag (default: any tag)

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        if not text:
            raise ValueError("Text cannot be empty")

        # Escape quotes in text for XPath
        escaped_text = text.replace("'", "\\'").replace('"', '\\"')
        xpath = f"//{tag}[contains(text(), '{escaped_text}')]"
        return (By.XPATH, xpath)

    @staticmethod
    def contains_attribute(
        attribute: str, value: str, tag: str = "*"
    ) -> Tuple[str, str]:
        """
        Create locator for element containing attribute value

        Args:
            attribute: Attribute name
            value: Attribute value to search for
            tag: HTML tag (default: any tag)

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        if not attribute or not value:
            raise ValueError("Attribute and value cannot be empty")

        xpath = f"//{tag}[contains(@{attribute}, '{value}')]"
        return (By.XPATH, xpath)

    @staticmethod
    def exact_attribute(attribute: str, value: str, tag: str = "*") -> Tuple[str, str]:
        """
        Create locator for element with exact attribute value

        Args:
            attribute: Attribute name
            value: Exact attribute value
            tag: HTML tag (default: any tag)

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        if not attribute or not value:
            raise ValueError("Attribute and value cannot be empty")

        xpath = f"//{tag}[@{attribute}='{value}']"
        return (By.XPATH, xpath)

    @staticmethod
    def nth_element(locator: Tuple[str, str], index: int) -> Tuple[str, str]:
        """
        Create locator for nth element matching base locator

        Args:
            locator: Base locator
            index: Element index (1-based)

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        if index < 1:
            raise ValueError("Index must be 1 or greater")

        by_type, selector = locator

        if by_type == By.XPATH:
            # For XPath, wrap in parentheses and add index
            xpath = f"({selector})[{index}]"
        else:
            # Convert other locators to XPath and add index
            xpath = LocatorFactory._convert_to_xpath(locator)
            xpath = f"({xpath})[{index}]"

        return (By.XPATH, xpath)

    @staticmethod
    def parent_element(locator: Tuple[str, str]) -> Tuple[str, str]:
        """
        Create locator for parent element

        Args:
            locator: Child element locator

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        xpath = LocatorFactory._convert_to_xpath(locator)
        parent_xpath = f"{xpath}/.."
        return (By.XPATH, parent_xpath)

    @staticmethod
    def child_element(
        parent_locator: Tuple[str, str], child_tag: str
    ) -> Tuple[str, str]:
        """
        Create locator for child element

        Args:
            parent_locator: Parent element locator
            child_tag: Child element tag name

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        parent_xpath = LocatorFactory._convert_to_xpath(parent_locator)
        child_xpath = f"{parent_xpath}//{child_tag}"
        return (By.XPATH, child_xpath)

    @staticmethod
    def sibling_element(
        locator: Tuple[str, str], direction: str = "following"
    ) -> Tuple[str, str]:
        """
        Create locator for sibling element

        Args:
            locator: Reference element locator
            direction: "following" or "preceding"

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        if direction not in ["following", "preceding"]:
            raise ValueError("Direction must be 'following' or 'preceding'")

        xpath = LocatorFactory._convert_to_xpath(locator)
        sibling_xpath = f"{xpath}/{direction}-sibling::*"
        return (By.XPATH, sibling_xpath)

    @staticmethod
    def element_with_text_and_attribute(
        text: str, attribute: str, attribute_value: str, tag: str = "*"
    ) -> Tuple[str, str]:
        """
        Create locator for element with specific text and attribute

        Args:
            text: Element text
            attribute: Attribute name
            attribute_value: Attribute value
            tag: HTML tag (default: any tag)

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        if not text or not attribute or not attribute_value:
            raise ValueError("Text, attribute, and attribute value cannot be empty")

        escaped_text = text.replace("'", "\\'").replace('"', '\\"')
        xpath = f"//{tag}[contains(text(), '{escaped_text}') and @{attribute}='{attribute_value}']"
        return (By.XPATH, xpath)

    @staticmethod
    def dynamic_locator(base_locator: Tuple[str, str], **kwargs) -> Tuple[str, str]:
        """
        Create dynamic locator with parameter substitution

        Args:
            base_locator: Base locator with placeholders
            **kwargs: Parameters to substitute

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        by_type, selector = base_locator

        # Replace placeholders with actual values
        formatted_selector = selector.format(**kwargs)
        return (by_type, formatted_selector)

    @staticmethod
    def combine_locators(locators: list, operator: str = "and") -> Tuple[str, str]:
        """
        Combine multiple locators with logical operator

        Args:
            locators: List of locators to combine
            operator: "and" or "or"

        Returns:
            Tuple: (By.XPATH, xpath_expression)
        """
        if not locators:
            raise ValueError("At least one locator is required")

        if operator not in ["and", "or"]:
            raise ValueError("Operator must be 'and' or 'or'")

        xpath_parts = []
        for locator in locators:
            xpath = LocatorFactory._convert_to_xpath(locator)
            xpath_parts.append(f"({xpath})")

        combined_xpath = f" {' and ' if operator == 'and' else ' or '} ".join(
            xpath_parts
        )
        return (By.XPATH, combined_xpath)

    @staticmethod
    def _convert_to_xpath(locator: Tuple[str, str]) -> str:
        """
        Convert any locator to XPath expression

        Args:
            locator: Locator tuple

        Returns:
            str: XPath expression
        """
        by_type, selector = locator

        if by_type == By.ID:
            return f"//*[@id='{selector}']"
        elif by_type == By.CLASS_NAME:
            return f"//*[@class='{selector}']"
        elif by_type == By.NAME:
            return f"//*[@name='{selector}']"
        elif by_type == By.TAG_NAME:
            return f"//{selector}"
        elif by_type == By.LINK_TEXT:
            return f"//a[text()='{selector}']"
        elif by_type == By.PARTIAL_LINK_TEXT:
            return f"//a[contains(text(), '{selector}')]"
        elif by_type == By.CSS_SELECTOR:
            # Simple CSS to XPath conversion (basic cases only)
            return LocatorFactory._css_to_xpath(selector)
        elif by_type == By.XPATH:
            return selector
        else:
            raise ValueError(f"Unsupported locator type: {by_type}")

    @staticmethod
    def _css_to_xpath(css_selector: str) -> str:
        """
        Convert CSS selector to XPath (basic conversion)

        Args:
            css_selector: CSS selector string

        Returns:
            str: XPath expression
        """
        # Basic CSS to XPath conversion
        # This is a simplified version - for complex selectors, use a dedicated library

        # Handle class selector
        if css_selector.startswith("."):
            class_name = css_selector[1:]
            return f"//*[@class='{class_name}']"

        # Handle ID selector
        if css_selector.startswith("#"):
            element_id = css_selector[1:]
            return f"//*[@id='{element_id}']"

        # Handle attribute selector
        if "[" in css_selector and "]" in css_selector:
            tag = css_selector.split("[")[0] if css_selector.split("[")[0] else "*"
            attr_part = css_selector.split("[")[1].split("]")[0]

            if "=" in attr_part:
                attr_name, attr_value = attr_part.split("=", 1)
                attr_value = attr_value.strip("\"'")
                return f"//{tag}[@{attr_name}='{attr_value}']"
            else:
                return f"//{tag}[@{attr_part}]"

        # Handle descendant selector
        if " " in css_selector:
            parts = css_selector.split(" ")
            xpath_parts = [LocatorFactory._css_to_xpath(part) for part in parts]
            return "//".join(xpath_parts)

        # Handle child selector
        if ">" in css_selector:
            parts = css_selector.split(">")
            parent = LocatorFactory._css_to_xpath(parts[0].strip())
            child = LocatorFactory._css_to_xpath(parts[1].strip())
            return f"{parent}/{child.lstrip('//')}"

        # Default: treat as tag name
        return f"//{css_selector}"

    @staticmethod
    def validate_locator(locator: Tuple[str, str]) -> bool:
        """
        Validate locator format and content

        Args:
            locator: Locator tuple to validate

        Returns:
            bool: True if valid, False otherwise
        """
        try:
            if not isinstance(locator, tuple) or len(locator) != 2:
                return False

            by_type, selector = locator

            if by_type not in LocatorFactory.LOCATOR_TYPES.values():
                return False

            if not selector or not isinstance(selector, str):
                return False

            # Additional validation for specific locator types
            if by_type == By.XPATH:
                # Basic XPath validation
                if not selector.startswith("/"):
                    return False

            return True

        except Exception:
            return False

    @staticmethod
    def get_locator_description(locator: Tuple[str, str]) -> str:
        """
        Get human-readable description of locator

        Args:
            locator: Locator tuple

        Returns:
            str: Description of locator
        """
        by_type, selector = locator

        type_names = {v: k for k, v in LocatorFactory.LOCATOR_TYPES.items()}
        type_name = type_names.get(by_type, "unknown")

        return f"{type_name}: {selector}"
