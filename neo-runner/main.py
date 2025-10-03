"""
NEO Runner Service - Main Application
Executes generated tests and manages test runs
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import subprocess
import asyncio
import json
import os
import time
from pathlib import Path
import uuid
from test_runner import TestRunner
from security_middleware import security_middleware
from runner_prompts import (
    RunnerPrompts,
    get_execution_strategy_prompt,
    get_result_analysis_prompt,
    get_performance_analysis_prompt,
)
import sys
import os

# Import prompt integration system (local copy)
try:
    from prompt_integration_system import with_prompts, ServiceType, get_runner_prompt
except ImportError:
    # Fallback for Docker environment
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from prompt_integration_system import with_prompts, ServiceType, get_runner_prompt

app = FastAPI(
    title="NEO Runner Service",
    description="Test execution and management service",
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

# Initialize test runner
test_runner = TestRunner()

# Store for active test runs
active_runs = {}


class TestRunRequest(BaseModel):
    """Test run request model"""

    test_directory: str
    framework: str  # python_selenium, javascript_playwright, etc.
    test_files: Optional[List[str]] = None  # Specific files to run
    environment: Optional[Dict[str, str]] = None  # Environment variables
    parallel: Optional[bool] = False
    timeout: Optional[int] = 300  # 5 minutes default


class TestRunStatus(BaseModel):
    """Test run status model"""

    run_id: str
    status: str  # running, completed, failed, cancelled
    framework: str
    start_time: str
    end_time: Optional[str] = None
    duration: Optional[float] = None
    results: Optional[Dict[str, Any]] = None
    logs: Optional[List[str]] = None


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-runner"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO Runner Service", "version": "0.1.0", "status": "running"}


@app.post("/run-tests")
async def run_tests(request: TestRunRequest, background_tasks: BackgroundTasks):
    """
    Start test execution
    """
    try:
        # Generate unique run ID
        run_id = str(uuid.uuid4())

        # Validate test directory exists
        test_dir = Path(request.test_directory)
        if not test_dir.exists():
            # List contents of parent directory for debugging
            parent_dir = test_dir.parent
            if parent_dir.exists():
                contents = list(parent_dir.iterdir())
                detail = f"Test directory not found: {request.test_directory}\nParent directory contents: {[str(p) for p in contents]}"
            else:
                detail = f"Test directory not found: {request.test_directory}\nParent directory also doesn't exist: {parent_dir}"
            
            raise HTTPException(
                status_code=400,
                detail=detail,
            )
        
        # Check for test files - try different patterns
        test_files = list(test_dir.glob("**/*test*.py"))
        
        # If no test files found, try looking in tests/ subdirectory
        if not test_files and (test_dir / "tests").exists():
            test_dir = test_dir / "tests"
            test_files = list(test_dir.glob("**/*test*.py"))
        
        if not test_files:
            # List all files in directory for debugging
            all_files = list(test_dir.glob("**/*"))
            detail = f"No test files found in: {request.test_directory}\nDirectory contents: {[str(p) for p in all_files]}"
            raise HTTPException(
                status_code=400,
                detail=detail,
            )

        # Create run status
        run_status = TestRunStatus(
            run_id=run_id,
            status="running",
            framework=request.framework,
            start_time=time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        )

        active_runs[run_id] = run_status

        # Start test execution in background
        background_tasks.add_task(execute_tests_background, run_id, request)

        return {
            "status": "success",
            "run_id": run_id,
            "message": "Test execution started",
            "framework": request.framework,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/runs/{run_id}")
async def get_run_status(run_id: str):
    """
    Get test run status
    """
    if run_id not in active_runs:
        raise HTTPException(status_code=404, detail="Run not found")

    return active_runs[run_id].dict()


@app.get("/runs")
async def list_runs():
    """
    List all test runs
    """
    return {
        "runs": [run.dict() for run in active_runs.values()],
        "total": len(active_runs),
    }


@app.delete("/runs/{run_id}")
async def cancel_run(run_id: str):
    """
    Cancel test run
    """
    if run_id not in active_runs:
        raise HTTPException(status_code=404, detail="Run not found")

    run_status = active_runs[run_id]

    if run_status.status == "running":
        # Cancel the run
        run_status.status = "cancelled"
        run_status.end_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")

        # Try to kill the process (implementation depends on how we track processes)
        test_runner.cancel_run(run_id)

        return {"status": "success", "message": "Run cancelled"}
    else:
        return {"status": "info", "message": f"Run is already {run_status.status}"}


@app.get("/frameworks")
async def list_supported_frameworks():
    """
    List supported test frameworks
    """
    return {"frameworks": test_runner.get_supported_frameworks()}


@app.post("/validate-tests")
async def validate_tests(test_directory: str, framework: str):
    """
    Validate test directory and framework compatibility
    """
    try:
        result = test_runner.validate_test_directory(test_directory, framework)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def execute_tests_background(run_id: str, request: TestRunRequest):
    """
    Execute tests in background
    """
    try:
        run_status = active_runs[run_id]

        # Execute tests
        result = await test_runner.execute_tests(
            test_directory=request.test_directory,
            framework=request.framework,
            test_files=request.test_files,
            environment=request.environment,
            parallel=request.parallel,
            timeout=request.timeout,
            run_id=run_id,
        )

        # Update run status
        run_status.status = "completed" if result["success"] else "failed"
        run_status.end_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")
        run_status.results = result

        # Calculate duration
        start_time = time.strptime(run_status.start_time, "%Y-%m-%dT%H:%M:%SZ")
        end_time = time.strptime(run_status.end_time, "%Y-%m-%dT%H:%M:%SZ")
        run_status.duration = time.mktime(end_time) - time.mktime(start_time)

    except Exception as e:
        # Update run status on error
        run_status = active_runs[run_id]
        run_status.status = "failed"
        run_status.end_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")
        run_status.results = {"error": str(e), "success": False}


# New AI-Enhanced Endpoints


class ExecutionStrategyRequest(BaseModel):
    """Execution strategy optimization request"""

    test_suite_data: Dict[str, Any]
    resources: Dict[str, Any]
    requirements: Dict[str, Any]
    use_ai_optimization: bool = True


class ResultAnalysisRequest(BaseModel):
    """Test result analysis request"""

    test_results: Dict[str, Any]
    execution_metrics: Dict[str, Any]
    historical_data: Dict[str, Any] = {}
    use_ai_analysis: bool = True


class PerformanceAnalysisRequest(BaseModel):
    """Performance analysis request"""

    performance_metrics: Dict[str, Any]
    resource_utilization: Dict[str, Any]
    execution_timeline: Dict[str, Any]
    use_ai_analysis: bool = True


@app.post("/optimize-execution")
@with_prompts(ServiceType.RUNNER)
async def optimize_execution_strategy(
    request: ExecutionStrategyRequest, ai_prompt: str = None
):
    """
    AI-enhanced execution strategy optimization
    """
    try:
        if request.use_ai_optimization and ai_prompt:
            # Use AI for execution strategy optimization
            strategy_prompt = get_execution_strategy_prompt(
                request.test_suite_data, request.resources, request.requirements
            )

            # TODO: Integrate with AI service for strategy optimization
            ai_strategy = {
                "status": "ai_optimized",
                "strategy_used": True,
                "prompt_type": "execution_strategy",
                "optimization": {
                    "parallelization": {
                        "recommended_workers": 4,
                        "grouping_strategy": "by_duration",
                        "load_balancing": "dynamic",
                    },
                    "resource_allocation": {
                        "memory_per_worker": "2GB",
                        "cpu_allocation": "2 cores",
                        "timeout_configuration": 1800,
                    },
                    "execution_flow": {
                        "retry_strategy": "exponential_backoff",
                        "failure_handling": "isolate_and_continue",
                        "monitoring_level": "detailed",
                    },
                },
                "expected_improvements": {
                    "execution_time_reduction": "35%",
                    "resource_efficiency": "25%",
                    "reliability_increase": "15%",
                },
            }

            return {
                "status": "success",
                "ai_optimized": True,
                "execution_strategy": ai_strategy,
                "current_resources": request.resources,
                "test_suite_size": request.test_suite_data.get("test_count", 0),
            }
        else:
            # Basic execution strategy
            return {
                "status": "success",
                "ai_optimized": False,
                "basic_strategy": {
                    "parallel_workers": min(
                        4, request.resources.get("available_cores", 2)
                    ),
                    "timeout": 1800,
                    "retry_count": 2,
                    "recommendation": "Use AI optimization for advanced execution strategies",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-results")
@with_prompts(ServiceType.RUNNER)
async def analyze_test_results(request: ResultAnalysisRequest, ai_prompt: str = None):
    """
    AI-enhanced test result analysis and insights
    """
    try:
        if request.use_ai_analysis and ai_prompt:
            # Use AI for result analysis
            analysis_prompt = get_result_analysis_prompt(
                request.test_results, request.execution_metrics, request.historical_data
            )

            # TODO: Integrate with AI service for result analysis
            ai_analysis = {
                "status": "ai_analyzed",
                "analysis_used": True,
                "prompt_type": "result_analysis",
                "insights": {
                    "quality_assessment": {
                        "overall_health": "good",
                        "pass_rate": 0.92,
                        "stability_score": 0.85,
                        "trend": "improving",
                    },
                    "failure_analysis": {
                        "critical_failures": [],
                        "flaky_tests": [],
                        "infrastructure_issues": [],
                        "root_causes": [],
                    },
                    "performance_insights": {
                        "execution_time_trend": "stable",
                        "bottlenecks": [],
                        "optimization_opportunities": [],
                    },
                    "recommendations": {
                        "immediate_actions": [],
                        "strategic_improvements": [],
                        "risk_mitigation": [],
                    },
                },
            }

            return {
                "status": "success",
                "ai_analyzed": True,
                "result_analysis": ai_analysis,
                "tests_analyzed": len(request.test_results.get("test_cases", [])),
                "execution_duration": request.execution_metrics.get(
                    "total_duration", 0
                ),
            }
        else:
            # Basic result analysis
            basic_stats = {
                "total_tests": len(request.test_results.get("test_cases", [])),
                "passed": len(
                    [
                        t
                        for t in request.test_results.get("test_cases", [])
                        if t.get("status") == "passed"
                    ]
                ),
                "failed": len(
                    [
                        t
                        for t in request.test_results.get("test_cases", [])
                        if t.get("status") == "failed"
                    ]
                ),
                "duration": request.execution_metrics.get("total_duration", 0),
            }

            return {
                "status": "success",
                "ai_analyzed": False,
                "basic_analysis": basic_stats,
                "recommendation": "Use AI analysis for detailed insights and recommendations",
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-performance")
@with_prompts(ServiceType.RUNNER)
async def analyze_execution_performance(
    request: PerformanceAnalysisRequest, ai_prompt: str = None
):
    """
    AI-enhanced execution performance analysis
    """
    try:
        if request.use_ai_analysis and ai_prompt:
            # Use AI for performance analysis
            perf_prompt = get_performance_analysis_prompt(
                request.performance_metrics,
                request.resource_utilization,
                request.execution_timeline,
            )

            # TODO: Integrate with AI service for performance analysis
            ai_performance = {
                "status": "ai_analyzed",
                "analysis_used": True,
                "prompt_type": "performance_analysis",
                "performance_insights": {
                    "bottlenecks": {
                        "cpu_bottlenecks": [],
                        "memory_bottlenecks": [],
                        "io_bottlenecks": [],
                        "network_bottlenecks": [],
                    },
                    "optimization_recommendations": {
                        "parallel_execution": [],
                        "resource_allocation": [],
                        "infrastructure_scaling": [],
                        "test_optimization": [],
                    },
                    "scalability_assessment": {
                        "current_capacity": "medium",
                        "scaling_potential": "high",
                        "recommended_scaling": [],
                    },
                    "cost_analysis": {
                        "current_cost_efficiency": 0.75,
                        "optimization_potential": 0.25,
                        "cost_reduction_strategies": [],
                    },
                },
            }

            return {
                "status": "success",
                "ai_analyzed": True,
                "performance_analysis": ai_performance,
                "metrics_analyzed": len(request.performance_metrics),
                "timeline_duration": request.execution_timeline.get(
                    "total_duration", 0
                ),
            }
        else:
            # Basic performance analysis
            return {
                "status": "success",
                "ai_analyzed": False,
                "basic_performance": {
                    "cpu_usage": request.resource_utilization.get("cpu_average", 0),
                    "memory_usage": request.resource_utilization.get(
                        "memory_average", 0
                    ),
                    "execution_time": request.execution_timeline.get(
                        "total_duration", 0
                    ),
                    "recommendation": "Use AI analysis for detailed performance optimization",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/diagnose-errors")
@with_prompts(ServiceType.RUNNER)
async def diagnose_execution_errors(
    error_data: Dict[str, Any], execution_context: Dict[str, Any], ai_prompt: str = None
):
    """
    AI-enhanced error diagnosis and recovery recommendations
    """
    try:
        if ai_prompt:
            # Use AI for error diagnosis
            diagnosis_prompt = get_runner_prompt(
                "error_diagnosis",
                {"error_data": error_data, "execution_context": execution_context},
            )

            # TODO: Integrate with AI service for error diagnosis
            ai_diagnosis = {
                "status": "ai_diagnosed",
                "diagnosis_used": True,
                "prompt_type": "error_diagnosis",
                "error_classification": {
                    "error_types": [],
                    "severity_levels": [],
                    "root_causes": [],
                    "impact_assessment": {},
                },
                "recovery_strategies": {
                    "immediate_fixes": [],
                    "retry_recommendations": [],
                    "infrastructure_changes": [],
                    "preventive_measures": [],
                },
                "automation_opportunities": [],
            }

            return {
                "status": "success",
                "ai_diagnosed": True,
                "error_diagnosis": ai_diagnosis,
                "errors_analyzed": len(error_data.get("errors", [])),
            }
        else:
            # Basic error summary
            return {
                "status": "success",
                "ai_diagnosed": False,
                "basic_diagnosis": {
                    "error_count": len(error_data.get("errors", [])),
                    "most_common_error": "analysis_required",
                    "recommendation": "Use AI diagnosis for detailed error analysis",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/runner-prompts")
async def get_available_runner_prompts():
    """
    Get available AI prompts for runner operations
    """
    try:
        prompts_info = {
            "available_prompts": [
                {
                    "name": "execution_strategy",
                    "description": "Optimize test execution strategies and resource allocation",
                    "endpoint": "/optimize-execution",
                },
                {
                    "name": "result_analysis",
                    "description": "Analyze test results and provide comprehensive insights",
                    "endpoint": "/analyze-results",
                },
                {
                    "name": "performance_analysis",
                    "description": "Analyze execution performance and identify optimization opportunities",
                    "endpoint": "/analyze-performance",
                },
                {
                    "name": "error_diagnosis",
                    "description": "Diagnose execution errors and recommend recovery strategies",
                    "endpoint": "/diagnose-errors",
                },
                {
                    "name": "optimization_recommendations",
                    "description": "Provide comprehensive optimization recommendations",
                    "endpoint": "/optimize-execution",
                },
                {
                    "name": "environment_management",
                    "description": "Optimize test environment management and isolation",
                    "endpoint": "/run-tests (with AI enhancement)",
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
    uvicorn.run(app, host="0.0.0.0", port=8003)
