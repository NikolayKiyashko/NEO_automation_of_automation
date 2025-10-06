"""
NEO Core - Playwright Integration Example Usage
Demonstrates the new web analysis capabilities
"""

import asyncio
import json
import requests
from typing import Dict, Any


class NeoCoreWebAnalyzer:
    """Example client for NEO Core Web Analyzer"""

    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url

    def analyze_website(self, url: str, analysis_level: str = "comprehensive",
                       auth_credentials: Dict[str, Any] = None) -> Dict[str, Any]:
        """Analyze a website using the new Playwright integration"""

        payload = {
            "url": url,
            "analysis_level": analysis_level,
            "max_pages": 20,
            "headless": True
        }

        if auth_credentials:
            payload["auth_credentials"] = auth_credentials

        response = requests.post(f"{self.base_url}/analyze-website", json=payload)
        return response.json()

    def analyze_and_generate_framework(self, url: str, framework_type: str = "python") -> Dict[str, Any]:
        """Complete workflow: analyze website and generate test framework"""

        analysis_request = {
            "url": url,
            "analysis_level": "comprehensive",
            "max_pages": 20,
            "headless": True
        }

        payload = {
            "analysis_request": analysis_request,
            "framework_type": framework_type,
            "output_dir": "generated_tests"
        }

        response = requests.post(f"{self.base_url}/analyze-website-and-generate-framework", json=payload)
        return response.json()

    def get_analyzer_status(self) -> Dict[str, Any]:
        """Get WebAnalyzer status and capabilities"""
        response = requests.get(f"{self.base_url}/web-analyzer/status")
        return response.json()

    def export_analysis_data(self, format: str = "json") -> Dict[str, Any]:
        """Export collected analysis data"""
        response = requests.post(f"{self.base_url}/web-analyzer/export-data",
                               params={"format": format})
        return response.json()


def example_basic_analysis():
    """Example: Basic website analysis"""
    print("=== Basic Website Analysis ===")

    analyzer = NeoCoreWebAnalyzer()

    # Analyze a simple website
    result = analyzer.analyze_website("https://example.com", analysis_level="basic")

    if result["status"] == "success":
        analysis_data = result["analysis_data"]
        print(f"✅ Analysis successful!")
        print(f"📄 Pages analyzed: {analysis_data['pages_analyzed']}")
        print(f"🔗 Links found: {len(analysis_data['comprehensive_data']['interactive_elements']['links'])}")
        print(f"📝 Forms found: {len(analysis_data['comprehensive_data']['forms'])}")
        print(f"🔘 Buttons found: {len(analysis_data['comprehensive_data']['interactive_elements']['buttons'])}")
        print(f"🧪 Test scenarios: {len(analysis_data['test_scenarios'])}")
    else:
        print(f"❌ Analysis failed: {result.get('error')}")


def example_authenticated_analysis():
    """Example: Analysis with authentication"""
    print("\n=== Authenticated Analysis ===")

    analyzer = NeoCoreWebAnalyzer()

    # Example credentials (replace with actual values)
    auth_credentials = {
        "type": "form_login",
        "username": "test@example.com",
        "password": "password123",
        "username_field": "email",
        "password_field": "password",
        "submit_button": "button[type='submit']",
        "success_indicators": ["dashboard", "welcome", "profile"]
    }

    # Note: This is just an example - replace with a real protected site
    result = analyzer.analyze_website(
        "https://app.example.com",
        analysis_level="comprehensive",
        auth_credentials=auth_credentials
    )

    if result["status"] == "success":
        print("✅ Authenticated analysis successful!")
        analysis_data = result["analysis_data"]
        print(f"🔐 Authentication handled successfully")
        print(f"📊 Security analysis: {len(analysis_data.get('security_analysis', {}))}")
        print(f"♿ Accessibility analysis: {len(analysis_data.get('accessibility_analysis', {}))}")
    else:
        print(f"❌ Authenticated analysis failed: {result.get('error')}")


def example_complete_workflow():
    """Example: Complete analysis and framework generation"""
    print("\n=== Complete Workflow ===")

    analyzer = NeoCoreWebAnalyzer()

    # Complete workflow: analyze and generate framework
    result = analyzer.analyze_and_generate_framework("https://example.com", "python")

    if result["status"] == "success":
        print("✅ Complete workflow successful!")
        summary = result["summary"]
        print(f"📄 Pages analyzed: {summary['pages_analyzed']}")
        print(f"🧪 Test scenarios generated: {summary['test_scenarios_generated']}")
        print(f"🔌 API endpoints found: {summary['api_endpoints_found']}")
        print(f"🏗️ Framework generated: {summary['framework_generated']}")

        # Show some test scenarios
        analysis_data = result["analysis_result"]
        test_scenarios = analysis_data.get("test_scenarios", [])[:3]  # First 3

        print("\n📋 Sample test scenarios:")
        for i, scenario in enumerate(test_scenarios, 1):
            print(f"  {i}. {scenario['name']}: {scenario['description']}")
    else:
        print(f"❌ Complete workflow failed: {result.get('error')}")


