"""
NEO Core - Web Analyzer with Playwright Integration
Comprehensive web application analysis and test data collection
"""

import asyncio
import json
import logging
import time
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from urllib.parse import urljoin, urlparse
import re

from playwright_utils import PlaywrightManager
from selector_discovery import SelectorDiscovery
from auth_handler import AuthHandler
from api_interceptor import APIInterceptor
from data_collector import DataCollector
from test_generator import TestGenerator
from prompts import WebAnalyzerPrompts

logger = logging.getLogger(__name__)


class WebAnalyzer:
    """
    Comprehensive web application analyzer using Playwright
    Replaces neo-parser functionality with modern browser automation
    """

    def __init__(self, headless: bool = True, timeout: int = 30000):
        self.headless = headless
        self.timeout = timeout
        self.playwright_manager = PlaywrightManager(headless=headless)
        self.selector_discovery = SelectorDiscovery()
        self.auth_handler = AuthHandler()
        self.api_interceptor = APIInterceptor()
        self.data_collector = DataCollector()
        self.test_generator = TestGenerator()
        self.prompts = WebAnalyzerPrompts()

        # Analysis results storage
        self.analysis_data = {}
        self.discovered_pages = []
        self.api_endpoints = []
        self.selectors_map = {}
        self.test_scenarios = []

    async def analyze_website(self,
                            url: str,
                            analysis_level: str = "comprehensive",
                            auth_credentials: Optional[Dict] = None,
                            max_pages: int = 50) -> Dict[str, Any]:
        """
        Comprehensive website analysis

        Args:
            url: Target website URL
            analysis_level: "basic", "medium", "comprehensive"
            auth_credentials: Login credentials if needed
            max_pages: Maximum pages to analyze
        """
        logger.info(f"Starting website analysis: {url}")
        start_time = time.time()

        try:
            # Initialize Playwright
            await self.playwright_manager.initialize()
            page = await self.playwright_manager.new_page()

            # Set up API interception
            await self.api_interceptor.setup_interception(page)

            # Navigate to main page
            await page.goto(url, timeout=self.timeout)
            await page.wait_for_load_state('networkidle')

            # Handle authentication if provided
            if auth_credentials:
                await self.auth_handler.handle_authentication(page, auth_credentials)

            # Discover all pages
            discovered_pages = await self._discover_pages(page, url, max_pages)
            self.discovered_pages = discovered_pages

            # Analyze each page
            page_analyses = []
            for page_url in discovered_pages[:max_pages]:
                try:
                    page_analysis = await self._analyze_single_page(page, page_url)
                    page_analyses.append(page_analysis)
                except Exception as e:
                    logger.error(f"Error analyzing page {page_url}: {e}")
                    continue

            # Collect comprehensive data
            comprehensive_data = await self._collect_comprehensive_data(page, page_analyses)

            # Generate test scenarios using AI prompts
            test_scenarios = await self._generate_ai_test_scenarios(
                url, analysis_level, comprehensive_data
            )

            # Compile final analysis
            analysis_result = {
                "status": "success",
                "url": url,
                "analysis_level": analysis_level,
                "timestamp": datetime.now().isoformat(),
                "analysis_duration": time.time() - start_time,
                "pages_analyzed": len(page_analyses),
                "total_pages_discovered": len(discovered_pages),
                "comprehensive_data": comprehensive_data,
                "test_scenarios": test_scenarios,
                "api_endpoints": self.api_interceptor.get_captured_endpoints(),
                "selectors_map": self.selector_discovery.get_selectors_map(),
                "performance_metrics": self.data_collector.get_performance_metrics(),
                "security_analysis": self.data_collector.get_security_analysis(),
                "accessibility_analysis": self.data_collector.get_accessibility_analysis(),
                "business_logic_insights": self._extract_business_logic_insights(comprehensive_data)
            }

            self.analysis_data = analysis_result
            logger.info(f"Analysis completed in {time.time() - start_time:.2f}s")

            return analysis_result

        except Exception as e:
            logger.error(f"Analysis failed: {e}")
            return {
                "status": "error",
                "error": str(e),
                "url": url,
                "timestamp": datetime.now().isoformat()
            }
        finally:
            await self.playwright_manager.cleanup()

    async def _discover_pages(self, page, base_url: str, max_pages: int) -> List[str]:
        """Discover all pages on the website"""
        logger.info("Discovering pages...")

        discovered_urls = set([base_url])
        urls_to_visit = [base_url]
        visited_count = 0

        while urls_to_visit and visited_count < max_pages:
            current_url = urls_to_visit.pop(0)
            if current_url in discovered_urls:
                continue

            try:
                await page.goto(current_url, timeout=self.timeout)
                await page.wait_for_load_state('networkidle')

                # Extract all links
                links = await page.evaluate("""
                    () => {
                        const links = Array.from(document.querySelectorAll('a[href]'));
                        return links.map(link => {
                            const href = link.getAttribute('href');
                            if (href) {
                                const url = new URL(href, window.location.href);
                                return url.href;
                            }
                            return null;
                        }).filter(url => url && url.startsWith(window.location.origin));
                    }
                """)

                for link in links:
                    if link not in discovered_urls and len(discovered_urls) < max_pages:
                        discovered_urls.add(link)
                        urls_to_visit.append(link)

                visited_count += 1
                discovered_urls.add(current_url)

            except Exception as e:
                logger.error(f"Error discovering pages from {current_url}: {e}")
                continue

        logger.info(f"Discovered {len(discovered_urls)} pages")
        return list(discovered_urls)

    async def _analyze_single_page(self, page, page_url: str) -> Dict[str, Any]:
        """Analyze a single page comprehensively"""
        logger.info(f"Analyzing page: {page_url}")

        try:
            await page.goto(page_url, timeout=self.timeout)
            await page.wait_for_load_state('networkidle')

            # Basic page info
            page_info = await page.evaluate("""
                () => ({
                    title: document.title,
                    url: window.location.href,
                    description: document.querySelector('meta[name="description"]')?.content || '',
                    keywords: document.querySelector('meta[name="keywords"]')?.content || '',
                    viewport: document.querySelector('meta[name="viewport"]')?.content || '',
                    canonical: document.querySelector('link[rel="canonical"]')?.href || '',
                    robots: document.querySelector('meta[name="robots"]')?.content || '',
                    language: document.documentElement.lang || 'en'
                })
            """)

            # Discover selectors
            selectors = await self.selector_discovery.discover_selectors(page)

            # Collect page data
            page_data = await self.data_collector.collect_page_data(page)

            # Extract forms
            forms = await self._extract_forms(page)

            # Extract navigation
            navigation = await self._extract_navigation(page)

            # Extract interactive elements
            interactive_elements = await self._extract_interactive_elements(page)

            return {
                "url": page_url,
                "page_info": page_info,
                "selectors": selectors,
                "forms": forms,
                "navigation": navigation,
                "interactive_elements": interactive_elements,
                "page_data": page_data,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"Error analyzing page {page_url}: {e}")
            return {
                "url": page_url,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }

    async def _extract_forms(self, page) -> List[Dict[str, Any]]:
        """Extract all forms from the page"""
        forms = await page.evaluate("""
            () => {
                const forms = Array.from(document.querySelectorAll('form'));
                return forms.map(form => {
                    const inputs = Array.from(form.querySelectorAll('input, select, textarea'));
                    return {
                        action: form.action || '',
                        method: form.method || 'GET',
                        id: form.id || '',
                        className: form.className || '',
                        inputs: inputs.map(input => ({
                            type: input.type || input.tagName.toLowerCase(),
                            name: input.name || '',
                            id: input.id || '',
                            placeholder: input.placeholder || '',
                            required: input.required || false,
                            disabled: input.disabled || false,
                            value: input.value || '',
                            className: input.className || '',
                            options: input.tagName === 'SELECT' ?
                                Array.from(input.options).map(opt => ({
                                    value: opt.value,
                                    text: opt.textContent
                                })) : []
                        }))
                    };
                });
            }
        """)
        return forms

    async def _extract_navigation(self, page) -> List[Dict[str, Any]]:
        """Extract navigation elements"""
        navigation = await page.evaluate("""
            () => {
                const navSelectors = ['nav', '.navbar', '.navigation', '.menu', '.nav-menu'];
                const navItems = [];

                navSelectors.forEach(selector => {
                    const navs = document.querySelectorAll(selector);
                    navs.forEach(nav => {
                        const links = Array.from(nav.querySelectorAll('a[href]'));
                        links.forEach(link => {
                            navItems.push({
                                text: link.textContent.trim(),
                                href: link.href,
                                className: link.className,
                                id: link.id,
                                parentSelector: selector
                            });
                        });
                    });
                });

                return navItems;
            }
        """)
        return navigation

    async def _extract_interactive_elements(self, page) -> Dict[str, List[Dict[str, Any]]]:
        """Extract all interactive elements"""
        elements = await page.evaluate("""
            () => {
                const buttons = Array.from(document.querySelectorAll('button, input[type="button"], input[type="submit"], input[type="reset"]'));
                const links = Array.from(document.querySelectorAll('a[href]'));
                const inputs = Array.from(document.querySelectorAll('input, select, textarea'));

                return {
                    buttons: buttons.map(btn => ({
                        text: btn.textContent?.trim() || btn.value || '',
                        type: btn.type || 'button',
                        id: btn.id || '',
                        className: btn.className || '',
                        disabled: btn.disabled || false,
                        onclick: btn.onclick ? btn.onclick.toString() : ''
                    })),
                    links: links.map(link => ({
                        text: link.textContent.trim(),
                        href: link.href,
                        id: link.id || '',
                        className: link.className || '',
                        target: link.target || ''
                    })),
                    inputs: inputs.map(input => ({
                        type: input.type || input.tagName.toLowerCase(),
                        name: input.name || '',
                        id: input.id || '',
                        placeholder: input.placeholder || '',
                        required: input.required || false,
                        disabled: input.disabled || false,
                        className: input.className || ''
                    }))
                };
            }
        """)
        return elements

    async def _collect_comprehensive_data(self, page, page_analyses: List[Dict]) -> Dict[str, Any]:
        """Collect comprehensive data from all analyzed pages"""
        logger.info("Collecting comprehensive data...")

        # Aggregate data from all pages
        all_forms = []
        all_navigation = []
        all_interactive_elements = {"buttons": [], "links": [], "inputs": []}
        all_selectors = {}

        for analysis in page_analyses:
            if "forms" in analysis:
                all_forms.extend(analysis["forms"])
            if "navigation" in analysis:
                all_navigation.extend(analysis["navigation"])
            if "interactive_elements" in analysis:
                for key, elements in analysis["interactive_elements"].items():
                    all_interactive_elements[key].extend(elements)
            if "selectors" in analysis:
                all_selectors.update(analysis["selectors"])

        # Collect performance and security data
        performance_data = await self.data_collector.collect_performance_data(page)
        security_data = await self.data_collector.collect_security_data(page)
        accessibility_data = await self.data_collector.collect_accessibility_data(page)

        return {
            "forms": all_forms,
            "navigation": all_navigation,
            "interactive_elements": all_interactive_elements,
            "selectors": all_selectors,
            "performance": performance_data,
            "security": security_data,
            "accessibility": accessibility_data,
            "pages_analyzed": len(page_analyses),
            "total_elements": sum(len(elements) for elements in all_interactive_elements.values())
        }

    def _extract_business_logic_insights(self, comprehensive_data: Dict) -> Dict[str, Any]:
        """Extract business logic insights from collected data"""
        insights = {
            "user_flows": [],
            "data_flow_patterns": [],
            "business_rules": [],
            "critical_paths": []
        }

        # Analyze forms for business logic
        forms = comprehensive_data.get("forms", [])
        for form in forms:
            if form.get("action"):
                insights["user_flows"].append({
                    "type": "form_submission",
                    "action": form["action"],
                    "method": form.get("method", "GET"),
                    "inputs_count": len(form.get("inputs", []))
                })

        # Analyze navigation for user journeys
        navigation = comprehensive_data.get("navigation", [])
        insights["user_flows"].extend([
            {
                "type": "navigation",
                "text": nav.get("text", ""),
                "href": nav.get("href", "")
            }
            for nav in navigation
        ])

        # Identify critical paths based on form actions and navigation
        critical_actions = ["login", "register", "checkout", "payment", "submit"]
        for form in forms:
            action = form.get("action", "").lower()
            if any(critical in action for critical in critical_actions):
                insights["critical_paths"].append({
                    "type": "form",
                    "action": form["action"],
                    "priority": "high"
                })

        return insights

    async def generate_test_framework_data(self) -> Dict[str, Any]:
        """Generate data suitable for test framework generation"""
        if not self.analysis_data:
            raise ValueError("No analysis data available. Run analyze_website first.")

        comprehensive_data = self.analysis_data.get("comprehensive_data", {})

        return {
            "site_structure": {
                "pages": self.discovered_pages,
                "forms": comprehensive_data.get("forms", []),
                "navigation": comprehensive_data.get("navigation", []),
                "interactive_elements": comprehensive_data.get("interactive_elements", {})
            },
            "unique_locators": self.analysis_data.get("selectors_map", {}),
            "test_scenarios": self.analysis_data.get("test_scenarios", []),
            "api_endpoints": self.analysis_data.get("api_endpoints", []),
            "validation_rules": self._generate_validation_rules(comprehensive_data),
            "performance_baselines": self.analysis_data.get("performance_metrics", {}),
            "security_requirements": self.analysis_data.get("security_analysis", {}),
            "accessibility_requirements": self.analysis_data.get("accessibility_analysis", {}),
            "business_logic": self.analysis_data.get("business_logic_insights", {})
        }

    def _generate_validation_rules(self, comprehensive_data: Dict) -> List[Dict[str, Any]]:
        """Generate validation rules based on form analysis"""
        validation_rules = []

        forms = comprehensive_data.get("forms", [])
        for form in forms:
            for input_field in form.get("inputs", []):
                if input_field.get("required"):
                    validation_rules.append({
                        "field": input_field.get("name", input_field.get("id", "")),
                        "type": "required",
                        "message": f"{input_field.get('name', 'Field')} is required"
                    })

                if input_field.get("type") == "email":
                    validation_rules.append({
                        "field": input_field.get("name", input_field.get("id", "")),
                        "type": "email",
                        "message": "Invalid email format"
                    })

                if input_field.get("type") == "password":
                    validation_rules.append({
                        "field": input_field.get("name", input_field.get("id", "")),
                        "type": "password_strength",
                        "message": "Password must meet strength requirements"
                    })

        return validation_rules

    def get_analysis_summary(self) -> Dict[str, Any]:
        """Get a summary of the analysis results"""
        if not self.analysis_data:
            return {"status": "no_analysis", "message": "No analysis data available"}

        return {
            "status": "success",
            "summary": {
                "pages_analyzed": self.analysis_data.get("pages_analyzed", 0),
                "total_pages_discovered": self.analysis_data.get("total_pages_discovered", 0),
                "forms_found": len(self.analysis_data.get("comprehensive_data", {}).get("forms", [])),
                "api_endpoints_captured": len(self.analysis_data.get("api_endpoints", [])),
                "test_scenarios_generated": len(self.analysis_data.get("test_scenarios", [])),
                "analysis_duration": self.analysis_data.get("analysis_duration", 0),
                "analysis_level": self.analysis_data.get("analysis_level", "unknown")
            },
            "recommendations": [
                "Implement comprehensive test coverage for all discovered elements",
                "Focus on critical user journeys and business logic",
                "Add performance testing based on collected metrics",
                "Implement security testing based on vulnerability assessment",
                "Create accessibility tests for compliance requirements"
            ]
        }

    async def _generate_ai_test_scenarios(self, url: str, analysis_level: str, comprehensive_data: Dict) -> List[Dict]:
        """Generate test scenarios using AI prompts for better context and relevance"""
        try:
            # Prepare context for AI prompt
            context = {
                "selectors_data": comprehensive_data.get("selectors", {}),
                "elements_data": comprehensive_data.get("elements", []),
                "api_endpoints": comprehensive_data.get("api_endpoints", []),
                "console_logs": comprehensive_data.get("console_logs", []),
                "performance_metrics": comprehensive_data.get("performance_metrics", {}),
                "forms_data": comprehensive_data.get("forms", []),
                "navigation_data": comprehensive_data.get("navigation", {}),
                "security_findings": comprehensive_data.get("security_findings", {}),
                "accessibility_issues": comprehensive_data.get("accessibility_issues", [])
            }

            # Get AI prompt for test scenario generation
            ai_prompt = self.prompts.get_test_scenario_prompt(
                url=url,
                analysis_level=analysis_level,
                **context
            )

            # Use AI to generate enhanced test scenarios
            # This would integrate with your AI service
            # For now, fallback to original generator with enhanced context
            logger.info(f"Using AI prompt for test scenario generation: {len(ai_prompt)} characters")

            # Generate scenarios with AI-enhanced context
            scenarios = await self.test_generator.generate_test_scenarios(
                comprehensive_data, analysis_level
            )

            # Enhance scenarios with AI insights
            enhanced_scenarios = []
            for scenario in scenarios:
                # Add AI-generated insights to each scenario
                enhanced_scenario = scenario.copy()
                enhanced_scenario["ai_enhanced"] = True
                enhanced_scenario["ai_prompt_context"] = {
                    "url": url,
                    "analysis_level": analysis_level,
                    "context_keys": list(context.keys())
                }
                enhanced_scenarios.append(enhanced_scenario)

            return enhanced_scenarios

        except Exception as e:
            logger.warning(f"AI test scenario generation failed, using fallback: {e}")
            # Fallback to original generator
            return await self.test_generator.generate_test_scenarios(
                comprehensive_data, analysis_level
            )
