"""
AI-Powered Testing Assistant
Advanced AI capabilities for intelligent test generation and maintenance
"""

import asyncio
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum
import openai
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
import cv2
import numpy as np
from PIL import Image
import pytesseract


class TestComplexity(Enum):
    SIMPLE = "simple"
    MODERATE = "moderate"
    COMPLEX = "complex"


class TestType(Enum):
    FUNCTIONAL = "functional"
    PERFORMANCE = "performance"
    SECURITY = "security"
    ACCESSIBILITY = "accessibility"
    VISUAL = "visual"


@dataclass
class AITestSuggestion:
    test_name: str
    test_type: TestType
    complexity: TestComplexity
    description: str
    code: str
    confidence_score: float
    reasoning: str


@dataclass
class ElementAnalysis:
    element_type: str
    accessibility_score: float
    usability_issues: List[str]
    suggested_improvements: List[str]
    test_recommendations: List[str]


class AITestingAssistant:
    """
    AI-powered testing assistant with advanced capabilities
    """

    def __init__(self, openai_api_key: str, options: Dict[str, Any] = None):
        self.openai_api_key = openai_api_key
        self.options = options or {}
        openai.api_key = openai_api_key

        # Initialize AI models
        self.vision_model = "gpt-4-vision-preview"
        self.code_model = "gpt-4"
        self.analysis_model = "gpt-3.5-turbo"

        # Testing patterns database
        self.test_patterns = self._load_test_patterns()
        self.common_selectors = self._load_common_selectors()

    def _load_test_patterns(self) -> Dict[str, List[str]]:
        """Load common testing patterns for AI reference"""
        return {
            "login_flows": [
                "test_valid_login",
                "test_invalid_credentials",
                "test_empty_fields",
                "test_password_visibility",
                "test_remember_me",
                "test_forgot_password",
            ],
            "form_validation": [
                "test_required_fields",
                "test_field_validation",
                "test_form_submission",
                "test_error_messages",
                "test_success_feedback",
            ],
            "navigation": [
                "test_menu_navigation",
                "test_breadcrumbs",
                "test_back_button",
                "test_url_changes",
                "test_page_loading",
            ],
            "ecommerce": [
                "test_add_to_cart",
                "test_checkout_flow",
                "test_payment_processing",
                "test_order_confirmation",
                "test_inventory_updates",
            ],
        }

    def _load_common_selectors(self) -> Dict[str, str]:
        """Load common element selectors for better AI suggestions"""
        return {
            "login_form": "form[action*='login'], .login-form, #login-form",
            "submit_button": "button[type='submit'], input[type='submit'], .submit-btn",
            "error_message": ".error, .alert-danger, [role='alert']",
            "success_message": ".success, .alert-success, .notification",
            "navigation_menu": "nav, .navbar, .menu, .navigation",
            "search_input": "input[type='search'], .search-input, #search",
            "modal_dialog": ".modal, .dialog, [role='dialog']",
            "loading_spinner": ".loading, .spinner, .loader",
        }

    async def analyze_page_for_testing(
        self, driver: WebDriver, page_url: str
    ) -> Dict[str, Any]:
        """
        Analyze a web page and suggest comprehensive test cases
        """
        try:
            # Capture page screenshot
            screenshot_path = await self._capture_page_screenshot(driver, page_url)

            # Extract page elements and structure
            page_structure = await self._extract_page_structure(driver)

            # Perform AI analysis
            analysis = await self._perform_ai_analysis(
                screenshot_path, page_structure, page_url
            )

            # Generate test suggestions
            test_suggestions = await self._generate_test_suggestions(analysis)

            # Analyze accessibility
            accessibility_analysis = await self._analyze_accessibility(driver)

            # Analyze performance
            performance_analysis = await self._analyze_performance(driver, page_url)

            return {
                "page_url": page_url,
                "analysis_timestamp": asyncio.get_event_loop().time(),
                "page_structure": page_structure,
                "test_suggestions": test_suggestions,
                "accessibility_analysis": accessibility_analysis,
                "performance_analysis": performance_analysis,
                "ai_confidence_score": analysis.get("confidence_score", 0.0),
            }

        except Exception as e:
            print(f"Error analyzing page: {e}")
            return {"error": str(e)}

    async def _capture_page_screenshot(self, driver: WebDriver, page_url: str) -> str:
        """Capture and save page screenshot for AI analysis"""
        screenshot_path = f"screenshots/ai_analysis_{hash(page_url)}.png"
        driver.save_screenshot(screenshot_path)
        return screenshot_path

    async def _extract_page_structure(self, driver: WebDriver) -> Dict[str, Any]:
        """Extract page structure and element information"""
        structure = {
            "title": driver.title,
            "url": driver.current_url,
            "forms": [],
            "buttons": [],
            "links": [],
            "inputs": [],
            "images": [],
            "tables": [],
            "metadata": {},
        }

        # Extract forms
        forms = driver.find_elements(By.TAG_NAME, "form")
        for form in forms:
            form_data = {
                "action": form.get_attribute("action"),
                "method": form.get_attribute("method"),
                "id": form.get_attribute("id"),
                "class": form.get_attribute("class"),
                "inputs": [],
            }

            # Extract form inputs
            inputs = form.find_elements(By.TAG_NAME, "input")
            for input_elem in inputs:
                input_data = {
                    "type": input_elem.get_attribute("type"),
                    "name": input_elem.get_attribute("name"),
                    "placeholder": input_elem.get_attribute("placeholder"),
                    "required": input_elem.get_attribute("required") is not None,
                }
                form_data["inputs"].append(input_data)

            structure["forms"].append(form_data)

        # Extract buttons
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for button in buttons:
            button_data = {
                "text": button.text,
                "type": button.get_attribute("type"),
                "id": button.get_attribute("id"),
                "class": button.get_attribute("class"),
                "onclick": button.get_attribute("onclick"),
            }
            structure["buttons"].append(button_data)

        # Extract links
        links = driver.find_elements(By.TAG_NAME, "a")
        for link in links:
            link_data = {
                "text": link.text,
                "href": link.get_attribute("href"),
                "target": link.get_attribute("target"),
                "class": link.get_attribute("class"),
            }
            structure["links"].append(link_data)

        # Extract page metadata
        structure["metadata"] = {
            "viewport": driver.execute_script(
                "return window.innerWidth + 'x' + window.innerHeight"
            ),
            "user_agent": driver.execute_script("return navigator.userAgent"),
            "cookies_enabled": driver.execute_script("return navigator.cookieEnabled"),
            "local_storage_available": driver.execute_script(
                "return typeof(Storage) !== 'undefined'"
            ),
        }

        return structure

    async def _perform_ai_analysis(
        self, screenshot_path: str, page_structure: Dict, page_url: str
    ) -> Dict[str, Any]:
        """Perform AI analysis on page screenshot and structure"""
        try:
            # Analyze screenshot with vision model
            with open(screenshot_path, "rb") as image_file:
                image_data = image_file.read()

            # Create AI prompt for analysis
            prompt = f"""
            Analyze this web page screenshot and provide comprehensive testing recommendations.
            
            Page URL: {page_url}
            Page Structure: {json.dumps(page_structure, indent=2)}
            
            Please provide:
            1. Page type identification (e-commerce, blog, dashboard, etc.)
            2. Critical user flows to test
            3. Potential usability issues
            4. Accessibility concerns
            5. Security considerations
            6. Performance optimization opportunities
            7. Test case suggestions with confidence scores
            
            Respond in JSON format.
            """

            response = openai.ChatCompletion.create(
                model=self.vision_model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{image_data.hex()}"
                                },
                            },
                        ],
                    }
                ],
                max_tokens=2000,
            )

            analysis = json.loads(response.choices[0].message.content)
            return analysis

        except Exception as e:
            print(f"Error in AI analysis: {e}")
            return {"error": str(e), "confidence_score": 0.0}

    async def _generate_test_suggestions(
        self, analysis: Dict
    ) -> List[AITestSuggestion]:
        """Generate AI-powered test suggestions"""
        suggestions = []

        try:
            prompt = f"""
            Based on this page analysis, generate specific test cases:
            
            Analysis: {json.dumps(analysis, indent=2)}
            
            For each test case, provide:
            1. Test name (descriptive)
            2. Test type (functional, performance, security, accessibility, visual)
            3. Complexity level (simple, moderate, complex)
            4. Description
            5. Python/Selenium code
            6. Confidence score (0.0-1.0)
            7. Reasoning
            
            Generate 5-10 test cases focusing on the most critical functionality.
            """

            response = openai.ChatCompletion.create(
                model=self.code_model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=3000,
            )

            # Parse AI response and create test suggestions
            ai_response = response.choices[0].message.content

            # Extract test cases from response (simplified parsing)
            test_cases = self._parse_test_cases(ai_response)

            for test_case in test_cases:
                suggestion = AITestSuggestion(
                    test_name=test_case.get("test_name", "AI Generated Test"),
                    test_type=TestType(test_case.get("test_type", "functional")),
                    complexity=TestComplexity(test_case.get("complexity", "simple")),
                    description=test_case.get("description", ""),
                    code=test_case.get("code", ""),
                    confidence_score=float(test_case.get("confidence_score", 0.5)),
                    reasoning=test_case.get("reasoning", ""),
                )
                suggestions.append(suggestion)

        except Exception as e:
            print(f"Error generating test suggestions: {e}")

        return suggestions

    async def _analyze_accessibility(self, driver: WebDriver) -> Dict[str, Any]:
        """Analyze page accessibility"""
        accessibility_analysis = {
            "wcag_compliance": {},
            "issues": [],
            "recommendations": [],
            "score": 0.0,
        }

        try:
            # Check for alt text on images
            images = driver.find_elements(By.TAG_NAME, "img")
            images_without_alt = []
            for img in images:
                alt_text = img.get_attribute("alt")
                if not alt_text:
                    images_without_alt.append(img.get_attribute("src"))

            if images_without_alt:
                accessibility_analysis["issues"].append(
                    {
                        "type": "missing_alt_text",
                        "description": f"Images without alt text: {len(images_without_alt)}",
                        "elements": images_without_alt,
                    }
                )

            # Check for proper heading structure
            headings = driver.find_elements(
                By.XPATH, "//h1 | //h2 | //h3 | //h4 | //h5 | //h6"
            )
            heading_structure = []
            for heading in headings:
                heading_structure.append(
                    {
                        "level": heading.tag_name,
                        "text": heading.text[:50],  # First 50 chars
                    }
                )

            accessibility_analysis["heading_structure"] = heading_structure

            # Check for form labels
            inputs = driver.find_elements(By.TAG_NAME, "input")
            inputs_without_labels = []
            for input_elem in inputs:
                input_id = input_elem.get_attribute("id")
                if input_id:
                    label = driver.find_element(By.XPATH, f"//label[@for='{input_id}']")
                    if not label:
                        inputs_without_labels.append(input_id)

            if inputs_without_labels:
                accessibility_analysis["issues"].append(
                    {
                        "type": "missing_labels",
                        "description": f"Inputs without labels: {len(inputs_without_labels)}",
                        "elements": inputs_without_labels,
                    }
                )

            # Calculate accessibility score
            total_issues = len(accessibility_analysis["issues"])
            accessibility_analysis["score"] = max(0.0, 1.0 - (total_issues * 0.1))

        except Exception as e:
            print(f"Error analyzing accessibility: {e}")
            accessibility_analysis["error"] = str(e)

        return accessibility_analysis

    async def _analyze_performance(
        self, driver: WebDriver, page_url: str
    ) -> Dict[str, Any]:
        """Analyze page performance"""
        performance_analysis = {"metrics": {}, "recommendations": [], "score": 0.0}

        try:
            # Get performance metrics
            performance_metrics = driver.execute_script(
                """
                var performance = window.performance;
                var navigation = performance.getEntriesByType('navigation')[0];
                var paint = performance.getEntriesByType('paint');
                
                return {
                    load_time: navigation.loadEventEnd - navigation.navigationStart,
                    dom_ready: navigation.domContentLoadedEventEnd - navigation.navigationStart,
                    first_paint: paint.find(p => p.name === 'first-paint')?.startTime || 0,
                    first_contentful_paint: paint.find(p => p.name === 'first-contentful-paint')?.startTime || 0
                };
            """
            )

            performance_analysis["metrics"] = performance_metrics

            # Analyze resource loading
            resources = driver.execute_script(
                """
                var resources = performance.getEntriesByType('resource');
                return resources.map(r => ({
                    name: r.name,
                    duration: r.duration,
                    size: r.transferSize,
                    type: r.initiatorType
                }));
            """
            )

            # Calculate performance score
            load_time = performance_metrics.get("load_time", 0)
            if load_time < 2000:
                performance_analysis["score"] = 1.0
            elif load_time < 4000:
                performance_analysis["score"] = 0.7
            elif load_time < 6000:
                performance_analysis["score"] = 0.4
            else:
                performance_analysis["score"] = 0.1

            # Generate recommendations
            if load_time > 3000:
                performance_analysis["recommendations"].append(
                    "Page load time is slow. Consider optimizing images and scripts."
                )

            large_resources = [
                r for r in resources if r.get("size", 0) > 1024 * 1024
            ]  # > 1MB
            if large_resources:
                performance_analysis["recommendations"].append(
                    f"Large resources detected: {len(large_resources)} files over 1MB"
                )

        except Exception as e:
            print(f"Error analyzing performance: {e}")
            performance_analysis["error"] = str(e)

        return performance_analysis

    def _parse_test_cases(self, ai_response: str) -> List[Dict[str, Any]]:
        """Parse AI response to extract test cases"""
        # This is a simplified parser - in production, you'd want more robust parsing
        test_cases = []

        try:
            # Try to parse as JSON first
            if ai_response.strip().startswith("{") or ai_response.strip().startswith(
                "["
            ):
                test_cases = json.loads(ai_response)
            else:
                # Parse text format (simplified)
                lines = ai_response.split("\n")
                current_test = {}

                for line in lines:
                    line = line.strip()
                    if line.startswith("Test Name:"):
                        if current_test:
                            test_cases.append(current_test)
                        current_test = {
                            "test_name": line.replace("Test Name:", "").strip()
                        }
                    elif line.startswith("Test Type:"):
                        current_test["test_type"] = (
                            line.replace("Test Type:", "").strip().lower()
                        )
                    elif line.startswith("Complexity:"):
                        current_test["complexity"] = (
                            line.replace("Complexity:", "").strip().lower()
                        )
                    elif line.startswith("Description:"):
                        current_test["description"] = line.replace(
                            "Description:", ""
                        ).strip()
                    elif line.startswith("Confidence:"):
                        current_test["confidence_score"] = float(
                            line.replace("Confidence:", "").strip()
                        )

                if current_test:
                    test_cases.append(current_test)

        except Exception as e:
            print(f"Error parsing test cases: {e}")

        return test_cases

    async def generate_test_code(
        self, test_description: str, page_elements: Dict[str, Any]
    ) -> str:
        """Generate Python/Selenium test code from description"""
        try:
            prompt = f"""
            Generate Python/Selenium test code for this test scenario:
            
            Test Description: {test_description}
            Page Elements: {json.dumps(page_elements, indent=2)}
            
            Requirements:
            1. Use Page Object Model
            2. Include proper waits and error handling
            3. Add assertions
            4. Follow Python best practices
            5. Include comments
            
            Generate a complete test method.
            """

            response = openai.ChatCompletion.create(
                model=self.code_model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1500,
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f"Error generating test code: {e}")
            return f"# Error generating test code: {e}"

    async def optimize_test_suite(
        self, test_results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze test results and suggest optimizations"""
        try:
            prompt = f"""
            Analyze these test results and provide optimization suggestions:
            
            Test Results: {json.dumps(test_results, indent=2)}
            
            Provide:
            1. Performance bottlenecks
            2. Flaky test identification
            3. Test coverage gaps
            4. Optimization recommendations
            5. Maintenance suggestions
            """

            response = openai.ChatCompletion.create(
                model=self.analysis_model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=2000,
            )

            return {"optimization_analysis": response.choices[0].message.content}

        except Exception as e:
            print(f"Error optimizing test suite: {e}")
            return {"error": str(e)}

    async def predict_test_failures(
        self, test_history: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Predict potential test failures based on historical data"""
        try:
            prompt = f"""
            Based on this test execution history, predict which tests are likely to fail:
            
            Test History: {json.dumps(test_history, indent=2)}
            
            For each test, provide:
            1. Failure probability (0.0-1.0)
            2. Risk factors
            3. Mitigation strategies
            4. Priority for investigation
            """

            response = openai.ChatCompletion.create(
                model=self.analysis_model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=2000,
            )

            return {"failure_predictions": response.choices[0].message.content}

        except Exception as e:
            print(f"Error predicting test failures: {e}")
            return {"error": str(e)}
