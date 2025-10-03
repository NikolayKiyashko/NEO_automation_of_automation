#!/usr/bin/env python3
"""
NEO Framework - URL Manager
Manage URLs for crawling
"""

import re
from typing import List, Set, Optional
from urllib.parse import urlparse, urljoin, urlunparse
from urllib.robotparser import RobotFileParser


class URLManager:
    """Manage URLs for web crawling"""

    def __init__(self):
        self.visited_urls: Set[str] = set()
        self.url_queue: List[str] = []
        self.robots_cache: dict = {}

        # URL patterns to skip
        self.skip_patterns = [
            r"\.(pdf|doc|docx|xls|xlsx|zip|rar|tar|gz)$",
            r"\.(jpg|jpeg|png|gif|svg|ico|css|js)$",
            r"mailto:",
            r"tel:",
            r"javascript:",
            r"#",
            r"data:",
            r"ftp:",
            r"file:",
        ]

        # Compile regex patterns
        self.compiled_patterns = [
            re.compile(pattern, re.IGNORECASE) for pattern in self.skip_patterns
        ]

    def add_url(self, url: str) -> bool:
        """Add URL to queue if valid and not visited"""
        if self.is_valid_url(url) and url not in self.visited_urls:
            self.url_queue.append(url)
            return True
        return False

    def get_next_url(self) -> Optional[str]:
        """Get next URL from queue"""
        if self.url_queue:
            return self.url_queue.pop(0)
        return None

    def mark_visited(self, url: str):
        """Mark URL as visited"""
        self.visited_urls.add(url)

    def is_visited(self, url: str) -> bool:
        """Check if URL has been visited"""
        return url in self.visited_urls

    def is_valid_url(self, url: str) -> bool:
        """Check if URL is valid for crawling"""
        try:
            parsed = urlparse(url)

            # Must have scheme and netloc
            if not parsed.scheme or not parsed.netloc:
                return False

            # Check against skip patterns
            for pattern in self.compiled_patterns:
                if pattern.search(url):
                    return False

            return True

        except Exception:
            return False

    def normalize_url(self, url: str, base_url: str = None) -> str:
        """Normalize URL"""
        try:
            # Make absolute URL if base_url provided
            if base_url:
                url = urljoin(base_url, url)

            parsed = urlparse(url)

            # Remove fragment
            normalized = urlunparse(
                (
                    parsed.scheme,
                    parsed.netloc,
                    parsed.path,
                    parsed.params,
                    parsed.query,
                    "",  # Remove fragment
                )
            )

            # Remove trailing slash for consistency
            if normalized.endswith("/") and len(parsed.path) > 1:
                normalized = normalized[:-1]

            return normalized

        except Exception:
            return url

    def is_same_domain(self, url1: str, url2: str) -> bool:
        """Check if two URLs are from the same domain"""
        try:
            domain1 = urlparse(url1).netloc
            domain2 = urlparse(url2).netloc
            return domain1 == domain2
        except Exception:
            return False

    def get_domain(self, url: str) -> Optional[str]:
        """Get domain from URL"""
        try:
            return urlparse(url).netloc
        except Exception:
            return None

    def should_follow_external(self, url: str, base_domain: str) -> bool:
        """Check if external URL should be followed"""
        try:
            url_domain = urlparse(url).netloc
            return url_domain == base_domain
        except Exception:
            return False

    def filter_urls(
        self, urls: List[str], base_domain: str = None, follow_external: bool = False
    ) -> List[str]:
        """Filter URLs based on criteria"""
        filtered_urls = []

        for url in urls:
            # Check if URL is valid
            if not self.is_valid_url(url):
                continue

            # Check if already visited
            if self.is_visited(url):
                continue

            # Check external links
            if base_domain and not follow_external:
                if not self.should_follow_external(url, base_domain):
                    continue

            filtered_urls.append(url)

        return filtered_urls

    def can_crawl(self, url: str) -> bool:
        """Check if URL can be crawled (respects robots.txt)"""
        try:
            parsed = urlparse(url)
            robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

            # Check cache first
            if robots_url in self.robots_cache:
                rp = self.robots_cache[robots_url]
            else:
                rp = RobotFileParser()
                rp.set_url(robots_url)
                rp.read()
                self.robots_cache[robots_url] = rp

            return rp.can_fetch("*", url)

        except Exception:
            # If robots.txt can't be read, allow crawling
            return True

    def get_priority_urls(self, urls: List[str]) -> List[str]:
        """Get URLs in priority order"""
        # Simple priority: shorter URLs first (usually more important)
        return sorted(urls, key=len)

    def get_stats(self) -> dict:
        """Get URL manager statistics"""
        return {
            "total_visited": len(self.visited_urls),
            "queue_size": len(self.url_queue),
            "robots_cache_size": len(self.robots_cache),
        }

    def clear_queue(self):
        """Clear URL queue"""
        self.url_queue.clear()

    def clear_visited(self):
        """Clear visited URLs"""
        self.visited_urls.clear()

    def clear_cache(self):
        """Clear robots.txt cache"""
        self.robots_cache.clear()

    def reset(self):
        """Reset URL manager"""
        self.clear_queue()
        self.clear_visited()
        self.clear_cache()
