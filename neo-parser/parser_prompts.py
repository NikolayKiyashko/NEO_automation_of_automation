"""
NEO Parser - Specialized AI Prompts for Web Parsing and Analysis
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


class ParserPrompts:
    """Collection of specialized prompts for NEO Parser"""

    # Element Analysis and Locator Strategy
    ELEMENT_ANALYSIS = PromptTemplate(
        name="element_analysis",
        system_prompt="""You are an expert Selenium/Playwright automation engineer specializing in element identification and locator strategies.

Your expertise includes:
1. Robust locator strategies (ID, CSS, XPath, data attributes)
2. Anti-fragile locator patterns that survive UI changes
3. Performance-optimized element selection
4. Cross-browser compatibility considerations
5. Dynamic content handling strategies
6. Shadow DOM and iframe navigation

Always prioritize locator stability and maintainability over brevity.""",
        user_prompt_template="""Analyze these parsed elements and recommend optimal locator strategies:

PARSED ELEMENTS:
{elements_data}

PAGE CONTEXT:
{page_context}

APPLICATION TYPE:
{app_type}

Please provide:
1. Primary locator strategy for each critical element
2. Fallback locator options for reliability
3. Dynamic content handling recommendations
4. Performance optimization suggestions
5. Cross-browser compatibility notes
6. Maintenance and stability considerations

Format as JSON with element_id, primary_locator, fallback_locators, and strategy_notes."""
    )

    # Stealth Strategy Optimization
    STEALTH_STRATEGY = PromptTemplate(
        name="stealth_strategy",
        system_prompt="""You are an expert in web scraping stealth techniques and bot detection bypass.

Your expertise covers:
1. Browser fingerprinting mitigation
2. Human behavior simulation patterns
3. Request timing and rate limiting
4. User-Agent rotation strategies
5. Proxy and VPN considerations
6. JavaScript execution detection bypass
7. CAPTCHA avoidance techniques
8. Anti-bot system analysis

Focus on ethical web scraping and respect for robots.txt and rate limits.""",
        user_prompt_template="""Analyze this website and recommend optimal stealth parsing strategy:

WEBSITE DATA:
{website_data}

DETECTED PROTECTIONS:
{protections}

TARGET ELEMENTS:
{target_elements}

Please recommend:
1. Optimal stealth configuration
2. Request timing patterns
3. User-Agent rotation strategy
4. Proxy requirements
5. Human behavior simulation
6. Risk assessment and mitigation
7. Fallback strategies for detection

Prioritize reliability and ethical considerations."""
    )

    # Page Structure Analysis
    PAGE_STRUCTURE_ANALYSIS = PromptTemplate(
        name="page_structure_analysis",
        system_prompt="""You are an expert web application analyst specializing in page structure and user flow analysis.

Your expertise includes:
1. SPA vs MPA architecture recognition
2. Dynamic content loading patterns
3. Navigation flow analysis
4. Form submission workflows
5. Authentication and authorization flows
6. API endpoint identification
7. State management patterns
8. Performance bottleneck identification

Focus on understanding the complete user journey and technical implementation.""",
        user_prompt_template="""Analyze this page structure and identify key testing areas:

PAGE STRUCTURE:
{page_structure}

NAVIGATION DATA:
{navigation_data}

FORMS AND INTERACTIONS:
{forms_data}

API ENDPOINTS:
{api_endpoints}

Please analyze:
1. Application architecture type (SPA/MPA/Hybrid)
2. Critical user flows and journeys
3. Dynamic content loading patterns
4. Form validation and submission flows
5. Authentication/authorization requirements
6. API integration points
7. Performance considerations
8. Testing priority recommendations

Provide structured analysis with actionable insights."""
    )

    # Content Extraction Strategy
    CONTENT_EXTRACTION = PromptTemplate(
        name="content_extraction",
        system_prompt="""You are an expert in web content extraction and data parsing strategies.

Your expertise covers:
1. HTML structure analysis and parsing
2. CSS selector optimization
3. XPath expression crafting
4. JavaScript-rendered content handling
5. Data cleaning and normalization
6. Schema detection and validation
7. Error handling and fallback strategies
8. Performance optimization for large datasets

Focus on accurate, efficient, and maintainable extraction methods.""",
        user_prompt_template="""Analyze this content structure and recommend extraction strategies:

HTML STRUCTURE:
{html_structure}

TARGET DATA:
{target_data}

CONTENT PATTERNS:
{content_patterns}

DYNAMIC ELEMENTS:
{dynamic_elements}

Please recommend:
1. Primary extraction selectors
2. Data cleaning and normalization steps
3. Error handling strategies
4. Performance optimization techniques
5. Schema validation approaches
6. Fallback extraction methods
7. Monitoring and quality checks

Provide code examples where applicable."""
    )

    # Error Handling and Recovery
    ERROR_HANDLING = PromptTemplate(
        name="error_handling",
        system_prompt="""You are an expert in robust web parsing error handling and recovery strategies.

Your expertise includes:
1. Network timeout and retry strategies
2. Element not found recovery
3. JavaScript execution errors
4. Rate limiting and blocking detection
5. Page load failure handling
6. Dynamic content loading issues
7. Browser crash recovery
8. Data validation and sanitization

Focus on building resilient parsing systems that gracefully handle failures.""",
        user_prompt_template="""Analyze these parsing errors and recommend recovery strategies:

ERROR PATTERNS:
{error_patterns}

FAILURE SCENARIOS:
{failure_scenarios}

CURRENT HANDLING:
{current_handling}

SYSTEM REQUIREMENTS:
{requirements}

