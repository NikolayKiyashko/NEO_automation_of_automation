"""
NEO Parser - Data Adapter Module
Transforms unified crawler-parser output to core service compatible format
"""

import json
import logging
from typing import Dict, Any, List, Optional
from pathlib import Path
from datetime import datetime

from unified_crawler_parser import IntelligenceReport, CrawlResult, ParseResult
from enhanced_parser import ExtractedElement, ElementCategory, FormAnalysis, APIEndpoint
from crawler_engine import CrawledElement, ElementType

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataAdapter:
    """
    Adapts unified crawler-parser intelligence output to core service format
    """

    def __init__(self):
        self.output_dir = Path("data/parsing_results")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def adapt_intelligence_report(
        self, intelligence_report: IntelligenceReport, target_url: str
    ) -> Dict[str, Any]:
        """
        Transform IntelligenceReport to core service compatible format

        Args:
            intelligence_report: Complete intelligence report from unified system
            target_url: Target URL for the analysis

        Returns:
            Core service compatible data structure
        """
        logger.info(f"Adapting intelligence report for {target_url}")

        try:
            # Extract core elements from parse results
            core_elements = self._extract_core_elements(
                intelligence_report.parse_results
            )

            # Create core service compatible structure
            adapted_data = {
                "status": "success",
                "url": target_url,
                "timestamp": intelligence_report.timestamp,
                "analysis_type": intelligence_report.analysis_type.value,
                "data": {
                    "forms": self._extract_forms(core_elements),
                    "buttons": self._extract_buttons(core_elements),
                    "links": self._extract_links(core_elements),
                    "inputs": self._extract_inputs(core_elements),
                    "navigation": self._extract_navigation(core_elements),
                    "content_areas": self._extract_content_areas(core_elements),
                    "api_endpoints": self._extract_api_endpoints(
                        intelligence_report.parse_results
                    ),
                },
                "intelligence": {
                    "site_structure": intelligence_report.site_intelligence,
                    "security_assessment": intelligence_report.security_assessment,
                    "performance_analysis": intelligence_report.performance_analysis,
                    "business_logic_insights": intelligence_report.business_logic_insights,
                },
                "recommendations": {
                    "optimization": intelligence_report.optimization_recommendations,
                    "security": intelligence_report.security_recommendations,
                    "business": intelligence_report.business_recommendations,
                },
                "metadata": {
                    "total_pages_analyzed": intelligence_report.total_pages_analyzed,
                    "success_rate": intelligence_report.success_rate,
                    "confidence_score": intelligence_report.confidence_score,
                    "execution_time": intelligence_report.execution_time,
                },
                "raw_data": {
                    "crawl_results": self._serialize_crawl_results(
                        intelligence_report.crawl_results
                    ),
                    "parse_results": self._serialize_parse_results(
                        intelligence_report.parse_results
                    ),
                },
            }

            # Save adapted data
            self._save_adapted_data(adapted_data, target_url)

            logger.info(f"Successfully adapted intelligence report for {target_url}")
            return adapted_data

        except Exception as e:
            logger.error(f"Failed to adapt intelligence report: {e}")
            return self._create_fallback_data(target_url, str(e))

    def _extract_core_elements(
        self, parse_results: List[ParseResult]
    ) -> List[ExtractedElement]:
        """Extract all core elements from parse results"""
        elements = []
        for parse_result in parse_results:
            elements.extend(parse_result.elements)
        return elements

    def _extract_forms(self, elements: List[ExtractedElement]) -> List[Dict[str, Any]]:
        """Extract form elements in core service format"""
        forms = []
        form_elements = [
            e
            for e in elements
            if e.category == ElementCategory.FORM_INPUT and e.element_type == "form"
        ]

        for element in form_elements:
            form_data = {
                "id": element.element_id,
                "selector": element.selector,
                "xpath": element.xpath,
                "attributes": element.attributes,
                "text_content": element.text_content,
                "url": element.url,
                "page_title": element.page_title,
                "validation_rules": element.validation_rules,
                "interactable": element.interactable,
                "visibility": element.visibility,
            }
            forms.append(form_data)

        return forms

    def _extract_buttons(
        self, elements: List[ExtractedElement]
    ) -> List[Dict[str, Any]]:
        """Extract button elements in core service format"""
        buttons = []
        button_elements = [
            e
            for e in elements
            if e.category == ElementCategory.INTERACTION
            and e.element_type in ["button", "input"]
            and e.attributes.get("type") in ["button", "submit", "reset"]
        ]

        for element in button_elements:
            button_data = {
                "id": element.element_id,
                "selector": element.selector,
                "xpath": element.xpath,
                "attributes": element.attributes,
                "text_content": element.text_content,
                "url": element.url,
                "page_title": element.page_title,
                "interactable": element.interactable,
                "visibility": element.visibility,
                "button_type": element.attributes.get("type", "button"),
            }
            buttons.append(button_data)

        return buttons

    def _extract_links(self, elements: List[ExtractedElement]) -> List[Dict[str, Any]]:
        """Extract link elements in core service format"""
        links = []
        link_elements = [
            e
            for e in elements
            if e.category == ElementCategory.NAVIGATION and e.element_type == "a"
        ]

        for element in link_elements:
            link_data = {
                "id": element.element_id,
                "selector": element.selector,
                "xpath": element.xpath,
                "attributes": element.attributes,
                "text_content": element.text_content,
                "url": element.url,
                "page_title": element.page_title,
                "href": element.attributes.get("href", ""),
                "interactable": element.interactable,
                "visibility": element.visibility,
            }
            links.append(link_data)

        return links

    def _extract_inputs(self, elements: List[ExtractedElement]) -> List[Dict[str, Any]]:
        """Extract input elements in core service format"""
        inputs = []
        input_elements = [
            e
            for e in elements
            if e.category == ElementCategory.FORM_INPUT
            and e.element_type in ["input", "textarea", "select"]
        ]

        for element in input_elements:
            input_data = {
                "id": element.element_id,
                "selector": element.selector,
                "xpath": element.xpath,
                "attributes": element.attributes,
                "text_content": element.text_content,
                "url": element.url,
                "page_title": element.page_title,
                "input_type": element.attributes.get("type", "text"),
                "validation_rules": element.validation_rules,
                "interactable": element.interactable,
                "visibility": element.visibility,
            }
            inputs.append(input_data)

        return inputs

    def _extract_navigation(
        self, elements: List[ExtractedElement]
    ) -> List[Dict[str, Any]]:
        """Extract navigation elements in core service format"""
        navigation = []
        nav_elements = [
            e
            for e in elements
            if e.category == ElementCategory.NAVIGATION
            and e.element_type in ["nav", "ul", "ol"]
        ]

        for element in nav_elements:
            nav_data = {
                "id": element.element_id,
                "selector": element.selector,
                "xpath": element.xpath,
                "attributes": element.attributes,
                "text_content": element.text_content,
                "url": element.url,
                "page_title": element.page_title,
                "interactable": element.interactable,
                "visibility": element.visibility,
            }
            navigation.append(nav_data)

        return navigation

    def _extract_content_areas(
        self, elements: List[ExtractedElement]
    ) -> List[Dict[str, Any]]:
        """Extract content area elements in core service format"""
        content_areas = []
        content_elements = [
            e
            for e in elements
            if e.category == ElementCategory.CONTENT
            and e.element_type in ["div", "section", "article", "main"]
        ]

        for element in content_elements:
            content_data = {
                "id": element.element_id,
                "selector": element.selector,
                "xpath": element.xpath,
                "attributes": element.attributes,
                "text_content": element.text_content,
                "url": element.url,
                "page_title": element.page_title,
                "visibility": element.visibility,
                "content_type": element.element_type,
            }
            content_areas.append(content_data)

        return content_areas

    def _extract_api_endpoints(
        self, parse_results: List[ParseResult]
    ) -> List[Dict[str, Any]]:
        """Extract API endpoints in core service format"""
        api_endpoints = []

        for parse_result in parse_results:
            for endpoint in parse_result.api_endpoints:
                api_data = {
                    "id": endpoint.endpoint_id,
                    "url": endpoint.url,
                    "method": endpoint.method,
                    "parameters": endpoint.parameters,
                    "headers": endpoint.headers,
                    "response_format": endpoint.response_format,
                    "authentication_required": endpoint.authentication_required,
                    "documentation_url": endpoint.documentation_url,
                }
                api_endpoints.append(api_data)

        return api_endpoints

    def _serialize_crawl_results(
        self, crawl_results: Optional[CrawlResult]
    ) -> Optional[Dict[str, Any]]:
        """Serialize crawl results for storage"""
        if not crawl_results:
            return None

        try:
            # Convert sets to lists for JSON serialization
            serialized = {
                "url": crawl_results.url,
                "status": crawl_results.status.value,
                "discovered_urls": list(crawl_results.discovered_urls),
                "total_pages": crawl_results.total_pages,
                "success_rate": crawl_results.success_rate,
                "technology_stack": {
                    "framework": crawl_results.technology_stack.framework,
                    "cms": crawl_results.technology_stack.cms,
                    "javascript_libs": crawl_results.technology_stack.javascript_libs,
                    "css_frameworks": crawl_results.technology_stack.css_frameworks,
                    "analytics": crawl_results.technology_stack.analytics,
                },
                "security_info": {
                    "authentication_forms": crawl_results.security_info.authentication_forms,
                    "csrf_tokens": crawl_results.security_info.csrf_tokens,
                    "security_headers": crawl_results.security_info.security_headers,
                },
                "performance_metrics": crawl_results.performance_metrics,
                "site_structure": crawl_results.site_structure,
                "crawl_timestamp": crawl_results.crawl_timestamp,
            }
            return serialized
        except Exception as e:
            logger.warning(f"Failed to serialize crawl results: {e}")
            return None

    def _serialize_parse_results(
        self, parse_results: List[ParseResult]
    ) -> List[Dict[str, Any]]:
        """Serialize parse results for storage"""
        serialized_results = []

        for parse_result in parse_results:
            try:
                serialized = {
                    "url": parse_result.url,
                    "parse_level": parse_result.parse_level.value,
                    "total_elements": parse_result.total_elements,
                    "success_rate": parse_result.success_rate,
                    "accessibility_score": parse_result.accessibility_score,
                    "performance_metrics": parse_result.performance_metrics,
                    "parse_timestamp": parse_result.parse_timestamp,
                    "element_count_by_category": {
                        "forms": len(
                            [
                                e
                                for e in parse_result.elements
                                if e.category == ElementCategory.FORM_INPUT
                            ]
                        ),
                        "buttons": len(
                            [
                                e
                                for e in parse_result.elements
                                if e.category == ElementCategory.INTERACTION
                            ]
                        ),
                        "links": len(
                            [
                                e
                                for e in parse_result.elements
                                if e.category == ElementCategory.NAVIGATION
                            ]
                        ),
                        "content": len(
                            [
                                e
                                for e in parse_result.elements
                                if e.category == ElementCategory.CONTENT
                            ]
                        ),
                    },
                }
                serialized_results.append(serialized)
            except Exception as e:
                logger.warning(f"Failed to serialize parse result: {e}")
                continue

        return serialized_results

    def _save_adapted_data(self, adapted_data: Dict[str, Any], target_url: str):
        """Save adapted data to file system"""
        try:
            # Create filename from URL
            safe_url = (
                target_url.replace("://", "_").replace("/", "_").replace(":", "_")
            )
            filename = f"adapted_data_{safe_url}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            filepath = self.output_dir / filename

            # Save JSON file
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(adapted_data, f, indent=2, ensure_ascii=False, default=str)

            # Also save a latest version
            latest_filepath = self.output_dir / f"latest_adapted_data_{safe_url}.json"
            with open(latest_filepath, "w", encoding="utf-8") as f:
                json.dump(adapted_data, f, indent=2, ensure_ascii=False, default=str)

            logger.info(f"Adapted data saved to {filepath}")

        except Exception as e:
            logger.error(f"Failed to save adapted data: {e}")

    def _create_fallback_data(
        self, target_url: str, error_message: str
    ) -> Dict[str, Any]:
        """Create fallback data structure when adaptation fails"""
        return {
            "status": "error",
            "url": target_url,
            "timestamp": datetime.now().isoformat(),
            "error": error_message,
            "data": {
                "forms": [],
                "buttons": [],
                "links": [],
                "inputs": [],
                "navigation": [],
                "content_areas": [],
                "api_endpoints": [],
            },
            "intelligence": {},
            "recommendations": {
                "optimization": ["Manual analysis recommended due to parsing error"],
                "security": ["Manual security review recommended"],
                "business": ["Manual business logic analysis recommended"],
            },
            "metadata": {
                "total_pages_analyzed": 0,
                "success_rate": 0.0,
                "confidence_score": 0.0,
                "execution_time": 0.0,
            },
            "raw_data": {
                "crawl_results": None,
                "parse_results": [],
            },
        }

    def load_latest_adapted_data(self, target_url: str) -> Optional[Dict[str, Any]]:
        """Load the latest adapted data for a target URL"""
        try:
            safe_url = (
                target_url.replace("://", "_").replace("/", "_").replace(":", "_")
            )
            latest_filepath = self.output_dir / f"latest_adapted_data_{safe_url}.json"

            if latest_filepath.exists():
                with open(latest_filepath, "r", encoding="utf-8") as f:
                    return json.load(f)

            return None
        except Exception as e:
            logger.error(f"Failed to load latest adapted data: {e}")
            return None

    def get_core_service_format(
        self, intelligence_report: IntelligenceReport, target_url: str
    ) -> Dict[str, Any]:
        """
        Get data in exact format expected by core service

        This method returns data in the specific format that the core service
        expects in config.settings.parsing_data
        """
        adapted_data = self.adapt_intelligence_report(intelligence_report, target_url)

        # Return in core service expected format
        return {
            "data": adapted_data["data"],
            "intelligence": adapted_data["intelligence"],
            "recommendations": adapted_data["recommendations"],
            "metadata": adapted_data["metadata"],
            "raw_data": adapted_data["raw_data"],
        }


# Example usage and testing
if __name__ == "__main__":
    # Test the data adapter
    adapter = DataAdapter()

    # This would typically be called with a real IntelligenceReport
    # from the unified crawler-parser system

    print("Data Adapter initialized successfully")
    print(f"Output directory: {adapter.output_dir}")
