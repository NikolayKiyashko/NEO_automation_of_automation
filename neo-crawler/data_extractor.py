#!/usr/bin/env python3
"""
NEO Framework - Data Extractor
Extract forms, links, and elements from web pages
"""

import re
from typing import List, Dict, Any, Optional
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup, Tag


class DataExtractor:
    """Extract structured data from web pages"""

    def __init__(self):
        self.form_selectors = ["form", '[role="form"]', ".form", "#form"]

        self.input_selectors = [
            "input",
            "textarea",
            "select",
            'button[type="submit"]',
            'button[type="button"]',
        ]

        self.link_selectors = ["a[href]", "area[href]", "link[href]"]

    def extract_forms(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        """Extract all forms from the page"""
        forms = []

        for form in soup.find_all("form"):
            form_data = self._parse_form(form)
            if form_data:
                forms.append(form_data)

        return forms

    def _parse_form(self, form: Tag) -> Optional[Dict[str, Any]]:
        """Parse a single form element"""
        try:
            form_data = {
                "action": form.get("action", ""),
                "method": form.get("method", "GET").upper(),
                "id": form.get("id", ""),
                "class": form.get("class", []),
                "name": form.get("name", ""),
                "inputs": [],
                "buttons": [],
                "selects": [],
                "textareas": [],
            }

            # Extract inputs
            for input_elem in form.find_all("input"):
                input_data = self._parse_input(input_elem)
                if input_data:
                    form_data["inputs"].append(input_data)

            # Extract textareas
            for textarea in form.find_all("textarea"):
                textarea_data = self._parse_textarea(textarea)
                if textarea_data:
                    form_data["textareas"].append(textarea_data)

            # Extract selects
            for select in form.find_all("select"):
                select_data = self._parse_select(select)
                if select_data:
                    form_data["selects"].append(select_data)

            # Extract buttons
            for button in form.find_all("button"):
                button_data = self._parse_button(button)
                if button_data:
                    form_data["buttons"].append(button_data)

            return form_data

        except Exception as e:
            return None

    def _parse_input(self, input_elem: Tag) -> Optional[Dict[str, Any]]:
        """Parse input element"""
        try:
            return {
                "type": input_elem.get("type", "text"),
                "name": input_elem.get("name", ""),
                "id": input_elem.get("id", ""),
                "class": input_elem.get("class", []),
                "placeholder": input_elem.get("placeholder", ""),
                "value": input_elem.get("value", ""),
                "required": input_elem.has_attr("required"),
                "disabled": input_elem.has_attr("disabled"),
                "readonly": input_elem.has_attr("readonly"),
                "pattern": input_elem.get("pattern", ""),
                "min": input_elem.get("min", ""),
                "max": input_elem.get("max", ""),
                "step": input_elem.get("step", ""),
                "maxlength": input_elem.get("maxlength", ""),
                "minlength": input_elem.get("minlength", ""),
                "autocomplete": input_elem.get("autocomplete", ""),
                "aria_label": input_elem.get("aria-label", ""),
                "aria_describedby": input_elem.get("aria-describedby", ""),
            }
        except Exception:
            return None

    def _parse_textarea(self, textarea: Tag) -> Optional[Dict[str, Any]]:
        """Parse textarea element"""
        try:
            return {
                "name": textarea.get("name", ""),
                "id": textarea.get("id", ""),
                "class": textarea.get("class", []),
                "placeholder": textarea.get("placeholder", ""),
                "required": textarea.has_attr("required"),
                "disabled": textarea.has_attr("disabled"),
                "readonly": textarea.has_attr("readonly"),
                "rows": textarea.get("rows", ""),
                "cols": textarea.get("cols", ""),
                "maxlength": textarea.get("maxlength", ""),
                "minlength": textarea.get("minlength", ""),
                "aria_label": textarea.get("aria-label", ""),
                "aria_describedby": textarea.get("aria-describedby", ""),
            }
        except Exception:
            return None

    def _parse_select(self, select: Tag) -> Optional[Dict[str, Any]]:
        """Parse select element"""
        try:
            options = []
            for option in select.find_all("option"):
                options.append(
                    {
                        "value": option.get("value", ""),
                        "text": option.get_text(strip=True),
                        "selected": option.has_attr("selected"),
                        "disabled": option.has_attr("disabled"),
                    }
                )

            return {
                "name": select.get("name", ""),
                "id": select.get("id", ""),
                "class": select.get("class", []),
                "required": select.has_attr("required"),
                "disabled": select.has_attr("disabled"),
                "multiple": select.has_attr("multiple"),
                "size": select.get("size", ""),
                "options": options,
                "aria_label": select.get("aria-label", ""),
                "aria_describedby": select.get("aria-describedby", ""),
            }
        except Exception:
            return None

    def _parse_button(self, button: Tag) -> Optional[Dict[str, Any]]:
        """Parse button element"""
        try:
            return {
                "type": button.get("type", "button"),
                "name": button.get("name", ""),
                "id": button.get("id", ""),
                "class": button.get("class", []),
                "value": button.get("value", ""),
                "text": button.get_text(strip=True),
                "disabled": button.has_attr("disabled"),
                "form": button.get("form", ""),
                "formaction": button.get("formaction", ""),
                "formmethod": button.get("formmethod", ""),
                "formtarget": button.get("formtarget", ""),
                "aria_label": button.get("aria-label", ""),
                "aria_describedby": button.get("aria-describedby", ""),
            }
        except Exception:
            return None

    def extract_links(self, soup: BeautifulSoup, base_url: str) -> List[str]:
        """Extract all links from the page"""
        links = []

        for link in soup.find_all("a", href=True):
            href = link["href"]
            absolute_url = urljoin(base_url, href)

            # Clean URL
            cleaned_url = self._clean_url(absolute_url)
            if cleaned_url and cleaned_url not in links:
                links.append(cleaned_url)

        return links

    def _clean_url(self, url: str) -> Optional[str]:
        """Clean and validate URL"""
        try:
            parsed = urlparse(url)

            # Skip invalid URLs
            if not parsed.scheme or not parsed.netloc:
                return None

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
                ".jpg",
                ".jpeg",
                ".png",
                ".gif",
                ".svg",
                ".ico",
                ".css",
                ".js",
            ]

            url_lower = url.lower()
            for pattern in skip_patterns:
                if pattern in url_lower:
                    return None

            return url

        except Exception:
            return None

    def extract_elements(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        """Extract interactive elements from the page"""
        elements = []

        # Extract clickable elements
        clickable_selectors = [
            "button",
            "a",
            'input[type="button"]',
            'input[type="submit"]',
            "[onclick]",
            '[role="button"]',
            "[tabindex]",
        ]

        for selector in clickable_selectors:
            for elem in soup.select(selector):
                element_data = self._parse_interactive_element(elem)
                if element_data:
                    elements.append(element_data)

        # Extract form elements
        form_elements = soup.find_all(["input", "textarea", "select"])
        for elem in form_elements:
            element_data = self._parse_form_element(elem)
            if element_data:
                elements.append(element_data)

        return elements

    def _parse_interactive_element(self, elem: Tag) -> Optional[Dict[str, Any]]:
        """Parse interactive element"""
        try:
            return {
                "tag": elem.name,
                "type": elem.get("type", ""),
                "id": elem.get("id", ""),
                "class": elem.get("class", []),
                "text": elem.get_text(strip=True),
                "onclick": elem.get("onclick", ""),
                "role": elem.get("role", ""),
                "tabindex": elem.get("tabindex", ""),
                "aria_label": elem.get("aria-label", ""),
                "aria_describedby": elem.get("aria-describedby", ""),
                "data_attributes": self._extract_data_attributes(elem),
            }
        except Exception:
            return None

    def _parse_form_element(self, elem: Tag) -> Optional[Dict[str, Any]]:
        """Parse form element"""
        try:
            return {
                "tag": elem.name,
                "type": elem.get("type", ""),
                "name": elem.get("name", ""),
                "id": elem.get("id", ""),
                "class": elem.get("class", []),
                "placeholder": elem.get("placeholder", ""),
                "required": elem.has_attr("required"),
                "disabled": elem.has_attr("disabled"),
                "readonly": elem.has_attr("readonly"),
                "aria_label": elem.get("aria-label", ""),
                "aria_describedby": elem.get("aria-describedby", ""),
                "data_attributes": self._extract_data_attributes(elem),
            }
        except Exception:
            return None

    def _extract_data_attributes(self, elem: Tag) -> Dict[str, str]:
        """Extract data-* attributes"""
        data_attrs = {}

        for attr, value in elem.attrs.items():
            if attr.startswith("data-"):
                data_attrs[attr] = value

        return data_attrs

    def extract_metadata(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """Extract page metadata"""
        metadata = {}

        # Title
        title_tag = soup.find("title")
        if title_tag:
            metadata["title"] = title_tag.get_text(strip=True)

        # Meta description
        meta_desc = soup.find("meta", attrs={"name": "description"})
        if meta_desc:
            metadata["description"] = meta_desc.get("content", "")

        # Meta keywords
        meta_keywords = soup.find("meta", attrs={"name": "keywords"})
        if meta_keywords:
            metadata["keywords"] = meta_keywords.get("content", "")

        # Language
        html_tag = soup.find("html")
        if html_tag:
            metadata["language"] = html_tag.get("lang", "")

        # Viewport
        viewport = soup.find("meta", attrs={"name": "viewport"})
        if viewport:
            metadata["viewport"] = viewport.get("content", "")

        return metadata
