"""
Driver Factory for Ultimate Test Framework
Provides WebDriver instances with various configurations
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.safari.options import Options as SafariOptions
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import os
import logging
from typing import Dict, Any, Optional
import undetected_chromedriver as uc


class DriverFactory:
    """
    Factory class for creating WebDriver instances
    Supports Chrome, Firefox, Edge, Safari with various configurations
    """

    def __init__(self):
        self.logger = logging.getLogger(__name__)

    @staticmethod
    def create_driver(
        browser: str = "chrome",
        headless: bool = False,
        grid_url: Optional[str] = None,
        window_size: str = "1920,1080",
        user_agent: Optional[str] = None,
        proxy: Optional[str] = None,
        download_dir: Optional[str] = None,
        stealth_mode: bool = False,
        mobile_emulation: Optional[Dict[str, str]] = None,
        extensions: Optional[List[str]] = None,
    ) -> WebDriver:
        """
        Create WebDriver instance with specified configuration

        Args:
            browser: Browser type ('chrome', 'firefox', 'edge', 'safari')
            headless: Run in headless mode
            grid_url: Selenium Grid URL for remote execution
            window_size: Browser window size (width,height)
            user_agent: Custom user agent string
            proxy: Proxy server URL
            download_dir: Directory for downloads
            stealth_mode: Use undetected-chromedriver
            mobile_emulation: Mobile device emulation settings
            extensions: List of extension paths to load

        Returns:
            WebDriver: Configured WebDriver instance
        """

        if grid_url:
            return DriverFactory._create_remote_driver(browser, grid_url)

        browser = browser.lower()

        if browser == "chrome":
            return DriverFactory._create_chrome_driver(
                headless,
                window_size,
                user_agent,
                proxy,
                download_dir,
                stealth_mode,
                mobile_emulation,
                extensions,
            )
        elif browser == "firefox":
            return DriverFactory._create_firefox_driver(
                headless, window_size, user_agent, proxy, download_dir, mobile_emulation
            )
        elif browser == "edge":
            return DriverFactory._create_edge_driver(
                headless, window_size, user_agent, proxy, download_dir, mobile_emulation
            )
        elif browser == "safari":
            return DriverFactory._create_safari_driver(headless)
        else:
            raise ValueError(f"Unsupported browser: {browser}")

    @staticmethod
    def _create_chrome_driver(
        headless: bool,
        window_size: str,
        user_agent: Optional[str],
        proxy: Optional[str],
        download_dir: Optional[str],
        stealth_mode: bool,
        mobile_emulation: Optional[Dict[str, str]],
        extensions: Optional[List[str]],
    ) -> WebDriver:
        """Create Chrome WebDriver instance"""

        if stealth_mode:
            return DriverFactory._create_stealth_chrome_driver(headless, window_size)

        options = ChromeOptions()

        # Basic options
        if headless:
            options.add_argument("--headless")

        options.add_argument(f"--window-size={window_size}")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-plugins")
        options.add_argument("--disable-images")
        options.add_argument("--disable-javascript")
        options.add_argument("--disable-web-security")
        options.add_argument("--disable-features=VizDisplayCompositor")
        options.add_argument("--disable-blink-features=AutomationControlled")

        # Performance optimizations
        options.add_argument("--disable-background-timer-throttling")
        options.add_argument("--disable-renderer-backgrounding")
        options.add_argument("--disable-backgrounding-occluded-windows")
        options.add_argument("--disable-client-side-phishing-detection")
        options.add_argument("--disable-sync")
        options.add_argument("--disable-default-apps")
        options.add_argument("--disable-background-networking")

        # User agent
        if user_agent:
            options.add_argument(f"--user-agent={user_agent}")

        # Proxy
        if proxy:
            options.add_argument(f"--proxy-server={proxy}")

        # Download directory
        if download_dir:
            prefs = {
                "download.default_directory": download_dir,
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
                "safebrowsing.enabled": True,
            }
            options.add_experimental_option("prefs", prefs)

        # Mobile emulation
        if mobile_emulation:
            options.add_experimental_option("mobileEmulation", mobile_emulation)

        # Extensions
        if extensions:
            for extension in extensions:
                options.add_extension(extension)

        # Exclude automation indicators
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        try:
            driver = webdriver.Chrome(
                service=webdriver.chrome.service.Service(
                    ChromeDriverManager().install()
                ),
                options=options,
            )

            # Execute script to remove webdriver property
            driver.execute_script(
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
            )

            return driver

        except Exception as e:
            raise Exception(f"Failed to create Chrome driver: {e}")

    @staticmethod
    def _create_stealth_chrome_driver(headless: bool, window_size: str) -> WebDriver:
        """Create stealth Chrome driver using undetected-chromedriver"""

        options = uc.ChromeOptions()

        if headless:
            options.add_argument("--headless")

        options.add_argument(f"--window-size={window_size}")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        try:
            driver = uc.Chrome(options=options)
            return driver

        except Exception as e:
            raise Exception(f"Failed to create stealth Chrome driver: {e}")

    @staticmethod
    def _create_firefox_driver(
        headless: bool,
        window_size: str,
        user_agent: Optional[str],
        proxy: Optional[str],
        download_dir: Optional[str],
        mobile_emulation: Optional[Dict[str, str]],
    ) -> WebDriver:
        """Create Firefox WebDriver instance"""

        options = FirefoxOptions()

        if headless:
            options.add_argument("--headless")

        # Profile settings
        profile = webdriver.FirefoxProfile()

        # User agent
        if user_agent:
            profile.set_preference("general.useragent.override", user_agent)

        # Proxy
        if proxy:
            profile.set_preference("network.proxy.type", 1)
            profile.set_preference("network.proxy.http", proxy.split(":")[0])
            profile.set_preference("network.proxy.http_port", int(proxy.split(":")[1]))

        # Download directory
        if download_dir:
            profile.set_preference("browser.download.folderList", 2)
            profile.set_preference("browser.download.dir", download_dir)
            profile.set_preference("browser.download.useDownloadDir", True)
            profile.set_preference(
                "browser.helperApps.neverAsk.saveToDisk",
                "application/pdf,application/octet-stream",
            )

        # Disable images for faster loading
        profile.set_preference("permissions.default.image", 2)

        # Disable notifications
        profile.set_preference("dom.webnotifications.enabled", False)

        try:
            driver = webdriver.Firefox(
                service=webdriver.firefox.service.Service(
                    GeckoDriverManager().install()
                ),
                options=options,
                firefox_profile=profile,
            )

            # Set window size
            width, height = window_size.split(",")
            driver.set_window_size(int(width), int(height))

            return driver

        except Exception as e:
            raise Exception(f"Failed to create Firefox driver: {e}")

    @staticmethod
    def _create_edge_driver(
        headless: bool,
        window_size: str,
        user_agent: Optional[str],
        proxy: Optional[str],
        download_dir: Optional[str],
        mobile_emulation: Optional[Dict[str, str]],
    ) -> WebDriver:
        """Create Edge WebDriver instance"""

        options = EdgeOptions()

        if headless:
            options.add_argument("--headless")

        options.add_argument(f"--window-size={window_size}")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")

        # User agent
        if user_agent:
            options.add_argument(f"--user-agent={user_agent}")

        # Proxy
        if proxy:
            options.add_argument(f"--proxy-server={proxy}")

        # Download directory
        if download_dir:
            prefs = {
                "download.default_directory": download_dir,
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
            }
            options.add_experimental_option("prefs", prefs)

        # Mobile emulation
        if mobile_emulation:
            options.add_experimental_option("mobileEmulation", mobile_emulation)

        try:
            driver = webdriver.Edge(
                service=webdriver.edge.service.Service(
                    EdgeChromiumDriverManager().install()
                ),
                options=options,
            )

            return driver

        except Exception as e:
            raise Exception(f"Failed to create Edge driver: {e}")

    @staticmethod
    def _create_safari_driver(headless: bool) -> WebDriver:
        """Create Safari WebDriver instance"""

        if headless:
            raise ValueError("Safari does not support headless mode")

        try:
            driver = webdriver.Safari()
            return driver

        except Exception as e:
            raise Exception(f"Failed to create Safari driver: {e}")

    @staticmethod
    def _create_remote_driver(browser: str, grid_url: str) -> WebDriver:
        """Create remote WebDriver for Selenium Grid"""

        capabilities = {
            "browserName": browser.lower(),
            "version": "latest",
            "platform": "ANY",
            "javascriptEnabled": True,
            "acceptSslCerts": True,
            "acceptInsecureCerts": True,
        }

        # Add specific capabilities based on browser
        if browser.lower() == "chrome":
            capabilities.update(
                {
                    "goog:chromeOptions": {
                        "args": ["--no-sandbox", "--disable-dev-shm-usage"]
                    }
                }
            )
        elif browser.lower() == "firefox":
            capabilities.update({"moz:firefoxOptions": {"args": ["--no-sandbox"]}})

        try:
            driver = webdriver.Remote(
                command_executor=grid_url, desired_capabilities=capabilities
            )
            return driver

        except Exception as e:
            raise Exception(f"Failed to create remote driver: {e}")

    @staticmethod
    def create_mobile_driver(
        device_name: str = "iPhone 12", browser: str = "chrome"
    ) -> WebDriver:
        """
        Create mobile emulation driver

        Args:
            device_name: Mobile device name for emulation
            browser: Browser type (only Chrome supported for mobile emulation)

        Returns:
            WebDriver: Mobile emulation driver
        """

        mobile_devices = {
            "iPhone 12": {"width": 390, "height": 844, "pixelRatio": 3},
            "iPhone 12 Pro": {"width": 390, "height": 844, "pixelRatio": 3},
            "iPhone 12 Pro Max": {"width": 428, "height": 926, "pixelRatio": 3},
            "Samsung Galaxy S20": {"width": 360, "height": 800, "pixelRatio": 3},
            "Samsung Galaxy Note 10": {"width": 412, "height": 869, "pixelRatio": 3.5},
            "iPad": {"width": 768, "height": 1024, "pixelRatio": 2},
            "iPad Pro": {"width": 1024, "height": 1366, "pixelRatio": 2},
        }

        if device_name not in mobile_devices:
            raise ValueError(f"Unsupported device: {device_name}")

        device_config = mobile_devices[device_name]

        mobile_emulation = {
            "deviceMetrics": {
                "width": device_config["width"],
                "height": device_config["height"],
                "pixelRatio": device_config["pixelRatio"],
            },
            "userAgent": f"Mozilla/5.0 ({device_name}) AppleWebKit/537.36",
        }

        return DriverFactory.create_driver(
            browser=browser, mobile_emulation=mobile_emulation
        )

    @staticmethod
    def get_browser_capabilities(browser: str) -> Dict[str, Any]:
        """
        Get browser capabilities for Selenium Grid

        Args:
            browser: Browser name

        Returns:
            Dict: Browser capabilities
        """

        capabilities = {
            "browserName": browser.lower(),
            "version": "latest",
            "platform": "ANY",
            "javascriptEnabled": True,
            "acceptSslCerts": True,
            "acceptInsecureCerts": True,
            "takesScreenshot": True,
            "handlesAlerts": True,
            "databaseEnabled": True,
            "locationContextEnabled": True,
            "applicationCacheEnabled": True,
            "webStorageEnabled": True,
            "rotatable": True,
            "nativeEvents": True,
        }

        return capabilities
