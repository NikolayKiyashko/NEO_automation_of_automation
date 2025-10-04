"""
Base Component Object Pattern class for Selenium WebDriver
Provides common functionality for reusable UI components
"""

import time
import logging
from typing import List, Optional, Union, Tuple, Any
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException,
)

from .base_page import BasePage
from .config import Config
from .logger import Logger


class BaseComponent:
    """
    Base class for all UI components
    Implements Component Object Pattern for reusable UI elements
    """

    def __init__(
        self, driver, container_locator: Tuple[str, str], component_name: str = None
    ):
        """
        Initialize base component

        Args:
            driver: WebDriver instance
            container_locator: Locator for component container
            component_name: Name of the component for logging
        """
        self.driver = driver
        self.container_locator = container_locator
        self.component_name = component_name or self.__class__.__name__
        self.config = Config()
        self.logger = Logger(self.component_name)

        # Wait configuration
        self.wait = WebDriverWait(self.driver, self.config.get("EXPLICIT_WAIT", 20))

        # Action chains for complex interactions
        self.actions = ActionChains(self.driver)

        # Ensure container is present
        self._ensure_container_present()

    def _ensure_container_present(self) -> None:
        """Ensure component container is present"""
        try:
            self.wait.until(EC.presence_of_element_located(self.container_locator))
            self.logger.debug(f"Component container present: {self.container_locator}")
        except TimeoutException:
            self.logger.error(
                f"Component container not found: {self.container_locator}"
            )
            raise

    def get_container(self) -> WebElement:
        """
        Get component container element

        Returns:
            WebElement: Container element
        """
        try:
            return self.driver.find_element(*self.container_locator)
        except NoSuchElementException:
            self.logger.error(f"Container not found: {self.container_locator}")
            raise

    def find_element_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> WebElement:
        """
        Find element within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            WebElement: Found element
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)

            def find_in_container(driver):
                container = driver.find_element(*self.container_locator)
                return container.find_element(*locator)

            element = wait.until(find_in_container)
            self.logger.debug(f"Element found in container: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Element not found in container: {locator}")
            raise

    def find_elements_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> List[WebElement]:
        """
        Find multiple elements within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            List[WebElement]: List of found elements
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)

            def find_in_container(driver):
                container = driver.find_element(*self.container_locator)
                return container.find_elements(*locator)

            elements = wait.until(find_in_container)
            self.logger.debug(f"Found {len(elements)} elements in container: {locator}")
            return elements
        except TimeoutException:
            self.logger.warning(f"No elements found in container: {locator}")
            return []

    def click_element_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Click element within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            element.click()
            self.logger.info(f"Element clicked in container: {locator}")
        except Exception as e:
            self.logger.error(
                f"Failed to click element in container: {locator}, Error: {e}"
            )
            raise

    def send_keys_to_element_in_container(
        self,
        locator: Tuple[str, str],
        text: str,
        clear: bool = True,
        timeout: int = None,
    ) -> None:
        """
        Send keys to element within component container

        Args:
            locator: Tuple of (By, value)
            text: Text to send
            clear: Whether to clear field before sending keys
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            if clear:
                element.clear()
            element.send_keys(text)
            self.logger.info(f"Keys sent to element in container: {locator}")
        except Exception as e:
            self.logger.error(
                f"Failed to send keys to element in container: {locator}, Error: {e}"
            )
            raise

    def get_text_from_element_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> str:
        """
        Get text from element within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            str: Element text
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            text = element.text
            self.logger.debug(
                f"Text retrieved from element in container: {locator} = '{text}'"
            )
            return text
        except Exception as e:
            self.logger.error(
                f"Failed to get text from element in container: {locator}, Error: {e}"
            )
            raise

    def get_attribute_from_element_in_container(
        self, locator: Tuple[str, str], attribute: str, timeout: int = None
    ) -> str:
        """
        Get attribute value from element within component container

        Args:
            locator: Tuple of (By, value)
            attribute: Attribute name
            timeout: Custom timeout in seconds

        Returns:
            str: Attribute value
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            value = element.get_attribute(attribute)
            self.logger.debug(
                f"Attribute '{attribute}' retrieved from element in container: {locator} = '{value}'"
            )
            return value
        except Exception as e:
            self.logger.error(
                f"Failed to get attribute from element in container: {locator}, Error: {e}"
            )
            raise

    def is_element_present_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> bool:
        """
        Check if element is present within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            bool: True if element is present
        """
        try:
            self.find_element_in_container(locator, timeout)
            return True
        except TimeoutException:
            return False

    def is_element_visible_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> bool:
        """
        Check if element is visible within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            bool: True if element is visible
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            return element.is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    def is_element_clickable_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> bool:
        """
        Check if element is clickable within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            bool: True if element is clickable
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            return element.is_enabled() and element.is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    def hover_element_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Hover over element within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            self.actions.move_to_element(element).perform()
            self.logger.info(f"Element hovered in container: {locator}")
        except Exception as e:
            self.logger.error(
                f"Failed to hover element in container: {locator}, Error: {e}"
            )
            raise

    def double_click_element_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Double click element within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            self.actions.double_click(element).perform()
            self.logger.info(f"Element double clicked in container: {locator}")
        except Exception as e:
            self.logger.error(
                f"Failed to double click element in container: {locator}, Error: {e}"
            )
            raise

    def right_click_element_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Right click element within component container

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            self.actions.context_click(element).perform()
            self.logger.info(f"Element right clicked in container: {locator}")
        except Exception as e:
            self.logger.error(
                f"Failed to right click element in container: {locator}, Error: {e}"
            )
            raise

    def select_dropdown_option_in_container(
        self, locator: Tuple[str, str], option_text: str, timeout: int = None
    ) -> None:
        """
        Select option from dropdown within component container

        Args:
            locator: Tuple of (By, value)
            option_text: Option text to select
            timeout: Custom timeout in seconds
        """
        try:
            from selenium.webdriver.support.ui import Select

            element = self.find_element_in_container(locator, timeout)
            select = Select(element)
            select.select_by_visible_text(option_text)
            self.logger.info(
                f"Dropdown option selected in container: {locator} = '{option_text}'"
            )
        except Exception as e:
            self.logger.error(
                f"Failed to select dropdown option in container: {locator}, Error: {e}"
            )
            raise

    def select_dropdown_by_value_in_container(
        self, locator: Tuple[str, str], value: str, timeout: int = None
    ) -> None:
        """
        Select dropdown option by value within component container

        Args:
            locator: Tuple of (By, value)
            value: Option value to select
            timeout: Custom timeout in seconds
        """
        try:
            from selenium.webdriver.support.ui import Select

            element = self.find_element_in_container(locator, timeout)
            select = Select(element)
            select.select_by_value(value)
            self.logger.info(
                f"Dropdown option selected by value in container: {locator} = '{value}'"
            )
        except Exception as e:
            self.logger.error(
                f"Failed to select dropdown by value in container: {locator}, Error: {e}"
            )
            raise

    def check_checkbox_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Check checkbox within component container if not already checked

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            if not element.is_selected():
                element.click()
                self.logger.info(f"Checkbox checked in container: {locator}")
            else:
                self.logger.info(f"Checkbox already checked in container: {locator}")
        except Exception as e:
            self.logger.error(
                f"Failed to check checkbox in container: {locator}, Error: {e}"
            )
            raise

    def uncheck_checkbox_in_container(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Uncheck checkbox within component container if checked

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_in_container(locator, timeout)
            if element.is_selected():
                element.click()
                self.logger.info(f"Checkbox unchecked in container: {locator}")
            else:
                self.logger.info(f"Checkbox already unchecked in container: {locator}")
        except Exception as e:
            self.logger.error(
                f"Failed to uncheck checkbox in container: {locator}, Error: {e}"
            )
            raise

    def is_component_visible(self, timeout: int = None) -> bool:
        """
        Check if component container is visible

        Args:
            timeout: Custom timeout in seconds

        Returns:
            bool: True if component is visible
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(EC.visibility_of_element_located(self.container_locator))
            return True
        except TimeoutException:
            return False

    def is_component_present(self, timeout: int = None) -> bool:
        """
        Check if component container is present

        Args:
            timeout: Custom timeout in seconds

        Returns:
            bool: True if component is present
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(EC.presence_of_element_located(self.container_locator))
            return True
        except TimeoutException:
            return False

    def wait_for_component_to_be_visible(self, timeout: int = None) -> None:
        """
        Wait for component to be visible

        Args:
            timeout: Custom timeout in seconds
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(EC.visibility_of_element_located(self.container_locator))
            self.logger.info(f"Component became visible: {self.container_locator}")
        except TimeoutException:
            self.logger.error(
                f"Component did not become visible: {self.container_locator}"
            )
            raise

    def wait_for_component_to_disappear(self, timeout: int = None) -> None:
        """
        Wait for component to disappear

        Args:
            timeout: Custom timeout in seconds
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(EC.invisibility_of_element_located(self.container_locator))
            self.logger.info(f"Component disappeared: {self.container_locator}")
        except TimeoutException:
            self.logger.error(f"Component did not disappear: {self.container_locator}")
            raise

    def get_component_text(self) -> str:
        """
        Get text content of component container

        Returns:
            str: Component text content
        """
        try:
            container = self.get_container()
            text = container.text
            self.logger.debug(f"Component text: '{text}'")
            return text
        except Exception as e:
            self.logger.error(f"Failed to get component text: {e}")
            raise

    def get_component_attribute(self, attribute: str) -> str:
        """
        Get attribute value of component container

        Args:
            attribute: Attribute name

        Returns:
            str: Attribute value
        """
        try:
            container = self.get_container()
            value = container.get_attribute(attribute)
            self.logger.debug(f"Component attribute '{attribute}': '{value}'")
            return value
        except Exception as e:
            self.logger.error(f"Failed to get component attribute '{attribute}': {e}")
            raise

    def scroll_to_component(self) -> None:
        """Scroll to component container"""
        try:
            container = self.get_container()
            self.driver.execute_script("arguments[0].scrollIntoView(true);", container)
            self.logger.info(f"Scrolled to component: {self.container_locator}")
        except Exception as e:
            self.logger.error(f"Failed to scroll to component: {e}")
            raise

    def wait(self, seconds: int) -> None:
        """
        Wait for specified seconds

        Args:
            seconds: Number of seconds to wait
        """
        time.sleep(seconds)
        self.logger.debug(f"Waited for {seconds} seconds")




