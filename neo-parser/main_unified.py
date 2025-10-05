"""
NEO Parser Service - Unified Crawler-Parser Intelligence System
"""

from fastapi import FastAPI, HTTPException, Request, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
import requests
from bs4 import BeautifulSoup
import json
import asyncio
import logging
from datetime import datetime
import uvicorn

# Import new unified system
from unified_crawler_parser import (
    UnifiedCrawlerParser,
    AnalysisType,
    ParseLevel,
    JobStatus,
    CrawlParseRequest,
    JobStatusResponse,
    IntelligenceReportResponse,
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="NEO Unified Crawler-Parser Intelligence System",
    description="""
    Advanced web intelligence gathering system that combines:
    - **Crawler**: Reconnaissance and site discovery
    - **Parser**: Data extraction and analysis
    - **Intelligence**: Comprehensive site intelligence synthesis
    
    ## Features
    
    ### Crawler Capabilities
    - Stealth web crawling with anti-detection
    - Site structure mapping and discovery
    - Technology stack identification
    - Security reconnaissance
    
    ### Parser Capabilities
    - Comprehensive element extraction
    - Form analysis and validation
    - API endpoint discovery
    - Interaction pattern analysis
    
    ### Intelligence Synthesis
    - Security assessment and recommendations
    - Performance analysis and optimization
    - Business logic insights
    - Comprehensive reporting
    """,
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:3000", "http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global unified system instance
unified_system = UnifiedCrawlerParser()


# Additional Pydantic models for extended functionality
class QuickAnalysisRequest(BaseModel):
    """Request for quick analysis"""

    target_url: str = Field(..., description="Target URL to analyze")
    stealth_mode: bool = Field(default=True, description="Enable stealth mode")
    max_pages: int = Field(default=10, description="Maximum pages to analyze")


class SecurityAnalysisRequest(BaseModel):
    """Request for security-focused analysis"""

    target_url: str = Field(..., description="Target URL to analyze")
    check_forms: bool = Field(default=True, description="Analyze forms for security")
    check_headers: bool = Field(default=True, description="Check security headers")
    check_apis: bool = Field(default=True, description="Analyze API endpoints")
    stealth_mode: bool = Field(default=True, description="Enable stealth mode")


class PerformanceAnalysisRequest(BaseModel):
    """Request for performance-focused analysis"""

    target_url: str = Field(..., description="Target URL to analyze")
    check_accessibility: bool = Field(default=True, description="Check accessibility")
    check_load_times: bool = Field(default=True, description="Check page load times")
    check_resources: bool = Field(default=True, description="Analyze resource usage")


class AnalysisResult(BaseModel):
    """Analysis result response"""

    job_id: str
    status: str
    summary: Dict[str, Any]
    recommendations: List[str]
    confidence_score: float


# API Endpoints


@app.get("/")
async def root():
    """Root endpoint with service information"""
    return {
        "service": "NEO Unified Crawler-Parser Intelligence System",
        "version": "2.0.0",
        "status": "operational",
        "description": "Advanced web intelligence gathering combining reconnaissance and data extraction",
        "endpoints": {
            "comprehensive_analysis": "/crawl-and-parse",
            "quick_analysis": "/quick-analysis",
            "security_analysis": "/security-analysis",
            "performance_analysis": "/performance-analysis",
            "job_status": "/status/{job_id}",
            "job_report": "/report/{job_id}",
            "health_check": "/health",
        },
    }


@app.post("/crawl-and-parse", response_model=JobStatusResponse)
async def start_comprehensive_analysis(
    request: CrawlParseRequest, background_tasks: BackgroundTasks
):
    """
    Start comprehensive crawl and parse analysis

    This endpoint performs the most thorough analysis including:
    - Site reconnaissance and discovery
    - Comprehensive data extraction
    - Security assessment
    - Performance analysis
    - Business logic insights
    - Intelligence synthesis
    """
    try:
        logger.info(f"Starting comprehensive analysis for {request.target_url}")

        # Create stealth config
        from crawler_engine import StealthConfig

        stealth_config = StealthConfig()
        stealth_config.use_stealth = request.stealth_mode
        stealth_config.max_pages = request.max_pages
        stealth_config.max_depth = request.max_depth

        # Create job config
        from unified_crawler_parser import JobConfig

        job_config = JobConfig(
            analysis_type=request.analysis_type,
            stealth_config=stealth_config,
            parse_level=request.parse_level,
            max_pages=request.max_pages,
            max_depth=request.max_depth,
            include_subdomains=False,
            custom_headers=request.custom_headers,
            proxy_settings=None,
            output_format="json",
            save_screenshots=request.save_screenshots,
            save_html=request.save_html,
            save_resources=False,
        )

        # Create job
        job_id = unified_system.job_manager.create_job(job_config)

        # Start background task
        background_tasks.add_task(
            unified_system.execute_intelligence_job, job_id, request.target_url
        )

        return JobStatusResponse(
            job_id=job_id,
            status=JobStatus.PENDING,
            progress=0.0,
            message=f"Comprehensive analysis started for {request.target_url}",
        )

    except Exception as e:
        logger.error(f"Failed to start comprehensive analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/quick-analysis", response_model=AnalysisResult)
async def quick_analysis(request: QuickAnalysisRequest):
    """
    Perform quick analysis for immediate insights

    This endpoint provides fast analysis focusing on:
    - Basic site structure
    - Key security issues
    - Performance metrics
    - Quick recommendations
    """
    try:
        logger.info(f"Starting quick analysis for {request.target_url}")

        # Create job for quick analysis
        from crawler_engine import StealthConfig

        stealth_config = StealthConfig()
        stealth_config.use_stealth = request.stealth_mode
        stealth_config.max_pages = request.max_pages
        stealth_config.max_depth = 2

        from unified_crawler_parser import JobConfig

        job_config = JobConfig(
            analysis_type=AnalysisType.FULL_INTELLIGENCE,
            stealth_config=stealth_config,
            parse_level=ParseLevel.BASIC,
            max_pages=request.max_pages,
            max_depth=2,
            include_subdomains=False,
            custom_headers={},
            proxy_settings=None,
            output_format="json",
            save_screenshots=False,
            save_html=False,
            save_resources=False,
        )

        job_id = unified_system.job_manager.create_job(job_config)

        # Execute analysis synchronously for quick results
        result = await unified_system.execute_intelligence_job(
            job_id, request.target_url
        )

        # Extract key insights for quick analysis
        summary = {
            "total_pages": result.total_pages_analyzed,
            "security_score": result.security_assessment.get("security_score", 0),
            "performance_score": result.performance_analysis.get(
                "accessibility_score", 0
            ),
            "technology_stack": result.site_intelligence.get("technology_analysis", {}),
            "key_findings": [],
        }

        # Add key findings
        if result.security_assessment.get("security_issues"):
            summary["key_findings"].extend(
                result.security_assessment["security_issues"][:3]
            )

        if result.performance_analysis.get("performance_issues"):
            summary["key_findings"].extend(
                result.performance_analysis["performance_issues"][:2]
            )

        # Combine recommendations
        recommendations = (
            result.security_recommendations[:3]
            + result.optimization_recommendations[:2]
            + result.business_recommendations[:2]
        )

        return AnalysisResult(
            job_id=job_id,
            status=result.status.value,
            summary=summary,
            recommendations=recommendations,
            confidence_score=result.confidence_score,
        )

    except Exception as e:
        logger.error(f"Quick analysis failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/security-analysis", response_model=AnalysisResult)
async def security_analysis(request: SecurityAnalysisRequest):
    """
    Perform security-focused analysis

    This endpoint focuses on:
    - Authentication mechanisms
    - CSRF protection
    - Security headers
    - Form security
    - API security
    - Vulnerability assessment
    """
    try:
        logger.info(f"Starting security analysis for {request.target_url}")

        from crawler_engine import StealthConfig

        stealth_config = StealthConfig()
        stealth_config.use_stealth = request.stealth_mode
        stealth_config.max_pages = 20
        stealth_config.max_depth = 3

        from unified_crawler_parser import JobConfig

        job_config = JobConfig(
            analysis_type=AnalysisType.SECURITY_FOCUSED,
            stealth_config=stealth_config,
            parse_level=ParseLevel.DEEP,
            max_pages=20,
            max_depth=3,
            include_subdomains=False,
            custom_headers={},
            proxy_settings=None,
            output_format="json",
            save_screenshots=False,
            save_html=False,
            save_resources=False,
        )

        job_id = unified_system.job_manager.create_job(job_config)
        result = await unified_system.execute_intelligence_job(
            job_id, request.target_url
        )

        # Security-focused summary
        summary = {
            "security_score": result.security_assessment.get("security_score", 0),
            "authentication_forms": result.security_assessment.get(
                "authentication_mechanisms", 0
            ),
            "csrf_protection": result.security_assessment.get("csrf_protection", 0),
            "security_headers": result.security_assessment.get("security_headers", {}),
            "security_issues": result.security_assessment.get("security_issues", []),
            "vulnerability_count": len(
                result.security_assessment.get("security_issues", [])
            ),
        }

        return AnalysisResult(
            job_id=job_id,
            status=result.status.value,
            summary=summary,
            recommendations=result.security_recommendations,
            confidence_score=result.confidence_score,
        )

    except Exception as e:
        logger.error(f"Security analysis failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/performance-analysis", response_model=AnalysisResult)
async def performance_analysis(request: PerformanceAnalysisRequest):
    """
    Perform performance-focused analysis

    This endpoint focuses on:
    - Page load times
    - Accessibility compliance
    - Resource optimization
    - User experience metrics
    - Performance bottlenecks
    """
    try:
        logger.info(f"Starting performance analysis for {request.target_url}")

        from crawler_engine import StealthConfig

        stealth_config = StealthConfig()
        stealth_config.use_stealth = True
        stealth_config.max_pages = 15
        stealth_config.max_depth = 2

        from unified_crawler_parser import JobConfig

        job_config = JobConfig(
            analysis_type=AnalysisType.PERFORMANCE_FOCUSED,
            stealth_config=stealth_config,
            parse_level=ParseLevel.STANDARD,
            max_pages=15,
            max_depth=2,
            include_subdomains=False,
            custom_headers={},
            proxy_settings=None,
            output_format="json",
            save_screenshots=False,
            save_html=False,
            save_resources=False,
        )

        job_id = unified_system.job_manager.create_job(job_config)
        result = await unified_system.execute_intelligence_job(
            job_id, request.target_url
        )

        # Performance-focused summary
        summary = {
            "average_load_time": result.performance_analysis.get(
                "average_page_load_time", 0
            ),
            "accessibility_score": result.performance_analysis.get(
                "accessibility_score", 0
            ),
            "total_pages_analyzed": result.performance_analysis.get(
                "total_pages_analyzed", 0
            ),
            "performance_issues": result.performance_analysis.get(
                "performance_issues", []
            ),
            "optimization_opportunities": len(
                result.performance_analysis.get("performance_issues", [])
            ),
        }

        return AnalysisResult(
            job_id=job_id,
            status=result.status.value,
            summary=summary,
            recommendations=result.optimization_recommendations,
            confidence_score=result.confidence_score,
        )

    except Exception as e:
        logger.error(f"Performance analysis failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/status/{job_id}", response_model=JobStatusResponse)
async def get_job_status(job_id: str):
    """Get job status and progress"""
    try:
        status = unified_system.job_manager.get_job_status(job_id)
        if not status:
            raise HTTPException(status_code=404, detail="Job not found")

        # Calculate progress based on status
        progress_map = {
            JobStatus.PENDING: 0.0,
            JobStatus.RUNNING: 50.0,
            JobStatus.COMPLETED: 100.0,
            JobStatus.FAILED: 0.0,
            JobStatus.CANCELLED: 0.0,
        }

        return JobStatusResponse(
            job_id=job_id,
            status=status,
            progress=progress_map.get(status, 0.0),
            message=f"Job status: {status.value}",
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get job status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/report/{job_id}", response_model=IntelligenceReportResponse)
async def get_job_report(job_id: str):
    """Get comprehensive intelligence report"""
    try:
        result = unified_system.job_manager.get_job_result(job_id)
        if not result:
            raise HTTPException(status_code=404, detail="Job result not found")

        # Convert dataclass to dict for JSON response
        from unified_crawler_parser import asdict

        report_dict = asdict(result)

        return IntelligenceReportResponse(
            job_id=job_id, status=result.status, report=report_dict
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get job report: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "NEO Unified Crawler-Parser Intelligence System",
        "version": "2.0.0",
        "timestamp": datetime.now().isoformat(),
        "active_jobs": len(unified_system.job_manager.active_jobs),
        "completed_jobs": len(unified_system.job_manager.job_results),
        "capabilities": {
            "crawler": "Advanced stealth crawling with reconnaissance",
            "parser": "Comprehensive data extraction and analysis",
            "intelligence": "Multi-dimensional site intelligence synthesis",
            "security": "Security assessment and vulnerability detection",
            "performance": "Performance analysis and optimization recommendations",
        },
    }


@app.get("/core-service-data/{job_id}")
async def get_core_service_data(job_id: str, target_url: str):
    """
    Get data in core service compatible format

    This endpoint provides data in the exact format expected by the NEO Core service
    for seamless integration between the unified crawler-parser and core services.
    """
    try:
        core_service_data = unified_system.get_core_service_data(job_id, target_url)

        if not core_service_data:
            raise HTTPException(
                status_code=404, detail="Job not found or data not available"
            )

        return {
            "status": "success",
            "job_id": job_id,
            "target_url": target_url,
            "core_service_data": core_service_data,
            "timestamp": datetime.now().isoformat(),
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get core service data: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/latest-core-service-data")
async def get_latest_core_service_data(target_url: str):
    """
    Get latest core service compatible data for a target URL

    This endpoint retrieves the most recent analysis data for a URL
    in the format expected by the NEO Core service.
    """
    try:
        core_service_data = unified_system.load_latest_core_service_data(target_url)

        if not core_service_data:
            raise HTTPException(
                status_code=404, detail="No analysis data found for this URL"
            )

        return {
            "status": "success",
            "target_url": target_url,
            "core_service_data": core_service_data,
            "timestamp": datetime.now().isoformat(),
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get latest core service data: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stats")
async def get_service_stats():
    """Get service statistics"""
    try:
        active_jobs = unified_system.job_manager.active_jobs
        completed_jobs = unified_system.job_manager.job_results

        # Calculate statistics
        total_jobs = len(active_jobs) + len(completed_jobs)
        success_rate = 0.0

        if completed_jobs:
            successful_jobs = len(
                [
                    job
                    for job in completed_jobs.values()
                    if job.status == JobStatus.COMPLETED
                ]
            )
            success_rate = successful_jobs / len(completed_jobs)

        # Job type distribution
        job_types = {}
        for job in completed_jobs.values():
            job_type = job.analysis_type.value
            job_types[job_type] = job_types.get(job_type, 0) + 1

        return {
            "total_jobs": total_jobs,
            "active_jobs": len(active_jobs),
            "completed_jobs": len(completed_jobs),
            "success_rate": success_rate,
            "job_type_distribution": job_types,
            "average_execution_time": (
                sum(job.execution_time for job in completed_jobs.values())
                / len(completed_jobs)
                if completed_jobs
                else 0
            ),
            "total_pages_analyzed": sum(
                job.total_pages_analyzed for job in completed_jobs.values()
            ),
            "timestamp": datetime.now().isoformat(),
        }

    except Exception as e:
        logger.error(f"Failed to get service stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Error handlers
@app.exception_handler(404)
async def not_found_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Not Found",
            "message": "The requested resource was not found",
            "path": str(request.url),
            "timestamp": datetime.now().isoformat(),
        },
    )


@app.exception_handler(500)
async def internal_error_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": "An internal error occurred",
            "path": str(request.url),
            "timestamp": datetime.now().isoformat(),
        },
    )


if __name__ == "__main__":
    # Run the application
    uvicorn.run(
        "main_unified:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info",
        access_log=True,
    )
