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
                headers=security_middleware.create_security_headers()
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
            headers=security_middleware.create_security_headers()
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
            headers=security_middleware.create_security_headers()
        )

# Initialize AI Analyzer
ai_analyzer = None
try:
    ai_analyzer = AIAnalyzer()
except ValueError as e:
    print(f"Warning: AI Analyzer not initialized: {e}")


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
            parsing_data = config.settings.get("parsing_data", {}) if config.settings else {}
            
            # Extract specific test scenarios from parsed data
            test_scenarios = []
            if parsing_data and "data" in parsing_data:
                website_data = parsing_data["data"]
                
                # Generate specific tests based on parsed elements
                if website_data.get("forms"):
                    test_scenarios.append("Form validation tests")
                    test_scenarios.append("Form submission tests")
                
                if website_data.get("buttons"):
                    test_scenarios.append("Button interaction tests")
                
                if website_data.get("links"):
                    test_scenarios.append("Navigation link tests")
                
                if website_data.get("navigation"):
                    test_scenarios.append("Navigation menu tests")
                
                if website_data.get("content_areas"):
                    test_scenarios.append("Content verification tests")
                
                # Add page load test
                test_scenarios.append("Page load performance test")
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
