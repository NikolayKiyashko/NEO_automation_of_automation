"""
NEO Crawler Engine - Advanced Web Reconnaissance System

This module provides comprehensive web crawling capabilities with stealth features
for conducting reconnaissance and site discovery.
"""

import asyncio
import aiohttp
import time
import random
import json
import logging
from typing import Dict, List, Set, Optional, Any, Tuple
from urllib.parse import urljoin, urlparse, parse_qs
from dataclasses import dataclass, asdict
from enum import Enum
import re
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, WebDriverException
import undetected_chromedriver as uc
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CrawlStatus(Enum):
    """Crawling job status"""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"


class ElementType(Enum):
    """Types of web elements discovered"""

    FORM = "form"
    INPUT = "input"
    BUTTON = "button"
    LINK = "link"
    API_ENDPOINT = "api_endpoint"
    NAVIGATION = "navigation"
    MEDIA = "media"
    SCRIPT = "script"


@dataclass
class CrawledElement:
    """Represents a discovered web element"""

    element_type: ElementType
    selector: str
    attributes: Dict[str, str]
    text_content: str
    url: str
    page_title: str
    xpath: str
    confidence: float
    metadata: Dict[str, Any]


@dataclass
class TechnologyInfo:
    """Technology stack information"""

    framework: Optional[str] = None
    cms: Optional[str] = None
    javascript_libs: List[str] = None
    css_frameworks: List[str] = None
    analytics: List[str] = None
    cdn: List[str] = None

    def __post_init__(self):
        if self.javascript_libs is None:
            self.javascript_libs = []
        if self.css_frameworks is None:
            self.css_frameworks = []
        if self.analytics is None:
            self.analytics = []
        if self.cdn is None:
            self.cdn = []


@dataclass
class SecurityInfo:
    """Security-related information"""

    authentication_forms: List[Dict[str, Any]]
    csrf_tokens: List[str]
    session_cookies: List[str]
    security_headers: Dict[str, str]
    vulnerabilities: List[str]
    ssl_info: Dict[str, Any]


@dataclass
class CrawlResult:
    """Complete crawling result"""

    url: str
    status: CrawlStatus
    discovered_urls: Set[str]
    elements: List[CrawledElement]
    technology_stack: TechnologyInfo
    security_info: SecurityInfo
    performance_metrics: Dict[str, float]
    site_structure: Dict[str, Any]
    error_messages: List[str]
    crawl_timestamp: str
    total_pages: int
    success_rate: float


class StealthConfig:
    """Configuration for stealth crawling"""

    def __init__(self):
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:121.0) Gecko/20100101 Firefox/121.0",
        ]

        self.delay_range = (1, 3)  # seconds
        self.max_depth = 5
        self.max_pages = 100
        self.timeout = 30
        self.use_stealth = True
        self.rotate_proxies = False
        self.proxies = []

        # Anti-detection settings
        self.randomize_viewport = True
        self.simulate_human_behavior = True
        self.block_images = False
        self.block_css = False
        self.block_js = False


