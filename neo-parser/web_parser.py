"""
NEO Parser - Web Application Parser Module
"""

import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, List, Optional
import re
import json
from urllib.parse import urljoin, urlparse
import time
from base_parser import WebParserBase


class WebParser(WebParserBase):
    """Advanced web application parser"""

    def __init__(self, timeout: int = 30, max_retries: int = 3):
        """Initialize web parser"""
        super().__init__()
        self.timeout = timeout
        self.max_retries = max_retries
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            }
        )

    def parse_web_application(
        self, url: str, parse_level: str = "medium"
    ) -> Dict[str, Any]:
        """
        Parse web application with specified level of detail
        """
        try:
            # Fetch webpage
            response = self._fetch_page(url)

            # Use base class method for HTML parsing
            result = self._parse_html_content(response.text, url, parse_level)

            # Add metadata specific to this parser
            if result.get("status") == "success":
                result["metadata"] = {
                    "parse_level": parse_level,
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "status": "success",
                    "page_size": len(response.content),
                    "response_time": response.elapsed.total_seconds(),
                }

            return {"url": url, **result}

        except Exception as e:
            return {
                "url": url,
                "error": str(e),
                "metadata": {
                    "parse_level": parse_level,
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "status": "error",
                },
            }

    def _fetch_page(self, url: str) -> requests.Response:
        """Fetch webpage with retries and proper encoding"""
        for attempt in range(self.max_retries):
            try:
                response = self.session.get(url, timeout=self.timeout)
                response.raise_for_status()

                # Fix encoding for Russian text
                if response.encoding.lower() in [
                    "iso-8859-1",
                    "windows-1251",
                    "cp1251",
                ]:
                    response.encoding = "utf-8"
                elif response.encoding.lower() == "utf-8":
                    pass  # Already correct
                else:
                    # Try to detect encoding from content
                    import chardet

                    detected = chardet.detect(response.content)
                    if detected["encoding"] and detected["confidence"] > 0.7:
                        response.encoding = detected["encoding"]
                    else:
                        response.encoding = "utf-8"

                return response
            except requests.RequestException as e:
                if attempt == self.max_retries - 1:
                    raise e
                time.sleep(2**attempt)  # Exponential backoff

    # Все методы извлечения данных теперь наследуются от WebParserBase
