"""
Allure Test Categories Configuration
Defines new test categories for enhanced reporting
"""

from enum import Enum
from typing import Dict, List, Any
import allure


class TestCategory(Enum):
    """Enhanced test categories for Allure reporting"""

    # Existing categories
    E2E = "e2e"
    API = "api"
    UNIT = "unit"
    PERFORMANCE = "performance"
    SECURITY = "security"

    # New categories from enhanced features
    VISUAL = "visual"
    ACCESSIBILITY = "accessibility"
    AI_GENERATED = "ai_generated"
    DATA_VALIDATION = "data_validation"
    CROSS_BROWSER = "cross_browser"
    RESPONSIVE = "responsive"
    USABILITY = "usability"
    COMPATIBILITY = "compatibility"
    INTEGRATION = "integration"
    SMOKE = "smoke"
    REGRESSION = "regression"


class AllureTestCategories:
    """
    Enhanced Allure test categorization system
    """

    def __init__(self):
        self.category_configs = self._load_category_configurations()
        self.category_hierarchy = self._build_category_hierarchy()

    def _load_category_configurations(self) -> Dict[TestCategory, Dict[str, Any]]:
        """Load configuration for each test category"""
        return {
            TestCategory.VISUAL: {
                "name": "Visual Testing",
                "description": "Visual regression and UI consistency testing",
                "color": "#FF6B6B",
                "icon": "👁️",
                "subcategories": [
                    "visual_regression",
                    "screenshot_comparison",
                    "layout_testing",
                    "ui_consistency",
                ],
                "metrics": ["similarity_score", "difference_count", "visual_coverage"],
            },
            TestCategory.ACCESSIBILITY: {
                "name": "Accessibility Testing",
                "description": "WCAG compliance and accessibility validation",
                "color": "#4ECDC4",
                "icon": "♿",
                "subcategories": [
                    "wcag_compliance",
                    "screen_reader_testing",
                    "keyboard_navigation",
                    "color_contrast",
                ],
                "metrics": [
                    "accessibility_score",
                    "wcag_violations",
                    "compliance_percentage",
                ],
            },
            TestCategory.AI_GENERATED: {
                "name": "AI-Generated Tests",
                "description": "Tests created and maintained by AI systems",
                "color": "#45B7D1",
                "icon": "🤖",
                "subcategories": [
                    "auto_generated_tests",
                    "smart_test_suggestions",
                    "predictive_testing",
                    "intelligent_maintenance",
                ],
                "metrics": [
                    "confidence_score",
                    "generation_accuracy",
                    "maintenance_efficiency",
                ],
            },
            TestCategory.DATA_VALIDATION: {
                "name": "Data Validation Testing",
                "description": "Test data quality and validation testing",
                "color": "#96CEB4",
                "icon": "📊",
                "subcategories": [
                    "data_quality",
                    "schema_validation",
                    "data_integrity",
                    "data_transformation",
                ],
                "metrics": ["data_quality_score", "validation_coverage", "error_rate"],
            },
            TestCategory.CROSS_BROWSER: {
                "name": "Cross-Browser Testing",
                "description": "Multi-browser compatibility testing",
                "color": "#FECA57",
                "icon": "🌐",
                "subcategories": [
                    "browser_compatibility",
                    "cross_platform",
                    "version_testing",
                    "feature_support",
                ],
                "metrics": [
                    "browser_coverage",
                    "compatibility_score",
                    "feature_support",
                ],
            },
            TestCategory.RESPONSIVE: {
                "name": "Responsive Testing",
                "description": "Multi-device and responsive design testing",
                "color": "#FF9FF3",
                "icon": "📱",
                "subcategories": [
                    "mobile_testing",
                    "tablet_testing",
                    "desktop_testing",
                    "breakpoint_testing",
                ],
                "metrics": [
                    "device_coverage",
                    "responsive_score",
                    "layout_consistency",
                ],
            },
            TestCategory.USABILITY: {
                "name": "Usability Testing",
                "description": "User experience and usability validation",
                "color": "#54A0FF",
                "icon": "👤",
                "subcategories": [
                    "user_journey",
                    "task_completion",
                    "user_satisfaction",
                    "usability_metrics",
                ],
                "metrics": [
                    "task_success_rate",
                    "user_satisfaction",
                    "efficiency_metrics",
                ],
            },
            TestCategory.COMPATIBILITY: {
                "name": "Compatibility Testing",
                "description": "System and environment compatibility",
                "color": "#5F27CD",
                "icon": "🔧",
                "subcategories": [
                    "os_compatibility",
                    "browser_compatibility",
                    "device_compatibility",
                    "version_compatibility",
                ],
                "metrics": [
                    "compatibility_score",
                    "supported_environments",
                    "coverage_percentage",
                ],
            },
            TestCategory.INTEGRATION: {
                "name": "Integration Testing",
                "description": "System integration and component testing",
                "color": "#00D2D3",
                "icon": "🔗",
                "subcategories": [
                    "api_integration",
                    "database_integration",
                    "service_integration",
                    "third_party_integration",
                ],
                "metrics": [
                    "integration_coverage",
                    "service_health",
                    "data_flow_validation",
                ],
            },
            TestCategory.SMOKE: {
                "name": "Smoke Testing",
                "description": "Basic functionality verification",
                "color": "#FF6348",
                "icon": "💨",
                "subcategories": [
                    "critical_paths",
                    "basic_functionality",
                    "deployment_verification",
                    "health_checks",
                ],
                "metrics": [
                    "smoke_coverage",
                    "critical_path_success",
                    "deployment_health",
                ],
            },
            TestCategory.REGRESSION: {
                "name": "Regression Testing",
                "description": "Regression and change impact testing",
                "color": "#FF4757",
                "icon": "🔄",
                "subcategories": [
                    "functional_regression",
                    "performance_regression",
                    "security_regression",
                    "visual_regression",
                ],
                "metrics": [
                    "regression_coverage",
                    "change_impact",
                    "stability_metrics",
                ],
            },
        }

    def _build_category_hierarchy(self) -> Dict[str, List[TestCategory]]:
        """Build category hierarchy for better organization"""
        return {
            "core_testing": [
                TestCategory.E2E,
                TestCategory.API,
                TestCategory.UNIT,
                TestCategory.INTEGRATION,
            ],
            "quality_assurance": [
                TestCategory.VISUAL,
                TestCategory.ACCESSIBILITY,
                TestCategory.USABILITY,
                TestCategory.DATA_VALIDATION,
            ],
            "compatibility": [
                TestCategory.CROSS_BROWSER,
                TestCategory.RESPONSIVE,
                TestCategory.COMPATIBILITY,
            ],
            "performance_security": [TestCategory.PERFORMANCE, TestCategory.SECURITY],
            "automation": [
                TestCategory.AI_GENERATED,
                TestCategory.SMOKE,
                TestCategory.REGRESSION,
            ],
        }

    def apply_category_decorator(self, category: TestCategory, **kwargs):
        """Apply category decorator to test"""
        config = self.category_configs.get(category, {})

        def decorator(func):
            # Apply Allure feature
            allure.feature(config.get("name", category.value))

            # Apply Allure story
            if "subcategory" in kwargs:
                allure.story(kwargs["subcategory"])

            # Apply Allure label
            allure.label("test_category", category.value)

            # Apply custom labels
            if "severity" in kwargs:
                allure.severity(kwargs["severity"])

            if "owner" in kwargs:
                allure.owner(kwargs["owner"])

            if "epic" in kwargs:
                allure.epic(kwargs["epic"])

            return func

        return decorator

    def get_category_metrics(self, category: TestCategory) -> List[str]:
        """Get metrics for specific category"""
        config = self.category_configs.get(category, {})
        return config.get("metrics", [])

    def get_category_subcategories(self, category: TestCategory) -> List[str]:
        """Get subcategories for specific category"""
        config = self.category_configs.get(category, {})
        return config.get("subcategories", [])

    def create_category_report(
        self, test_results: Dict[TestCategory, Any]
    ) -> Dict[str, Any]:
        """Create comprehensive category report"""
        report = {
            "summary": {
                "total_categories": len(test_results),
                "total_tests": sum(
                    len(results.get("tests", [])) for results in test_results.values()
                ),
                "passed_tests": sum(
                    len(
                        [
                            t
                            for t in results.get("tests", [])
                            if t.get("status") == "passed"
                        ]
                    )
                    for results in test_results.values()
                ),
                "failed_tests": sum(
                    len(
                        [
                            t
                            for t in results.get("tests", [])
                            if t.get("status") == "failed"
                        ]
                    )
                    for results in test_results.values()
                ),
            },
            "categories": {},
        }

        for category, results in test_results.items():
            config = self.category_configs.get(category, {})
            category_report = {
                "name": config.get("name", category.value),
                "description": config.get("description", ""),
                "icon": config.get("icon", ""),
                "color": config.get("color", "#000000"),
                "metrics": self._calculate_category_metrics(category, results),
                "subcategories": self._analyze_subcategories(category, results),
                "trends": self._calculate_trends(category, results),
            }
            report["categories"][category.value] = category_report

        return report

    def _calculate_category_metrics(
        self, category: TestCategory, results: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate metrics for specific category"""
        tests = results.get("tests", [])
        metrics = {}

        # Common metrics
        metrics["total_tests"] = len(tests)
        metrics["passed_tests"] = len([t for t in tests if t.get("status") == "passed"])
        metrics["failed_tests"] = len([t for t in tests if t.get("status") == "failed"])
        metrics["success_rate"] = (
            metrics["passed_tests"] / metrics["total_tests"]
            if metrics["total_tests"] > 0
            else 0
        )

        # Category-specific metrics
        category_metrics = self.get_category_metrics(category)
        for metric in category_metrics:
            if metric in results:
                metrics[metric] = results[metric]

        return metrics

    def _analyze_subcategories(
        self, category: TestCategory, results: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze subcategories within a category"""
        subcategories = self.get_category_subcategories(category)
        analysis = {}

        for subcategory in subcategories:
            if subcategory in results:
                subcategory_tests = results[subcategory].get("tests", [])
                analysis[subcategory] = {
                    "total_tests": len(subcategory_tests),
                    "passed_tests": len(
                        [t for t in subcategory_tests if t.get("status") == "passed"]
                    ),
                    "success_rate": (
                        len(
                            [
                                t
                                for t in subcategory_tests
                                if t.get("status") == "passed"
                            ]
                        )
                        / len(subcategory_tests)
                        if subcategory_tests
                        else 0
                    ),
                }

        return analysis

    def _calculate_trends(
        self, category: TestCategory, results: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate trends for category"""
        # This would typically use historical data
        # For now, return basic trend indicators
        tests = results.get("tests", [])

        return {
            "stability": "stable",  # Would be calculated from historical data
            "trend": "improving",  # Would be calculated from historical data
            "volatility": "low",  # Would be calculated from historical data
        }


# Convenience decorators for easy use
def visual_test(subcategory: str = None, **kwargs):
    """Decorator for visual testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.VISUAL, subcategory=subcategory, **kwargs
    )


def accessibility_test(subcategory: str = None, **kwargs):
    """Decorator for accessibility testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.ACCESSIBILITY, subcategory=subcategory, **kwargs
    )


def ai_generated_test(subcategory: str = None, **kwargs):
    """Decorator for AI-generated testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.AI_GENERATED, subcategory=subcategory, **kwargs
    )


