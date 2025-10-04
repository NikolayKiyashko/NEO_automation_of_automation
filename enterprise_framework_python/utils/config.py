"""
Configuration management for the testing framework
Handles environment variables and default settings
"""

import os
from typing import Any, Union, Optional
from dotenv import load_dotenv


class Config:
    """
    Configuration manager for the testing framework
    Handles environment variables, default values, and configuration validation
    """

    def __init__(self, env_file: str = None):
        """
        Initialize configuration manager

        Args:
            env_file: Path to .env file (optional)
        """
        # Load environment variables
        if env_file:
            load_dotenv(env_file)
        else:
            load_dotenv()

        # Default configuration values
        self._defaults = {
            # Environment Settings
            "TEST_ENV": "staging",
            "DEBUG": "false",
            "LOG_LEVEL": "INFO",
            # Browser Configuration
            "BROWSER": "chrome",
            "HEADLESS": "true",
            "WINDOW_WIDTH": "1920",
            "WINDOW_HEIGHT": "1080",
            "IMPLICIT_WAIT": "10",
            "EXPLICIT_WAIT": "20",
            "PAGE_LOAD_TIMEOUT": "30",
            # URLs
            "BASE_URL": "https://example.com",
            "API_URL": "https://api.example.com",
            "ADMIN_URL": "https://admin.example.com",
            "MOBILE_URL": "https://m.example.com",
            # Database Configuration
            "DB_HOST": "localhost",
            "DB_PORT": "5432",
            "DB_NAME": "test_db",
            "DB_USER": "test_user",
            "DB_PASSWORD": "test_password",
            "DB_URL": "postgresql://test_user:test_password@localhost:5432/test_db",
            # Redis Configuration
            "REDIS_HOST": "localhost",
            "REDIS_PORT": "6379",
            "REDIS_DB": "0",
            "REDIS_PASSWORD": "",
            # API Configuration
            "API_TIMEOUT": "30",
            "API_RETRIES": "3",
            "API_RETRY_DELAY": "1",
            # Test Data
            "TEST_DATA_PATH": "test_data/",
            "SCREENSHOTS_PATH": "reports/screenshots/",
            "LOGS_PATH": "reports/logs/",
            "REPORTS_PATH": "reports/",
            # Parallel Execution
            "PARALLEL_WORKERS": "4",
            "MAX_FAILURES": "5",
            # Allure Configuration
            "ALLURE_RESULTS_DIR": "reports/allure-results",
            "ALLURE_REPORTS_DIR": "reports/allure-reports",
            "ALLURE_SERVER_URL": "http://localhost:5050",
            # Security Testing
            "SECURITY_SCAN_ENABLED": "true",
            "VULNERABILITY_SCAN_ENABLED": "true",
            # Load Testing
            "LOAD_TEST_USERS": "100",
            "LOAD_TEST_DURATION": "300",
            "LOAD_TEST_RAMP_UP": "60",
            # Email Configuration
            "EMAIL_HOST": "smtp.gmail.com",
            "EMAIL_PORT": "587",
            "EMAIL_USER": "test@example.com",
            "EMAIL_PASSWORD": "test_password",
            "EMAIL_USE_TLS": "true",
            # Slack Integration
            "SLACK_WEBHOOK_URL": "",
            "SLACK_CHANNEL": "#testing",
            # JIRA Integration
            "JIRA_URL": "https://example.atlassian.net",
            "JIRA_USERNAME": "test@example.com",
            "JIRA_API_TOKEN": "test_token",
            # TestRail Integration
            "TESTRAIL_URL": "https://example.testrail.io",
            "TESTRAIL_USERNAME": "test@example.com",
            "TESTRAIL_PASSWORD": "test_password",
            # Selenium Grid
            "SELENIUM_HUB_URL": "http://localhost:4444/wd/hub",
            "GRID_MAX_SESSIONS": "16",
            "GRID_BROWSER_TIMEOUT": "300",
            # Mobile Testing
            "APPIUM_SERVER_URL": "http://localhost:4723",
            "ANDROID_DEVICE_NAME": "emulator-5554",
            "IOS_DEVICE_NAME": "iPhone 14",
            # Performance Testing
            "PERFORMANCE_THRESHOLD_RESPONSE_TIME": "2000",
            "PERFORMANCE_THRESHOLD_LOAD_TIME": "5000",
            "PERFORMANCE_THRESHOLD_MEMORY_USAGE": "80",
            # Screenshots and Videos
            "SCREENSHOT_ON_FAILURE": "true",
            "VIDEO_RECORDING": "false",
            "SCREENSHOT_QUALITY": "90",
            # Logging
            "LOG_FORMAT": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            "LOG_FILE_MAX_SIZE": "10MB",
            "LOG_FILE_BACKUP_COUNT": "5",
            # Feature Flags
            "ENABLE_AI_ANALYSIS": "true",
            "ENABLE_AUTO_RETRY": "true",
            "ENABLE_SMART_WAITS": "true",
            "ENABLE_DYNAMIC_LOCATORS": "true",
        }

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value

        Args:
            key: Configuration key
            default: Default value if key not found

        Returns:
            Configuration value
        """
        # Get from environment variables first
        value = os.getenv(key)

        # If not found, use default
        if value is None:
            value = self._defaults.get(key, default)

        # Convert string values to appropriate types
        return self._convert_value(value)

    def get_string(self, key: str, default: str = "") -> str:
        """
        Get configuration value as string

        Args:
            key: Configuration key
            default: Default string value

        Returns:
            String configuration value
        """
        return str(self.get(key, default))

    def get_int(self, key: str, default: int = 0) -> int:
        """
        Get configuration value as integer

        Args:
            key: Configuration key
            default: Default integer value

        Returns:
            Integer configuration value
        """
        try:
            return int(self.get(key, default))
        except (ValueError, TypeError):
            return default

    def get_float(self, key: str, default: float = 0.0) -> float:
        """
        Get configuration value as float

        Args:
            key: Configuration key
            default: Default float value

        Returns:
            Float configuration value
        """
        try:
            return float(self.get(key, default))
        except (ValueError, TypeError):
            return default

    def get_bool(self, key: str, default: bool = False) -> bool:
        """
        Get configuration value as boolean

        Args:
            key: Configuration key
            default: Default boolean value

        Returns:
            Boolean configuration value
        """
        value = self.get(key, default)
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ("true", "1", "yes", "on", "enabled")
        return bool(value)

    def get_list(self, key: str, default: list = None, separator: str = ",") -> list:
        """
        Get configuration value as list

        Args:
            key: Configuration key
            default: Default list value
            separator: Separator for splitting string values

        Returns:
            List configuration value
        """
        if default is None:
            default = []

        value = self.get(key, default)
        if isinstance(value, list):
            return value
        if isinstance(value, str):
            return [item.strip() for item in value.split(separator) if item.strip()]
        return default

    def get_dict(self, key: str, default: dict = None) -> dict:
        """
        Get configuration value as dictionary

        Args:
            key: Configuration key
            default: Default dictionary value

        Returns:
            Dictionary configuration value
        """
        if default is None:
            default = {}

        value = self.get(key, default)
        if isinstance(value, dict):
            return value
        return default

    def set(self, key: str, value: Any) -> None:
        """
        Set configuration value

        Args:
            key: Configuration key
            value: Configuration value
        """
        os.environ[key] = str(value)

    def has(self, key: str) -> bool:
        """
        Check if configuration key exists

        Args:
            key: Configuration key

        Returns:
            True if key exists
        """
        return key in os.environ or key in self._defaults

    def get_all(self) -> dict:
        """
        Get all configuration values

        Returns:
            Dictionary of all configuration values
        """
        config = {}
        for key in self._defaults:
            config[key] = self.get(key)
        return config

    def get_browser_config(self) -> dict:
        """
        Get browser-specific configuration

        Returns:
            Dictionary of browser configuration
        """
        return {
            "browser": self.get_string("BROWSER"),
            "headless": self.get_bool("HEADLESS"),
            "window_width": self.get_int("WINDOW_WIDTH"),
            "window_height": self.get_int("WINDOW_HEIGHT"),
            "implicit_wait": self.get_int("IMPLICIT_WAIT"),
            "explicit_wait": self.get_int("EXPLICIT_WAIT"),
            "page_load_timeout": self.get_int("PAGE_LOAD_TIMEOUT"),
        }

    def get_database_config(self) -> dict:
        """
        Get database configuration

        Returns:
            Dictionary of database configuration
        """
        return {
            "host": self.get_string("DB_HOST"),
            "port": self.get_int("DB_PORT"),
            "name": self.get_string("DB_NAME"),
            "user": self.get_string("DB_USER"),
            "password": self.get_string("DB_PASSWORD"),
            "url": self.get_string("DB_URL"),
        }

    def get_redis_config(self) -> dict:
        """
        Get Redis configuration

        Returns:
            Dictionary of Redis configuration
        """
        return {
            "host": self.get_string("REDIS_HOST"),
            "port": self.get_int("REDIS_PORT"),
            "db": self.get_int("REDIS_DB"),
            "password": self.get_string("REDIS_PASSWORD"),
        }

    def get_api_config(self) -> dict:
        """
        Get API configuration

        Returns:
            Dictionary of API configuration
        """
        return {
            "base_url": self.get_string("API_URL"),
            "timeout": self.get_int("API_TIMEOUT"),
            "retries": self.get_int("API_RETRIES"),
            "retry_delay": self.get_int("API_RETRY_DELAY"),
        }

    def get_allure_config(self) -> dict:
        """
        Get Allure configuration

        Returns:
            Dictionary of Allure configuration
        """
        return {
            "results_dir": self.get_string("ALLURE_RESULTS_DIR"),
            "reports_dir": self.get_string("ALLURE_REPORTS_DIR"),
            "server_url": self.get_string("ALLURE_SERVER_URL"),
        }

    def get_parallel_config(self) -> dict:
        """
        Get parallel execution configuration

        Returns:
            Dictionary of parallel configuration
        """
        return {
            "workers": self.get_int("PARALLEL_WORKERS"),
            "max_failures": self.get_int("MAX_FAILURES"),
        }

    def get_security_config(self) -> dict:
        """
        Get security testing configuration

        Returns:
            Dictionary of security configuration
        """
        return {
            "scan_enabled": self.get_bool("SECURITY_SCAN_ENABLED"),
            "vulnerability_scan_enabled": self.get_bool("VULNERABILITY_SCAN_ENABLED"),
        }

    def get_load_test_config(self) -> dict:
        """
        Get load testing configuration

        Returns:
            Dictionary of load test configuration
        """
        return {
            "users": self.get_int("LOAD_TEST_USERS"),
            "duration": self.get_int("LOAD_TEST_DURATION"),
            "ramp_up": self.get_int("LOAD_TEST_RAMP_UP"),
        }

    def get_performance_config(self) -> dict:
        """
        Get performance testing configuration

        Returns:
            Dictionary of performance configuration
        """
        return {
            "response_time_threshold": self.get_int(
                "PERFORMANCE_THRESHOLD_RESPONSE_TIME"
            ),
            "load_time_threshold": self.get_int("PERFORMANCE_THRESHOLD_LOAD_TIME"),
            "memory_usage_threshold": self.get_int(
                "PERFORMANCE_THRESHOLD_MEMORY_USAGE"
            ),
        }

    def get_feature_flags(self) -> dict:
        """
        Get feature flags configuration

        Returns:
            Dictionary of feature flags
        """
        return {
            "ai_analysis": self.get_bool("ENABLE_AI_ANALYSIS"),
            "auto_retry": self.get_bool("ENABLE_AUTO_RETRY"),
            "smart_waits": self.get_bool("ENABLE_SMART_WAITS"),
            "dynamic_locators": self.get_bool("ENABLE_DYNAMIC_LOCATORS"),
        }

    def validate(self) -> list:
        """
        Validate configuration values

        Returns:
            List of validation errors
        """
        errors = []

        # Validate required settings
        required_settings = ["BASE_URL", "BROWSER", "IMPLICIT_WAIT", "EXPLICIT_WAIT"]

        for setting in required_settings:
            if not self.has(setting) or not self.get(setting):
                errors.append(f"Required setting '{setting}' is missing or empty")

        # Validate numeric settings
        numeric_settings = [
            "WINDOW_WIDTH",
            "WINDOW_HEIGHT",
            "IMPLICIT_WAIT",
            "EXPLICIT_WAIT",
            "PAGE_LOAD_TIMEOUT",
            "PARALLEL_WORKERS",
            "MAX_FAILURES",
        ]

        for setting in numeric_settings:
            try:
                value = self.get_int(setting)
                if value <= 0:
                    errors.append(f"Setting '{setting}' must be positive, got: {value}")
            except (ValueError, TypeError):
                errors.append(f"Setting '{setting}' must be a valid integer")

        # Validate boolean settings
        boolean_settings = [
            "HEADLESS",
            "DEBUG",
            "SCREENSHOT_ON_FAILURE",
            "VIDEO_RECORDING",
        ]

        for setting in boolean_settings:
            try:
                self.get_bool(setting)
            except (ValueError, TypeError):
                errors.append(f"Setting '{setting}' must be a valid boolean")

        # Validate URL settings
        url_settings = ["BASE_URL", "API_URL"]

        for setting in url_settings:
            value = self.get_string(setting)
            if value and not value.startswith(("http://", "https://")):
                errors.append(f"Setting '{setting}' must be a valid URL, got: {value}")

        return errors

    def _convert_value(self, value: Any) -> Any:
        """
        Convert string value to appropriate type

        Args:
            value: Value to convert

        Returns:
            Converted value
        """
        if value is None:
            return None

        if isinstance(value, str):
            # Convert boolean strings
            if value.lower() in ("true", "false"):
                return value.lower() == "true"

            # Convert numeric strings
            if value.isdigit():
                return int(value)

            try:
                if "." in value:
                    return float(value)
            except ValueError:
                pass

            # Convert list strings
            if "," in value:
                return [item.strip() for item in value.split(",") if item.strip()]

        return value

    def __getitem__(self, key: str) -> Any:
        """Allow dictionary-style access"""
        return self.get(key)

    def __setitem__(self, key: str, value: Any) -> None:
        """Allow dictionary-style assignment"""
        self.set(key, value)

    def __contains__(self, key: str) -> bool:
        """Allow 'in' operator"""
        return self.has(key)

    def __repr__(self) -> str:
        """String representation"""
        return f"Config({len(self.get_all())} settings)"




