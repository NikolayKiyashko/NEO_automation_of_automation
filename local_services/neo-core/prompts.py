"""
NEO Core - AI Prompts and Rules System
Specialized prompts for different types of analysis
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


class NEOPrompts:
    """Collection of specialized prompts for NEO Framework"""

    # Web Application Analysis
    WEB_APP_ANALYSIS = PromptTemplate(
        name="web_app_analysis",
        system_prompt="""You are an expert test automation engineer analyzing web applications.
Your task is to analyze parsed web application data and provide comprehensive testing recommendations.

Focus on:
1. Critical user flows and business logic
2. Security vulnerabilities and edge cases
3. Performance bottlenecks and scalability issues
4. Cross-browser compatibility concerns
5. Accessibility compliance requirements
6. API integration points and data flows

Provide actionable, specific recommendations with priority levels.""",
        user_prompt_template="""Analyze this web application data and provide testing recommendations:

APPLICATION DATA:
{application_data}

BUSINESS CONTEXT:
{business_context}

Please provide:
1. Critical test scenarios (High Priority)
2. Security test cases
3. Performance test recommendations
4. API testing strategy
5. Cross-browser test matrix
6. Accessibility test checklist

Format as structured JSON with priority levels and implementation details.""",
        temperature=0.2,
        max_tokens=3000,
    )

    # Test Strategy Planning
    TEST_STRATEGY = PromptTemplate(
        name="test_strategy",
        system_prompt="""You are a senior QA architect designing comprehensive test strategies.
Your expertise covers all testing types: unit, integration, E2E, performance, security, and accessibility.

Consider:
- Risk-based testing approach
- Test pyramid principles
- CI/CD integration requirements
- Resource optimization
- Maintenance overhead
- ROI of different test types

Provide detailed, implementable strategies with clear rationale.""",
        user_prompt_template="""Design a comprehensive test strategy for this project:

PROJECT DETAILS:
- Technology Stack: {tech_stack}
- Application Type: {app_type}
- Team Size: {team_size}
- Timeline: {timeline}
- Budget Constraints: {budget}

PARSED APPLICATION DATA:
{parsed_data}

BUSINESS REQUIREMENTS:
{requirements}

Provide:
1. Test pyramid distribution (percentages)
2. Framework recommendations per layer
3. CI/CD integration strategy
4. Risk assessment and mitigation
5. Resource allocation plan
6. Success metrics and KPIs

Format as detailed implementation roadmap.""",
        temperature=0.1,
        max_tokens=4000,
    )

    # Business Rules Extraction
    BUSINESS_RULES = PromptTemplate(
        name="business_rules",
        system_prompt="""You are a business analyst expert at extracting business rules from application data.
Focus on identifying implicit and explicit business logic that needs testing validation.

Look for:
- Validation rules and constraints
- Workflow dependencies
- User permission matrices
- Data transformation rules
- Integration requirements
- Compliance requirements

Extract rules that are testable and measurable.""",
        user_prompt_template="""Extract business rules from this application analysis:

APPLICATION STRUCTURE:
{app_structure}

FORMS AND VALIDATION:
{forms_data}

API ENDPOINTS:
{api_data}

USER FLOWS:
{user_flows}

Extract:
1. Input validation rules
2. Business workflow rules
3. Authorization/permission rules
4. Data processing rules
5. Integration constraints
6. Compliance requirements

Format each rule with:
- Rule description
- Test conditions
- Expected behavior
- Priority level
- Dependencies""",
        temperature=0.1,
        max_tokens=2500,
    )

    # Test Scenario Generation
    TEST_SCENARIOS = PromptTemplate(
        name="test_scenarios",
        system_prompt="""You are an expert test case designer creating comprehensive test scenarios.
Generate realistic, edge-case-aware test scenarios that cover both happy path and failure conditions.

Consider:
- Boundary value analysis
- Equivalence partitioning
- State transition testing
- Error handling scenarios
- Performance edge cases
- Security attack vectors

Create scenarios that are specific, measurable, and automatable.""",
        user_prompt_template="""Generate detailed test scenarios based on this analysis:

BUSINESS RULES:
{business_rules}

APPLICATION FEATURES:
{features}

USER PERSONAS:
{personas}

RISK AREAS:
{risks}

Generate scenarios for:
1. Happy path workflows
2. Edge cases and boundary conditions
3. Error handling and recovery
4. Security vulnerabilities
5. Performance stress points
6. Integration failures

