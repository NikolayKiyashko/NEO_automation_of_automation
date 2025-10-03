#!/usr/bin/env python3
"""
NEO Framework - Stealth WebDriver
Stealth WebDriver implementation for crawler
"""

import random
import time
from typing import Optional
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from selenium_stealth import stealth
from fake_useragent import UserAgent


class StealthWebDriver:
    """Stealth WebDriver with anti-detection capabilities"""

    def __init__(self):
        self.ua = UserAgent()
        self.driver = None

    def get_driver(self) -> webdriver.Chrome:
        """Get configured stealth WebDriver"""
        options = self._get_chrome_options()

        # Create driver
        self.driver = webdriver.Chrome(options=options)

        # Apply stealth settings
        stealth(
            self.driver,
            languages=["en-US", "en"],
            vendor="Google Inc.",
            platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel Iris OpenGL Engine",
            fix_hairline=True,
        )

        # Additional stealth measures
        self._apply_stealth_measures()

        return self.driver

    def _get_chrome_options(self) -> Options:
        """Get Chrome options for stealth mode"""
        options = Options()

        # Basic stealth options
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        # User agent
        user_agent = self.ua.random
        options.add_argument(f"--user-agent={user_agent}")

        # Window size (randomize)
        width = random.randint(1200, 1920)
        height = random.randint(800, 1080)
        options.add_argument(f"--window-size={width},{height}")

        # Disable images for faster loading (optional)
        prefs = {
            "profile.managed_default_content_settings.images": 2,
            "profile.default_content_setting_values.notifications": 2,
            "profile.managed_default_content_settings.media_stream": 2,
        }
        options.add_experimental_option("prefs", prefs)

        # Additional stealth arguments
        stealth_args = [
            "--disable-web-security",
            "--disable-features=VizDisplayCompositor",
            "--disable-extensions",
            "--disable-plugins",
            "--disable-images",
            "--disable-javascript",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-default-apps",
            "--disable-popup-blocking",
            "--disable-translate",
            "--disable-background-timer-throttling",
            "--disable-renderer-backgrounding",
            "--disable-backgrounding-occluded-windows",
            "--disable-client-side-phishing-detection",
            "--disable-sync",
            "--metrics-recording-only",
            "--no-report-upload",
            "--disable-logging",
            "--disable-permissions-api",
            "--disable-presentation-api",
            "--disable-remote-fonts",
            "--disable-speech-api",
            "--hide-scrollbars",
            "--mute-audio",
            "--no-zygote",
            "--disable-background-networking",
            "--disable-component-extensions-with-background-pages",
            "--disable-domain-reliability",
            "--disable-features=TranslateUI",
            "--disable-ipc-flooding-protection",
        ]

        for arg in stealth_args:
            options.add_argument(arg)

        return options

    def _apply_stealth_measures(self):
        """Apply additional stealth measures"""
        if not self.driver:
            return

        # Override navigator properties
        self.driver.execute_script(
            """
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined,
            });
        """
        )

        # Override chrome property
        self.driver.execute_script(
            """
            window.chrome = {
                runtime: {},
            };
        """
        )

        # Override permissions
        self.driver.execute_script(
            """
            const originalQuery = window.navigator.permissions.query;
            return window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({ state: Notification.permission }) :
                    originalQuery(parameters)
            );
        """
        )

        # Override plugins
        self.driver.execute_script(
            """
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5],
            });
        """
        )

        # Override languages
        self.driver.execute_script(
            """
            Object.defineProperty(navigator, 'languages', {
                get: () => ['en-US', 'en'],
            });
        """
        )

        # Randomize viewport
        viewport_width = random.randint(1200, 1920)
        viewport_height = random.randint(800, 1080)
        self.driver.execute_script(
            f"""
            Object.defineProperty(screen, 'width', {{
                get: () => {viewport_width},
            }});
            Object.defineProperty(screen, 'height', {{
                get: () => {viewport_height},
            }});
        """
        )

    def add_random_delay(self, min_delay: float = 1.0, max_delay: float = 3.0):
        """Add random delay to mimic human behavior"""
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)

    def random_mouse_movement(self):
        """Simulate random mouse movement"""
        if not self.driver:
            return

        try:
            # Get window size
            size = self.driver.get_window_size()
            width = size["width"]
            height = size["height"]

            # Generate random coordinates
            x = random.randint(0, width)
            y = random.randint(0, height)

            # Move mouse (if ActionChains is available)
            from selenium.webdriver.common.action_chains import ActionChains

            actions = ActionChains(self.driver)
            actions.move_by_offset(x, y).perform()

        except Exception as e:
            # Ignore mouse movement errors
            pass

    def random_scroll(self):
        """Simulate random scrolling"""
        if not self.driver:
            return

        try:
            # Random scroll amount
            scroll_amount = random.randint(100, 500)

            # Random scroll direction
            if random.choice([True, False]):
                self.driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
            else:
                self.driver.execute_script(f"window.scrollBy(0, -{scroll_amount});")

            # Random pause after scroll
            time.sleep(random.uniform(0.5, 2.0))

        except Exception as e:
            # Ignore scroll errors
            pass

    def quit(self):
        """Quit the driver"""
        if self.driver:
            self.driver.quit()
            self.driver = None