def example_analyzer_status():
    """Example: Check analyzer status and capabilities"""
    print("\n=== Analyzer Status ===")

    analyzer = NeoCoreWebAnalyzer()

    status = analyzer.get_analyzer_status()

    print(f"Status: {status['status']}")
    print("Capabilities:")
    for capability in status["capabilities"]:
        print(f"  • {capability}")

    print("\nSupported authentication methods:")
    for auth_method in status["supported_auth_methods"]:
        print(f"  • {auth_method}")

    print("\nAnalysis levels:")
    for level in status["analysis_levels"]:
        print(f"  • {level}")


def example_export_data():
    """Example: Export analysis data"""
    print("\n=== Export Analysis Data ===")

    analyzer = NeoCoreWebAnalyzer()

    try:
        # First run an analysis
        result = analyzer.analyze_website("https://example.com", analysis_level="basic")

        if result["status"] == "success":
            # Export the data
            export_data = analyzer.export_analysis_data("json")
            print("✅ Data exported successfully!")
            print(f"📊 Export timestamp: {export_data.get('export_timestamp')}")
            print(f"📄 Format: {export_data.get('format')}")
        else:
            print("❌ No analysis data to export")
    except Exception as e:
        print(f"❌ Export failed: {e}")


def example_advanced_analysis():
    """Example: Advanced analysis with custom configuration"""
    print("\n=== Advanced Analysis ===")

    analyzer = NeoCoreWebAnalyzer()

    # Advanced analysis configuration
    result = analyzer.analyze_website(
        url="https://example.com",
        analysis_level="comprehensive",
        auth_credentials=None  # No authentication needed for this example
    )

    if result["status"] == "success":
        analysis_data = result["analysis_data"]
        comprehensive_data = analysis_data["comprehensive_data"]

        print("✅ Advanced analysis completed!")

        # Performance metrics
        performance = comprehensive_data.get("performance", {})
        if performance:
            print(f"⚡ Performance metrics collected: {len(performance)} metrics")

        # Security analysis
        security = comprehensive_data.get("security", {})
        if security:
            print(f"🔒 Security analysis: {len(security)} security checks")
            if security.get("https"):
                print("  ✅ HTTPS enabled")
            else:
                print("  ❌ HTTPS not enabled")

        # Accessibility analysis
        accessibility = comprehensive_data.get("accessibility", {})
        if accessibility:
            print(f"♿ Accessibility analysis: {len(accessibility)} accessibility checks")
            images_without_alt = len(accessibility.get("images_without_alt", []))
            if images_without_alt > 0:
                print(f"  ⚠️ {images_without_alt} images without alt text")
            else:
                print("  ✅ All images have alt text")

        # API endpoints
        api_endpoints = analysis_data.get("api_endpoints", [])
        if api_endpoints:
            print(f"🔌 API endpoints discovered: {len(api_endpoints)}")
            for endpoint in api_endpoints[:3]:  # Show first 3
                print(f"  • {endpoint.get('method', 'GET')} {endpoint.get('url', 'N/A')}")

        # Test framework data
        test_framework_data = result.get("test_framework_data", {})
        if test_framework_data:
            unique_locators = test_framework_data.get("unique_locators", {})
            print(f"🎯 Unique locators discovered: {len(unique_locators)}")

            validation_rules = test_framework_data.get("validation_rules", [])
            print(f"✅ Validation rules generated: {len(validation_rules)}")
    else:
        print(f"❌ Advanced analysis failed: {result.get('error')}")


def main():
    """Run all examples"""
    print("🚀 NEO Core Web Analyzer Examples")
    print("=" * 50)

    try:
        # Check if service is running
        analyzer = NeoCoreWebAnalyzer()
        status = analyzer.get_analyzer_status()

        if status["status"] != "active":
            print("❌ NEO Core service is not running or not accessible")
            print("Please start the service with: python main.py")
            return

        # Run examples
        example_analyzer_status()
        example_basic_analysis()
        example_authenticated_analysis()
        example_complete_workflow()
        example_advanced_analysis()
        example_export_data()

        print("\n✅ All examples completed successfully!")

    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to NEO Core service")
        print("Please ensure the service is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ Error running examples: {e}")


if __name__ == "__main__":
    main()