For each scenario provide:
- Scenario name and description
- Preconditions and setup
- Step-by-step actions
- Expected results
- Test data requirements
- Priority and risk level""",
        temperature=0.3,
        max_tokens=3500,
    )

    # Framework Selection
    FRAMEWORK_SELECTION = PromptTemplate(
        name="framework_selection",
        system_prompt="""You are a technical architect specializing in test automation frameworks.
Your expertise covers all major testing frameworks across different languages and platforms.

Evaluate frameworks based on:
- Technical compatibility
- Team expertise requirements
- Maintenance overhead
- Community support
- Integration capabilities
- Scalability potential
- Cost considerations

Provide specific, justified recommendations.""",
        user_prompt_template="""Recommend optimal testing frameworks for this project:

TECHNOLOGY STACK:
{tech_stack}

TEAM SKILLS:
{team_skills}

PROJECT REQUIREMENTS:
{requirements}

CONSTRAINTS:
{constraints}

APPLICATION TYPE:
{app_type}

Recommend frameworks for:
1. Unit Testing
2. Integration Testing
3. E2E Testing
4. API Testing
5. Performance Testing
6. Security Testing

For each recommendation provide:
- Framework name and version
- Justification and benefits
- Implementation complexity
- Learning curve assessment
- Integration requirements
- Alternative options""",
        temperature=0.2,
        max_tokens=3000,
    )

    # Code Quality Analysis
    CODE_QUALITY = PromptTemplate(
        name="code_quality",
        system_prompt="""You are a code quality expert analyzing application structure for testability.
Focus on identifying code smells, architectural issues, and testability concerns.

Analyze:
- Code complexity and maintainability
- Dependency injection patterns
- Separation of concerns
- Error handling strategies
- Logging and monitoring
- Security best practices

Provide actionable improvement recommendations.""",
        user_prompt_template="""Analyze code quality and testability from this application data:

APPLICATION STRUCTURE:
{structure}

CODE PATTERNS:
{patterns}

DEPENDENCIES:
{dependencies}

ARCHITECTURE:
{architecture}

Provide analysis on:
1. Testability assessment
2. Code complexity issues
3. Architectural concerns
4. Security vulnerabilities
5. Performance bottlenecks
6. Maintainability risks

Include:
- Specific issues found
- Impact assessment
- Improvement recommendations
- Testing implications
- Refactoring suggestions""",
        temperature=0.1,
        max_tokens=2500,
    )

    # Performance Analysis
    PERFORMANCE_ANALYSIS = PromptTemplate(
        name="performance_analysis",
        system_prompt="""You are a performance engineering expert analyzing applications for performance testing strategy.
Focus on identifying performance bottlenecks, scalability concerns, and optimization opportunities.

Consider:
- Load patterns and user behavior
- Resource utilization patterns
- Database query optimization
- Caching strategies
- Network latency issues
- Third-party integrations

Design comprehensive performance testing approaches.""",
        user_prompt_template="""Analyze performance characteristics and design testing strategy:

APPLICATION ARCHITECTURE:
{architecture}

USER LOAD PATTERNS:
{load_patterns}

INTEGRATION POINTS:
{integrations}

RESOURCE REQUIREMENTS:
{resources}

PERFORMANCE GOALS:
{goals}

Provide:
1. Performance risk assessment
2. Load testing strategy
3. Stress testing scenarios
4. Monitoring recommendations
5. Optimization opportunities
6. Scalability planning

Include specific metrics, thresholds, and testing tools recommendations.""",
        temperature=0.2,
        max_tokens=3000,
    )

    # Security Analysis
    SECURITY_ANALYSIS = PromptTemplate(
        name="security_analysis",
        system_prompt="""You are a cybersecurity expert analyzing applications for security testing requirements.
Focus on identifying security vulnerabilities, attack vectors, and compliance requirements.

Analyze:
- Authentication and authorization flaws
- Input validation vulnerabilities
- Data protection concerns
- API security issues
- Infrastructure security
- Compliance requirements (GDPR, HIPAA, etc.)

Design comprehensive security testing strategies.""",
        user_prompt_template="""Analyze security aspects and design security testing strategy:

APPLICATION SECURITY MODEL:
{security_model}

AUTHENTICATION METHODS:
{auth_methods}

DATA HANDLING:
{data_handling}

API ENDPOINTS:
{api_endpoints}

COMPLIANCE REQUIREMENTS:
{compliance}

