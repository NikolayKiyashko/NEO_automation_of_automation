"""
Base Page Object Model class for Ultimate Test Framework
Provides common functionality for all page objects
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import allure
import logging
import time
from typing import Tuple, Optional, List
import os


class BasePage:
    """
    Base class for all page objects
    Implements Page Object Model pattern with advanced functionality
    """

    def __init__(self, driver):
        """
        Initialize base page with WebDriver instance

        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = logging.getLogger(__name__)
        self.actions = ActionChains(driver)

        # Screenshot settings
        self.screenshot_dir = os.path.join(os.getcwd(), "reports", "screenshots")
        os.makedirs(self.screenshot_dir, exist_ok=True)

    @allure.step("Navigate to URL: {url}")
    def navigate_to(self, url: str) -> None:
        """
        Navigate to specified URL

        Args:
            url: URL to navigate to
        """
        try:
            self.logger.info(f"Navigating to: {url}")
            self.driver.get(url)
            self.wait_for_page_load()
            self.logger.info(f"Successfully navigated to: {url}")
        except Exception as e:
            self.logger.error(f"Failed to navigate to {url}: {e}")
            self.take_screenshot(f"navigation_error_{int(time.time())}")
            raise

    @allure.step("Click element: {locator}")
    def click_element(self, locator: Tuple[str, str], timeout: int = 10) -> bool:
        """
        Click element with waiting and error handling

        Args:
            locator: Tuple of (By, value) for element location
            timeout: Maximum time to wait for element

        Returns:
            bool: True if click successful, False otherwise
        """
        try:
            element = self.wait_for_element(locator, timeout)

            # Scroll element into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(0.5)  # Small delay for scroll animation

            element.click()
            self.logger.info(f"Successfully clicked element: {locator}")
            return True

        except Exception as e:
            self.logger.error(f"Failed to click element {locator}: {e}")
            self.take_screenshot(f"click_error_{int(time.time())}")
            raise

    @allure.step("Send keys to element: {locator}")
    def send_keys_to_element(
        self, locator: Tuple[str, str], text: str, clear_first: bool = True
    ) -> bool:
        """
        Send text to element

        Args:
            locator: Tuple of (By, value) for element location
            text: Text to send
            clear_first: Whether to clear field before sending text

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            element = self.wait_for_element(locator)

            if clear_first:
                element.clear()

            element.send_keys(text)
            self.logger.info(f"Successfully sent keys to element {locator}: {text}")
            return True

        except Exception as e:
            self.logger.error(f"Failed to send keys to element {locator}: {e}")
            self.take_screenshot(f"send_keys_error_{int(time.time())}")
            raise

    @allure.step("Wait for element: {locator}")
    def wait_for_element(self, locator: Tuple[str, str], timeout: int = 10):
        """
        Wait for element to be present and visible

        Args:
            locator: Tuple of (By, value) for element location
            timeout: Maximum time to wait

        Returns:
            WebElement: Found element
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element

        except TimeoutException:
            self.logger.error(f"Element not found within {timeout} seconds: {locator}")
            self.take_screenshot(f"element_not_found_{int(time.time())}")
            raise

    @allure.step("Wait for element to be clickable: {locator}")
    def wait_for_clickable(self, locator: Tuple[str, str], timeout: int = 10):
        """
        Wait for element to be clickable

        Args:
            locator: Tuple of (By, value) for element location
            timeout: Maximum time to wait

        Returns:
            WebElement: Clickable element
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            return element

        except TimeoutException:
            self.logger.error(
                f"Element not clickable within {timeout} seconds: {locator}"
            )
            self.take_screenshot(f"element_not_clickable_{int(time.time())}")
            raise

    @allure.step("Get element text: {locator}")
    def get_element_text(self, locator: Tuple[str, str]) -> str:
        """
        Get text from element

        Args:
            locator: Tuple of (By, value) for element location

        Returns:
            str: Element text
        """
        try:
            element = self.wait_for_element(locator)
            text = element.text
            self.logger.info(f"Retrieved text from element {locator}: {text}")
            return text

        except Exception as e:
            self.logger.error(f"Failed to get text from element {locator}: {e}")
            self.take_screenshot(f"get_text_error_{int(time.time())}")
            raise

    @allure.step("Check if element is displayed: {locator}")
    def is_element_displayed(self, locator: Tuple[str, str], timeout: int = 5) -> bool:
        """
        Check if element is displayed

        Args:
            locator: Tuple of (By, value) for element location
            timeout: Maximum time to wait

        Returns:
            bool: True if element is displayed, False otherwise
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element.is_displayed()

        except TimeoutException:
            return False

    @allure.step("Wait for page load")
    def wait_for_page_load(self, timeout: int = 30) -> None:
        """
        Wait for page to fully load

        Args:
            timeout: Maximum time to wait
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda driver: driver.execute_script("return document.readyState")
                == "complete"
            )

            # Additional wait for any AJAX requests
            time.sleep(1)

        except TimeoutException:
            self.logger.warning(
                f"Page did not load completely within {timeout} seconds"
            )

    @allure.step("Take screenshot")
    def take_screenshot(self, name: Optional[str] = None) -> str:
        """
        Take screenshot and attach to Allure report

        Args:
            name: Screenshot name (optional)

        Returns:
            str: Path to screenshot file
        """
        try:
            timestamp = int(time.time())
            screenshot_name = name or f"screenshot_{timestamp}"
            screenshot_path = os.path.join(
                self.screenshot_dir, f"{screenshot_name}.png"
            )

            self.driver.save_screenshot(screenshot_path)

            # Attach to Allure report
            with open(screenshot_path, "rb") as file:
                allure.attach(
                    file.read(),
                    name=screenshot_name,
                    attachment_type=allure.attachment_type.PNG,
                )

            self.logger.info(f"Screenshot saved: {screenshot_path}")
            return screenshot_path

        except Exception as e:
            self.logger.error(f"Failed to take screenshot: {e}")
            raise

    @allure.step("Switch to frame: {frame_locator}")
    def switch_to_frame(self, frame_locator: Tuple[str, str]) -> None:
        """
        Switch to iframe

        Args:
            frame_locator: Tuple of (By, value) for frame location
        """
        try:
            frame = self.wait_for_element(frame_locator)
            self.driver.switch_to.frame(frame)
            self.logger.info(f"Switched to frame: {frame_locator}")

        except Exception as e:
            self.logger.error(f"Failed to switch to frame {frame_locator}: {e}")
            raise

    @allure.step("Switch to default content")
    def switch_to_default_content(self) -> None:
        """Switch back to default content from iframe"""
        try:
            self.driver.switch_to.default_content()
            self.logger.info("Switched to default content")

        except Exception as e:
            self.logger.error(f"Failed to switch to default content: {e}")
            raise

    @allure.step("Execute JavaScript: {script}")
    def execute_javascript(self, script: str, *args) -> any:
        """
        Execute JavaScript code

        Args:
            script: JavaScript code to execute
            *args: Arguments to pass to script

        Returns:
            Result of JavaScript execution
        """
        try:
            result = self.driver.execute_script(script, *args)
            self.logger.info(f"Executed JavaScript: {script}")
            return result

        except Exception as e:
            self.logger.error(f"Failed to execute JavaScript: {e}")
            raise

    @allure.step("Hover over element: {locator}")
    def hover_over_element(self, locator: Tuple[str, str]) -> None:
        """
        Hover over element

        Args:
            locator: Tuple of (By, value) for element location
        """
        try:
            element = self.wait_for_element(locator)
            self.actions.move_to_element(element).perform()
            self.logger.info(f"Hovered over element: {locator}")

        except Exception as e:
            self.logger.error(f"Failed to hover over element {locator}: {e}")
            raise

    @allure.step("Double click element: {locator}")
    def double_click_element(self, locator: Tuple[str, str]) -> None:
        """
        Double click element

        Args:
            locator: Tuple of (By, value) for element location
        """
        try:
            element = self.wait_for_element(locator)
            self.actions.double_click(element).perform()
            self.logger.info(f"Double clicked element: {locator}")

        except Exception as e:
            self.logger.error(f"Failed to double click element {locator}: {e}")
            raise

    @allure.step("Right click element: {locator}")
    def right_click_element(self, locator: Tuple[str, str]) -> None:
        """
        Right click element

        Args:
            locator: Tuple of (By, value) for element location
        """
        try:
            element = self.wait_for_element(locator)
            self.actions.context_click(element).perform()
            self.logger.info(f"Right clicked element: {locator}")

        except Exception as e:
            self.logger.error(f"Failed to right click element {locator}: {e}")
            raise

    @allure.step("Drag and drop: {source} to {target}")
    def drag_and_drop(
        self, source_locator: Tuple[str, str], target_locator: Tuple[str, str]
    ) -> None:
        """
        Drag and drop element

        Args:
            source_locator: Source element locator
            target_locator: Target element locator
        """
        try:
            source = self.wait_for_element(source_locator)
            target = self.wait_for_element(target_locator)
            self.actions.drag_and_drop(source, target).perform()
            self.logger.info(f"Dragged element {source_locator} to {target_locator}")

        except Exception as e:
            self.logger.error(f"Failed to drag and drop: {e}")
            raise

    @allure.step("Press key: {key}")
    def press_key(self, key: str) -> None:
        """
        Press keyboard key

        Args:
            key: Key to press (e.g., 'ENTER', 'ESCAPE', 'TAB')
        """
        try:
            key_obj = getattr(Keys, key.upper())
            self.actions.send_keys(key_obj).perform()
            self.logger.info(f"Pressed key: {key}")

        except AttributeError:
            self.logger.error(f"Invalid key: {key}")
            raise
        except Exception as e:
            self.logger.error(f"Failed to press key {key}: {e}")
            raise

    @allure.step("Get current URL")
    def get_current_url(self) -> str:
        """
        Get current page URL

        Returns:
            str: Current URL
        """
        url = self.driver.current_url
        self.logger.info(f"Current URL: {url}")
        return url

    @allure.step("Get page title")
    def get_page_title(self) -> str:
        """
        Get page title

        Returns:
            str: Page title
        """
        title = self.driver.title
        self.logger.info(f"Page title: {title}")
        return title

    @allure.step("Refresh page")
    def refresh_page(self) -> None:
        """Refresh current page"""
        try:
            self.driver.refresh()
            self.wait_for_page_load()
            self.logger.info("Page refreshed successfully")

        except Exception as e:
            self.logger.error(f"Failed to refresh page: {e}")
            raise

    @allure.step("Go back")
    def go_back(self) -> None:
        """Go back to previous page"""
        try:
            self.driver.back()
            self.wait_for_page_load()
            self.logger.info("Navigated back")

        except Exception as e:
            self.logger.error(f"Failed to go back: {e}")
            raise

    @allure.step("Go forward")
    def go_forward(self) -> None:
        """Go forward to next page"""
        try:
            self.driver.forward()
            self.wait_for_page_load()
            self.logger.info("Navigated forward")

        except Exception as e:
            self.logger.error(f"Failed to go forward: {e}")
            raise
