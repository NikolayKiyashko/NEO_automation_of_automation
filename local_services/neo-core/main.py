"""
NEO Core Service - Main Application
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, Optional
import yaml
import os
from pathlib import Path
from ai_analyzer import AIAnalyzer
from security_middleware import security_middleware

app = FastAPI(
    title="NEO Core Service",
    description="AI-powered test generation core service",
    version="0.1.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Security middleware
@app.middleware("http")
async def security_middleware_handler(request: Request, call_next):
    """Security middleware handler"""
    try:
        # Rate limiting check
        client_ip = security_middleware.get_client_ip(request)
        if not security_middleware.check_rate_limit(client_ip):
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded"},
                headers=security_middleware.create_security_headers(),
            )

        # Process request
        response = await call_next(request)

        # Add security headers
        for header, value in security_middleware.create_security_headers().items():
            response.headers[header] = value

        return response

    except HTTPException as e:
        return JSONResponse(
            status_code=e.status_code,
            content={"detail": e.detail},
            headers=security_middleware.create_security_headers(),
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
            headers=security_middleware.create_security_headers(),
        )


# Initialize AI Analyzers
ai_analyzer = None
enhanced_ai_analyzer = None

try:
    ai_analyzer = AIAnalyzer()
    print("Basic AI Analyzer initialized successfully")
except ValueError as e:
    print(f"Warning: Basic AI Analyzer not initialized: {e}")

try:
    from enhanced_ai_analyzer import EnhancedAIAnalyzer

    enhanced_ai_analyzer = EnhancedAIAnalyzer()
    print("Enhanced AI Analyzer initialized successfully")
except Exception as e:
    print(f"Warning: Enhanced AI Analyzer not initialized: {e}")


class ProjectConfig(BaseModel):
    """Project configuration model"""

    url: str
    name: str
    credentials: Optional[Dict[str, str]] = None
    documentation: Optional[Dict[str, str]] = None
    settings: Optional[Dict[str, Any]] = None


class TestPlan(BaseModel):
    """Generated test plan model"""

    project_name: str
    test_scenarios: list
    estimated_time: str
    priority: str


class WebAppAnalysisRequest(BaseModel):
    """Web application analysis request"""

    parsed_data: Dict[str, Any]
    business_context: Optional[Dict[str, Any]] = None


class TestStrategyRequest(BaseModel):
    """Test strategy generation request"""

    technology_stack: str
    application_type: str = "Web Application"
    team_size: str = "Small (2-5)"
    timeline: str = "3-6 months"
    budget_constraints: str = "Medium"
    parsed_data: Optional[Dict[str, Any]] = None
    requirements: Optional[Dict[str, Any]] = None


class FrameworkRecommendationRequest(BaseModel):
    """Framework recommendation request"""

    technology_stack: Dict[str, Any]
    team_skills: Dict[str, Any]
    requirements: Dict[str, Any]
    constraints: Optional[Dict[str, Any]] = None
    application_type: str = "Web Application"


class SecurityAnalysisRequest(BaseModel):
    """Security analysis request"""

    security_model: Dict[str, Any]
    authentication: Dict[str, Any]
    data_handling: Dict[str, Any]
    api_endpoints: Dict[str, Any]
    compliance_requirements: Optional[Dict[str, Any]] = None


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-core"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO Core Service", "version": "0.1.0", "status": "running"}


@app.post("/analyze-project")
async def analyze_project(config: ProjectConfig, request: Request):
    """
    Analyze project and generate test plan using AI
    """
    try:
        # Security check
        await security_middleware.security_check(request, config.dict())

        if not ai_analyzer:
            # Fallback when AI is not available - create test plan from parsed data
            parsing_data = (
                config.settings.get("parsing_data", {}) if config.settings else {}
            )

            # Extract specific test scenarios from parsed data
            test_scenarios = []
            if parsing_data and "data" in parsing_data:
                website_data = parsing_data["data"]

                # Generate specific tests based on parsed elements
                if website_data.get("forms"):
                    form_count = len(website_data["forms"])
                    test_scenarios.append(f"Form validation tests ({form_count} forms)")
                    test_scenarios.append("Form submission tests")
                    test_scenarios.append("Form field validation tests")

                if website_data.get("buttons"):
                    button_count = len(website_data["buttons"])
                    test_scenarios.append(
                        f"Button interaction tests ({button_count} buttons)"
                    )
                    test_scenarios.append("Button click functionality tests")

                if website_data.get("links"):
                    link_count = len(website_data["links"])
                    test_scenarios.append(f"Navigation link tests ({link_count} links)")
                    test_scenarios.append("Link accessibility tests")

                if website_data.get("navigation"):
                    nav_count = len(website_data["navigation"])
                    test_scenarios.append(f"Navigation menu tests ({nav_count} menus)")
                    test_scenarios.append("Navigation structure tests")

                if website_data.get("inputs"):
                    input_count = len(website_data["inputs"])
                    test_scenarios.append(f"Input field tests ({input_count} inputs)")
                    test_scenarios.append("Input validation tests")

                if website_data.get("content_areas"):
                    content_count = len(website_data["content_areas"])
                    test_scenarios.append(
                        f"Content verification tests ({content_count} areas)"
                    )
                    test_scenarios.append("Content accessibility tests")

                if website_data.get("api_endpoints"):
                    api_count = len(website_data["api_endpoints"])
                    test_scenarios.append(f"API endpoint tests ({api_count} endpoints)")
                    test_scenarios.append("API response validation tests")

                # Add page load test
                test_scenarios.append("Page load performance test")

                # Add security tests if security data is available
                if parsing_data.get("intelligence", {}).get("security_assessment"):
                    test_scenarios.append("Security vulnerability tests")
                    test_scenarios.append("Authentication security tests")
            else:
                # Default fallback
                test_scenarios = [
                    "Login functionality",
                    "User registration",
                    "Main navigation",
                    "API endpoints validation",
                ]

            test_plan = TestPlan(
                project_name=config.name,
                test_scenarios=test_scenarios,
                estimated_time="2-3 hours",
                priority="high",
            )

            return {
                "status": "success",
                "test_plan": test_plan.dict(),
                "parsing_data": parsing_data,  # Include parsed data for generator
                "next_steps": [
                    "Generate test code from parsed elements",
                    "Create page objects with specific locators",
                    "Implement test scenarios",
                ],
                "ai_available": False,
            }

        # Use AI analyzer
        project_data = {
            "name": config.name,
            "url": config.url,
            "credentials": config.credentials,
            "documentation": config.documentation,
            "settings": config.settings,
        }

        analysis_result = ai_analyzer.analyze_project(project_data)

        if analysis_result["status"] == "success":
            return {
                "status": "success",
                "test_plan": analysis_result["test_plan"],
                "business_rules": analysis_result["business_rules"],
                "test_scenarios": analysis_result["test_scenarios"],
                "recommendations": analysis_result["recommendations"],
                "next_steps": [
                    "Parse web application",
                    "Extract UI elements",
                    "Generate test code",
                ],
                "ai_available": True,
            }
        else:
            # Use fallback plan
            return {
                "status": "success",
                "test_plan": analysis_result["fallback"]["test_plan"],
                "business_rules": analysis_result["fallback"]["business_rules"],
                "test_scenarios": analysis_result["fallback"]["test_scenarios"],
                "next_steps": [
                    "Parse web application",
                    "Extract UI elements",
                    "Generate test code",
                ],
                "ai_available": False,
                "ai_error": analysis_result["error"],
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-tests")
async def generate_tests(project_data: Dict[str, Any]):
    """
    Generate tests based on analyzed project data
    """
    try:
        # TODO: Implement test generation logic
        return {
            "status": "success",
            "message": "Tests generated successfully",
            "generated_files": [
                "tests/e2e/login_test.py",
                "tests/api/auth_test.py",
                "tests/load/performance_test.py",
            ],
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-web-app")
async def analyze_web_application(request: WebAppAnalysisRequest):
    """Analyze web application using specialized AI prompts"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        result = ai_analyzer.analyze_web_application(
            request.parsed_data, request.business_context
        )
        return {"status": "success", "analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-test-strategy")