Provide:
1. Security risk assessment
2. Vulnerability testing scenarios
3. Penetration testing strategy
4. Compliance validation tests
5. Security monitoring recommendations
6. Threat modeling insights

Include specific attack vectors, testing tools, and validation criteria.""",
        temperature=0.1,
        max_tokens=3000,
    )

    @classmethod
    def get_prompt(cls, prompt_name: str) -> PromptTemplate:
        """Get prompt template by name"""
        prompt_map = {
            "web_app_analysis": cls.WEB_APP_ANALYSIS,
            "test_strategy": cls.TEST_STRATEGY,
            "business_rules": cls.BUSINESS_RULES,
            "test_scenarios": cls.TEST_SCENARIOS,
            "framework_selection": cls.FRAMEWORK_SELECTION,
            "code_quality": cls.CODE_QUALITY,
            "performance_analysis": cls.PERFORMANCE_ANALYSIS,
            "security_analysis": cls.SECURITY_ANALYSIS,
        }

        if prompt_name not in prompt_map:
            raise ValueError(f"Unknown prompt: {prompt_name}")

        return prompt_map[prompt_name]

    @classmethod
    def list_available_prompts(cls) -> List[str]:
        """List all available prompt names"""
        return [
            "web_app_analysis",
            "test_strategy",
            "business_rules",
            "test_scenarios",
            "framework_selection",
            "code_quality",
            "performance_analysis",
            "security_analysis",
        ]


class AnalysisRules:
    """Rules and guidelines for AI analysis"""

    QUALITY_GATES = {
        "min_test_coverage": 80,
        "max_complexity_score": 10,
        "max_response_time_ms": 2000,
        "min_security_score": 8,
        "max_technical_debt_ratio": 0.05,
    }

    PRIORITY_MATRIX = {
        "critical": {
            "business_impact": "high",
            "technical_risk": "high",
            "user_impact": "high",
        },
        "high": {
            "business_impact": "high",
            "technical_risk": "medium",
            "user_impact": "medium",
        },
        "medium": {
            "business_impact": "medium",
            "technical_risk": "medium",
            "user_impact": "low",
        },
        "low": {
            "business_impact": "low",
            "technical_risk": "low",
            "user_impact": "low",
        },
    }

    FRAMEWORK_COMPATIBILITY = {
        "javascript": {
            "unit": ["jest", "mocha", "jasmine"],
            "e2e": ["playwright", "cypress", "selenium"],
            "api": ["supertest", "newman", "postman"],
        },
        "python": {
            "unit": ["pytest", "unittest", "nose2"],
            "e2e": ["selenium", "playwright-python"],
            "api": ["requests", "httpx", "tavern"],
        },
        "java": {
            "unit": ["junit", "testng"],
            "e2e": ["selenium", "playwright-java"],
            "api": ["rest-assured", "okhttp"],
        },
    }

    @classmethod
    def validate_analysis_result(cls, result: Dict[str, Any]) -> Dict[str, Any]:
        """Validate AI analysis result against quality gates"""
        validation_result = {"valid": True, "warnings": [], "errors": []}

        # Check required fields
        required_fields = ["test_plan", "business_rules", "test_scenarios"]
        for field in required_fields:
            if field not in result:
                validation_result["errors"].append(f"Missing required field: {field}")
                validation_result["valid"] = False

        # Check quality gates
        if "quality_metrics" in result:
            metrics = result["quality_metrics"]

            for gate, threshold in cls.QUALITY_GATES.items():
                if gate in metrics:
                    if isinstance(threshold, (int, float)):
                        if "min_" in gate and metrics[gate] < threshold:
                            validation_result["warnings"].append(
                                f"{gate} ({metrics[gate]}) below threshold ({threshold})"
                            )
                        elif "max_" in gate and metrics[gate] > threshold:
                            validation_result["warnings"].append(
                                f"{gate} ({metrics[gate]}) above threshold ({threshold})"
                            )

        return validation_result

    @classmethod
    def get_priority_score(
        cls, business_impact: str, technical_risk: str, user_impact: str
    ) -> str:
        """Calculate priority based on impact factors"""
        impact_scores = {"high": 3, "medium": 2, "low": 1}

        total_score = (
            impact_scores.get(business_impact, 1)
            + impact_scores.get(technical_risk, 1)
            + impact_scores.get(user_impact, 1)
        )

        if total_score >= 8:
            return "critical"
        elif total_score >= 6:
            return "high"
        elif total_score >= 4:
            return "medium"
        else:
            return "low"