class CrawlerEngine:
    """Advanced web crawler with stealth capabilities"""

    def __init__(self, config: Optional[StealthConfig] = None):
        self.config = config or StealthConfig()
        self.session = None
        self.driver = None
        self.visited_urls: Set[str] = set()
        self.discovered_urls: Set[str] = set()
        self.crawl_results: Dict[str, CrawlResult] = {}
        self.technology_patterns = self._load_technology_patterns()
        self.security_patterns = self._load_security_patterns()

    def _load_technology_patterns(self) -> Dict[str, List[str]]:
        """Load patterns for technology detection"""
        return {
            "frameworks": {
                "react": [r"data-react", r"__REACT_DEVTOOLS_GLOBAL_HOOK__", r"React\."],
                "angular": [r"ng-app", r"angular\.module", r"data-ng-"],
                "vue": [r"v-if", r"v-for", r"Vue\."],
                "jquery": [r"jquery", r"\$\(", r"jQuery"],
                "bootstrap": [r"bootstrap", r"data-toggle", r"data-target"],
                "tailwind": [r"tailwind", r"tw-", r'class="[^"]*\b(bg|text|p|m)-'],
                "material": [r"material", r"mdl-", r"mdc-"],
                "foundation": [r"foundation", r"data-accordion"],
                "semantic": [r"semantic", r"ui-", r"data-ui"],
            },
            "cms": {
                "wordpress": [r"wp-content", r"wp-includes", r"wordpress"],
                "drupal": [r"drupal", r"sites/default", r"misc/drupal"],
                "joomla": [r"joomla", r"media/system", r"templates/system"],
                "shopify": [
                    r"shopify",
                    r"cdn\.shopify\.com",
                    r"checkout\.shopify\.com",
                ],
                "squarespace": [r"squarespace", r"sqsp", r"squarespace\.com"],
                "wix": [r"wix", r"wixstatic", r"wix\.com"],
                "ghost": [r"ghost", r"ghost\.org", r"ghost\.io"],
            },
            "analytics": {
                "google_analytics": [r"google-analytics", r"gtag", r"ga\("],
                "facebook_pixel": [r"facebook", r"fbq", r"connect\.facebook\.net"],
                "hotjar": [r"hotjar", r"hj\("],
                "mixpanel": [r"mixpanel", r"mixpanel\."],
                "amplitude": [r"amplitude", r"amplitude\."],
                "segment": [r"segment", r"analytics\.js"],
            },
        }

    def _load_security_patterns(self) -> Dict[str, List[str]]:
        """Load patterns for security analysis"""
        return {
            "csrf_patterns": [r"_token", r"csrf", r"authenticity_token", r"_token_"],
            "auth_patterns": [r"login", r"signin", r"authenticate", r"auth"],
            "session_patterns": [r"sessionid", r"jsessionid", r"phpsessid", r"session"],
            "security_headers": [
                "X-Frame-Options",
                "X-Content-Type-Options",
                "X-XSS-Protection",
                "Strict-Transport-Security",
                "Content-Security-Policy",
                "Referrer-Policy",
            ],
        }

    async def crawl_site(
        self, start_url: str, max_pages: Optional[int] = None
    ) -> CrawlResult:
        """
        Perform comprehensive site crawling

        Args:
            start_url: Starting URL for crawling
            max_pages: Maximum number of pages to crawl

        Returns:
            CrawlResult with comprehensive site information
        """
        logger.info(f"Starting crawl for: {start_url}")

        max_pages = max_pages or self.config.max_pages
        start_time = time.time()

        try:
            # Initialize browser with stealth settings
            await self._init_stealth_browser()

            # Start crawling from the root URL
            await self._crawl_recursive(start_url, max_pages)

            # Analyze collected data
            technology_stack = await self._analyze_technology_stack()
            security_info = await self._analyze_security()
            site_structure = await self._analyze_site_structure()

            # Calculate performance metrics
            crawl_time = time.time() - start_time
            success_rate = len(self.visited_urls) / max(len(self.discovered_urls), 1)

            result = CrawlResult(
                url=start_url,
                status=CrawlStatus.COMPLETED,
                discovered_urls=self.discovered_urls.copy(),
                elements=self._extract_all_elements(),
                technology_stack=technology_stack,
                security_info=security_info,
                performance_metrics={
                    "crawl_time": crawl_time,
                    "pages_per_second": len(self.visited_urls) / crawl_time,
                    "average_page_load": crawl_time / len(self.visited_urls),
                },
                site_structure=site_structure,
                error_messages=[],
                crawl_timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
                total_pages=len(self.visited_urls),
                success_rate=success_rate,
            )

            self.crawl_results[start_url] = result
            logger.info(
                f"Crawl completed for {start_url}: {len(self.visited_urls)} pages, {len(self.discovered_urls)} URLs discovered"
            )

            return result

        except Exception as e:
            logger.error(f"Crawl failed for {start_url}: {str(e)}")
            return CrawlResult(
                url=start_url,
                status=CrawlStatus.FAILED,
                discovered_urls=set(),
                elements=[],
                technology_stack=TechnologyInfo(),
                security_info=SecurityInfo(),
                performance_metrics={},
                site_structure={},
                error_messages=[str(e)],
                crawl_timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
                total_pages=0,
                success_rate=0.0,
            )
        finally:
            await self._cleanup()

    async def _init_stealth_browser(self):
        """Initialize stealth browser with anti-detection measures"""
        if not self.config.use_stealth:
            return

        options = uc.ChromeOptions()

        # Anti-detection settings
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        # Performance optimizations
        if self.config.block_images:
            prefs = {"profile.managed_default_content_settings.images": 2}
            options.add_experimental_option("prefs", prefs)

        # Randomize viewport
        if self.config.randomize_viewport:
            width = random.randint(1200, 1920)
            height = random.randint(800, 1080)
            options.add_argument(f"--window-size={width},{height}")

        # Set random user agent
        user_agent = random.choice(self.config.user_agents)
        options.add_argument(f"--user-agent={user_agent}")

        try:
            self.driver = uc.Chrome(options=options)

            # Execute stealth script
            self.driver.execute_script(
                """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined,
                });
            """
            )

            logger.info("Stealth browser initialized successfully")

        except Exception as e:
            logger.warning(f"Failed to initialize stealth browser: {e}")
            # Fallback to regular Chrome
            self.driver = webdriver.Chrome(options=Options())

    async def _crawl_recursive(self, url: str, max_pages: int, depth: int = 0):
        """Recursively crawl URLs"""
        if depth > self.config.max_depth or len(self.visited_urls) >= max_pages:
            return

        if url in self.visited_urls:
            return

        try:
            # Add delay for stealth
            if self.config.simulate_human_behavior:
                delay = random.uniform(*self.config.delay_range)
                await asyncio.sleep(delay)

            # Navigate to URL
            self.driver.get(url)
            self.visited_urls.add(url)

            # Wait for page to load
            WebDriverWait(self.driver, self.config.timeout).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

            # Discover new URLs
            new_urls = await self._discover_urls(url)
            self.discovered_urls.update(new_urls)

            # Extract elements from current page
            await self._extract_page_elements(url)

            # Crawl discovered URLs
            for new_url in new_urls:
                if len(self.visited_urls) < max_pages:
                    await self._crawl_recursive(new_url, max_pages, depth + 1)

        except TimeoutException:
            logger.warning(f"Timeout loading page: {url}")
        except WebDriverException as e:
            logger.warning(f"Browser error for {url}: {e}")
        except Exception as e:
            logger.error(f"Unexpected error crawling {url}: {e}")

    async def _discover_urls(self, base_url: str) -> Set[str]:
        """Discover URLs from the current page"""
        urls = set()

        try:
            # Get all links
            links = self.driver.find_elements(By.TAG_NAME, "a")

            for link in links:
                try:
                    href = link.get_attribute("href")
                    if href:
                        # Convert relative URLs to absolute
                        absolute_url = urljoin(base_url, href)

                        # Filter URLs (same domain, not file downloads, etc.)
                        if self._is_valid_url(absolute_url, base_url):
                            urls.add(absolute_url)

                except Exception as e:
                    continue

            # Also check for JavaScript-based navigation
            js_urls = await self._discover_js_urls()
            urls.update(js_urls)

        except Exception as e:
            logger.warning(f"Error discovering URLs from {base_url}: {e}")

        return urls

    def _is_valid_url(self, url: str, base_url: str) -> bool:
        """Check if URL is valid for crawling"""
        try:
            parsed_url = urlparse(url)
            parsed_base = urlparse(base_url)

            # Must be HTTP/HTTPS
            if parsed_url.scheme not in ["http", "https"]:
                return False

            # Should be same domain (configurable)
            if parsed_url.netloc != parsed_base.netloc:
                return False

            # Skip common file extensions
            skip_extensions = {
                ".pdf",
                ".jpg",
                ".jpeg",
                ".png",
                ".gif",
                ".css",
                ".js",
                ".zip",
                ".exe",
            }
            if any(url.lower().endswith(ext) for ext in skip_extensions):
                return False

            # Skip common non-content paths
            skip_paths = {"/admin", "/login", "/logout", "/api/", "/ajax/"}
            if any(path in url.lower() for path in skip_paths):
                return False

            return True

        except Exception:
            return False

    async def _discover_js_urls(self) -> Set[str]:
        """Discover URLs from JavaScript code"""
        urls = set()

        try:
            # Execute JavaScript to find URLs
            js_code = """
                var urls = [];
                var scripts = document.querySelectorAll('script');
                scripts.forEach(function(script) {
                    if (script.textContent) {
                        var matches = script.textContent.match(/https?:\/\/[^\s"']+/g);
                        if (matches) {
                            urls = urls.concat(matches);
                        }
                    }
                });
                return urls;
            """

            js_urls = self.driver.execute_script(js_code)
            if js_urls:
                urls.update(js_urls)

        except Exception as e:
            logger.warning(f"Error discovering JS URLs: {e}")

        return urls

    async def _extract_page_elements(self, url: str):
        """Extract interactive elements from the current page"""
        try:
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, "html.parser")

            # Extract forms
            forms = soup.find_all("form")
            for form in forms:
                element = self._create_element(form, ElementType.FORM, url)
                # Store element (implementation depends on storage mechanism)

            # Extract inputs
            inputs = soup.find_all("input")
            for input_elem in inputs:
                element = self._create_element(input_elem, ElementType.INPUT, url)
                # Store element

            # Extract buttons
            buttons = soup.find_all(
                ["button", 'input[type="button"]', 'input[type="submit"]']
            )
            for button in buttons:
                element = self._create_element(button, ElementType.BUTTON, url)
                # Store element

            # Extract links
            links = soup.find_all("a", href=True)
            for link in links:
                element = self._create_element(link, ElementType.LINK, url)
                # Store element

        except Exception as e:
            logger.warning(f"Error extracting elements from {url}: {e}")

    def _create_element(
        self, soup_element, element_type: ElementType, url: str
    ) -> CrawledElement:
        """Create CrawledElement from BeautifulSoup element"""
        attributes = {}
        if soup_element.attrs:
            attributes = soup_element.attrs.copy()

        return CrawledElement(
            element_type=element_type,
            selector=self._generate_selector(soup_element),
            attributes=attributes,
            text_content=soup_element.get_text(strip=True),
            url=url,
            page_title=self.driver.title if self.driver else "",
            xpath=self._generate_xpath(soup_element),
            confidence=0.8,  # Default confidence
            metadata={},
        )

    def _generate_selector(self, element) -> str:
        """Generate CSS selector for element"""
        try:
            # Simple selector generation
            if element.get("id"):
                return f"#{element['id']}"
            elif element.get("class"):
                return f".{'.'.join(element['class'])}"
            else:
                return element.name
        except Exception:
            return element.name

    def _generate_xpath(self, element) -> str:
        """Generate XPath for element"""
        try:
            # Simple XPath generation
            if element.get("id"):
                return f"//*[@id='{element['id']}']"
            else:
                return f"//{element.name}"
        except Exception:
            return f"//{element.name}"

    async def _analyze_technology_stack(self) -> TechnologyInfo:
        """Analyze technology stack from collected data"""
        tech_info = TechnologyInfo()

        try:
            if not self.driver:
                return tech_info

            # Get page source for analysis
            page_source = self.driver.page_source

            # Detect frameworks
            for framework, patterns in self.technology_patterns["frameworks"].items():
                for pattern in patterns:
                    if re.search(pattern, page_source, re.IGNORECASE):
                        if framework in ["react", "angular", "vue"]:
                            tech_info.framework = framework
                        elif framework in ["bootstrap", "tailwind", "material"]:
                            tech_info.css_frameworks.append(framework)
                        break

            # Detect CMS
            for cms, patterns in self.technology_patterns["cms"].items():
                for pattern in patterns:
                    if re.search(pattern, page_source, re.IGNORECASE):
                        tech_info.cms = cms
                        break

            # Detect analytics
            for analytics, patterns in self.technology_patterns["analytics"].items():
                for pattern in patterns:
                    if re.search(pattern, page_source, re.IGNORECASE):
                        tech_info.analytics.append(analytics)
                        break

        except Exception as e:
            logger.warning(f"Error analyzing technology stack: {e}")

        return tech_info

    async def _analyze_security(self) -> SecurityInfo:
        """Analyze security aspects"""
        security_info = SecurityInfo()

        try:
            if not self.driver:
                return security_info

            # Get security headers
            response = self.driver.execute_cdp_cmd(
                "Network.getResponseBody", {"requestId": self.driver.current_url}
            )

            # Analyze forms for authentication
            forms = self.driver.find_elements(By.TAG_NAME, "form")
            for form in forms:
                form_data = self._analyze_form_security(form)
                if form_data.get("is_auth_form"):
                    security_info.authentication_forms.append(form_data)

            # Look for CSRF tokens
            csrf_inputs = self.driver.find_elements(
                By.CSS_SELECTOR, "input[name*='token'], input[name*='csrf']"
            )
            for input_elem in csrf_inputs:
                token_value = input_elem.get_attribute("value")
                if token_value:
                    security_info.csrf_tokens.append(token_value)

        except Exception as e:
            logger.warning(f"Error analyzing security: {e}")

        return security_info

    def _analyze_form_security(self, form) -> Dict[str, Any]:
        """Analyze form for security features"""
        form_data = {
            "action": form.get_attribute("action"),
            "method": form.get_attribute("method"),
            "is_auth_form": False,
            "has_csrf": False,
            "password_fields": 0,
        }

        # Check for password fields
        password_inputs = form.find_elements(By.CSS_SELECTOR, "input[type='password']")
        form_data["password_fields"] = len(password_inputs)

        if password_inputs:
            form_data["is_auth_form"] = True

        # Check for CSRF protection
        csrf_inputs = form.find_elements(
            By.CSS_SELECTOR, "input[name*='token'], input[name*='csrf']"
        )
        form_data["has_csrf"] = len(csrf_inputs) > 0

        return form_data

    async def _analyze_site_structure(self) -> Dict[str, Any]:
        """Analyze overall site structure"""
        structure = {
            "total_pages": len(self.visited_urls),
            "total_links": len(self.discovered_urls),
            "depth_distribution": {},
            "page_types": {},
            "navigation_patterns": [],
        }

        try:
            # Analyze URL patterns
            url_patterns = {}
            for url in self.visited_urls:
                parsed = urlparse(url)
                path_parts = parsed.path.split("/")

                # Categorize by path structure
                if len(path_parts) > 1:
                    category = path_parts[1] if path_parts[1] else "root"
                    url_patterns[category] = url_patterns.get(category, 0) + 1

            structure["page_types"] = url_patterns

        except Exception as e:
            logger.warning(f"Error analyzing site structure: {e}")

        return structure

    def _extract_all_elements(self) -> List[CrawledElement]:
        """Extract all collected elements"""
        # This would return all collected elements
        # Implementation depends on how elements are stored during crawling
        return []

    async def _cleanup(self):
        """Clean up resources"""
        if self.driver:
            try:
                self.driver.quit()
            except Exception as e:
                logger.warning(f"Error closing driver: {e}")
            finally:
                self.driver = None


# Example usage and testing
if __name__ == "__main__":

    async def test_crawler():
        """Test the crawler engine"""
        config = StealthConfig()
        config.max_pages = 10
        config.max_depth = 2

        crawler = CrawlerEngine(config)

        result = await crawler.crawl_site("https://example.com")

        print(f"Crawl Status: {result.status}")
        print(f"Pages Crawled: {result.total_pages}")
        print(f"URLs Discovered: {len(result.discovered_urls)}")
        print(f"Technology Stack: {result.technology_stack}")
        print(f"Security Info: {result.security_info}")

    # Run test
    asyncio.run(test_crawler())