def data_validation_test(subcategory: str = None, **kwargs):
    """Decorator for data validation testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.DATA_VALIDATION, subcategory=subcategory, **kwargs
    )


def cross_browser_test(subcategory: str = None, **kwargs):
    """Decorator for cross-browser testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.CROSS_BROWSER, subcategory=subcategory, **kwargs
    )


def responsive_test(subcategory: str = None, **kwargs):
    """Decorator for responsive testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.RESPONSIVE, subcategory=subcategory, **kwargs
    )


def usability_test(subcategory: str = None, **kwargs):
    """Decorator for usability testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.USABILITY, subcategory=subcategory, **kwargs
    )


def compatibility_test(subcategory: str = None, **kwargs):
    """Decorator for compatibility testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.COMPATIBILITY, subcategory=subcategory, **kwargs
    )


def integration_test(subcategory: str = None, **kwargs):
    """Decorator for integration testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.INTEGRATION, subcategory=subcategory, **kwargs
    )


def smoke_test(subcategory: str = None, **kwargs):
    """Decorator for smoke testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.SMOKE, subcategory=subcategory, **kwargs
    )


def regression_test(subcategory: str = None, **kwargs):
    """Decorator for regression testing"""
    categories = AllureTestCategories()
    return categories.apply_category_decorator(
        TestCategory.REGRESSION, subcategory=subcategory, **kwargs
    )
