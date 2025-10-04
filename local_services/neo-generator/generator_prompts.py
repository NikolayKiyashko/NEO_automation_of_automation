"""
NEO Generator - Specialized AI Prompts for Test Generation and Code Quality
"""

from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class PromptTemplate:
    """Template for AI prompts"""
    name: str
    system_prompt: str
    user_prompt_template: str
    temperature: float = 0.1
    max_tokens: int = 2000


class GeneratorPrompts:
    """Collection of specialized prompts for NEO Generator"""

    # Test Case Design and Generation
    TEST_CASE_DESIGN = PromptTemplate(
        name="test_case_design",
        system_prompt="""You are an expert test automation engineer specializing in comprehensive test case design.

Your expertise includes:
1. Test case design patterns and best practices
2. Boundary value analysis and equivalence partitioning
3. User journey mapping and scenario coverage
4. Risk-based testing and priority assessment
5. Data-driven test design and parameterization
6. Cross-browser and cross-platform considerations
7. Accessibility and usability testing integration
8. Performance and security test case inclusion

Focus on creating maintainable, comprehensive, and efficient test suites.""",
        user_prompt_template="""Design comprehensive test cases for this application:

APPLICATION DATA:
{app_data}

USER FLOWS:
{user_flows}

BUSINESS REQUIREMENTS:
{requirements}

TECHNICAL CONSTRAINTS:
{constraints}

TARGET FRAMEWORK: {framework}

Please generate:
1. Critical path test scenarios (High Priority)
2. Edge case and boundary testing
3. Error handling and negative scenarios
4. Data validation and input testing
5. Cross-browser compatibility tests
6. Performance and load considerations
7. Security and accessibility checks
8. Regression test recommendations

Provide test cases with clear steps, expected results, and priority levels."""
    )

    # Framework-Specific Code Generation
    FRAMEWORK_CODE_GENERATION = PromptTemplate(
        name="framework_code_generation",
        system_prompt="""You are an expert in multiple test automation frameworks with deep knowledge of best practices.

Your expertise covers:
1. Playwright: Modern browser automation with auto-waiting
2. Selenium: Cross-browser WebDriver automation
3. Jest: JavaScript testing with mocking and assertions
4. Pytest: Python testing with fixtures and parametrization
5. Page Object Model implementation
6. Test data management and factories
7. Error handling and retry mechanisms
8. Reporting and logging integration

Always generate clean, maintainable, well-documented code following framework conventions.""",
        user_prompt_template="""Generate high-quality test code for {framework}:

TEST SCENARIOS:
{test_scenarios}

PAGE ELEMENTS:
{page_elements}

TEST DATA:
{test_data}

CONFIGURATION:
{config}

Please generate:
1. Complete test file with proper imports
2. Page Object classes (if applicable)
3. Test data setup and fixtures
4. Assertion strategies and error handling
5. Configuration and environment setup
6. Documentation and comments
7. Best practices implementation
8. Maintenance considerations

Code should be production-ready and follow {framework} conventions."""
    )

    # Page Object Model Optimization
    PAGE_OBJECT_DESIGN = PromptTemplate(
        name="page_object_design",
        system_prompt="""You are an expert in Page Object Model design and implementation across multiple frameworks.

Your expertise includes:
1. Page Object pattern best practices
2. Element encapsulation and abstraction
3. Action method design and naming
4. Wait strategies and synchronization
5. Error handling and recovery
6. Inheritance and composition patterns
7. Cross-framework compatibility
8. Maintenance and scalability considerations

Focus on creating reusable, maintainable, and robust page objects.""",
        user_prompt_template="""Design optimal Page Object Model structure:

PAGE ANALYSIS:
{page_analysis}

ELEMENTS AND INTERACTIONS:
{elements}

USER ACTIONS:
{actions}

FRAMEWORK: {framework}

EXISTING PATTERNS:
{existing_patterns}

Please design:
1. Page Object class structure
2. Element locator strategies
3. Action method implementations
4. Wait and synchronization strategies
5. Error handling approaches
6. Inheritance/composition patterns
7. Test data integration
8. Maintenance guidelines

Provide complete, production-ready code with documentation."""
    )

    # Test Data Strategy and Generation
    TEST_DATA_STRATEGY = PromptTemplate(
        name="test_data_strategy",
        system_prompt="""You are an expert in test data management and generation strategies.

Your expertise covers:
1. Test data categorization and lifecycle
2. Dynamic data generation with Faker
3. Database seeding and cleanup strategies
4. API data setup and teardown
5. Environment-specific data management
6. Data privacy and security considerations
7. Performance impact of data operations
8. Data-driven testing implementation

Focus on efficient, maintainable, and secure test data strategies.""",
        user_prompt_template="""Design comprehensive test data strategy:

APPLICATION SCHEMA:
{app_schema}

DATA REQUIREMENTS:
{data_requirements}

TEST SCENARIOS:
{test_scenarios}

ENVIRONMENT CONSTRAINTS:
{env_constraints}

FRAMEWORK: {framework}

Please design:
1. Test data categorization and structure
2. Data generation and factory patterns
3. Database setup and cleanup strategies
4. API data management approaches
5. Environment-specific configurations
6. Data privacy and security measures
7. Performance optimization techniques
8. Maintenance and versioning strategies

Include code examples and implementation guidelines."""
    )

    # Code Quality and Standards
    CODE_QUALITY_REVIEW = PromptTemplate(
        name="code_quality_review",
        system_prompt="""You are an expert code reviewer specializing in test automation code quality and standards.

Your expertise includes:
1. Code readability and maintainability
2. Testing best practices and patterns
3. Performance optimization techniques
4. Security considerations in test code
5. Documentation and commenting standards
6. Error handling and logging practices
7. Framework-specific conventions
8. CI/CD integration requirements

Focus on creating high-quality, production-ready test automation code.""",
        user_prompt_template="""Review and improve this generated test code:

GENERATED CODE:
{generated_code}

FRAMEWORK: {framework}

REQUIREMENTS:
{requirements}

QUALITY STANDARDS:
{quality_standards}

Please analyze and improve:
1. Code structure and organization
2. Naming conventions and readability
3. Error handling and resilience
4. Performance and efficiency
5. Documentation and comments
6. Test coverage and completeness
7. Maintenance and scalability
8. Framework best practices adherence

Provide improved code with explanations for changes."""
    )

    # API Test Generation
    API_TEST_GENERATION = PromptTemplate(
        name="api_test_generation",
        system_prompt="""You are an expert in API testing and automation with comprehensive knowledge of REST, GraphQL, and WebSocket testing.

Your expertise covers:
1. REST API testing patterns and best practices
2. GraphQL query and mutation testing
3. WebSocket real-time communication testing
4. Authentication and authorization testing
5. Data validation and schema verification
6. Performance and load testing for APIs
7. Error handling and edge case testing
8. Contract testing and API versioning

Focus on comprehensive, maintainable API test automation.""",
        user_prompt_template="""Generate comprehensive API tests:

API SPECIFICATION:
{api_spec}

ENDPOINTS:
{endpoints}

AUTHENTICATION:
{auth_config}

TEST SCENARIOS:
{scenarios}

FRAMEWORK: {framework}

Please generate:
1. Complete API test suite structure
2. Authentication and setup methods
3. CRUD operation test coverage
4. Data validation and schema tests
5. Error handling and edge cases
6. Performance and load considerations
7. Contract testing implementation
8. Documentation and maintenance guides

Include proper assertions, error handling, and test data management."""
    )

    # Mobile Test Generation
    MOBILE_TEST_GENERATION = PromptTemplate(
        name="mobile_test_generation",
        system_prompt="""You are an expert in mobile test automation with deep knowledge of iOS and Android testing.

Your expertise covers:
1. Appium framework and capabilities
2. Native app testing strategies
3. Hybrid and web app testing
4. Device-specific considerations
5. Gesture and touch interaction testing
6. Performance and battery testing
7. Cross-platform compatibility
8. Cloud testing integration

Focus on robust, cross-platform mobile test automation.""",
        user_prompt_template="""Generate mobile test automation code:

APP ANALYSIS:
{app_analysis}

MOBILE ELEMENTS:
{mobile_elements}

USER INTERACTIONS:
{interactions}

PLATFORMS: {platforms}

FRAMEWORK: Appium + {test_framework}

Please generate:
1. Mobile test suite structure
2. Device capability configurations
3. Page Object implementations for mobile
4. Gesture and interaction methods
5. Cross-platform compatibility handling
6. Performance testing integration
7. Cloud testing setup
8. Maintenance and debugging guides

Include platform-specific considerations and best practices."""
    )


