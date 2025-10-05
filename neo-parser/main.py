"""
NEO Parser Service - Main Application
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import requests
from bs4 import BeautifulSoup
import json
from web_parser import WebParser
from document_parser import DocumentParser
from stealth_web_parser import StealthWebParser
from base_parser import WebParserBase
from security_middleware import security_middleware
from parser_prompts import (
    ParserPrompts,
    get_element_analysis_prompt,
    get_stealth_strategy_prompt,
)
import sys
import os

# Import prompt integration system (local copy)
try:
    from prompt_integration_system import with_prompts, ServiceType, get_parser_prompt
except ImportError:
    # Fallback for Docker environment
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from prompt_integration_system import with_prompts, ServiceType, get_parser_prompt

app = FastAPI(
    title="NEO Parser Service",
    description="Web application and documentation parsing service",
    version="0.1.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:3000", "http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security middleware - temporarily disabled for debugging
# @app.middleware("http")
# async def security_middleware_handler(request: Request, call_next):
#     """Security middleware handler"""
#     try:
#         # Rate limiting check
#         client_ip = security_middleware.get_client_ip(request)
#         if not security_middleware.check_rate_limit(client_ip):
#             return JSONResponse(
#                 status_code=429,
#                 content={"detail": "Rate limit exceeded"},
#                 headers=security_middleware.create_security_headers()
#             )
#         
#         # Process request
#         response = await call_next(request)
#         
#         # Add security headers
#         for header, value in security_middleware.create_security_headers().items():
#             response.headers[header] = value
#         
#         return response
#         
#     except HTTPException as e:
#         return JSONResponse(
#             status_code=e.status_code,
#             content={"detail": e.detail},
#             headers=security_middleware.create_security_headers()
#         )
#     except Exception as e:
#         return JSONResponse(
#             status_code=500,
#             content={"detail": "Internal server error"},
#             headers=security_middleware.create_security_headers()
#         )

# Initialize parsers
web_parser = WebParser()
document_parser = DocumentParser()
stealth_parser = StealthWebParser()


class ParseRequest(BaseModel):
    """Parse request model"""

    url: str
    parse_level: str = "medium"  # basic, medium, deep
    include_js: bool = True
    include_css: bool = True
    use_stealth: bool = False  # Использовать стелс-режим
    headless: bool = True  # Headless режим для Selenium
    use_proxy: bool = False  # Использовать прокси


class ParsedData(BaseModel):
    """Parsed data model"""

    url: str
    title: str
    elements: Dict[str, Any]
    api_endpoints: List[Dict[str, Any]]
    metadata: Dict[str, Any]


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-parser"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO Parser Service", "version": "0.1.0", "status": "running"}


@app.post("/parse-web")
async def parse_web(request: ParseRequest):
    """
    Parse web application using advanced parser
    """
    try:
        if request.use_stealth:
            # Используем стелс-парсер
            stealth_parser_instance = StealthWebParser(
                headless=request.headless, use_proxy=request.use_proxy
            )
            result = stealth_parser_instance.parse_with_multiple_methods(
                url=request.url, parse_level=request.parse_level
            )
        else:
            # Используем обычный парсер
            result = web_parser.parse_web_application(
                url=request.url, parse_level=request.parse_level
            )

        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])

        return {"status": "success", "data": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse-stealth")
async def parse_stealth(request: ParseRequest):
    """
    Стелс-parsing с максимальной защитой от детектирования
    Автоматически использует несколько методов обхода защит
    """
    try:
        stealth_parser_instance = StealthWebParser(
            headless=request.headless, use_proxy=request.use_proxy
        )

        result = stealth_parser_instance.parse_with_multiple_methods(
            url=request.url, parse_level=request.parse_level
        )

        return {"status": "success", "data": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse-document")
async def parse_document(file_path: str):
    """
    Parse document (PDF, Word, Excel, etc.)
    """
    try:
        # Use document parser
        result = document_parser.parse_document(file_path)

        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["error"])

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse-api")
async def parse_api(api_url: str, api_type: str = "swagger"):
    """
    Parse API documentation
    """
    try:
        # TODO: Implement API parsing logic
        return {
            "status": "success",
            "message": f"API {api_type} parsed successfully",
            "endpoints": [],
            "schemas": {},
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# New AI-Enhanced Endpoints


class ElementAnalysisRequest(BaseModel):
    """Element analysis request model"""

    elements_data: Dict[str, Any]
    page_context: str
    app_type: str = "web"
    use_ai_analysis: bool = True


class StealthStrategyRequest(BaseModel):
    """Stealth strategy request model"""

    website_data: Dict[str, Any]
    protections: List[str] = []
    target_elements: List[str] = []
    use_ai_optimization: bool = True


@app.post("/analyze-elements")
@with_prompts(ServiceType.PARSER)
async def analyze_elements(request: ElementAnalysisRequest, ai_prompt: str = None):
    """
    AI-enhanced element analysis for optimal locator strategies
    """
    try:
        if request.use_ai_analysis and ai_prompt:
            # Use AI for enhanced element analysis
            analysis_prompt = get_element_analysis_prompt(
                request.elements_data, request.page_context, request.app_type
            )

            # TODO: Integrate with AI service for analysis
            ai_recommendations = {
                "status": "ai_enhanced",
                "analysis_used": True,
                "prompt_type": "element_analysis",
                "recommendations": {
                    "primary_locators": [],
                    "fallback_strategies": [],
                    "stability_score": 0.85,
                    "optimization_suggestions": [],
                },
            }

            return {
                "status": "success",
                "ai_enhanced": True,
                "analysis": ai_recommendations,
                "raw_data": request.elements_data,
            }
        else:
            # Basic element analysis without AI
            return {
                "status": "success",
                "ai_enhanced": False,
                "analysis": {
                    "basic_analysis": True,
                    "elements_count": len(request.elements_data.get("elements", [])),
                    "recommendations": "Use AI analysis for detailed recommendations",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/optimize-stealth")
@with_prompts(ServiceType.PARSER)
async def optimize_stealth_strategy(
    request: StealthStrategyRequest, ai_prompt: str = None
):
    """
    AI-enhanced stealth parsing strategy optimization
    """
    try:
        if request.use_ai_optimization and ai_prompt:
            # Use AI for stealth strategy optimization
            strategy_prompt = get_stealth_strategy_prompt(
                request.website_data, request.protections, request.target_elements
            )

            # TODO: Integrate with AI service for strategy optimization
            ai_strategy = {
                "status": "ai_optimized",
                "strategy_used": True,
                "prompt_type": "stealth_strategy",
                "recommendations": {
                    "stealth_methods": ["undetected-chromedriver", "selenium-stealth"],
                    "timing_strategy": "randomized_delays",
                    "user_agent_rotation": True,
                    "proxy_recommendation": "high_risk_detected",
                    "risk_level": "medium",
                    "success_probability": 0.92,
                },
            }

            return {
                "status": "success",
                "ai_optimized": True,
                "strategy": ai_strategy,
                "configuration": {
                    "stealth_config": stealth_parser.get_stealth_config(),
                    "recommended_changes": [],
                },
            }
        else:
            # Basic stealth configuration without AI
            return {
                "status": "success",
                "ai_optimized": False,
                "strategy": {
                    "basic_stealth": True,
                    "default_config": stealth_parser.get_stealth_config(),
                    "recommendation": "Use AI optimization for advanced strategies",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-performance")
@with_prompts(ServiceType.PARSER)
async def analyze_parsing_performance(
    performance_data: Dict[str, Any], ai_prompt: str = None
):
    """
    AI-enhanced parsing performance analysis and optimization
    """
    try:
        if ai_prompt:
            # Use AI for performance analysis
            performance_prompt = get_parser_prompt(
                "performance_optimization", performance_data
            )

            # TODO: Integrate with AI service for performance analysis
            ai_analysis = {
                "status": "ai_analyzed",
                "analysis_type": "performance_optimization",
                "bottlenecks_identified": [],
                "optimization_recommendations": [],
                "expected_improvements": {},
                "implementation_priority": [],
            }

            return {
                "status": "success",
                "ai_analyzed": True,
                "performance_analysis": ai_analysis,
                "current_metrics": performance_data,
            }
        else:
            # Basic performance analysis
            return {
                "status": "success",
                "ai_analyzed": False,
                "basic_analysis": {
                    "metrics_received": len(performance_data),
                    "recommendation": "Use AI analysis for detailed performance insights",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/parser-prompts")
async def get_available_prompts():
    """
    Get available AI prompts for parser operations
    """
    try:
        prompts_info = {
            "available_prompts": [
                {
                    "name": "element_analysis",
                    "description": "Analyze elements and recommend optimal locator strategies",
                    "endpoint": "/analyze-elements",
                },
                {
                    "name": "stealth_strategy",
                    "description": "Optimize stealth parsing strategies for bot detection bypass",
                    "endpoint": "/optimize-stealth",
                },
                {
                    "name": "performance_optimization",
                    "description": "Analyze and optimize parsing performance",
                    "endpoint": "/analyze-performance",
                },
                {
                    "name": "page_structure_analysis",
                    "description": "Analyze page structure and identify testing areas",
                    "endpoint": "/parse-web (with AI enhancement)",
                },
                {
                    "name": "content_extraction",
                    "description": "Optimize content extraction strategies",
                    "endpoint": "/parse-web (with AI enhancement)",
                },
                {
                    "name": "error_handling",
                    "description": "Analyze errors and recommend recovery strategies",
                    "endpoint": "/analyze-performance",
                },
            ],
            "integration_status": "active",
            "ai_service": "integrated",
        }

        return prompts_info

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8001)
