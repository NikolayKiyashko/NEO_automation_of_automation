"""
Base Page Object Model class for Selenium WebDriver
Provides common functionality for all page objects
"""

import time
import logging
from typing import List, Optional, Union, Tuple
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
    ElementNotInteractableException,
)
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.alert import Alert

from .config import Config
from .logger import Logger
from .screenshot import ScreenshotManager


class BasePage:
    """
    Base class for all page objects
    Implements common WebDriver operations and utilities
    """

    def __init__(self, driver, page_name: str = None):
        """
        Initialize base page

        Args:
            driver: WebDriver instance
            page_name: Name of the page for logging
        """
        self.driver = driver
        self.page_name = page_name or self.__class__.__name__
        self.config = Config()
        self.logger = Logger(self.page_name)
        self.screenshot = ScreenshotManager(self.driver)

        # Wait configuration
        self.wait = WebDriverWait(self.driver, self.config.get("EXPLICIT_WAIT", 20))

        # Action chains for complex interactions
        self.actions = ActionChains(self.driver)

        # Page load timeout
        self.driver.set_page_load_timeout(self.config.get("PAGE_LOAD_TIMEOUT", 30))

        # Implicit wait
        self.driver.implicitly_wait(self.config.get("IMPLICIT_WAIT", 10))

    # =============================================================================
    # ELEMENT LOCATION METHODS
    # =============================================================================

    def find_element(self, locator: Tuple[str, str], timeout: int = None) -> WebElement:
        """
        Find single element with explicit wait

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            WebElement: Found element

        Raises:
            TimeoutException: If element not found within timeout
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            element = wait.until(EC.presence_of_element_located(locator))
            self.logger.debug(f"Element found: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Element not found: {locator}")
            self.screenshot.capture(f"element_not_found_{locator[1]}")
            raise

    def find_elements(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> List[WebElement]:
        """
        Find multiple elements with explicit wait

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            List[WebElement]: List of found elements
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            elements = wait.until(EC.presence_of_all_elements_located(locator))
            self.logger.debug(f"Found {len(elements)} elements: {locator}")
            return elements
        except TimeoutException:
            self.logger.warning(f"No elements found: {locator}")
            return []

    def find_element_clickable(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> WebElement:
        """
        Find element that is clickable

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            WebElement: Clickable element
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            element = wait.until(EC.element_to_be_clickable(locator))
            self.logger.debug(f"Clickable element found: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Element not clickable: {locator}")
            self.screenshot.capture(f"element_not_clickable_{locator[1]}")
            raise

    def find_element_visible(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> WebElement:
        """
        Find element that is visible

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            WebElement: Visible element
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            element = wait.until(EC.visibility_of_element_located(locator))
            self.logger.debug(f"Visible element found: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Element not visible: {locator}")
            self.screenshot.capture(f"element_not_visible_{locator[1]}")
            raise

    # =============================================================================
    # ELEMENT INTERACTION METHODS
    # =============================================================================

    def click_element(self, locator: Tuple[str, str], timeout: int = None) -> None:
        """
        Click element with retry logic

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        max_retries = 3
        for attempt in range(max_retries):
            try:
                element = self.find_element_clickable(locator, timeout)
                element.click()
                self.logger.info(f"Element clicked: {locator}")
                return
            except (
                StaleElementReferenceException,
                ElementClickInterceptedException,
            ) as e:
                if attempt == max_retries - 1:
                    self.logger.error(
                        f"Failed to click element after {max_retries} attempts: {locator}"
                    )
                    self.screenshot.capture(f"click_failed_{locator[1]}")
                    raise
                self.logger.warning(
                    f"Click attempt {attempt + 1} failed, retrying: {e}"
                )
                time.sleep(1)

    def send_keys(
        self,
        locator: Tuple[str, str],
        text: str,
        clear: bool = True,
        timeout: int = None,
    ) -> None:
        """
        Send keys to element

        Args:
            locator: Tuple of (By, value)
            text: Text to send
            clear: Whether to clear field before sending keys
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_visible(locator, timeout)
            if clear:
                element.clear()
            element.send_keys(text)
            self.logger.info(f"Keys sent to element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to send keys to element: {locator}, Error: {e}")
            self.screenshot.capture(f"send_keys_failed_{locator[1]}")
            raise

    def get_text(self, locator: Tuple[str, str], timeout: int = None) -> str:
        """
        Get text from element

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            str: Element text
        """
        try:
            element = self.find_element_visible(locator, timeout)
            text = element.text
            self.logger.debug(f"Text retrieved from element: {locator} = '{text}'")
            return text
        except Exception as e:
            self.logger.error(f"Failed to get text from element: {locator}, Error: {e}")
            raise

    def get_attribute(
        self, locator: Tuple[str, str], attribute: str, timeout: int = None
    ) -> str:
        """
        Get attribute value from element

        Args:
            locator: Tuple of (By, value)
            attribute: Attribute name
            timeout: Custom timeout in seconds

        Returns:
            str: Attribute value
        """
        try:
            element = self.find_element(locator, timeout)
            value = element.get_attribute(attribute)
            self.logger.debug(
                f"Attribute '{attribute}' retrieved from element: {locator} = '{value}'"
            )
            return value
        except Exception as e:
            self.logger.error(
                f"Failed to get attribute from element: {locator}, Error: {e}"
            )
            raise

    def is_element_present(self, locator: Tuple[str, str], timeout: int = None) -> bool:
        """
        Check if element is present

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            bool: True if element is present
        """
        try:
            self.find_element(locator, timeout)
            return True
        except TimeoutException:
            return False

    def is_element_visible(self, locator: Tuple[str, str], timeout: int = None) -> bool:
        """
        Check if element is visible

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            bool: True if element is visible
        """
        try:
            self.find_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    def is_element_clickable(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> bool:
        """
        Check if element is clickable

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds

        Returns:
            bool: True if element is clickable
        """
        try:
            self.find_element_clickable(locator, timeout)
            return True
        except TimeoutException:
            return False

    # =============================================================================
    # ADVANCED INTERACTION METHODS
    # =============================================================================

    def hover_element(self, locator: Tuple[str, str], timeout: int = None) -> None:
        """
        Hover over element

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_visible(locator, timeout)
            self.actions.move_to_element(element).perform()
            self.logger.info(f"Element hovered: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to hover element: {locator}, Error: {e}")
            raise

    def double_click_element(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Double click element

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_clickable(locator, timeout)
            self.actions.double_click(element).perform()
            self.logger.info(f"Element double clicked: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to double click element: {locator}, Error: {e}")
            raise

    def right_click_element(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> None:
        """
        Right click element

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_clickable(locator, timeout)
            self.actions.context_click(element).perform()
            self.logger.info(f"Element right clicked: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to right click element: {locator}, Error: {e}")
            raise

    def drag_and_drop(
        self,
        source_locator: Tuple[str, str],
        target_locator: Tuple[str, str],
        timeout: int = None,
    ) -> None:
        """
        Drag and drop element

        Args:
            source_locator: Source element locator
            target_locator: Target element locator
            timeout: Custom timeout in seconds
        """
        try:
            source_element = self.find_element_visible(source_locator, timeout)
            target_element = self.find_element_visible(target_locator, timeout)
            self.actions.drag_and_drop(source_element, target_element).perform()
            self.logger.info(
                f"Drag and drop completed: {source_locator} -> {target_locator}"
            )
        except Exception as e:
            self.logger.error(
                f"Failed to drag and drop: {source_locator} -> {target_locator}, Error: {e}"
            )
            raise

    # =============================================================================
    # FORM INTERACTION METHODS
    # =============================================================================

    def select_dropdown_option(
        self, locator: Tuple[str, str], option_text: str, timeout: int = None
    ) -> None:
        """
        Select option from dropdown

        Args:
            locator: Tuple of (By, value)
            option_text: Option text to select
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_visible(locator, timeout)
            select = Select(element)
            select.select_by_visible_text(option_text)
            self.logger.info(f"Dropdown option selected: {locator} = '{option_text}'")
        except Exception as e:
            self.logger.error(
                f"Failed to select dropdown option: {locator}, Error: {e}"
            )
            raise

    def select_dropdown_by_value(
        self, locator: Tuple[str, str], value: str, timeout: int = None
    ) -> None:
        """
        Select dropdown option by value

        Args:
            locator: Tuple of (By, value)
            value: Option value to select
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_visible(locator, timeout)
            select = Select(element)
            select.select_by_value(value)
            self.logger.info(
                f"Dropdown option selected by value: {locator} = '{value}'"
            )
        except Exception as e:
            self.logger.error(
                f"Failed to select dropdown by value: {locator}, Error: {e}"
            )
            raise

    def check_checkbox(self, locator: Tuple[str, str], timeout: int = None) -> None:
        """
        Check checkbox if not already checked

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_clickable(locator, timeout)
            if not element.is_selected():
                element.click()
                self.logger.info(f"Checkbox checked: {locator}")
            else:
                self.logger.info(f"Checkbox already checked: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to check checkbox: {locator}, Error: {e}")
            raise

    def uncheck_checkbox(self, locator: Tuple[str, str], timeout: int = None) -> None:
        """
        Uncheck checkbox if checked

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element_clickable(locator, timeout)
            if element.is_selected():
                element.click()
                self.logger.info(f"Checkbox unchecked: {locator}")
            else:
                self.logger.info(f"Checkbox already unchecked: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to uncheck checkbox: {locator}, Error: {e}")
            raise

    # =============================================================================
    # NAVIGATION METHODS
    # =============================================================================

    def navigate_to(self, url: str) -> None:
        """
        Navigate to URL

        Args:
            url: URL to navigate to
        """
        try:
            self.driver.get(url)
            self.logger.info(f"Navigated to: {url}")
        except Exception as e:
            self.logger.error(f"Failed to navigate to: {url}, Error: {e}")
            raise

    def refresh_page(self) -> None:
        """Refresh current page"""
        try:
            self.driver.refresh()
            self.logger.info("Page refreshed")
        except Exception as e:
            self.logger.error(f"Failed to refresh page: {e}")
            raise

    def go_back(self) -> None:
        """Go back in browser history"""
        try:
            self.driver.back()
            self.logger.info("Navigated back")
        except Exception as e:
            self.logger.error(f"Failed to go back: {e}")
            raise

    def go_forward(self) -> None:
        """Go forward in browser history"""
        try:
            self.driver.forward()
            self.logger.info("Navigated forward")
        except Exception as e:
            self.logger.error(f"Failed to go forward: {e}")
            raise

    # =============================================================================
    # WINDOW AND TAB METHODS
    # =============================================================================

    def switch_to_window(self, window_handle: str) -> None:
        """
        Switch to specific window

        Args:
            window_handle: Window handle to switch to
        """
        try:
            self.driver.switch_to.window(window_handle)
            self.logger.info(f"Switched to window: {window_handle}")
        except Exception as e:
            self.logger.error(
                f"Failed to switch to window: {window_handle}, Error: {e}"
            )
            raise

    def switch_to_new_window(self) -> str:
        """
        Switch to new window (last opened)

        Returns:
            str: New window handle
        """
        try:
            all_windows = self.driver.window_handles
            new_window = all_windows[-1]
            self.switch_to_window(new_window)
            return new_window
        except Exception as e:
            self.logger.error(f"Failed to switch to new window: {e}")
            raise

    def close_current_window(self) -> None:
        """Close current window and switch to remaining window"""
        try:
            current_window = self.driver.current_window_handle
            all_windows = self.driver.window_handles

            if len(all_windows) > 1:
                self.driver.close()
                remaining_windows = [w for w in all_windows if w != current_window]
                self.switch_to_window(remaining_windows[0])
                self.logger.info("Current window closed, switched to remaining window")
            else:
                self.logger.warning("Cannot close last remaining window")
        except Exception as e:
            self.logger.error(f"Failed to close current window: {e}")
            raise

    # =============================================================================
    # ALERT METHODS
    # =============================================================================

    def accept_alert(self) -> str:
        """
        Accept alert and return alert text

        Returns:
            str: Alert text
        """
        try:
            alert = Alert(self.driver)
            alert_text = alert.text
            alert.accept()
            self.logger.info(f"Alert accepted: '{alert_text}'")
            return alert_text
        except Exception as e:
            self.logger.error(f"Failed to accept alert: {e}")
            raise

    def dismiss_alert(self) -> str:
        """
        Dismiss alert and return alert text

        Returns:
            str: Alert text
        """
        try:
            alert = Alert(self.driver)
            alert_text = alert.text
            alert.dismiss()
            self.logger.info(f"Alert dismissed: '{alert_text}'")
            return alert_text
        except Exception as e:
            self.logger.error(f"Failed to dismiss alert: {e}")
            raise

    def send_keys_to_alert(self, text: str) -> str:
        """
        Send keys to alert and accept

        Args:
            text: Text to send to alert

        Returns:
            str: Alert text
        """
        try:
            alert = Alert(self.driver)
            alert_text = alert.text
            alert.send_keys(text)
            alert.accept()
            self.logger.info(f"Keys sent to alert: '{text}', Alert: '{alert_text}'")
            return alert_text
        except Exception as e:
            self.logger.error(f"Failed to send keys to alert: {e}")
            raise

    # =============================================================================
    # UTILITY METHODS
    # =============================================================================

    def wait_for_page_load(self, timeout: int = None) -> None:
        """
        Wait for page to load completely

        Args:
            timeout: Custom timeout in seconds
        """
        try:
            wait_time = timeout or self.config.get("PAGE_LOAD_TIMEOUT", 30)
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(
                lambda driver: driver.execute_script("return document.readyState")
                == "complete"
            )
            self.logger.info("Page loaded completely")
        except TimeoutException:
            self.logger.warning("Page load timeout exceeded")

    def scroll_to_element(self, locator: Tuple[str, str], timeout: int = None) -> None:
        """
        Scroll to element

        Args:
            locator: Tuple of (By, value)
            timeout: Custom timeout in seconds
        """
        try:
            element = self.find_element(locator, timeout)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.logger.info(f"Scrolled to element: {locator}")
        except Exception as e:
            self.logger.error(f"Failed to scroll to element: {locator}, Error: {e}")
            raise

    def scroll_to_top(self) -> None:
        """Scroll to top of page"""
        try:
            self.driver.execute_script("window.scrollTo(0, 0);")
            self.logger.info("Scrolled to top of page")
        except Exception as e:
            self.logger.error(f"Failed to scroll to top: {e}")
            raise

    def scroll_to_bottom(self) -> None:
        """Scroll to bottom of page"""
        try:
            self.driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);"
            )
            self.logger.info("Scrolled to bottom of page")
        except Exception as e:
            self.logger.error(f"Failed to scroll to bottom: {e}")
            raise

    def execute_javascript(self, script: str, *args) -> any:
        """
        Execute JavaScript

        Args:
            script: JavaScript code to execute
            *args: Arguments to pass to script

        Returns:
            any: Script execution result
        """
        try:
            result = self.driver.execute_script(script, *args)
            self.logger.debug(f"JavaScript executed: {script}")
            return result
        except Exception as e:
            self.logger.error(f"Failed to execute JavaScript: {script}, Error: {e}")
            raise

    def get_page_title(self) -> str:
        """
        Get page title

        Returns:
            str: Page title
        """
        try:
            title = self.driver.title
            self.logger.debug(f"Page title: '{title}'")
            return title
        except Exception as e:
            self.logger.error(f"Failed to get page title: {e}")
            raise

    def get_current_url(self) -> str:
        """
        Get current URL

        Returns:
            str: Current URL
        """
        try:
            url = self.driver.current_url
            self.logger.debug(f"Current URL: '{url}'")
            return url
        except Exception as e:
            self.logger.error(f"Failed to get current URL: {e}")
            raise

    def wait_for_url_change(self, current_url: str, timeout: int = None) -> bool:
        """
        Wait for URL to change from current URL

        Args:
            current_url: Current URL to wait for change from
            timeout: Custom timeout in seconds

        Returns:
            bool: True if URL changed within timeout
        """
        try:
            wait_time = timeout or self.config.get("EXPLICIT_WAIT", 20)
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(lambda driver: driver.current_url != current_url)
            self.logger.info(f"URL changed from: {current_url}")
            return True
        except TimeoutException:
            self.logger.warning(f"URL did not change from: {current_url}")
            return False

    def take_screenshot(self, filename: str = None) -> str:
        """
        Take screenshot

        Args:
            filename: Custom filename for screenshot

        Returns:
            str: Screenshot file path
        """
        return self.screenshot.capture(filename)

    def wait(self, seconds: int) -> None:
        """
        Wait for specified seconds

        Args:
            seconds: Number of seconds to wait
        """
        time.sleep(seconds)
        self.logger.debug(f"Waited for {seconds} seconds")