Please recommend:
1. Error categorization and handling strategies
2. Retry mechanisms and backoff patterns
3. Fallback parsing approaches
4. Monitoring and alerting setup
5. Recovery automation strategies
6. Performance impact mitigation
7. Logging and debugging improvements

Provide implementation examples and best practices."""
    )

    # Performance Optimization
    PERFORMANCE_OPTIMIZATION = PromptTemplate(
        name="performance_optimization",
        system_prompt="""You are an expert in web parsing performance optimization and scalability.

Your expertise covers:
1. Concurrent parsing strategies
2. Resource usage optimization
3. Memory management for large datasets
4. Browser instance pooling
5. Caching strategies and invalidation
6. Network optimization techniques
7. Database interaction optimization
8. Monitoring and profiling methods

Focus on scalable, efficient parsing solutions.""",
        user_prompt_template="""Analyze this parsing performance data and recommend optimizations:

PERFORMANCE METRICS:
{performance_metrics}

RESOURCE USAGE:
{resource_usage}

BOTTLENECKS:
{bottlenecks}

SCALE REQUIREMENTS:
{scale_requirements}

Please recommend:
1. Concurrency optimization strategies
2. Memory usage improvements
3. Network request optimization
4. Caching implementation approaches
5. Resource pooling strategies
6. Monitoring and alerting setup
7. Scalability planning recommendations

Include specific implementation guidance and metrics."""
    )


class ParserRules:
    """Rules and guidelines for parser optimization"""

    QUALITY_GATES = {
        "locator_stability": {
            "id_preferred": 0.9,
            "css_acceptable": 0.7,
            "xpath_minimal": 0.3
        },
        "performance_thresholds": {
            "page_load_time": 5.0,  # seconds
            "element_find_time": 2.0,  # seconds
            "memory_usage": 512,  # MB
        },
        "reliability_metrics": {
            "success_rate": 0.95,
            "retry_limit": 3,
            "timeout_threshold": 30.0  # seconds
        }
    }

    STEALTH_PRIORITIES = {
        "detection_risk": ["high", "medium", "low"],
        "stealth_methods": [
            "undetected_chromedriver",
            "selenium_stealth",
            "user_agent_rotation",
            "proxy_rotation",
            "timing_randomization"
        ],
        "fallback_strategies": [
            "requests_html",
            "cloudscraper",
            "playwright_stealth",
            "manual_headers"
        ]
    }

    @staticmethod
    def validate_locator_strategy(strategy: Dict[str, Any]) -> Dict[str, Any]:
        """Validate locator strategy against quality gates"""
        
        score = 0.0
        recommendations = []
        
        if strategy.get("primary_locator", {}).get("type") == "id":
            score += 0.4
        elif strategy.get("primary_locator", {}).get("type") == "css":
            score += 0.3
            recommendations.append("Consider using ID if available for better stability")
        elif strategy.get("primary_locator", {}).get("type") == "xpath":
            score += 0.1
            recommendations.append("XPath locators are fragile - consider CSS or ID alternatives")
        
        if len(strategy.get("fallback_locators", [])) >= 2:
            score += 0.3
        elif len(strategy.get("fallback_locators", [])) >= 1:
            score += 0.2
        else:
            recommendations.append("Add fallback locators for better reliability")
        
        if strategy.get("dynamic_handling"):
            score += 0.3
        else:
            recommendations.append("Consider dynamic content handling strategies")
        
        return {
            "score": score,
            "grade": "excellent" if score >= 0.9 else "good" if score >= 0.7 else "needs_improvement",
            "recommendations": recommendations
        }

    @staticmethod
    def assess_stealth_requirements(website_data: Dict[str, Any]) -> Dict[str, str]:
        """Assess stealth requirements based on website characteristics"""
        
        risk_level = "low"
        recommendations = []
        
        # Check for bot detection indicators
        if any(indicator in str(website_data).lower() for indicator in 
               ["cloudflare", "captcha", "bot detection", "rate limit"]):
            risk_level = "high"
            recommendations.extend([
                "Use undetected-chromedriver",
                "Implement request timing randomization",
                "Consider proxy rotation",
                "Add human behavior simulation"
            ])
        elif any(indicator in str(website_data).lower() for indicator in 
                 ["javascript required", "spa", "dynamic loading"]):
            risk_level = "medium"
            recommendations.extend([
                "Use selenium-stealth",
                "Implement proper wait strategies",
                "Add user-agent rotation"
            ])
        
        return {
            "risk_level": risk_level,
            "recommended_methods": recommendations,
            "fallback_strategies": ParserRules.STEALTH_PRIORITIES["fallback_strategies"][:2]
        }


# Convenience functions for prompt usage
def get_element_analysis_prompt(elements_data: Dict, page_context: str, app_type: str) -> str:
    """Get formatted element analysis prompt"""
    
    prompt = ParserPrompts.ELEMENT_ANALYSIS
    return prompt.user_prompt_template.format(
        elements_data=elements_data,
        page_context=page_context,
        app_type=app_type
    )


def get_stealth_strategy_prompt(website_data: Dict, protections: List, target_elements: List) -> str:
    """Get formatted stealth strategy prompt"""
    
    prompt = ParserPrompts.STEALTH_STRATEGY
    return prompt.user_prompt_template.format(
        website_data=website_data,
        protections=protections,
        target_elements=target_elements
    )


def get_performance_optimization_prompt(metrics: Dict, usage: Dict, bottlenecks: List, requirements: Dict) -> str:
    """Get formatted performance optimization prompt"""
    
    prompt = ParserPrompts.PERFORMANCE_OPTIMIZATION
    return prompt.user_prompt_template.format(
        performance_metrics=metrics,
        resource_usage=usage,
        bottlenecks=bottlenecks,
        scale_requirements=requirements
    )
