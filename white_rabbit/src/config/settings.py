"""
Settings and Configuration for Ultimate Test Framework
Centralized configuration management with environment support
"""

import os
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from pathlib import Path
import yaml
import json


@dataclass
class BrowserConfig:
    """Browser configuration settings"""

    name: str = "chrome"
    headless: bool = False
    window_size: str = "1920,1080"
    user_agent: Optional[str] = None
    proxy: Optional[str] = None
    download_dir: Optional[str] = None
    stealth_mode: bool = False
    mobile_emulation: Optional[Dict[str, Any]] = None
    extensions: List[str] = field(default_factory=list)


@dataclass
class TimeoutConfig:
    """Timeout configuration settings"""

    implicit_wait: int = 10
    explicit_wait: int = 20
    page_load_timeout: int = 30
    script_timeout: int = 30
    element_wait: int = 10
    ajax_wait: int = 5


@dataclass
class DatabaseConfig:
    """Database configuration settings"""

    host: str = "localhost"
    port: int = 5432
    name: str = "test_db"
    user: str = "test_user"
    password: str = "test_pass"
    driver: str = "postgresql"
    pool_size: int = 10
    timeout: int = 30


@dataclass
class APIConfig:
    """API configuration settings"""

    base_url: str = "https://api.example.com"
    timeout: int = 30
    retry_count: int = 3
    retry_delay: int = 1
    headers: Dict[str, str] = field(default_factory=dict)
    auth_type: Optional[str] = None
    auth_token: Optional[str] = None


@dataclass
class AllureConfig:
    """Allure reporting configuration"""

    results_dir: str = "reports/allure"
    server_url: str = "http://localhost:5050"
    enable_history: bool = True
    enable_attachments: bool = True
    max_attachment_size: int = 10 * 1024 * 1024  # 10MB


@dataclass
class LoggingConfig:
    """Logging configuration settings"""

    level: str = "INFO"
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    file_path: str = "reports/logs/test.log"
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    backup_count: int = 5
    enable_console: bool = True
    enable_file: bool = True


@dataclass
class PerformanceConfig:
    """Performance testing configuration"""

    enable_monitoring: bool = True
    monitor_interval: int = 1  # seconds
    max_cpu_threshold: float = 80.0
    max_memory_threshold: float = 80.0
    enable_network_monitoring: bool = True
    enable_database_monitoring: bool = True


@dataclass
class SecurityConfig:
    """Security testing configuration"""

    enable_owasp_scan: bool = True
    enable_sql_injection_test: bool = True
    enable_xss_test: bool = True
    enable_authentication_test: bool = True
    scan_timeout: int = 60
    max_requests_per_second: int = 10


