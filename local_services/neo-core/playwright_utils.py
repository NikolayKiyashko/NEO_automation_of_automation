"""
NEO Core - Playwright Utilities
Helper functions and classes for Playwright integration
"""

import asyncio
import logging
from typing import Optional, Dict, Any, List
from playwright.async_api import async_playwright, Browser, BrowserContext, Page

logger = logging.getLogger(__name__)


class PlaywrightManager:
    """Manages Playwright browser instances and pages"""

    def __init__(self, headless: bool = True, browser_type: str = "chromium"):
        self.headless = headless
        self.browser_type = browser_type
        self.playwright = None
        self.browser = None
        self.context = None
        self.pages = []

    async def initialize(self):
        """Initialize Playwright and browser"""
        try:
            self.playwright = await async_playwright().start()

            # Browser launch options
            launch_options = {
                "headless": self.headless,
                "args": [
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                    "--disable-blink-features=AutomationControlled",
                    "--disable-web-security",
                    "--disable-features=VizDisplayCompositor"
                ]
            }

            if self.browser_type == "chromium":
                self.browser = await self.playwright.chromium.launch(**launch_options)
            elif self.browser_type == "firefox":
                self.browser = await self.playwright.firefox.launch(**launch_options)
            elif self.browser_type == "webkit":
                self.browser = await self.playwright.webkit.launch(**launch_options)
            else:
                raise ValueError(f"Unsupported browser type: {self.browser_type}")

            # Create browser context with stealth settings
            self.context = await self.browser.new_context(
                viewport={"width": 1920, "height": 1080},
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                extra_http_headers={
                    "Accept-Language": "en-US,en;q=0.9",
                    "Accept-Encoding": "gzip, deflate, br",
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8"
                }
            )

            # Add stealth scripts
            await self._add_stealth_scripts()

            logger.info(f"Playwright initialized with {self.browser_type} browser")

        except Exception as e:
            logger.error(f"Failed to initialize Playwright: {e}")
            raise

    async def _add_stealth_scripts(self):
        """Add stealth scripts to avoid detection"""
        stealth_script = """
        // Remove webdriver property
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined,
        });

        // Mock plugins
        Object.defineProperty(navigator, 'plugins', {
            get: () => [1, 2, 3, 4, 5],
        });

        // Mock languages
        Object.defineProperty(navigator, 'languages', {
            get: () => ['en-US', 'en'],
        });

        // Mock permissions
        const originalQuery = window.navigator.permissions.query;
        window.navigator.permissions.query = (parameters) => (
            parameters.name === 'notifications' ?
                Promise.resolve({ state: Notification.permission }) :
                originalQuery(parameters)
        );

        // Mock chrome object
        window.chrome = {
            runtime: {},
        };

        // Mock permissions API
        const originalQuery = window.navigator.permissions.query;
        return originalQuery.apply(this, arguments);
        """

        await self.context.add_init_script(stealth_script)

    async def new_page(self) -> Page:
        """Create a new page"""
        if not self.context:
            raise RuntimeError("Playwright not initialized. Call initialize() first.")

        page = await self.context.new_page()
        self.pages.append(page)

        # Set up page event handlers
        await self._setup_page_handlers(page)

        return page

    async def _setup_page_handlers(self, page: Page):
        """Set up page event handlers for monitoring"""

        # Handle console messages
        def handle_console(msg):
            if msg.type in ['error', 'warning']:
                logger.warning(f"Console {msg.type}: {msg.text}")

        page.on("console", handle_console)

        # Handle page errors
        def handle_page_error(error):
            logger.error(f"Page error: {error}")

        page.on("pageerror", handle_page_error)

        # Handle request failures
        def handle_request_failed(request):
            logger.warning(f"Request failed: {request.url} - {request.failure}")

        page.on("requestfailed", handle_request_failed)

    async def close_page(self, page: Page):
        """Close a specific page"""
        try:
            await page.close()
            if page in self.pages:
                self.pages.remove(page)
        except Exception as e:
            logger.error(f"Error closing page: {e}")

    async def cleanup(self):
        """Clean up all resources"""
        try:
            # Close all pages
            for page in self.pages:
                try:
                    await page.close()
                except:
                    pass

            # Close context
            if self.context:
                await self.context.close()

            # Close browser
            if self.browser:
                await self.browser.close()

            # Stop playwright
            if self.playwright:
                await self.playwright.stop()

            logger.info("Playwright cleanup completed")

        except Exception as e:
            logger.error(f"Error during cleanup: {e}")

    async def take_screenshot(self, page: Page, name: str, full_page: bool = True) -> str:
        """Take a screenshot of the page"""
        try:
            screenshot_path = f"screenshots/{name}_{int(time.time())}.png"
            await page.screenshot(path=screenshot_path, full_page=full_page)
            return screenshot_path
        except Exception as e:
            logger.error(f"Error taking screenshot: {e}")
            return ""

    async def wait_for_element(self, page: Page, selector: str, timeout: int = 30000) -> bool:
        """Wait for an element to appear on the page"""
        try:
            await page.wait_for_selector(selector, timeout=timeout)
            return True
        except:
            return False

    async def get_page_metrics(self, page: Page) -> Dict[str, Any]:
        """Get performance metrics from the page"""
        try:
            metrics = await page.evaluate("""
                () => {
                    const navigation = performance.getEntriesByType('navigation')[0];
                    const paint = performance.getEntriesByType('paint');

                    return {
                        loadTime: navigation ? navigation.loadEventEnd - navigation.loadEventStart : 0,
                        domContentLoaded: navigation ? navigation.domContentLoadedEventEnd - navigation.domContentLoadedEventStart : 0,
                        firstPaint: paint.find(p => p.name === 'first-paint')?.startTime || 0,
                        firstContentfulPaint: paint.find(p => p.name === 'first-contentful-paint')?.startTime || 0,
                        resourceCount: performance.getEntriesByType('resource').length,
                        memoryUsage: performance.memory ? {
                            usedJSHeapSize: performance.memory.usedJSHeapSize,
                            totalJSHeapSize: performance.memory.totalJSHeapSize,
                            jsHeapSizeLimit: performance.memory.jsHeapSizeLimit
                        } : null
                    };
                }
            """)
            return metrics
        except Exception as e:
            logger.error(f"Error getting page metrics: {e}")
            return {}

    async def inject_scripts(self, page: Page, scripts: List[str]):
        """Inject custom scripts into the page"""
        for script in scripts:
            try:
                await page.add_script_tag(content=script)
            except Exception as e:
                logger.error(f"Error injecting script: {e}")

    async def set_geolocation(self, page: Page, latitude: float, longitude: float):
        """Set geolocation for the page"""
        try:
            await self.context.set_geolocation({"latitude": latitude, "longitude": longitude})
        except Exception as e:
            logger.error(f"Error setting geolocation: {e}")

    async def block_resources(self, page: Page, resource_types: List[str] = None):
        """Block certain resource types to speed up loading"""
        if resource_types is None:
            resource_types = ["image", "media", "font"]

        async def handle_route(route):
            if route.request.resource_type in resource_types:
                await route.abort()
            else:
                await route.continue_()

        await page.route("**/*", handle_route)

    async def simulate_human_behavior(self, page: Page):
        """Simulate human-like behavior"""
        import random
        import asyncio

        # Random mouse movements
        for _ in range(random.randint(2, 5)):
            x = random.randint(100, 800)
            y = random.randint(100, 600)
            await page.mouse.move(x, y)
            await asyncio.sleep(random.uniform(0.1, 0.3))

        # Random scrolling
        scroll_amount = random.randint(200, 800)
        await page.evaluate(f"window.scrollBy(0, {scroll_amount})")
        await asyncio.sleep(random.uniform(0.5, 1.0))

    def get_browser_info(self) -> Dict[str, Any]:
        """Get information about the current browser"""
        return {
            "browser_type": self.browser_type,
            "headless": self.headless,
            "pages_open": len(self.pages),
            "context_active": self.context is not None,
            "browser_active": self.browser is not None
        }
