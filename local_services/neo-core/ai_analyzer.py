"""
NEO Core - AI Analyzer Module
Local AI implementation without external API dependencies
"""

import os
from typing import Dict, Any, List, Optional
import yaml
import json
from pathlib import Path
from datetime import datetime


class AIAnalyzer:
    """Local AI analyzer for project analysis and test planning"""

    def __init__(self, openai_api_key: Optional[str] = None):
        """Initialize local AI analyzer (no external API required)"""
        # No API key needed - we use local analysis
        self.analysis_cache = {}
        self.analysis_rules = self._load_analysis_rules()

    def _load_analysis_rules(self) -> Dict[str, Any]:
        """Load local analysis rules and patterns"""
        return {
            "critical_paths": [
                "User Authentication",
                "Main Navigation",
                "Core Functionality",
                "Data Input/Output",
                "Search and Filter",
                "User Profile Management",
            ],
            "common_ui_elements": [
                "Login Form",
                "Navigation Menu",
                "Search Bar",
                "Data Tables",
                "Forms with Validation",
                "Buttons and Links",
                "Modals and Dialogs",
            ],
            "api_patterns": [
                "Authentication endpoints",
                "CRUD operations",
                "Data retrieval",
                "File upload/download",
                "Search and filtering",
            ],
            "security_checks": [
                "Authentication bypass",
                "Authorization levels",
                "Input validation",
                "SQL injection",
                "XSS protection",
            ],
        }

    def _analyze_with_prompt(
        self, prompt_name: str, context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze using local logic patterns"""
        try:
            # Use local analysis based on prompt type
            if prompt_name == "web_app_analysis":
                return self._analyze_web_application_local(context)
            elif prompt_name == "test_strategy":
                return self._generate_test_strategy_local(context)
            elif prompt_name == "framework_selection":
                return self._recommend_frameworks_local(context)
            elif prompt_name == "security_analysis":
                return self._analyze_security_local(context)
            else:
                return self._default_analysis(context)

        except Exception as e:
            return {"error": str(e), "prompt_used": prompt_name, "fallback": True}

    def analyze_project(self, project_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze project and generate test plan using local AI logic
        """
        try:
            # Prepare context for analysis
            context = self._prepare_context(project_config)

            # Generate test plan using local logic
            test_plan = self._generate_test_plan_local(context)

            # Analyze business logic
            business_rules = self._extract_business_rules_local(context)

            # Generate test scenarios
            test_scenarios = self._generate_test_scenarios_local(
                context, business_rules
            )

            return {
                "status": "success",
                "test_plan": test_plan,
                "business_rules": business_rules,
                "test_scenarios": test_scenarios,
                "recommendations": self._generate_recommendations_local(context),
                "metadata": {
                    "analysis_timestamp": self._get_timestamp(),
                    "model_used": "local-ai-analyzer",
                    "confidence_score": 0.80,
                },
            }

        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "fallback": self._generate_fallback_plan(project_config),
            }

    def _prepare_context(self, project_config: Dict[str, Any]) -> str:
        """Prepare context string for AI analysis"""
        context_parts = []

        # Project basic info
        context_parts.append(f"Project: {project_config.get('name', 'Unknown')}")
        context_parts.append(f"URL: {project_config.get('url', 'Not provided')}")

        # Documentation
        if project_config.get("documentation"):
            docs = project_config["documentation"]
            context_parts.append("Documentation available:")
            for doc_type, doc_url in docs.items():
                context_parts.append(f"- {doc_type}: {doc_url}")

        # Settings
        if project_config.get("settings"):
            settings = project_config["settings"]
            context_parts.append("Settings:")
            for key, value in settings.items():
                context_parts.append(f"- {key}: {value}")

        return "\n".join(context_parts)

    def _generate_test_plan_local(self, context: str) -> Dict[str, Any]:
        """Generate test plan using local analysis logic"""
        # Analyze context to determine test complexity
        is_complex = self._is_complex_application(context)

        if is_complex:
            return {
                "priority": "high",
                "estimated_time": "4-6 hours",
                "test_types": ["e2e", "api", "performance", "security"],
                "critical_paths": self.analysis_rules["critical_paths"],
                "api_endpoints": self.analysis_rules["api_patterns"],
                "ui_elements": self.analysis_rules["common_ui_elements"],
            }
        else:
            return {
                "priority": "medium",
                "estimated_time": "2-3 hours",
                "test_types": ["e2e", "api"],
                "critical_paths": ["Login", "Main navigation", "Core functionality"],
                "api_endpoints": ["Authentication", "Data retrieval"],
                "ui_elements": ["Login form", "Navigation menu", "Main content area"],
            }

    def _is_complex_application(self, context: str) -> bool:
        """Determine if application is complex based on context"""
        complex_indicators = [
            "dashboard",
            "admin",
            "api",
            "database",
            "authentication",
            "user management",
            "reports",
            "analytics",
            "integration",
        ]
        context_lower = context.lower()
        return any(indicator in context_lower for indicator in complex_indicators)

    def _extract_business_rules_local(self, context: str) -> List[str]:
        """Extract business rules using local analysis"""
        rules = [
            "Users must authenticate before accessing protected areas",
            "Form validation is required for all user inputs",
            "Data must be validated on both client and server side",
        ]

        # Add specific rules based on context
        context_lower = context.lower()
        if "admin" in context_lower:
            rules.append("Admin users have elevated permissions")
        if "payment" in context_lower or "transaction" in context_lower:
            rules.append("Payment transactions must be secure and validated")
        if "user" in context_lower and "management" in context_lower:
            rules.append("User data must be protected and anonymized")
        if "api" in context_lower:
            rules.append("API endpoints must implement rate limiting")

        return rules

    def _generate_test_scenarios_local(
        self, context: str, business_rules: List[str]
    ) -> List[Dict[str, Any]]:
        """Generate detailed test scenarios using local logic"""
        scenarios = [
            {
                "name": "User Login",
                "description": "Test user authentication functionality",
                "steps": [
                    "Navigate to login page",
                    "Enter valid credentials",
                    "Click login button",
                    "Verify successful login",
                ],
                "expected_result": "User is logged in and redirected to dashboard",
                "priority": "high",
            },
            {
                "name": "Form Validation",
                "description": "Test form validation for required fields",
                "steps": [
                    "Navigate to form page",
                    "Submit form without required fields",
                    "Verify validation messages appear",
                    "Fill required fields and submit",
                    "Verify successful submission",
                ],
                "expected_result": "Validation works correctly",
                "priority": "medium",
            },
        ]

        # Add context-specific scenarios
        context_lower = context.lower()
        if "admin" in context_lower:
            scenarios.append(
                {
                    "name": "Admin Access Control",
                    "description": "Test admin-only functionality access",
                    "steps": [
                        "Login as regular user",
                        "Try to access admin panel",
                        "Verify access is denied",
                        "Login as admin user",
                        "Verify admin panel is accessible",
                    ],
                    "expected_result": "Access control works correctly",
                    "priority": "high",
                }
            )

        if "api" in context_lower:
            scenarios.append(
                {
                    "name": "API Endpoint Testing",
                    "description": "Test API endpoint functionality",
                    "steps": [
                        "Send GET request to API endpoint",
                        "Verify response status is 200",
                        "Validate response structure",
                        "Test error handling with invalid data",
                    ],
                    "expected_result": "API responds correctly",
                    "priority": "high",
                }
            )

        return scenarios

    def _generate_recommendations_local(self, context: str) -> List[str]:
        """Generate recommendations for testing approach"""
        recommendations = [
            "Start with critical user journeys (login, main functionality)",
            "Implement API testing for all backend endpoints",
            "Add visual regression testing for UI consistency",
            "Consider performance testing for high-traffic scenarios",
            "Implement security testing for authentication and data protection",
        ]

        # Add context-specific recommendations
        context_lower = context.lower()
        if "complex" in context_lower or "enterprise" in context_lower:
            recommendations.extend(
                [
                    "Implement comprehensive test data management",
                    "Add integration testing between modules",
                    "Consider load testing for scalability",
                ]
            )

        return recommendations

    def _generate_fallback_plan(self, project_config: Dict[str, Any]) -> Dict[str, Any]:
        """Generate fallback plan when AI fails"""
        return {
            "test_plan": {
                "priority": "high",
                "estimated_time": "2-3 hours",
                "test_types": ["e2e", "api"],
                "critical_paths": ["Login", "Main navigation", "Core functionality"],
                "api_endpoints": ["Authentication", "Data retrieval"],
                "ui_elements": ["Login form", "Navigation menu", "Main content area"],
            },
            "business_rules": [
                "Users must authenticate before accessing protected areas",
                "Form validation is required for all user inputs",
            ],
            "test_scenarios": [
                {
                    "name": "Basic Functionality",
                    "description": "Test basic application functionality",
                    "priority": "high",
                }
            ],
        }

    # Specialized Analysis Methods using NEO Prompts

    def analyze_web_application(
        self, parsed_data: Dict[str, Any], business_context: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Specialized web application analysis using dedicated prompt"""
        context = {
            "application_data": json.dumps(parsed_data, indent=2),
            "business_context": json.dumps(business_context or {}, indent=2),
        }
        return self._analyze_with_prompt("web_app_analysis", context)

    def generate_test_strategy(self, project_details: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive test strategy"""
        context = {
            "tech_stack": project_details.get("technology_stack", "Unknown"),
            "app_type": project_details.get("application_type", "Web Application"),
            "team_size": project_details.get("team_size", "Small (2-5)"),
            "timeline": project_details.get("timeline", "3-6 months"),
            "budget": project_details.get("budget_constraints", "Medium"),
            "parsed_data": json.dumps(project_details.get("parsed_data", {}), indent=2),
            "requirements": json.dumps(
                project_details.get("requirements", {}), indent=2
            ),
        }
        return self._analyze_with_prompt("test_strategy", context)

    def recommend_frameworks(self, project_context: Dict[str, Any]) -> Dict[str, Any]:
        """Recommend optimal testing frameworks"""
        context = {
            "tech_stack": json.dumps(
                project_context.get("technology_stack", {}), indent=2
            ),
            "team_skills": json.dumps(project_context.get("team_skills", {}), indent=2),
            "requirements": json.dumps(
                project_context.get("requirements", {}), indent=2
            ),
            "constraints": json.dumps(project_context.get("constraints", {}), indent=2),
            "app_type": project_context.get("application_type", "Web Application"),
        }
        return self._analyze_with_prompt("framework_selection", context)

    def analyze_security(self, security_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze security aspects"""
        context = {
            "security_model": json.dumps(
                security_data.get("security_model", {}), indent=2
            ),
            "auth_methods": json.dumps(
                security_data.get("authentication", {}), indent=2
            ),
            "data_handling": json.dumps(
                security_data.get("data_handling", {}), indent=2
            ),
            "api_endpoints": json.dumps(
                security_data.get("api_endpoints", {}), indent=2
            ),
            "compliance": json.dumps(
                security_data.get("compliance_requirements", {}), indent=2
            ),
        }
        return self._analyze_with_prompt("security_analysis", context)

    def get_available_analysis_types(self) -> List[str]:
        """Get list of available analysis types"""
        return [
            "web_app_analysis",
            "test_strategy",
            "framework_selection",
            "security_analysis",
        ]

    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        return datetime.now().isoformat()

    # Local analysis methods for specialized prompts

    def _analyze_web_application_local(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Local web application analysis"""
        return {
            "analysis_type": "web_application",
            "complexity": "medium",
            "recommended_tests": ["e2e", "api", "ui"],
            "critical_elements": self.analysis_rules["common_ui_elements"][:5],
            "security_considerations": self.analysis_rules["security_checks"][:3],
        }

    def _generate_test_strategy_local(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Generate test strategy using local logic"""
        return {
            "strategy_type": "comprehensive",
            "phases": ["unit", "integration", "e2e", "performance"],
            "tools_recommended": ["pytest", "selenium", "playwright"],
            "timeline": "2-4 weeks",
            "team_size": "2-4 testers",
        }

    def _recommend_frameworks_local(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Recommend testing frameworks using local logic"""
        return {
            "python_frameworks": ["pytest", "selenium", "requests"],
            "javascript_frameworks": ["jest", "playwright", "cypress"],
            "api_testing": ["requests", "httpx", "pytest-httpx"],
            "performance_testing": ["locust", "pytest-benchmark"],
            "recommendation": "Use pytest + selenium for Python, jest + playwright for JavaScript",
        }

    def _analyze_security_local(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze security using local logic"""
        return {
            "security_level": "medium",
            "vulnerabilities_to_test": self.analysis_rules["security_checks"],
            "recommended_tools": ["bandit", "safety", "snyk"],
            "priority_areas": ["authentication", "input_validation", "data_protection"],
        }

    def _default_analysis(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Default analysis for unknown prompt types"""
        return {
            "analysis_type": "general",
            "status": "completed",
            "recommendations": ["Run basic smoke tests", "Test critical user flows"],
        }
