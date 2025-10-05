"""
Environment Configuration for Ultimate Test Framework
Manages different environment configurations (dev, staging, prod)
"""

from typing import Dict, Any, Optional
from dataclasses import dataclass
import os


@dataclass
class EnvironmentConfig:
    """Configuration for specific environment"""

    name: str
    base_url: str
    api_url: str
    database_config: Dict[str, Any]
    browser_config: Dict[str, Any]
    api_config: Dict[str, Any]
    logging_config: Dict[str, Any]
    performance_config: Dict[str, Any]
    security_config: Dict[str, Any]


class EnvironmentManager:
    """
    Manages different environment configurations
    Provides environment-specific settings and overrides
    """

    def __init__(self):
        self.environments = self._initialize_environments()
        self.current_environment = os.getenv("TEST_ENVIRONMENT", "dev")

    def _initialize_environments(self) -> Dict[str, EnvironmentConfig]:
        """Initialize all environment configurations"""

        return {
            "dev": EnvironmentConfig(
                name="development",
                base_url="https://dev.example.com",
                api_url="https://dev-api.example.com",
                database_config={
                    "host": "localhost",
                    "port": 5432,
                    "database": "dev_db",
                    "user": "dev_user",
                    "password": "dev_password",
                    "pool_size": 5,
                },
                browser_config={
                    "headless": False,
                    "window_size": "1920,1080",
                    "enable_screenshots": True,
                    "slow_mode": True,
                },
                api_config={
                    "timeout": 30,
                    "retry_count": 3,
                    "base_headers": {
                        "Content-Type": "application/json",
                        "Accept": "application/json",
                    },
                },
                logging_config={
                    "level": "DEBUG",
                    "enable_console": True,
                    "enable_file": True,
                    "enable_allure": True,
                },
                performance_config={
                    "enable_monitoring": True,
                    "monitor_interval": 1,
                    "threshold_warnings": True,
                },
                security_config={
                    "enable_scan": True,
                    "scan_timeout": 30,
                    "detailed_reporting": True,
                },
            ),
            "staging": EnvironmentConfig(
                name="staging",
                base_url="https://staging.example.com",
                api_url="https://staging-api.example.com",
                database_config={
                    "host": "staging-db.example.com",
                    "port": 5432,
                    "database": "staging_db",
                    "user": "staging_user",
                    "password": "staging_password",
                    "pool_size": 10,
                },
                browser_config={
                    "headless": True,
                    "window_size": "1920,1080",
                    "enable_screenshots": True,
                    "slow_mode": False,
                },
                api_config={
                    "timeout": 60,
                    "retry_count": 5,
                    "base_headers": {
                        "Content-Type": "application/json",
                        "Accept": "application/json",
                        "X-Environment": "staging",
                    },
                },
                logging_config={
                    "level": "INFO",
                    "enable_console": False,
                    "enable_file": True,
                    "enable_allure": True,
                },
                performance_config={
                    "enable_monitoring": True,
                    "monitor_interval": 2,
                    "threshold_warnings": True,
                },
                security_config={
                    "enable_scan": True,
                    "scan_timeout": 60,
                    "detailed_reporting": True,
                },
            ),
            "prod": EnvironmentConfig(
                name="production",
                base_url="https://example.com",
                api_url="https://api.example.com",
                database_config={
                    "host": "prod-db.example.com",
                    "port": 5432,
                    "database": "prod_db",
                    "user": "prod_user",
                    "password": "prod_password",
                    "pool_size": 20,
                },
                browser_config={
                    "headless": True,
                    "window_size": "1920,1080",
                    "enable_screenshots": False,
                    "slow_mode": False,
                },
                api_config={
                    "timeout": 120,
                    "retry_count": 10,
                    "base_headers": {
                        "Content-Type": "application/json",
                        "Accept": "application/json",
                        "X-Environment": "production",
                    },
                },
                logging_config={
                    "level": "WARNING",
                    "enable_console": False,
                    "enable_file": True,
                    "enable_allure": False,
                },
                performance_config={
                    "enable_monitoring": True,
                    "monitor_interval": 5,
                    "threshold_warnings": False,
                },
                security_config={
                    "enable_scan": False,
                    "scan_timeout": 120,
                    "detailed_reporting": False,
                },
            ),
            "local": EnvironmentConfig(
                name="local",
                base_url="http://localhost:3000",
                api_url="http://localhost:8000",
                database_config={
                    "host": "localhost",
                    "port": 5432,
                    "database": "local_db",
                    "user": "local_user",
                    "password": "local_password",
                    "pool_size": 3,
                },
                browser_config={
                    "headless": False,
                    "window_size": "1366,768",
                    "enable_screenshots": True,
                    "slow_mode": True,
                },
                api_config={
                    "timeout": 15,
                    "retry_count": 2,
                    "base_headers": {
                        "Content-Type": "application/json",
                        "Accept": "application/json",
                    },
                },
                logging_config={
                    "level": "DEBUG",
                    "enable_console": True,
                    "enable_file": True,
                    "enable_allure": True,
                },
                performance_config={
                    "enable_monitoring": True,
                    "monitor_interval": 1,
                    "threshold_warnings": True,
                },
                security_config={
                    "enable_scan": True,
                    "scan_timeout": 15,
                    "detailed_reporting": True,
                },
            ),
        }

    def get_environment(
        self, environment_name: Optional[str] = None
    ) -> EnvironmentConfig:
        """
        Get configuration for specific environment

        Args:
            environment_name: Environment name (defaults to current environment)

        Returns:
            EnvironmentConfig: Environment configuration
        """
        env_name = environment_name or self.current_environment

        if env_name not in self.environments:
            raise ValueError(
                f"Unknown environment: {env_name}. Available: {list(self.environments.keys())}"
            )

        return self.environments[env_name]

    def get_current_environment(self) -> EnvironmentConfig:
        """
        Get current environment configuration

        Returns:
            EnvironmentConfig: Current environment configuration
        """
        return self.get_environment()

    def set_environment(self, environment_name: str) -> None:
        """
        Set current environment

        Args:
            environment_name: Environment name to set
        """
        if environment_name not in self.environments:
            raise ValueError(
                f"Unknown environment: {environment_name}. Available: {list(self.environments.keys())}"
            )

        self.current_environment = environment_name
        os.environ["TEST_ENVIRONMENT"] = environment_name

    def get_base_url(self, environment_name: Optional[str] = None) -> str:
        """
        Get base URL for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            str: Base URL
        """
        return self.get_environment(environment_name).base_url

    def get_api_url(self, environment_name: Optional[str] = None) -> str:
        """
        Get API URL for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            str: API URL
        """
        return self.get_environment(environment_name).api_url

    def get_database_config(
        self, environment_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get database configuration for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            Dict: Database configuration
        """
        return self.get_environment(environment_name).database_config

    def get_browser_config(
        self, environment_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get browser configuration for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            Dict: Browser configuration
        """
        return self.get_environment(environment_name).browser_config

    def get_api_config(self, environment_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Get API configuration for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            Dict: API configuration
        """
        return self.get_environment(environment_name).api_config

    def get_logging_config(
        self, environment_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get logging configuration for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            Dict: Logging configuration
        """
        return self.get_environment(environment_name).logging_config

    def get_performance_config(
        self, environment_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get performance configuration for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            Dict: Performance configuration
        """
        return self.get_environment(environment_name).performance_config

    def get_security_config(
        self, environment_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get security configuration for environment

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            Dict: Security configuration
        """
        return self.get_environment(environment_name).security_config

    def is_development(self, environment_name: Optional[str] = None) -> bool:
        """
        Check if environment is development

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            bool: True if development environment
        """
        env_name = environment_name or self.current_environment
        return env_name.lower() in ["dev", "development", "local"]

    def is_production(self, environment_name: Optional[str] = None) -> bool:
        """
        Check if environment is production

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            bool: True if production environment
        """
        env_name = environment_name or self.current_environment
        return env_name.lower() in ["prod", "production"]

    def is_staging(self, environment_name: Optional[str] = None) -> bool:
        """
        Check if environment is staging

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            bool: True if staging environment
        """
        env_name = environment_name or self.current_environment
        return env_name.lower() in ["staging", "stage"]

    def get_available_environments(self) -> list:
        """
        Get list of available environments

        Returns:
            list: Available environment names
        """
        return list(self.environments.keys())

    def add_custom_environment(self, name: str, config: EnvironmentConfig) -> None:
        """
        Add custom environment configuration

        Args:
            name: Environment name
            config: Environment configuration
        """
        self.environments[name] = config

    def get_environment_summary(
        self, environment_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get environment summary information

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            Dict: Environment summary
        """
        env_config = self.get_environment(environment_name)

        return {
            "name": env_config.name,
            "base_url": env_config.base_url,
            "api_url": env_config.api_url,
            "database_host": env_config.database_config["host"],
            "browser_headless": env_config.browser_config["headless"],
            "logging_level": env_config.logging_config["level"],
            "performance_monitoring": env_config.performance_config[
                "enable_monitoring"
            ],
            "security_scanning": env_config.security_config["enable_scan"],
        }

    def validate_environment(self, environment_name: Optional[str] = None) -> list:
        """
        Validate environment configuration

        Args:
            environment_name: Environment name (defaults to current)

        Returns:
            list: List of validation errors (empty if valid)
        """
        errors = []
        env_config = self.get_environment(environment_name)

        # Validate URLs
        if not env_config.base_url.startswith(("http://", "https://")):
            errors.append(f"Invalid base URL: {env_config.base_url}")

        if not env_config.api_url.startswith(("http://", "https://")):
            errors.append(f"Invalid API URL: {env_config.api_url}")

        # Validate database configuration
        db_config = env_config.database_config
        if not db_config["host"]:
            errors.append("Database host is required")

        if not isinstance(db_config["port"], int) or db_config["port"] < 1:
            errors.append("Database port must be a positive integer")

        if not db_config["database"]:
            errors.append("Database name is required")

        # Validate browser configuration
        browser_config = env_config.browser_config
        if not isinstance(browser_config["headless"], bool):
            errors.append("Browser headless must be boolean")

        # Validate API configuration
        api_config = env_config.api_config
        if not isinstance(api_config["timeout"], int) or api_config["timeout"] < 1:
            errors.append("API timeout must be a positive integer")

        if (
            not isinstance(api_config["retry_count"], int)
            or api_config["retry_count"] < 0
        ):
            errors.append("API retry count must be a non-negative integer")

        return errors


# Global environment manager instance
environment_manager = EnvironmentManager()


def get_environment_manager() -> EnvironmentManager:
    """
    Get global environment manager instance

    Returns:
        EnvironmentManager: Global environment manager instance
    """
    return environment_manager


def get_current_environment() -> EnvironmentConfig:
    """
    Get current environment configuration

    Returns:
        EnvironmentConfig: Current environment configuration
    """
    return environment_manager.get_current_environment()


def set_environment(environment_name: str) -> None:
    """
    Set current environment

    Args:
        environment_name: Environment name to set
    """
    environment_manager.set_environment(environment_name)