class GeneratorRules:
    """Rules and guidelines for test generation quality"""

    QUALITY_GATES = {
        "code_quality": {
            "cyclomatic_complexity": 10,
            "function_length": 50,
            "class_length": 300,
            "documentation_coverage": 0.8
        },
        "test_coverage": {
            "critical_paths": 1.0,
            "edge_cases": 0.8,
            "error_scenarios": 0.9,
            "integration_points": 0.95
        },
        "maintainability": {
            "dry_principle": 0.9,
            "single_responsibility": 0.95,
            "naming_conventions": 1.0,
            "error_handling": 0.9
        }
    }

    FRAMEWORK_STANDARDS = {
        "playwright": {
            "auto_waiting": True,
            "page_object_required": True,
            "async_methods": True,
            "locator_strategy": "getBy* methods preferred"
        },
        "selenium": {
            "explicit_waits": True,
            "page_object_required": True,
            "driver_management": "WebDriverManager",
            "locator_strategy": "By class methods"
        },
        "jest": {
            "describe_blocks": True,
            "setup_teardown": "beforeEach/afterEach",
            "mocking": "jest.mock preferred",
            "assertions": "expect() style"
        },
        "pytest": {
            "fixtures": True,
            "parametrize": "pytest.mark.parametrize",
            "assertions": "assert statements",
            "setup_teardown": "fixtures preferred"
        }
    }

    @staticmethod
    def validate_test_quality(test_code: str, framework: str) -> Dict[str, Any]:
        """Validate generated test code quality"""
        
        quality_score = 0.0
        issues = []
        recommendations = []
        
        # Basic quality checks
        lines = test_code.split('\n')
        
        # Check for documentation
        if '"""' in test_code or "'''" in test_code:
            quality_score += 0.2
        else:
            issues.append("Missing documentation/docstrings")
        
        # Check for error handling
        if 'try:' in test_code or 'except:' in test_code:
            quality_score += 0.2
        else:
            recommendations.append("Consider adding error handling")
        
        # Framework-specific checks
        standards = GeneratorRules.FRAMEWORK_STANDARDS.get(framework.lower(), {})
        
        if framework.lower() == "playwright":
            if "await" in test_code:
                quality_score += 0.2
            if "page." in test_code:
                quality_score += 0.2
            if ".getBy" in test_code:
                quality_score += 0.2
        elif framework.lower() == "selenium":
            if "WebDriverWait" in test_code:
                quality_score += 0.2
            if "By." in test_code:
                quality_score += 0.2
        
        return {
            "quality_score": min(quality_score, 1.0),
            "grade": "excellent" if quality_score >= 0.9 else "good" if quality_score >= 0.7 else "needs_improvement",
            "issues": issues,
            "recommendations": recommendations
        }

    @staticmethod
    def get_framework_template(framework: str) -> Dict[str, str]:
        """Get framework-specific code templates"""
        
        templates = {
            "playwright": {
                "test_file": """
import { test, expect } from '@playwright/test';
import { {PageClass} } from '../pages/{page_file}';

test.describe('{TestSuite}', () => {
    test('{test_name}', async ({ page }) => {
        const {page_instance} = new {PageClass}(page);
        // Test implementation
    });
});
""",
                "page_object": """
export class {PageClass} {
    constructor(page) {
        this.page = page;
        // Locators
    }
    
    async {action_method}() {
        // Implementation
    }
}
"""
            },
            "selenium": {
                "test_file": """
import pytest
from selenium import webdriver
from pages.{page_file} import {PageClass}

class Test{TestClass}:
    def test_{test_name}(self, driver):
        page = {PageClass}(driver)
        # Test implementation
""",
                "page_object": """
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class {PageClass}:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def {action_method}(self):
        # Implementation
        pass
"""
            }
        }
        
        return templates.get(framework.lower(), {})


# Convenience functions for prompt usage
def get_test_design_prompt(app_data: Dict, user_flows: List, requirements: Dict, framework: str) -> str:
    """Get formatted test case design prompt"""
    
    prompt = GeneratorPrompts.TEST_CASE_DESIGN
    return prompt.user_prompt_template.format(
        app_data=app_data,
        user_flows=user_flows,
        requirements=requirements,
        constraints={},
        framework=framework
    )


def get_code_generation_prompt(framework: str, scenarios: List, elements: Dict, test_data: Dict) -> str:
    """Get formatted code generation prompt"""
    
    prompt = GeneratorPrompts.FRAMEWORK_CODE_GENERATION
    return prompt.user_prompt_template.format(
        framework=framework,
        test_scenarios=scenarios,
        page_elements=elements,
        test_data=test_data,
        config={}
    )


def get_page_object_prompt(page_analysis: Dict, elements: List, actions: List, framework: str) -> str:
    """Get formatted page object design prompt"""
    
    prompt = GeneratorPrompts.PAGE_OBJECT_DESIGN
    return prompt.user_prompt_template.format(
        page_analysis=page_analysis,
        elements=elements,
        actions=actions,
        framework=framework,
        existing_patterns={}
    )
