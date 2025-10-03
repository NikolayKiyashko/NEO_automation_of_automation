#!/usr/bin/env python3
"""
NEO Framework - Web Crawler
Advanced web crawler with stealth capabilities
"""

import asyncio
import time
import random
import logging
from typing import List, Dict, Any, Optional, Callable
from urllib.parse import urljoin, urlparse
from datetime import datetime
import json

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from bs4 import BeautifulSoup
import requests
from fake_useragent import UserAgent

from stealth_driver import StealthWebDriver
from data_extractor import DataExtractor
from url_manager import URLManager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NEOWebCrawler:
    """Advanced web crawler with stealth capabilities"""

    def __init__(
        self,
        max_pages: int = 50,
        delay_range: tuple = (1, 3),
        follow_external: bool = False,
        stealth_mode: bool = True,
    ):
        self.max_pages = max_pages
        self.delay_range = delay_range
        self.follow_external = follow_external
        self.stealth_mode = stealth_mode

        # Initialize components
        self.driver = None
        self.data_extractor = DataExtractor()
        self.url_manager = URLManager()

        # Crawl state
        self.visited_urls = set()
        self.crawl_results = []
        self.start_time = None
        self.callback = None

    async def crawl_website(
        self, start_url: str, callback: Optional[Callable] = None
    ) -> Dict[str, Any]:
        """Crawl a website starting from the given URL"""
        self.start_time = datetime.now()
        self.callback = callback

        try:
            # Initialize stealth driver
            if self.stealth_mode:
                self.driver = StealthWebDriver().get_driver()
            else:
                self.driver = webdriver.Chrome()

            # Start crawling
            await self._crawl_recursive(start_url)

            # Generate results
            results = self._generate_results()

            return results

        except Exception as e:
            logger.error(f"Crawling failed: {e}")
            raise
        finally:
            if self.driver:
                self.driver.quit()

    async def crawl_pages(
        self, urls: List[str], callback: Optional[Callable] = None
    ) -> Dict[str, Any]:
        """Crawl specific pages from a list"""
        self.start_time = datetime.now()
        self.callback = callback

        try:
            # Initialize stealth driver
            if self.stealth_mode:
                self.driver = StealthWebDriver().get_driver()
            else:
                self.driver = webdriver.Chrome()

            # Crawl each page
            for url in urls[: self.max_pages]:
                if url not in self.visited_urls:
                    await self._crawl_page(url)
                    await self._random_delay()

            # Generate results
            results = self._generate_results()

            return results

        except Exception as e:
            logger.error(f"Pages crawling failed: {e}")
            raise
        finally:
            if self.driver:
                self.driver.quit()

    async def _crawl_recursive(self, url: str):
        """Recursively crawl pages"""
        if len(self.visited_urls) >= self.max_pages:
            return

        if url in self.visited_urls:
            return

        # Crawl current page
        await self._crawl_page(url)

        # Get new URLs to crawl
        new_urls = self._get_new_urls()

        # Crawl new URLs
        for new_url in new_urls:
            if len(self.visited_urls) >= self.max_pages:
                break
            await self._crawl_recursive(new_url)
            await self._random_delay()

    async def _crawl_page(self, url: str):
        """Crawl a single page"""
        try:
            logger.info(f"Crawling: {url}")

            # Load page
            self.driver.get(url)

            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

            # Extract data
            page_data = await self._extract_page_data(url)

            # Store results
            self.visited_urls.add(url)
            self.crawl_results.append(page_data)

            # Update progress
            if self.callback:
                progress = int((len(self.visited_urls) / self.max_pages) * 100)
                self.callback(progress, len(self.visited_urls))

            logger.info(f"Successfully crawled: {url}")

        except TimeoutException:
            logger.warning(f"Timeout loading page: {url}")
            self._add_error_page(url, "Timeout loading page")
        except WebDriverException as e:
            logger.warning(f"WebDriver error on {url}: {e}")
            self._add_error_page(url, str(e))
        except Exception as e:
            logger.error(f"Error crawling {url}: {e}")
            self._add_error_page(url, str(e))

    async def _extract_page_data(self, url: str) -> Dict[str, Any]:
        """Extract data from current page"""
        start_time = time.time()

        try:
            # Get page source
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, "html.parser")

            # Extract basic info
            title = self.driver.title
            status_code = 200  # Selenium doesn't provide status code directly

            # Extract forms
            forms = self.data_extractor.extract_forms(soup)

            # Extract links
            links = self.data_extractor.extract_links(soup, url)

            # Extract elements
            elements = self.data_extractor.extract_elements(soup)

            # Calculate load time
            load_time = time.time() - start_time

            return {
                "url": url,
                "title": title,
                "forms": forms,
                "links": links,
                "elements": elements,
                "status_code": status_code,
                "load_time": load_time,
                "error": None,
            }

        except Exception as e:
            logger.error(f"Error extracting data from {url}: {e}")
            return {
                "url": url,
                "title": None,
                "forms": [],
                "links": [],
                "elements": [],
                "status_code": 500,
                "load_time": time.time() - start_time,
                "error": str(e),
            }

    def _get_new_urls(self) -> List[str]:
        """Get new URLs to crawl from current results"""
        new_urls = []

        for result in self.crawl_results:
            for link in result.get("links", []):
                # Check if URL should be followed
                if self._should_follow_url(link):
                    new_urls.append(link)

        # Remove already visited URLs
        new_urls = [url for url in new_urls if url not in self.visited_urls]

        return new_urls[: self.max_pages - len(self.visited_urls)]

    def _should_follow_url(self, url: str) -> bool:
        """Determine if URL should be followed"""
        try:
            parsed = urlparse(url)

            # Skip invalid URLs
            if not parsed.scheme or not parsed.netloc:
                return False

            # Skip external URLs if not following external
            if not self.follow_external:
                # This would need to be compared with the original domain
                return True  # Simplified for now

            # Skip common non-content URLs
            skip_patterns = [
                "mailto:",
                "tel:",
                "javascript:",
                "#",
                ".pdf",
                ".doc",
                ".docx",
                ".xls",
                ".xlsx",
                ".zip",
                ".rar",
                ".tar",
                ".gz",
            ]

            for pattern in skip_patterns:
                if pattern in url.lower():
                    return False

            return True

        except Exception:
            return False

    def _add_error_page(self, url: str, error: str):
        """Add error page to results"""
        self.visited_urls.add(url)
        self.crawl_results.append(
            {
                "url": url,
                "title": None,
                "forms": [],
                "links": [],
                "elements": [],
                "status_code": 500,
                "load_time": 0,
                "error": error,
            }
        )

    async def _random_delay(self):
        """Add random delay between requests"""
        delay = random.uniform(*self.delay_range)
        await asyncio.sleep(delay)

    def _generate_results(self) -> Dict[str, Any]:
        """Generate final crawl results"""
        end_time = datetime.now()
        duration = (end_time - self.start_time).total_seconds()

        # Calculate statistics
        total_forms = sum(len(result.get("forms", [])) for result in self.crawl_results)
        total_links = sum(len(result.get("links", [])) for result in self.crawl_results)
        successful_pages = len(
            [r for r in self.crawl_results if r.get("status_code") == 200]
        )

        # Generate sitemap
        sitemap = self._generate_sitemap()

        return {
            "crawl_id": str(int(time.time())),
            "status": "completed",
            "start_time": self.start_time.isoformat(),
            "end_time": end_time.isoformat(),
            "total_pages": len(self.crawl_results),
            "total_forms": total_forms,
            "total_links": total_links,
            "pages": self.crawl_results,
            "sitemap": sitemap,
            "statistics": {
                "duration_seconds": duration,
                "successful_pages": successful_pages,
                "failed_pages": len(self.crawl_results) - successful_pages,
                "success_rate": (
                    (successful_pages / len(self.crawl_results) * 100)
                    if self.crawl_results
                    else 0
                ),
                "average_load_time": (
                    sum(r.get("load_time", 0) for r in self.crawl_results)
                    / len(self.crawl_results)
                    if self.crawl_results
                    else 0
                ),
            },
        }

    def _generate_sitemap(self) -> Dict[str, List[str]]:
        """Generate sitemap from crawled pages"""
        sitemap = {}

        for result in self.crawl_results:
            url = result["url"]
            parsed = urlparse(url)
            domain = parsed.netloc
            path = parsed.path

            if domain not in sitemap:
                sitemap[domain] = []

            if path not in sitemap[domain]:
                sitemap[domain].append(path)

        return sitemap
