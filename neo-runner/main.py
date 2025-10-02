"""
NEO Runner Service - Main Application
Executes generated tests and manages test runs
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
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
            raise HTTPException(
                status_code=400,
                detail=f"Test directory not found: {request.test_directory}",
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


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8003)