class Settings:
    """
    Main settings class for Ultimate Test Framework
    Provides centralized configuration management
    """

    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize settings

        Args:
            config_file: Path to configuration file (YAML or JSON)
        """
        self.config_file = config_file
        self.environment = os.getenv("TEST_ENVIRONMENT", "dev")

        # Initialize configuration objects
        self.browser = BrowserConfig()
        self.timeouts = TimeoutConfig()
        self.database = DatabaseConfig()
        self.api = APIConfig()
        self.allure = AllureConfig()
        self.logging = LoggingConfig()
        self.performance = PerformanceConfig()
        self.security = SecurityConfig()

        # Load configuration
        self._load_configuration()
        self._load_environment_variables()

    def _load_configuration(self) -> None:
        """Load configuration from file"""
        if not self.config_file or not os.path.exists(self.config_file):
            return

        try:
            with open(self.config_file, "r", encoding="utf-8") as file:
                if self.config_file.endswith(".yaml") or self.config_file.endswith(
                    ".yml"
                ):
                    config_data = yaml.safe_load(file)
                elif self.config_file.endswith(".json"):
                    config_data = json.load(file)
                else:
                    raise ValueError("Unsupported configuration file format")

            self._apply_config_data(config_data)

        except Exception as e:
            print(f"Warning: Failed to load configuration file {self.config_file}: {e}")

    def _apply_config_data(self, config_data: Dict[str, Any]) -> None:
        """Apply configuration data to settings objects"""

        # Apply browser config
        if "browser" in config_data:
            browser_config = config_data["browser"]
            self.browser = BrowserConfig(**browser_config)

        # Apply timeout config
        if "timeouts" in config_data:
            timeout_config = config_data["timeouts"]
            self.timeouts = TimeoutConfig(**timeout_config)

        # Apply database config
        if "database" in config_data:
            db_config = config_data["database"]
            self.database = DatabaseConfig(**db_config)

        # Apply API config
        if "api" in config_data:
            api_config = config_data["api"]
            self.api = APIConfig(**api_config)

        # Apply Allure config
        if "allure" in config_data:
            allure_config = config_data["allure"]
            self.allure = AllureConfig(**allure_config)

        # Apply logging config
        if "logging" in config_data:
            logging_config = config_data["logging"]
            self.logging = LoggingConfig(**logging_config)

        # Apply performance config
        if "performance" in config_data:
            perf_config = config_data["performance"]
            self.performance = PerformanceConfig(**perf_config)

        # Apply security config
        if "security" in config_data:
            security_config = config_data["security"]
            self.security = SecurityConfig(**security_config)

    def _load_environment_variables(self) -> None:
        """Load configuration from environment variables"""

        # Browser settings
        self.browser.name = os.getenv("BROWSER", self.browser.name)
        self.browser.headless = os.getenv("HEADLESS", "false").lower() == "true"
        self.browser.window_size = os.getenv("WINDOW_SIZE", self.browser.window_size)
        self.browser.user_agent = os.getenv("USER_AGENT", self.browser.user_agent)
        self.browser.proxy = os.getenv("PROXY", self.browser.proxy)
        self.browser.stealth_mode = os.getenv("STEALTH_MODE", "false").lower() == "true"

        # Timeout settings
        self.timeouts.implicit_wait = int(
            os.getenv("IMPLICIT_WAIT", str(self.timeouts.implicit_wait))
        )
        self.timeouts.explicit_wait = int(
            os.getenv("EXPLICIT_WAIT", str(self.timeouts.explicit_wait))
        )
        self.timeouts.page_load_timeout = int(
            os.getenv("PAGE_LOAD_TIMEOUT", str(self.timeouts.page_load_timeout))
        )

        # Database settings
        self.database.host = os.getenv("DB_HOST", self.database.host)
        self.database.port = int(os.getenv("DB_PORT", str(self.database.port)))
        self.database.name = os.getenv("DB_NAME", self.database.name)
        self.database.user = os.getenv("DB_USER", self.database.user)
        self.database.password = os.getenv("DB_PASSWORD", self.database.password)

        # API settings
        self.api.base_url = os.getenv("API_BASE_URL", self.api.base_url)
        self.api.timeout = int(os.getenv("API_TIMEOUT", str(self.api.timeout)))
        self.api.retry_count = int(
            os.getenv("API_RETRY_COUNT", str(self.api.retry_count))
        )

        # Allure settings
        self.allure.results_dir = os.getenv(
            "ALLURE_RESULTS_DIR", self.allure.results_dir
        )
        self.allure.server_url = os.getenv("ALLURE_SERVER_URL", self.allure.server_url)

        # Logging settings
        self.logging.level = os.getenv("LOG_LEVEL", self.logging.level)
        self.logging.file_path = os.getenv("LOG_FILE", self.logging.file_path)

        # Performance settings
        self.performance.enable_monitoring = (
            os.getenv("ENABLE_PERFORMANCE_MONITORING", "true").lower() == "true"
        )

        # Security settings
        self.security.enable_owasp_scan = (
            os.getenv("ENABLE_OWASP_SCAN", "true").lower() == "true"
        )

    def get_browser_capabilities(self) -> Dict[str, Any]:
        """
        Get browser capabilities for Selenium Grid

        Returns:
            Dict: Browser capabilities
        """
        capabilities = {
            "browserName": self.browser.name,
            "version": "latest",
            "platform": "ANY",
            "javascriptEnabled": True,
            "acceptSslCerts": True,
            "acceptInsecureCerts": True,
        }

        if self.browser.name.lower() == "chrome":
            capabilities["goog:chromeOptions"] = {
                "args": ["--no-sandbox", "--disable-dev-shm-usage"]
            }
        elif self.browser.name.lower() == "firefox":
            capabilities["moz:firefoxOptions"] = {"args": ["--no-sandbox"]}

        return capabilities

    def get_database_url(self) -> str:
        """
        Get database connection URL

        Returns:
            str: Database URL
        """
        return f"{self.database.driver}://{self.database.user}:{self.database.password}@{self.database.host}:{self.database.port}/{self.database.name}"

    def get_grid_url(self) -> Optional[str]:
        """
        Get Selenium Grid URL

        Returns:
            Optional[str]: Grid URL if configured
        """
        return os.getenv("GRID_URL")

    def get_test_data_dir(self) -> str:
        """
        Get test data directory path

        Returns:
            str: Test data directory path
        """
        return os.getenv("TEST_DATA_DIR", "test_data")

    def get_screenshots_dir(self) -> str:
        """
        Get screenshots directory path

        Returns:
            str: Screenshots directory path
        """
        return os.getenv("SCREENSHOTS_DIR", "reports/screenshots")

    def get_reports_dir(self) -> str:
        """
        Get reports directory path

        Returns:
            str: Reports directory path
        """
        return os.getenv("REPORTS_DIR", "reports")

    def is_development(self) -> bool:
        """
        Check if running in development environment

        Returns:
            bool: True if development environment
        """
        return self.environment.lower() in ["dev", "development"]

    def is_production(self) -> bool:
        """
        Check if running in production environment

        Returns:
            bool: True if production environment
        """
        return self.environment.lower() in ["prod", "production"]

    def is_staging(self) -> bool:
        """
        Check if running in staging environment

        Returns:
            bool: True if staging environment
        """
        return self.environment.lower() in ["staging", "stage"]

    def get_environment_config(self) -> Dict[str, Any]:
        """
        Get environment-specific configuration

        Returns:
            Dict: Environment configuration
        """
        base_config = {
            "browser": self.browser.__dict__,
            "timeouts": self.timeouts.__dict__,
            "database": self.database.__dict__,
            "api": self.api.__dict__,
            "allure": self.allure.__dict__,
            "logging": self.logging.__dict__,
            "performance": self.performance.__dict__,
            "security": self.security.__dict__,
        }

        # Environment-specific overrides
        if self.is_production():
            # Production settings
            base_config["browser"]["headless"] = True
            base_config["logging"]["level"] = "WARNING"
            base_config["performance"]["enable_monitoring"] = True

        elif self.is_development():
            # Development settings
            base_config["browser"]["headless"] = False
            base_config["logging"]["level"] = "DEBUG"
            base_config["logging"]["enable_console"] = True

        elif self.is_staging():
            # Staging settings
            base_config["browser"]["headless"] = True
            base_config["logging"]["level"] = "INFO"
            base_config["performance"]["enable_monitoring"] = True

        return base_config

    def save_configuration(self, file_path: str, format: str = "yaml") -> None:
        """
        Save current configuration to file

        Args:
            file_path: Path to save configuration
            format: File format ("yaml" or "json")
        """
        config_data = self.get_environment_config()

        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        try:
            with open(file_path, "w", encoding="utf-8") as file:
                if format.lower() == "yaml":
                    yaml.dump(config_data, file, default_flow_style=False, indent=2)
                elif format.lower() == "json":
                    json.dump(config_data, file, indent=2, ensure_ascii=False)
                else:
                    raise ValueError("Unsupported format. Use 'yaml' or 'json'")

            print(f"Configuration saved to {file_path}")

        except Exception as e:
            print(f"Failed to save configuration: {e}")

    def validate_configuration(self) -> List[str]:
        """
        Validate current configuration

        Returns:
            List[str]: List of validation errors (empty if valid)
        """
        errors = []

        # Validate browser settings
        if self.browser.name not in ["chrome", "firefox", "edge", "safari"]:
            errors.append(f"Unsupported browser: {self.browser.name}")

        # Validate timeout settings
        if self.timeouts.implicit_wait < 0:
            errors.append("Implicit wait cannot be negative")

        if self.timeouts.explicit_wait < 0:
            errors.append("Explicit wait cannot be negative")

        # Validate database settings
        if not self.database.host:
            errors.append("Database host is required")

        if self.database.port < 1 or self.database.port > 65535:
            errors.append("Database port must be between 1 and 65535")

        # Validate API settings
        if not self.api.base_url:
            errors.append("API base URL is required")

        # Validate file paths
        if self.logging.file_path and not os.path.exists(
            os.path.dirname(self.logging.file_path)
        ):
            try:
                os.makedirs(os.path.dirname(self.logging.file_path), exist_ok=True)
            except Exception:
                errors.append(
                    f"Cannot create logging directory: {os.path.dirname(self.logging.file_path)}"
                )

        return errors


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """
    Get global settings instance

    Returns:
        Settings: Global settings instance
    """
    return settings


def reload_settings(config_file: Optional[str] = None) -> Settings:
    """
    Reload settings from configuration file

    Args:
        config_file: Path to configuration file

    Returns:
        Settings: Reloaded settings instance
    """
    global settings
    settings = Settings(config_file)
    return settings

# Website-specific configuration
WEBSITE_URL = "https://nkiyashko.ru"
WEBSITE_DOMAIN = "nkiyashko.ru"
WEBSITE_NAME = "nkiyashko_ru"
WEBSITE_TITLE = "ÐÐ¸ÑÑÐºÐ¾ ÐÐ¸ÐºÐ¾Ð»Ð°Ð¹ - Senior QA Engineer"
