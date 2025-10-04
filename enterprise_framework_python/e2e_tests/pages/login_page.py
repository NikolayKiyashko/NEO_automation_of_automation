"""
Login Page Object Model
Implements Page Object Pattern for login functionality
"""

from typing import Optional
from selenium.webdriver.remote.webdriver import WebDriver
from ..utils.base_page import BasePage
from ...locators.locators import Locators


class LoginPage(BasePage):
    """
    Login page object model
    Handles all login page interactions and validations
    """

    def __init__(self, driver: WebDriver):
        """
        Initialize login page

        Args:
            driver: WebDriver instance
        """
        super().__init__(driver, "LoginPage")

        # Page locators
        self.username_field = Locators.LoginPage.USERNAME_FIELD
        self.password_field = Locators.LoginPage.PASSWORD_FIELD
        self.login_button = Locators.LoginPage.LOGIN_BUTTON
        self.remember_me_checkbox = Locators.LoginPage.REMEMBER_ME_CHECKBOX
        self.forgot_password_link = Locators.LoginPage.FORGOT_PASSWORD_LINK
        self.register_link = Locators.LoginPage.REGISTER_LINK
        self.error_message = Locators.LoginPage.ERROR_MESSAGE
        self.success_message = Locators.LoginPage.SUCCESS_MESSAGE
        self.login_form = Locators.LoginPage.LOGIN_FORM
        self.logo = Locators.LoginPage.LOGO
        self.title = Locators.LoginPage.TITLE
        self.subtitle = Locators.LoginPage.SUBTITLE

    # =============================================================================
    # NAVIGATION METHODS
    # =============================================================================

    def navigate_to_login_page(self) -> None:
        """Navigate to login page"""
        login_url = f"{self.config.get('BASE_URL')}/login"
        self.navigate_to(login_url)
        self.wait_for_page_load()
        self.logger.step("Navigated to login page")

    def is_login_page_loaded(self) -> bool:
        """
        Check if login page is loaded

        Returns:
            bool: True if login page is loaded
        """
        try:
            return (
                self.is_element_present(self.login_form)
                and self.is_element_visible(self.username_field)
                and self.is_element_visible(self.password_field)
                and self.is_element_visible(self.login_button)
            )
        except Exception as e:
            self.logger.error(f"Failed to check if login page is loaded: {e}")
            return False

    # =============================================================================
    # LOGIN METHODS
    # =============================================================================

    def login(self, username: str, password: str, remember_me: bool = False) -> None:
        """
        Perform login action

        Args:
            username: Username to login with
            password: Password to login with
            remember_me: Whether to check remember me checkbox
        """
        try:
            self.logger.step(f"Attempting to login with username: {username}")

            # Clear and fill username field
            self.send_keys(self.username_field, username, clear=True)
            self.logger.action(f"Entered username: {username}")

            # Clear and fill password field
            self.send_keys(self.password_field, password, clear=True)
            self.logger.action(f"Entered password: {'*' * len(password)}")

            # Handle remember me checkbox
            if remember_me:
                self.check_checkbox(self.remember_me_checkbox)
                self.logger.action("Checked remember me checkbox")

            # Click login button
            self.click_element(self.login_button)
            self.logger.action("Clicked login button")

            # Wait for page to process login
            self.wait(2)

        except Exception as e:
            self.logger.error(f"Login failed: {e}")
            self.take_screenshot(f"login_failed_{username}")
            raise

    def quick_login(self, username: str, password: str) -> None:
        """
        Quick login without additional checks

        Args:
            username: Username to login with
            password: Password to login with
        """
        self.send_keys(self.username_field, username)
        self.send_keys(self.password_field, password)
        self.click_element(self.login_button)
        self.logger.step(f"Quick login performed for user: {username}")

    def login_with_enter_key(self, username: str, password: str) -> None:
        """
        Login using Enter key instead of clicking button

        Args:
            username: Username to login with
            password: Password to login with
        """
        self.send_keys(self.username_field, username)
        self.send_keys(self.password_field, password)

        # Press Enter key on password field
        password_element = self.find_element(self.password_field)
        password_element.send_keys("\n")

        self.logger.step(f"Login performed using Enter key for user: {username}")

    # =============================================================================
    # VALIDATION METHODS
    # =============================================================================

    def is_login_successful(self) -> bool:
        """
        Check if login was successful

        Returns:
            bool: True if login was successful
        """
        try:
            # Check for success indicators
            success_indicators = [
                self.success_message,
                Locators.Common.USER_MENU,
                Locators.Common.LOGOUT_BUTTON,
            ]

            for indicator in success_indicators:
                if self.is_element_visible(indicator, timeout=5):
                    self.logger.verification(
                        "Login successful - success indicator found"
                    )
                    return True

            # Check if we're no longer on login page
            current_url = self.get_current_url()
            if "/login" not in current_url and "/dashboard" in current_url:
                self.logger.verification("Login successful - redirected to dashboard")
                return True

            return False

        except Exception as e:
            self.logger.error(f"Failed to check login success: {e}")
            return False

    def is_login_failed(self) -> bool:
        """
        Check if login failed

        Returns:
            bool: True if login failed
        """
        try:
            return self.is_element_visible(self.error_message, timeout=5)
        except Exception as e:
            self.logger.error(f"Failed to check login failure: {e}")
            return False

    def get_error_message(self) -> Optional[str]:
        """
        Get login error message

        Returns:
            str: Error message if present, None otherwise
        """
        try:
            if self.is_element_visible(self.error_message, timeout=2):
                error_text = self.get_text(self.error_message)
                self.logger.debug(f"Login error message: {error_text}")
                return error_text
            return None
        except Exception as e:
            self.logger.error(f"Failed to get error message: {e}")
            return None

    def get_success_message(self) -> Optional[str]:
        """
        Get login success message

        Returns:
            str: Success message if present, None otherwise
        """
        try:
            if self.is_element_visible(self.success_message, timeout=2):
                success_text = self.get_text(self.success_message)
                self.logger.debug(f"Login success message: {success_text}")
                return success_text
            return None
        except Exception as e:
            self.logger.error(f"Failed to get success message: {e}")
            return None

    # =============================================================================
    # FIELD VALIDATION METHODS
    # =============================================================================

    def is_username_field_visible(self) -> bool:
        """
        Check if username field is visible

        Returns:
            bool: True if username field is visible
        """
        return self.is_element_visible(self.username_field)

    def is_password_field_visible(self) -> bool:
        """
        Check if password field is visible

        Returns:
            bool: True if password field is visible
        """
        return self.is_element_visible(self.password_field)

    def is_login_button_visible(self) -> bool:
        """
        Check if login button is visible

        Returns:
            bool: True if login button is visible
        """
        return self.is_element_visible(self.login_button)

    def is_login_button_enabled(self) -> bool:
        """
        Check if login button is enabled

        Returns:
            bool: True if login button is enabled
        """
        try:
            login_element = self.find_element(self.login_button)
            return login_element.is_enabled()
        except Exception as e:
            self.logger.error(f"Failed to check if login button is enabled: {e}")
            return False

    def get_username_field_value(self) -> str:
        """
        Get username field value

        Returns:
            str: Username field value
        """
        return self.get_attribute(self.username_field, "value")

    def get_password_field_value(self) -> str:
        """
        Get password field value

        Returns:
            str: Password field value
        """
        return self.get_attribute(self.password_field, "value")

    def clear_username_field(self) -> None:
        """Clear username field"""
        self.send_keys(self.username_field, "", clear=True)
        self.logger.action("Cleared username field")

    def clear_password_field(self) -> None:
        """Clear password field"""
        self.send_keys(self.password_field, "", clear=True)
        self.logger.action("Cleared password field")

    def clear_all_fields(self) -> None:
        """Clear all form fields"""
        self.clear_username_field()
        self.clear_password_field()
        self.logger.action("Cleared all form fields")

    # =============================================================================
    # REMEMBER ME FUNCTIONALITY
    # =============================================================================

    def check_remember_me(self) -> None:
        """Check remember me checkbox"""
        self.check_checkbox(self.remember_me_checkbox)
        self.logger.action("Checked remember me checkbox")

    def uncheck_remember_me(self) -> None:
        """Uncheck remember me checkbox"""
        self.uncheck_checkbox(self.remember_me_checkbox)
        self.logger.action("Unchecked remember me checkbox")

    def is_remember_me_checked(self) -> bool:
        """
        Check if remember me checkbox is checked

        Returns:
            bool: True if remember me is checked
        """
        try:
            remember_element = self.find_element(self.remember_me_checkbox)
            return remember_element.is_selected()
        except Exception as e:
            self.logger.error(f"Failed to check remember me status: {e}")
            return False

    # =============================================================================
    # LINK METHODS
    # =============================================================================

    def click_forgot_password_link(self) -> None:
        """Click forgot password link"""
        self.click_element(self.forgot_password_link)
        self.logger.action("Clicked forgot password link")

    def click_register_link(self) -> None:
        """Click register link"""
        self.click_element(self.register_link)
        self.logger.action("Clicked register link")

    def is_forgot_password_link_visible(self) -> bool:
        """
        Check if forgot password link is visible

        Returns:
            bool: True if forgot password link is visible
        """
        return self.is_element_visible(self.forgot_password_link)

    def is_register_link_visible(self) -> bool:
        """
        Check if register link is visible

        Returns:
            bool: True if register link is visible
        """
        return self.is_element_visible(self.register_link)

    # =============================================================================
    # PAGE ELEMENT METHODS
    # =============================================================================

    def get_page_title(self) -> str:
        """
        Get login page title

        Returns:
            str: Page title
        """
        return self.get_text(self.title)

    def get_page_subtitle(self) -> str:
        """
        Get login page subtitle

        Returns:
            str: Page subtitle
        """
        return self.get_text(self.subtitle)

    def is_logo_visible(self) -> bool:
        """
        Check if logo is visible

        Returns:
            bool: True if logo is visible
        """
        return self.is_element_visible(self.logo)

    def get_logo_src(self) -> str:
        """
        Get logo source URL

        Returns:
            str: Logo source URL
        """
        return self.get_attribute(self.logo, "src")

    # =============================================================================
    # FORM VALIDATION METHODS
    # =============================================================================

    def is_form_valid(self) -> bool:
        """
        Check if login form is valid

        Returns:
            bool: True if form is valid
        """
        try:
            # Check if all required fields are present and visible
            required_fields = [
                self.username_field,
                self.password_field,
                self.login_button,
            ]

            for field in required_fields:
                if not self.is_element_visible(field):
                    self.logger.debug(
                        f"Form validation failed - field not visible: {field}"
                    )
                    return False

            # Check if login button is enabled
            if not self.is_login_button_enabled():
                self.logger.debug("Form validation failed - login button not enabled")
                return False

            self.logger.verification("Login form is valid")
            return True

        except Exception as e:
            self.logger.error(f"Form validation failed: {e}")
            return False

    def get_form_validation_errors(self) -> list:
        """
        Get form validation errors

        Returns:
            list: List of validation errors
        """
        errors = []

        try:
            # Check for field validation errors
            if not self.is_username_field_visible():
                errors.append("Username field is not visible")

            if not self.is_password_field_visible():
                errors.append("Password field is not visible")

            if not self.is_login_button_visible():
                errors.append("Login button is not visible")

            if not self.is_login_button_enabled():
                errors.append("Login button is not enabled")

            # Check for error messages
            if self.is_element_visible(self.error_message):
                error_text = self.get_text(self.error_message)
                errors.append(f"Form error: {error_text}")

        except Exception as e:
            self.logger.error(f"Failed to get form validation errors: {e}")
            errors.append(f"Validation error: {e}")

        return errors

    # =============================================================================
    # WAIT METHODS
    # =============================================================================

    def wait_for_login_form(self, timeout: int = 10) -> None:
        """
        Wait for login form to be visible

        Args:
            timeout: Timeout in seconds
        """
        self.wait_for_element_to_be_visible(self.login_form, timeout)
        self.logger.step("Login form is visible")

    def wait_for_login_success(self, timeout: int = 10) -> bool:
        """
        Wait for login success indicators

        Args:
            timeout: Timeout in seconds

        Returns:
            bool: True if login was successful
        """
        try:
            # Wait for success indicators
            success_indicators = [
                self.success_message,
                Locators.Common.USER_MENU,
                Locators.Common.LOGOUT_BUTTON,
            ]

            for indicator in success_indicators:
                if self.is_element_visible(indicator, timeout):
                    self.logger.verification("Login success detected")
                    return True

            # Check URL change
            self.wait_for_url_change(self.get_current_url(), timeout)
            current_url = self.get_current_url()
            if "/dashboard" in current_url or "/home" in current_url:
                self.logger.verification("Login success - URL changed to dashboard")
                return True

            return False

        except Exception as e:
            self.logger.error(f"Failed to wait for login success: {e}")
            return False

    def wait_for_login_error(self, timeout: int = 5) -> bool:
        """
        Wait for login error message

        Args:
            timeout: Timeout in seconds

        Returns:
            bool: True if error message appeared
        """
        try:
            return self.is_element_visible(self.error_message, timeout)
        except Exception as e:
            self.logger.error(f"Failed to wait for login error: {e}")
            return False