async def generate_test_strategy(request: TestStrategyRequest):
    """Generate comprehensive test strategy"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        project_details = {
            "technology_stack": request.technology_stack,
            "application_type": request.application_type,
            "team_size": request.team_size,
            "timeline": request.timeline,
            "budget_constraints": request.budget_constraints,
            "parsed_data": request.parsed_data or {},
            "requirements": request.requirements or {},
        }

        result = ai_analyzer.generate_test_strategy(project_details)
        return {"status": "success", "strategy": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/recommend-frameworks")
async def recommend_frameworks(request: FrameworkRecommendationRequest):
    """Recommend optimal testing frameworks"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        project_context = {
            "technology_stack": request.technology_stack,
            "team_skills": request.team_skills,
            "requirements": request.requirements,
            "constraints": request.constraints or {},
            "application_type": request.application_type,
        }

        result = ai_analyzer.recommend_frameworks(project_context)
        return {"status": "success", "recommendations": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-security")
async def analyze_security(request: SecurityAnalysisRequest):
    """Analyze security aspects of the application"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        security_data = {
            "security_model": request.security_model,
            "authentication": request.authentication,
            "data_handling": request.data_handling,
            "api_endpoints": request.api_endpoints,
            "compliance_requirements": request.compliance_requirements or {},
        }

        result = ai_analyzer.analyze_security(security_data)
        return {"status": "success", "security_analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-from-parser")
async def analyze_from_parser_data(parser_data: Dict[str, Any], request: Request):
    """
    Analyze project using data from the unified crawler-parser system

    This endpoint accepts data directly from the unified parser service
    and generates comprehensive test plans and analysis.
    """
    try:
        # Security check
        await security_middleware.security_check(request, parser_data)

        # Extract core data from parser response
        core_data = parser_data.get("core_service_data", {})
        if not core_data:
            raise HTTPException(
                status_code=400, detail="No core service data found in parser response"
            )

        # Create enhanced test plan using rich parser data
        test_plan = await _create_enhanced_test_plan(core_data)

        # Extract business insights from intelligence data
        intelligence_data = core_data.get("intelligence", {})
        business_insights = await _extract_business_insights(intelligence_data)

        # Generate recommendations
        recommendations = await _generate_enhanced_recommendations(core_data)

        return {
            "status": "success",
            "test_plan": test_plan,
            "business_insights": business_insights,
            "recommendations": recommendations,
            "parser_metadata": {
                "total_pages_analyzed": core_data.get("metadata", {}).get(
                    "total_pages_analyzed", 0
                ),
                "confidence_score": core_data.get("metadata", {}).get(
                    "confidence_score", 0.0
                ),
                "success_rate": core_data.get("metadata", {}).get("success_rate", 0.0),
            },
            "next_steps": [
                "Generate comprehensive test framework",
                "Create page objects with extracted locators",
                "Implement security and performance tests",
                "Set up CI/CD integration",
            ],
            "ai_available": False,  # Using local analysis
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/comprehensive-analysis")
async def comprehensive_analysis(
    parser_data: Dict[str, Any],
    user_documentation: Optional[Dict[str, Any]] = None,
    test_data: Optional[Dict[str, Any]] = None,
    request: Request = None,
):
    """
    Comprehensive site analysis using enhanced AI analyzer

    This endpoint performs deep analysis of the site structure, creates unique locators,
    generates comprehensive test scenarios, and integrates user documentation and test data.
    """
    try:
        if request:
            # Security check
            await security_middleware.security_check(request, parser_data)

        if not enhanced_ai_analyzer:
            raise HTTPException(
                status_code=503,
                detail="Enhanced AI Analyzer not available. Please use /analyze-from-parser endpoint.",
            )

        # Extract core data from parser response
        core_data = parser_data.get("core_service_data", {})
        if not core_data:
            raise HTTPException(
                status_code=400, detail="No core service data found in parser response"
            )

        # Perform comprehensive analysis
        analysis_result = enhanced_ai_analyzer.analyze_comprehensive_site_data(
            core_data, user_documentation, test_data
        )

        if analysis_result.get("status") == "error":
            raise HTTPException(
                status_code=500,
                detail=f"Analysis failed: {analysis_result.get('error', 'Unknown error')}",
            )

        return {
            "status": "success",
            "analysis_type": "comprehensive",
            "analysis_result": analysis_result,
            "generator_ready_data": {
                "site_structure": analysis_result.get("site_structure"),
                "unique_locators": analysis_result.get("unique_locators"),
                "test_scenarios": analysis_result.get("test_scenarios"),
                "validation_rules": analysis_result.get("validation_rules"),
                "analysis_metadata": analysis_result.get("analysis_metadata"),
            },
            "next_steps": [
                "Generate test framework with unique locators",
                "Implement comprehensive test scenarios",
                "Set up test data management",
                "Configure CI/CD pipeline",
            ],
            "ai_available": True,
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def _create_enhanced_test_plan(core_data: Dict[str, Any]) -> Dict[str, Any]:
    """Create enhanced test plan from rich parser data"""
    website_data = core_data.get("data", {})

    # Calculate complexity based on element counts
    total_elements = sum(len(website_data.get(key, [])) for key in website_data.keys())
    complexity = (
        "high" if total_elements > 50 else "medium" if total_elements > 20 else "low"
    )

    # Estimate time based on complexity and elements
    base_time = 2 if complexity == "low" else 4 if complexity == "medium" else 6
    element_factor = min(total_elements * 0.1, 4)  # Max 4 hours additional
    estimated_time = f"{base_time + element_factor:.1f} hours"

    return {
        "priority": "high" if complexity == "high" else "medium",
        "estimated_time": estimated_time,
        "complexity": complexity,
        "total_elements": total_elements,
        "test_types": ["e2e", "api", "performance", "security", "accessibility"],
        "critical_paths": [
            "User Authentication",
            "Main Navigation",
            "Form Interactions",
            "Content Accessibility",
            "API Endpoint Validation",
            "Security Controls",
        ],
        "element_breakdown": {
            "forms": len(website_data.get("forms", [])),
            "buttons": len(website_data.get("buttons", [])),
            "links": len(website_data.get("links", [])),
            "inputs": len(website_data.get("inputs", [])),
            "navigation": len(website_data.get("navigation", [])),
            "content_areas": len(website_data.get("content_areas", [])),
            "api_endpoints": len(website_data.get("api_endpoints", [])),
        },
    }


async def _extract_business_insights(
    intelligence_data: Dict[str, Any],
) -> Dict[str, Any]:
    """Extract business insights from intelligence data"""
    insights = {
        "technology_stack": intelligence_data.get("site_structure", {}).get(
            "technology_analysis", {}
        ),
        "security_level": intelligence_data.get("security_assessment", {}).get(
            "security_level", "unknown"
        ),
        "performance_score": intelligence_data.get("performance_analysis", {}).get(
            "accessibility_score", 0.0
        ),
        "business_logic_complexity": "medium",  # Could be enhanced with more analysis
        "user_interaction_patterns": [],
        "data_flow_analysis": {},
    }

    # Extract specific insights if available
    if intelligence_data.get("business_logic_insights"):
        insights.update(intelligence_data["business_logic_insights"])

    return insights


async def _generate_enhanced_recommendations(
    core_data: Dict[str, Any],
) -> Dict[str, Any]:
    """Generate enhanced recommendations from parser data"""
    recommendations = core_data.get("recommendations", {})

    return {
        "optimization": recommendations.get("optimization", []),
        "security": recommendations.get("security", []),
        "business": recommendations.get("business", []),
        "testing_strategy": [
            "Implement comprehensive test coverage for all identified elements",
            "Focus on critical user journeys and business logic",
            "Add performance testing for identified bottlenecks",
            "Implement security testing based on vulnerability assessment",
            "Create accessibility tests for compliance requirements",
        ],
        "framework_recommendations": [
            "Use pytest + selenium for comprehensive E2E testing",
            "Implement playwright for modern web application testing",
            "Add API testing with requests/httpx libraries",
            "Include performance testing with locust or pytest-benchmark",
            "Implement security testing with bandit and custom security tests",
        ],
    }


@app.get("/analysis-types")
async def get_analysis_types():
    """Get available analysis types"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        types = ai_analyzer.get_available_analysis_types()
        return {
            "status": "success",
            "available_types": types,
            "endpoints": {
                "web_app_analysis": "/analyze-web-app",
                "test_strategy": "/generate-test-strategy",
                "framework_selection": "/recommend-frameworks",
                "security_analysis": "/analyze-security",
            },
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
