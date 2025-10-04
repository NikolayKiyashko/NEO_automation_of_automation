"""
NEO Enhanced Parser - Advanced Data Extraction System

This module provides comprehensive data extraction and analysis capabilities
that work in conjunction with the crawler engine to extract meaningful
information from web pages and applications.
"""

import asyncio
import json
import logging
import re
import time
from typing import Dict, List, Set, Optional, Any, Tuple, Union
from dataclasses import dataclass, asdict
from enum import Enum
from urllib.parse import urljoin, urlparse, parse_qs
import base64
from bs4 import BeautifulSoup, Tag
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import js2py
from PIL import Image
import io

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ParseLevel(Enum):
    """Parsing depth levels"""

    BASIC = "basic"
    STANDARD = "standard"
    DEEP = "deep"
    COMPREHENSIVE = "comprehensive"


class ElementCategory(Enum):
    """Categories of extracted elements"""

    FORM_INPUT = "form_input"
    NAVIGATION = "navigation"
    CONTENT = "content"
    INTERACTION = "interaction"
    DATA_DISPLAY = "data_display"
    MEDIA = "media"
    API_ENDPOINT = "api_endpoint"
    SECURITY = "security"


@dataclass
class ExtractedElement:
    """Detailed information about an extracted element"""

    element_id: str
    element_type: str
    category: ElementCategory
    selector: str
    xpath: str
    attributes: Dict[str, str]
    text_content: str
    html_content: str
    position: Dict[str, int]  # x, y, width, height
    visibility: bool
    interactable: bool
    validation_rules: List[str]
    data_attributes: Dict[str, str]
    javascript_handlers: List[str]
    css_classes: List[str]
    parent_elements: List[str]
    child_elements: List[str]
    url: str
    page_title: str
    extraction_timestamp: str
    confidence_score: float
    metadata: Dict[str, Any]


@dataclass
class FormAnalysis:
    """Comprehensive form analysis"""

    form_id: str
    form_action: str
    form_method: str
    form_enctype: str
    input_fields: List[ExtractedElement]
    validation_patterns: List[str]
    submission_handlers: List[str]
    csrf_protection: bool
    file_uploads: bool
    multi_part: bool
    ajax_submission: bool
    success_patterns: List[str]
    error_patterns: List[str]
    field_dependencies: Dict[str, List[str]]


@dataclass
class APIEndpoint:
    """Discovered API endpoint information"""

    endpoint_id: str
    url: str
    method: str
    parameters: Dict[str, Any]
    headers: Dict[str, str]
    response_format: str
    authentication_required: bool
    rate_limiting: Optional[Dict[str, Any]]
    documentation_url: Optional[str]
    example_payload: Optional[Dict[str, Any]]
    example_response: Optional[Dict[str, Any]]


@dataclass
class InteractionPattern:
    """User interaction patterns"""

    pattern_id: str
    trigger_element: str
    trigger_event: str
    target_element: str
    action_type: str
    data_flow: List[str]
    state_changes: List[str]
    side_effects: List[str]
    success_indicators: List[str]
    error_conditions: List[str]


@dataclass
class ParseResult:
    """Complete parsing result"""

    url: str
    parse_level: ParseLevel
    elements: List[ExtractedElement]
    forms: List[FormAnalysis]
    api_endpoints: List[APIEndpoint]
    interaction_patterns: List[InteractionPattern]
    content_analysis: Dict[str, Any]
    performance_metrics: Dict[str, float]
    accessibility_score: float
    seo_analysis: Dict[str, Any]
    security_analysis: Dict[str, Any]
    error_messages: List[str]
    parse_timestamp: str
    total_elements: int
    success_rate: float


