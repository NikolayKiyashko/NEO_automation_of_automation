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


class WebParser:
    """Advanced web application parser"""

    def __init__(self, timeout: int = 30, max_retries: int = 3):
        """Initialize web parser"""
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
            soup = BeautifulSoup(response.content, "html.parser")

            # Extract basic information
            basic_info = self._extract_basic_info(soup, url)

            # Extract elements based on parse level
            elements = {}
            if parse_level in ["medium", "deep"]:
                elements.update(self._extract_forms(soup))
                elements.update(self._extract_buttons(soup))
                elements.update(self._extract_links(soup))
                elements.update(self._extract_inputs(soup))
                elements.update(self._extract_navigation(soup))

            if parse_level == "deep":
                elements.update(self._extract_css_info(soup))
                elements.update(self._extract_js_info(soup))
                elements.update(self._extract_api_calls(response.text))

            # Extract API endpoints
            api_endpoints = self._extract_api_endpoints(soup, response.text)

            return {
                "url": url,
                "basic_info": basic_info,
                "elements": elements,
                "api_endpoints": api_endpoints,
                "metadata": {
                    "parse_level": parse_level,
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "status": "success",
                    "page_size": len(response.content),
                    "response_time": response.elapsed.total_seconds(),
                },
            }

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
        """Fetch webpage with retries"""
        for attempt in range(self.max_retries):
            try:
                response = self.session.get(url, timeout=self.timeout)
                response.raise_for_status()
                return response
            except requests.RequestException as e:
                if attempt == self.max_retries - 1:
                    raise e
                time.sleep(2**attempt)  # Exponential backoff

    def _extract_basic_info(self, soup: BeautifulSoup, url: str) -> Dict[str, Any]:
        """Extract basic page information"""
        return {
            "title": soup.title.string if soup.title else "No title",
            "description": self._get_meta_content(soup, "description"),
            "keywords": self._get_meta_content(soup, "keywords"),
            "viewport": self._get_meta_content(soup, "viewport"),
            "canonical": self._get_meta_content(soup, "canonical"),
            "robots": self._get_meta_content(soup, "robots"),
            "language": soup.get("lang", "unknown"),
            "domain": urlparse(url).netloc,
        }

    def _get_meta_content(self, soup: BeautifulSoup, name: str) -> Optional[str]:
        """Get meta tag content by name"""
        meta = soup.find("meta", attrs={"name": name})
        if meta:
            return meta.get("content")
        return None

    def _extract_forms(self, soup: BeautifulSoup) -> Dict[str, List[Dict[str, Any]]]:
        """Extract all forms from the page"""
        forms = []
        for form in soup.find_all("form"):
            form_data = {
                "action": form.get("action", ""),
                "method": form.get("method", "GET").upper(),
                "id": form.get("id", ""),
                "class": form.get("class", []),
                "inputs": [],
            }

            # Extract form inputs
            for input_elem in form.find_all(["input", "select", "textarea"]):
                input_data = {
                    "type": input_elem.get("type", "text"),
                    "name": input_elem.get("name", ""),
                    "id": input_elem.get("id", ""),
                    "placeholder": input_elem.get("placeholder", ""),
                    "required": input_elem.has_attr("required"),
                    "disabled": input_elem.has_attr("disabled"),
                    "value": input_elem.get("value", ""),
                    "class": input_elem.get("class", []),
                }

                # Special handling for select elements
                if input_elem.name == "select":
                    input_data["options"] = [
                        {
                            "value": opt.get("value", ""),
                            "text": opt.get_text(strip=True),
                        }
                        for opt in input_elem.find_all("option")
                    ]

                form_data["inputs"].append(input_data)

            forms.append(form_data)

        return {"forms": forms}

    def _extract_buttons(self, soup: BeautifulSoup) -> Dict[str, List[Dict[str, Any]]]:
        """Extract all buttons from the page"""
        buttons = []

        # Regular buttons
        for button in soup.find_all(
            [
                "button",
                'input[type="button"]',
                'input[type="submit"]',
                'input[type="reset"]',
            ]
        ):
            button_data = {
                "text": button.get_text(strip=True) or button.get("value", ""),
                "type": button.get("type", "button"),
                "id": button.get("id", ""),
                "class": button.get("class", []),
                "onclick": button.get("onclick", ""),
                "disabled": button.has_attr("disabled"),
            }
            buttons.append(button_data)

        # Links that look like buttons
        for link in soup.find_all("a", class_=re.compile(r"btn|button", re.I)):
            button_data = {
                "text": link.get_text(strip=True),
                "type": "link-button",
                "href": link.get("href", ""),
                "id": link.get("id", ""),
                "class": link.get("class", []),
            }
            buttons.append(button_data)

        return {"buttons": buttons}

    def _extract_links(self, soup: BeautifulSoup) -> Dict[str, List[Dict[str, Any]]]:
        """Extract all links from the page"""
        links = []

        for link in soup.find_all("a", href=True):
            link_data = {
                "text": link.get_text(strip=True),
                "href": link["href"],
                "id": link.get("id", ""),
                "class": link.get("class", []),
                "target": link.get("target", ""),
                "rel": link.get("rel", []),
            }
            links.append(link_data)

        return {"links": links}

    def _extract_inputs(self, soup: BeautifulSoup) -> Dict[str, List[Dict[str, Any]]]:
        """Extract all input elements from the page"""
        inputs = []

        for input_elem in soup.find_all("input"):
            input_data = {
                "type": input_elem.get("type", "text"),
                "name": input_elem.get("name", ""),
                "id": input_elem.get("id", ""),
                "placeholder": input_elem.get("placeholder", ""),
                "value": input_elem.get("value", ""),
                "required": input_elem.has_attr("required"),
                "disabled": input_elem.has_attr("disabled"),
                "class": input_elem.get("class", []),
            }
            inputs.append(input_data)

        return {"inputs": inputs}

    def _extract_navigation(
        self, soup: BeautifulSoup
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Extract navigation elements"""
        navigation = []

        # Common navigation selectors
        nav_selectors = [
            "nav",
            "nav ul",
            "nav ol",
            ".navbar",
            ".navigation",
            ".menu",
            ".nav-menu",
            ".main-menu",
            ".primary-menu",
        ]

        for selector in nav_selectors:
            nav_elements = soup.select(selector)
            for nav in nav_elements:
                nav_data = {"type": "navigation", "selector": selector, "items": []}

                # Extract navigation items
                for item in nav.find_all(["a", "li"]):
                    if item.name == "a":
                        nav_data["items"].append(
                            {
                                "text": item.get_text(strip=True),
                                "href": item.get("href", ""),
                                "class": item.get("class", []),
                            }
                        )
                    elif item.name == "li":
                        link = item.find("a")
                        if link:
                            nav_data["items"].append(
                                {
                                    "text": link.get_text(strip=True),
                                    "href": link.get("href", ""),
                                    "class": link.get("class", []),
                                }
                            )

                if nav_data["items"]:
                    navigation.append(nav_data)

        return {"navigation": navigation}

    def _extract_css_info(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """Extract CSS information"""
        css_info = {"stylesheets": [], "inline_styles": [], "css_classes": set()}

        # Extract external stylesheets
        for link in soup.find_all("link", rel="stylesheet"):
            css_info["stylesheets"].append(
                {
                    "href": link.get("href", ""),
                    "media": link.get("media", "all"),
                    "type": link.get("type", "text/css"),
                }
            )

        # Extract inline styles
        for style in soup.find_all("style"):
            css_info["inline_styles"].append(style.get_text())

        # Extract CSS classes
        for element in soup.find_all(class_=True):
            if isinstance(element.get("class"), list):
                css_info["css_classes"].update(element.get("class"))

        css_info["css_classes"] = list(css_info["css_classes"])

        return {"css_info": css_info}

    def _extract_js_info(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """Extract JavaScript information"""
        js_info = {"scripts": [], "inline_scripts": [], "event_handlers": []}

        # Extract external scripts
        for script in soup.find_all("script", src=True):
            js_info["scripts"].append(
                {
                    "src": script.get("src", ""),
                    "type": script.get("type", "text/javascript"),
                    "async": script.has_attr("async"),
                    "defer": script.has_attr("defer"),
                }
            )

        # Extract inline scripts
        for script in soup.find_all("script", src=False):
            if script.string:
                js_info["inline_scripts"].append(script.string.strip())

        # Extract event handlers
        for element in soup.find_all(
            attrs=lambda x: x and any(attr.startswith("on") for attr in x.keys())
        ):
            for attr, value in element.attrs.items():
                if attr.startswith("on"):
                    js_info["event_handlers"].append(
                        {"element": element.name, "event": attr, "handler": value}
                    )

        return {"js_info": js_info}

    def _extract_api_calls(self, html_content: str) -> Dict[str, List[str]]:
        """Extract potential API calls from HTML/JS content"""
        api_patterns = {
            "fetch_calls": re.findall(
                r'fetch\s*\(\s*["\']([^"\']+)["\']', html_content
            ),
            "ajax_calls": re.findall(
                r'\.ajax\s*\(\s*{\s*url\s*:\s*["\']([^"\']+)["\']', html_content
            ),
            "axios_calls": re.findall(
                r'axios\.(?:get|post|put|delete)\s*\(\s*["\']([^"\']+)["\']',
                html_content,
            ),
            "xhr_calls": re.findall(
                r'open\s*\(\s*["\'](?:GET|POST|PUT|DELETE)["\']\s*,\s*["\']([^"\']+)["\']',
                html_content,
            ),
        }

        return api_patterns

    def _extract_api_endpoints(
        self, soup: BeautifulSoup, html_content: str
    ) -> List[Dict[str, Any]]:
        """Extract API endpoints from the page"""
        endpoints = []

        # Extract from JavaScript
        api_calls = self._extract_api_calls(html_content)

        for call_type, urls in api_calls.items():
            for url in urls:
                if url.startswith(("http", "/", "./")):
                    endpoints.append(
                        {
                            "url": url,
                            "type": call_type,
                            "method": self._guess_http_method(call_type),
                            "source": "javascript",
                        }
                    )

        # Extract from forms
        for form in soup.find_all("form"):
            action = form.get("action", "")
            method = form.get("method", "GET").upper()

            if action:
                endpoints.append(
                    {
                        "url": action,
                        "type": "form_submission",
                        "method": method,
                        "source": "form",
                    }
                )

        return endpoints

    def _guess_http_method(self, call_type: str) -> str:
        """Guess HTTP method based on call type"""
        method_map = {
            "fetch_calls": "GET",
            "ajax_calls": "POST",
            "axios_calls": "GET",
            "xhr_calls": "GET",
        }
        return method_map.get(call_type, "GET")
