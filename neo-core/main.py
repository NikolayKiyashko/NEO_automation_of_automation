"""
NEO Core Service - Main Application
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional
import yaml
import os
from pathlib import Path
from ai_analyzer import AIAnalyzer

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


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-core"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO Core Service", "version": "0.1.0", "status": "running"}


@app.post("/analyze-project")
async def analyze_project(config: ProjectConfig):
    """
    Analyze project and generate test plan using AI
    """
    try:
        if not ai_analyzer:
            # Fallback when AI is not available
            test_plan = TestPlan(
                project_name=config.name,
                test_scenarios=[
                    "Login functionality",
                    "User registration", 
                    "Main navigation",
                    "API endpoints validation",
                ],
                estimated_time="2-3 hours",
                priority="high",
            )
            
            return {
                "status": "success",
                "test_plan": test_plan.dict(),
                "next_steps": [
                    "Parse web application",
                    "Extract UI elements", 
                    "Generate test code",
                ],
                "ai_available": False
            }
        
        # Use AI analyzer
        project_data = {
            "name": config.name,
            "url": config.url,
            "credentials": config.credentials,
            "documentation": config.documentation,
            "settings": config.settings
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
                "ai_available": True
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
                "ai_error": analysis_result["error"]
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


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