class EnhancedParser:
    """Advanced web page parser with comprehensive extraction capabilities"""

    def __init__(self, parse_level: ParseLevel = ParseLevel.STANDARD):
        self.parse_level = parse_level
        self.driver = None
        self.session = None
        self.extracted_elements: List[ExtractedElement] = []
        self.form_analyses: List[FormAnalysis] = []
        self.api_endpoints: List[APIEndpoint] = []
        self.interaction_patterns: List[InteractionPattern] = []

        # Initialize patterns and rules
        self.validation_patterns = self._load_validation_patterns()
        self.interaction_patterns_db = self._load_interaction_patterns()
        self.api_patterns = self._load_api_patterns()

    def _load_validation_patterns(self) -> Dict[str, List[str]]:
        """Load validation patterns for different input types"""
        return {
            "email": [r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"],
            "phone": [r"\+?[\d\s\-\(\)]{10,}", r"\(\d{3}\)\s?\d{3}-\d{4}"],
            "url": [r"https?://[^\s]+"],
            "credit_card": [r"\d{4}[\s\-]?\d{4}[\s\-]?\d{4}[\s\-]?\d{4}"],
            "ssn": [r"\d{3}-\d{2}-\d{4}"],
            "date": [r"\d{1,2}/\d{1,2}/\d{4}", r"\d{4}-\d{2}-\d{2}"],
            "zip_code": [r"\d{5}(-\d{4})?"],
            "password": [
                r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
            ],
        }

    def _load_interaction_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Load known interaction patterns"""
        return {
            "modal_dialog": {
                "trigger_selectors": [
                    ".modal-trigger",
                    '[data-toggle="modal"]',
                    ".btn-modal",
                ],
                "modal_selectors": [".modal", ".dialog", ".popup"],
                "close_selectors": [".modal-close", ".dialog-close", ".btn-close"],
            },
            "dropdown_menu": {
                "trigger_selectors": [".dropdown-toggle", ".menu-trigger"],
                "menu_selectors": [".dropdown-menu", ".menu-list"],
                "item_selectors": [".dropdown-item", ".menu-item"],
            },
            "tabs": {
                "tab_selectors": [".tab", ".nav-tab"],
                "content_selectors": [".tab-content", ".tab-pane"],
                "active_class": "active",
            },
            "accordion": {
                "trigger_selectors": [".accordion-header", ".accordion-toggle"],
                "content_selectors": [".accordion-content", ".accordion-body"],
                "active_class": "active",
            },
        }

    def _load_api_patterns(self) -> Dict[str, List[str]]:
        """Load API endpoint patterns"""
        return {
            "rest_api": [r"/api/v\d+/", r"/api/", r"/rest/"],
            "graphql": [r"/graphql", r"/query", r"/mutate"],
            "ajax": [r"/ajax/", r"/xhr/", r"/async/"],
            "webhook": [r"/webhook/", r"/callback/", r"/notify/"],
            "websocket": [r"/ws/", r"/socket/", r"/stream/"],
        }

    async def parse_page(self, url: str, driver: webdriver.Chrome) -> ParseResult:
        """
        Perform comprehensive page parsing

        Args:
            url: URL to parse
            driver: Selenium WebDriver instance

        Returns:
            ParseResult with comprehensive page information
        """
        logger.info(f"Starting enhanced parsing for: {url}")

        self.driver = driver
        start_time = time.time()

        try:
            # Navigate to page
            self.driver.get(url)

            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

            # Perform parsing based on level
            if self.parse_level in [
                ParseLevel.STANDARD,
                ParseLevel.DEEP,
                ParseLevel.COMPREHENSIVE,
            ]:
                await self._extract_elements()
                await self._analyze_forms()
                await self._discover_api_endpoints()

            if self.parse_level in [ParseLevel.DEEP, ParseLevel.COMPREHENSIVE]:
                await self._analyze_interactions()
                await self._perform_content_analysis()
                await self._analyze_accessibility()

            if self.parse_level == ParseLevel.COMPREHENSIVE:
                await self._analyze_security()
                await self._perform_seo_analysis()
                await self._analyze_performance()

            # Calculate metrics
            parse_time = time.time() - start_time
            success_rate = len(self.extracted_elements) / max(
                len(self.extracted_elements), 1
            )

            result = ParseResult(
                url=url,
                parse_level=self.parse_level,
                elements=self.extracted_elements.copy(),
                forms=self.form_analyses.copy(),
                api_endpoints=self.api_endpoints.copy(),
                interaction_patterns=self.interaction_patterns.copy(),
                content_analysis=self._get_content_analysis(),
                performance_metrics={
                    "parse_time": parse_time,
                    "elements_per_second": len(self.extracted_elements) / parse_time,
                    "page_load_time": parse_time,
                },
                accessibility_score=self._calculate_accessibility_score(),
                seo_analysis=self._get_seo_analysis(),
                security_analysis=self._get_security_analysis(),
                error_messages=[],
                parse_timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
                total_elements=len(self.extracted_elements),
                success_rate=success_rate,
            )

            logger.info(
                f"Enhanced parsing completed for {url}: {len(self.extracted_elements)} elements extracted"
            )
            return result

        except Exception as e:
            logger.error(f"Enhanced parsing failed for {url}: {str(e)}")
            return ParseResult(
                url=url,
                parse_level=self.parse_level,
                elements=[],
                forms=[],
                api_endpoints=[],
                interaction_patterns=[],
                content_analysis={},
                performance_metrics={},
                accessibility_score=0.0,
                seo_analysis={},
                security_analysis={},
                error_messages=[str(e)],
                parse_timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
                total_elements=0,
                success_rate=0.0,
            )

    async def _extract_elements(self):
        """Extract all interactive and meaningful elements"""
        try:
            # Get page source
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, "html.parser")

            # Extract different types of elements
            await self._extract_form_elements(soup)
            await self._extract_navigation_elements(soup)
            await self._extract_content_elements(soup)
            await self._extract_interactive_elements(soup)
            await self._extract_data_elements(soup)

        except Exception as e:
            logger.warning(f"Error extracting elements: {e}")

    async def _extract_form_elements(self, soup: BeautifulSoup):
        """Extract form-related elements"""
        try:
            # Extract forms
            forms = soup.find_all("form")
            for form in forms:
                form_element = await self._create_element_from_soup(
                    form, ElementCategory.FORM_INPUT
                )
                self.extracted_elements.append(form_element)

            # Extract individual form inputs
            inputs = soup.find_all("input")
            for input_elem in inputs:
                element = await self._create_element_from_soup(
                    input_elem, ElementCategory.FORM_INPUT
                )
                self.extracted_elements.append(element)

            # Extract textareas
            textareas = soup.find_all("textarea")
            for textarea in textareas:
                element = await self._create_element_from_soup(
                    textarea, ElementCategory.FORM_INPUT
                )
                self.extracted_elements.append(element)

            # Extract selects
            selects = soup.find_all("select")
            for select in selects:
                element = await self._create_element_from_soup(
                    select, ElementCategory.FORM_INPUT
                )
                self.extracted_elements.append(element)

        except Exception as e:
            logger.warning(f"Error extracting form elements: {e}")

    async def _extract_navigation_elements(self, soup: BeautifulSoup):
        """Extract navigation elements"""
        try:
            # Extract navigation menus
            nav_elements = soup.find_all(["nav", "ul", "ol"])
            for nav in nav_elements:
                if self._is_navigation_element(nav):
                    element = await self._create_element_from_soup(
                        nav, ElementCategory.NAVIGATION
                    )
                    self.extracted_elements.append(element)

            # Extract links
            links = soup.find_all("a", href=True)
            for link in links:
                element = await self._create_element_from_soup(
                    link, ElementCategory.NAVIGATION
                )
                self.extracted_elements.append(element)

        except Exception as e:
            logger.warning(f"Error extracting navigation elements: {e}")

    async def _extract_content_elements(self, soup: BeautifulSoup):
        """Extract content elements"""
        try:
            # Extract headings
            headings = soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])
            for heading in headings:
                element = await self._create_element_from_soup(
                    heading, ElementCategory.CONTENT
                )
                self.extracted_elements.append(element)

            # Extract paragraphs
            paragraphs = soup.find_all("p")
            for paragraph in paragraphs:
                if (
                    len(paragraph.get_text(strip=True)) > 50
                ):  # Only meaningful paragraphs
                    element = await self._create_element_from_soup(
                        paragraph, ElementCategory.CONTENT
                    )
                    self.extracted_elements.append(element)

            # Extract lists
            lists = soup.find_all(["ul", "ol"])
            for list_elem in lists:
                element = await self._create_element_from_soup(
                    list_elem, ElementCategory.CONTENT
                )
                self.extracted_elements.append(element)

        except Exception as e:
            logger.warning(f"Error extracting content elements: {e}")

    async def _extract_interactive_elements(self, soup: BeautifulSoup):
        """Extract interactive elements"""
        try:
            # Extract buttons
            buttons = soup.find_all(
                [
                    "button",
                    'input[type="button"]',
                    'input[type="submit"]',
                    'input[type="reset"]',
                ]
            )
            for button in buttons:
                element = await self._create_element_from_soup(
                    button, ElementCategory.INTERACTION
                )
                self.extracted_elements.append(element)

            # Extract clickable divs/spans
            clickable_elements = soup.find_all(["div", "span"], {"onclick": True})
            for elem in clickable_elements:
                element = await self._create_element_from_soup(
                    elem, ElementCategory.INTERACTION
                )
                self.extracted_elements.append(element)

        except Exception as e:
            logger.warning(f"Error extracting interactive elements: {e}")

    async def _extract_data_elements(self, soup: BeautifulSoup):
        """Extract data display elements"""
        try:
            # Extract tables
            tables = soup.find_all("table")
            for table in tables:
                element = await self._create_element_from_soup(
                    table, ElementCategory.DATA_DISPLAY
                )
                self.extracted_elements.append(element)

            # Extract data containers
            data_containers = soup.find_all(["div", "section"], {"data-": True})
            for container in data_containers:
                if self._is_data_container(container):
                    element = await self._create_element_from_soup(
                        container, ElementCategory.DATA_DISPLAY
                    )
                    self.extracted_elements.append(element)

        except Exception as e:
            logger.warning(f"Error extracting data elements: {e}")

    async def _create_element_from_soup(
        self, soup_element: Tag, category: ElementCategory
    ) -> ExtractedElement:
        """Create ExtractedElement from BeautifulSoup element"""
        try:
            # Generate unique ID
            element_id = f"{category.value}_{len(self.extracted_elements)}"

            # Get basic attributes
            attributes = soup_element.attrs.copy() if soup_element.attrs else {}

            # Generate selectors
            selector = self._generate_css_selector(soup_element)
            xpath = self._generate_xpath(soup_element)

            # Get text content
            text_content = soup_element.get_text(strip=True)

            # Get HTML content (limited)
            html_content = str(soup_element)[:1000]  # Limit size

            # Get position (if available via Selenium)
            position = await self._get_element_position(soup_element)

            # Check visibility and interactability
            visibility = await self._is_element_visible(soup_element)
            interactable = await self._is_element_interactable(soup_element)

            # Extract validation rules
            validation_rules = self._extract_validation_rules(soup_element)

            # Extract data attributes
            data_attributes = self._extract_data_attributes(soup_element)

            # Extract JavaScript handlers
            js_handlers = self._extract_javascript_handlers(soup_element)

            # Get CSS classes
            css_classes = soup_element.get("class", [])

            # Get parent and child elements
            parent_elements = [
                str(parent.name) for parent in soup_element.parents if parent.name
            ]
            child_elements = [
                str(child.name)
                for child in soup_element.children
                if hasattr(child, "name") and child.name
            ]

            # Calculate confidence score
            confidence_score = self._calculate_element_confidence(
                soup_element, category
            )

            return ExtractedElement(
                element_id=element_id,
                element_type=soup_element.name,
                category=category,
                selector=selector,
                xpath=xpath,
                attributes=attributes,
                text_content=text_content,
                html_content=html_content,
                position=position,
                visibility=visibility,
                interactable=interactable,
                validation_rules=validation_rules,
                data_attributes=data_attributes,
                javascript_handlers=js_handlers,
                css_classes=css_classes,
                parent_elements=parent_elements,
                child_elements=child_elements,
                url=self.driver.current_url if self.driver else "",
                page_title=self.driver.title if self.driver else "",
                extraction_timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
                confidence_score=confidence_score,
                metadata={},
            )

        except Exception as e:
            logger.warning(f"Error creating element from soup: {e}")
            # Return minimal element
            return ExtractedElement(
                element_id=f"error_{len(self.extracted_elements)}",
                element_type=(
                    soup_element.name if hasattr(soup_element, "name") else "unknown"
                ),
                category=category,
                selector="",
                xpath="",
                attributes={},
                text_content="",
                html_content="",
                position={},
                visibility=False,
                interactable=False,
                validation_rules=[],
                data_attributes={},
                javascript_handlers=[],
                css_classes=[],
                parent_elements=[],
                child_elements=[],
                url="",
                page_title="",
                extraction_timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
                confidence_score=0.0,
                metadata={"error": str(e)},
            )

    def _generate_css_selector(self, element: Tag) -> str:
        """Generate CSS selector for element"""
        try:
            # Try ID first
            if element.get("id"):
                return f"#{element['id']}"

            # Try class combination
            if element.get("class"):
                classes = ".".join(element["class"])
                return f".{classes}"

            # Try attribute selector
            if element.get("name"):
                return f"{element.name}[name='{element['name']}']"

            # Fallback to tag name
            return element.name

        except Exception:
            return element.name if hasattr(element, "name") else "unknown"

    def _generate_xpath(self, element: Tag) -> str:
        """Generate XPath for element"""
        try:
            # Try ID first
            if element.get("id"):
                return f"//*[@id='{element['id']}']"

            # Try name attribute
            if element.get("name"):
                return f"//{element.name}[@name='{element['name']}']"

            # Try class
            if element.get("class"):
                classes = " and ".join(
                    [f"contains(@class, '{cls}')" for cls in element["class"]]
                )
                return f"//{element.name}[{classes}]"

            # Fallback
            return f"//{element.name}"

        except Exception:
            return f"//{element.name}" if hasattr(element, "name") else "//unknown"

    async def _get_element_position(self, element: Tag) -> Dict[str, int]:
        """Get element position using Selenium"""
        try:
            if not self.driver:
                return {"x": 0, "y": 0, "width": 0, "height": 0}

            # Try to find element by various selectors
            selenium_element = None

            # Try by ID
            if element.get("id"):
                try:
                    selenium_element = self.driver.find_element(By.ID, element["id"])
                except NoSuchElementException:
                    pass

            # Try by CSS selector
            if not selenium_element:
                try:
                    selector = self._generate_css_selector(element)
                    selenium_element = self.driver.find_element(
                        By.CSS_SELECTOR, selector
                    )
                except NoSuchElementException:
                    pass

            if selenium_element:
                location = selenium_element.location
                size = selenium_element.size
                return {
                    "x": location["x"],
                    "y": location["y"],
                    "width": size["width"],
                    "height": size["height"],
                }

        except Exception as e:
            logger.warning(f"Error getting element position: {e}")

        return {"x": 0, "y": 0, "width": 0, "height": 0}

    async def _is_element_visible(self, element: Tag) -> bool:
        """Check if element is visible"""
        try:
            if not self.driver:
                return True  # Assume visible if no driver

            # Check CSS visibility
            if element.get("style") and "display:none" in element.get("style", ""):
                return False

            if element.get("style") and "visibility:hidden" in element.get("style", ""):
                return False

            # Try to find element and check visibility
            try:
                selector = self._generate_css_selector(element)
                selenium_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                return selenium_element.is_displayed()
            except NoSuchElementException:
                return False

        except Exception as e:
            logger.warning(f"Error checking element visibility: {e}")
            return True  # Default to visible

    async def _is_element_interactable(self, element: Tag) -> bool:
        """Check if element is interactable"""
        try:
            # Check if element is a form element
            if element.name in ["input", "button", "select", "textarea"]:
                return True

            # Check for click handlers
            if element.get("onclick"):
                return True

            # Check for data attributes that suggest interactivity
            interactive_attrs = [
                "data-toggle",
                "data-target",
                "data-dismiss",
                "data-bs-toggle",
            ]
            if any(attr in element.attrs for attr in interactive_attrs):
                return True

            # Check for specific classes that suggest interactivity
            interactive_classes = ["btn", "button", "clickable", "interactive"]
            element_classes = element.get("class", [])
            if any(cls in interactive_classes for cls in element_classes):
                return True

            return False

        except Exception as e:
            logger.warning(f"Error checking element interactability: {e}")
            return False

    def _extract_validation_rules(self, element: Tag) -> List[str]:
        """Extract validation rules from element"""
        rules = []

        try:
            # Check HTML5 validation attributes
            validation_attrs = [
                "required",
                "pattern",
                "min",
                "max",
                "minlength",
                "maxlength",
            ]
            for attr in validation_attrs:
                if element.get(attr):
                    rules.append(f"{attr}: {element[attr]}")

            # Check input type
            if element.name == "input" and element.get("type"):
                input_type = element["type"]
                if input_type in self.validation_patterns:
                    rules.append(f"type_validation: {input_type}")

            # Check custom validation attributes
            if element.get("data-validation"):
                rules.append(f"custom: {element['data-validation']}")

        except Exception as e:
            logger.warning(f"Error extracting validation rules: {e}")

        return rules

    def _extract_data_attributes(self, element: Tag) -> Dict[str, str]:
        """Extract data attributes from element"""
        data_attrs = {}

        try:
            if element.attrs:
                for attr, value in element.attrs.items():
                    if attr.startswith("data-"):
                        data_attrs[attr] = str(value)

        except Exception as e:
            logger.warning(f"Error extracting data attributes: {e}")

        return data_attrs

    def _extract_javascript_handlers(self, element: Tag) -> List[str]:
        """Extract JavaScript event handlers from element"""
        handlers = []

        try:
            if element.attrs:
                js_events = [
                    "onclick",
                    "onchange",
                    "onsubmit",
                    "onload",
                    "onmouseover",
                    "onmouseout",
                ]
                for event in js_events:
                    if element.get(event):
                        handlers.append(f"{event}: {element[event]}")

        except Exception as e:
            logger.warning(f"Error extracting JavaScript handlers: {e}")

        return handlers

    def _calculate_element_confidence(
        self, element: Tag, category: ElementCategory
    ) -> float:
        """Calculate confidence score for element extraction"""
        try:
            confidence = 0.5  # Base confidence

            # Increase confidence for elements with IDs
            if element.get("id"):
                confidence += 0.2

            # Increase confidence for elements with names
            if element.get("name"):
                confidence += 0.1

            # Increase confidence for elements with classes
            if element.get("class"):
                confidence += 0.1

            # Increase confidence for form elements
            if element.name in ["input", "button", "select", "textarea"]:
                confidence += 0.1

            # Increase confidence for visible elements
            if not element.get("style") or "display:none" not in element.get(
                "style", ""
            ):
                confidence += 0.1

            return min(confidence, 1.0)

        except Exception as e:
            logger.warning(f"Error calculating element confidence: {e}")
            return 0.5

    def _is_navigation_element(self, element: Tag) -> bool:
        """Check if element is likely a navigation element"""
        try:
            # Check for navigation-related classes
            nav_classes = ["nav", "menu", "navigation", "navbar", "sidebar"]
            element_classes = element.get("class", [])

            if any(
                nav_cls in " ".join(element_classes).lower() for nav_cls in nav_classes
            ):
                return True

            # Check for navigation role
            if element.get("role") == "navigation":
                return True

            # Check for nav tag
            if element.name == "nav":
                return True

            return False

        except Exception as e:
            logger.warning(f"Error checking navigation element: {e}")
            return False

    def _is_data_container(self, element: Tag) -> bool:
        """Check if element is a data container"""
        try:
            # Check for data-related attributes
            data_attrs = [
                attr for attr in element.attrs.keys() if attr.startswith("data-")
            ]
            if len(data_attrs) >= 2:  # Multiple data attributes suggest data container
                return True

            # Check for data-related classes
            data_classes = ["data", "table", "list", "grid", "feed"]
            element_classes = element.get("class", [])

            if any(
                data_cls in " ".join(element_classes).lower()
                for data_cls in data_classes
            ):
                return True

            return False

        except Exception as e:
            logger.warning(f"Error checking data container: {e}")
            return False

    async def _analyze_forms(self):
        """Analyze forms for comprehensive information"""
        try:
            forms = [
                elem for elem in self.extracted_elements if elem.element_type == "form"
            ]

            for form_element in forms:
                form_analysis = await self._create_form_analysis(form_element)
                self.form_analyses.append(form_analysis)

        except Exception as e:
            logger.warning(f"Error analyzing forms: {e}")

    async def _create_form_analysis(
        self, form_element: ExtractedElement
    ) -> FormAnalysis:
        """Create comprehensive form analysis"""
        try:
            # Get form attributes
            form_action = form_element.attributes.get("action", "")
            form_method = form_element.attributes.get("method", "GET").upper()
            form_enctype = form_element.attributes.get(
                "enctype", "application/x-www-form-urlencoded"
            )

            # Find form inputs
            input_fields = [
                elem
                for elem in self.extracted_elements
                if elem.element_type in ["input", "textarea", "select"]
                and elem.parent_elements
                and "form" in elem.parent_elements
            ]

            # Analyze validation patterns
            validation_patterns = []
            for field in input_fields:
                validation_patterns.extend(field.validation_rules)

            # Check for CSRF protection
            csrf_protection = any(
                "csrf" in str(field.attributes).lower()
                or "token" in str(field.attributes).lower()
                for field in input_fields
            )

            # Check for file uploads
            file_uploads = any(
                field.attributes.get("type") == "file" for field in input_fields
            )

            # Check for multipart encoding
            multipart = form_enctype == "multipart/form-data"

            return FormAnalysis(
                form_id=form_element.element_id,
                form_action=form_action,
                form_method=form_method,
                form_enctype=form_enctype,
                input_fields=input_fields,
                validation_patterns=validation_patterns,
                submission_handlers=form_element.javascript_handlers,
                csrf_protection=csrf_protection,
                file_uploads=file_uploads,
                multi_part=multipart,
                ajax_submission=False,  # Would need JavaScript analysis
                success_patterns=[],
                error_patterns=[],
                field_dependencies={},
            )

        except Exception as e:
            logger.warning(f"Error creating form analysis: {e}")
            return FormAnalysis(
                form_id=form_element.element_id,
                form_action="",
                form_method="GET",
                form_enctype="",
                input_fields=[],
                validation_patterns=[],
                submission_handlers=[],
                csrf_protection=False,
                file_uploads=False,
                multi_part=False,
                ajax_submission=False,
                success_patterns=[],
                error_patterns=[],
                field_dependencies={},
            )

    async def _discover_api_endpoints(self):
        """Discover API endpoints from the page"""
        try:
            if not self.driver:
                return

            # Analyze JavaScript for API calls
            api_endpoints = await self._extract_api_from_javascript()
            self.api_endpoints.extend(api_endpoints)

            # Analyze forms for API submissions
            form_apis = await self._extract_api_from_forms()
            self.api_endpoints.extend(form_apis)

        except Exception as e:
            logger.warning(f"Error discovering API endpoints: {e}")

    async def _extract_api_from_javascript(self) -> List[APIEndpoint]:
        """Extract API endpoints from JavaScript"""
        endpoints = []

        try:
            # Execute JavaScript to find API calls
            js_code = """
                var apiCalls = [];
                var scripts = document.querySelectorAll('script');
                
                scripts.forEach(function(script) {
                    if (script.textContent) {
                        // Look for fetch, XMLHttpRequest, axios calls
                        var fetchMatches = script.textContent.match(/fetch\s*\(\s*['"`]([^'"`]+)['"`]/g);
                        var xhrMatches = script.textContent.match(/\.open\s*\(\s*['"`]([^'"`]+)['"`]\s*,\s*['"`]([^'"`]+)['"`]/g);
                        var axiosMatches = script.textContent.match(/axios\.[a-z]+\s*\(\s*['"`]([^'"`]+)['"`]/g);
                        
                        if (fetchMatches) apiCalls = apiCalls.concat(fetchMatches);
                        if (xhrMatches) apiCalls = apiCalls.concat(xhrMatches);
                        if (axiosMatches) apiCalls = apiCalls.concat(axiosMatches);
                    }
                });
                
                return apiCalls;
            """

            api_calls = self.driver.execute_script(js_code)

            for i, call in enumerate(api_calls):
                endpoint = APIEndpoint(
                    endpoint_id=f"js_api_{i}",
                    url=call,
                    method="GET",  # Default, would need more analysis
                    parameters={},
                    headers={},
                    response_format="json",  # Default
                    authentication_required=False,
                    rate_limiting=None,
                    documentation_url=None,
                    example_payload=None,
                    example_response=None,
                )
                endpoints.append(endpoint)

        except Exception as e:
            logger.warning(f"Error extracting API from JavaScript: {e}")

        return endpoints

    async def _extract_api_from_forms(self) -> List[APIEndpoint]:
        """Extract API endpoints from forms"""
        endpoints = []

        try:
            for form in self.form_analyses:
                if form.form_action and any(
                    pattern in form.form_action
                    for pattern in ["/api/", "/rest/", "/ajax/"]
                ):
                    endpoint = APIEndpoint(
                        endpoint_id=f"form_api_{form.form_id}",
                        url=form.form_action,
                        method=form.form_method,
                        parameters={},
                        headers={},
                        response_format="form",  # Form submission
                        authentication_required=form.csrf_protection,
                        rate_limiting=None,
                        documentation_url=None,
                        example_payload=None,
                        example_response=None,
                    )
                    endpoints.append(endpoint)

        except Exception as e:
            logger.warning(f"Error extracting API from forms: {e}")

        return endpoints

    async def _analyze_interactions(self):
        """Analyze user interaction patterns"""
        # This would involve more complex analysis of JavaScript and user flows
        # For now, we'll create a placeholder implementation
        pass

    async def _perform_content_analysis(self):
        """Perform content analysis"""
        # This would involve analyzing text content, structure, etc.
        # For now, we'll create a placeholder implementation
        pass

    async def _analyze_accessibility(self):
        """Analyze accessibility features"""
        # This would involve checking for accessibility features
        # For now, we'll create a placeholder implementation
        pass

    async def _analyze_security(self):
        """Analyze security aspects"""
        # This would involve security analysis
        # For now, we'll create a placeholder implementation
        pass

    async def _perform_seo_analysis(self):
        """Perform SEO analysis"""
        # This would involve SEO analysis
        # For now, we'll create a placeholder implementation
        pass

    async def _analyze_performance(self):
        """Analyze performance metrics"""
        # This would involve performance analysis
        # For now, we'll create a placeholder implementation
        pass

    def _get_content_analysis(self) -> Dict[str, Any]:
        """Get content analysis results"""
        return {
            "total_text_length": sum(
                len(elem.text_content) for elem in self.extracted_elements
            ),
            "heading_structure": {},
            "content_quality": "medium",
            "language": "en",
        }

    def _calculate_accessibility_score(self) -> float:
        """Calculate accessibility score"""
        # Placeholder implementation
        return 0.75

    def _get_seo_analysis(self) -> Dict[str, Any]:
        """Get SEO analysis results"""
        return {
            "meta_tags": {},
            "heading_structure": {},
            "internal_links": 0,
            "external_links": 0,
            "images_without_alt": 0,
        }

    def _get_security_analysis(self) -> Dict[str, Any]:
        """Get security analysis results"""
        return {
            "forms_with_csrf": len(
                [f for f in self.form_analyses if f.csrf_protection]
            ),
            "insecure_forms": 0,
            "mixed_content": False,
            "security_headers": {},
        }


# Example usage
if __name__ == "__main__":

    async def test_enhanced_parser():
        """Test the enhanced parser"""
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options

        # Setup driver
        options = Options()
        options.add_argument("--headless")
        driver = webdriver.Chrome(options=options)

        try:
            parser = EnhancedParser(ParseLevel.COMPREHENSIVE)
            result = await parser.parse_page("https://example.com", driver)

            print(f"Parse Status: {result.parse_level}")
            print(f"Elements Extracted: {result.total_elements}")
            print(f"Forms Analyzed: {len(result.forms)}")
            print(f"API Endpoints: {len(result.api_endpoints)}")
            print(f"Accessibility Score: {result.accessibility_score}")

        finally:
            driver.quit()

    # Run test
    asyncio.run(test_enhanced_parser())
