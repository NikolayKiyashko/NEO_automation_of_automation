"""
NEO CI Service - Main Application
CI/CD integration and pipeline management
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import json
import os
import time
import uuid
from pathlib import Path
from ci_manager import CIManager

app = FastAPI(
    title="NEO CI Service",
    description="CI/CD integration and pipeline management service",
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

# Initialize CI manager
ci_manager = CIManager()

# Store for pipelines
active_pipelines = {}


class PipelineRequest(BaseModel):
    """Pipeline creation request"""

    project_name: str
    repository_url: Optional[str] = None
    branch: Optional[str] = "main"
    test_framework: str
    test_directory: str
    ci_platform: str  # github, gitlab, jenkins, azure
    triggers: Optional[List[str]] = ["push", "pull_request"]
    environment_vars: Optional[Dict[str, str]] = None
    notifications: Optional[Dict[str, Any]] = None


class PipelineStatus(BaseModel):
    """Pipeline status model"""

    pipeline_id: str
    project_name: str
    status: str  # created, running, success, failed
    ci_platform: str
    created_time: str
    last_run: Optional[str] = None
    runs_count: int = 0
    success_rate: float = 0.0


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-ci"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO CI Service", "version": "0.1.0", "status": "running"}


@app.post("/pipelines")
async def create_pipeline(request: PipelineRequest):
    """
    Create CI/CD pipeline
    """
    try:
        # Generate pipeline ID
        pipeline_id = str(uuid.uuid4())

        # Create pipeline configuration
        result = ci_manager.create_pipeline(
            pipeline_id=pipeline_id,
            project_name=request.project_name,
            repository_url=request.repository_url,
            branch=request.branch,
            test_framework=request.test_framework,
            test_directory=request.test_directory,
            ci_platform=request.ci_platform,
            triggers=request.triggers,
            environment_vars=request.environment_vars,
            notifications=request.notifications,
        )

        if result["success"]:
            # Store pipeline status
            pipeline_status = PipelineStatus(
                pipeline_id=pipeline_id,
                project_name=request.project_name,
                status="created",
                ci_platform=request.ci_platform,
                created_time=time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            )

            active_pipelines[pipeline_id] = pipeline_status

            return {
                "status": "success",
                "pipeline_id": pipeline_id,
                "message": "Pipeline created successfully",
                "config_files": result["config_files"],
                "setup_instructions": result["setup_instructions"],
            }
        else:
            raise HTTPException(status_code=400, detail=result["error"])

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/pipelines")
async def list_pipelines():
    """
    List all pipelines
    """
    return {
        "pipelines": [pipeline.dict() for pipeline in active_pipelines.values()],
        "total": len(active_pipelines),
    }


@app.get("/pipelines/{pipeline_id}")
async def get_pipeline(pipeline_id: str):
    """
    Get pipeline details
    """
    if pipeline_id not in active_pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    pipeline = active_pipelines[pipeline_id]

    # Get additional details from CI manager
    details = ci_manager.get_pipeline_details(pipeline_id)

    return {**pipeline.dict(), **details}


@app.post("/pipelines/{pipeline_id}/trigger")
async def trigger_pipeline(pipeline_id: str, background_tasks: BackgroundTasks):
    """
    Manually trigger pipeline execution
    """
    if pipeline_id not in active_pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    pipeline = active_pipelines[pipeline_id]

    # Trigger pipeline execution
    background_tasks.add_task(execute_pipeline_background, pipeline_id)

    pipeline.status = "running"
    pipeline.last_run = time.strftime("%Y-%m-%dT%H:%M:%SZ")

    return {
        "status": "success",
        "message": "Pipeline triggered",
        "pipeline_id": pipeline_id,
    }


@app.delete("/pipelines/{pipeline_id}")
async def delete_pipeline(pipeline_id: str):
    """
    Delete pipeline
    """
    if pipeline_id not in active_pipelines:
        raise HTTPException(status_code=404, detail="Pipeline not found")

    # Remove pipeline files
    ci_manager.delete_pipeline(pipeline_id)

    # Remove from active pipelines
    del active_pipelines[pipeline_id]

    return {"status": "success", "message": "Pipeline deleted"}


@app.get("/platforms")
async def list_ci_platforms():
    """
    List supported CI platforms
    """
    return {"platforms": ci_manager.get_supported_platforms()}


@app.post("/generate-config")
async def generate_ci_config(
    ci_platform: str,
    test_framework: str,
    test_directory: str = "tests",
    environment_vars: Optional[Dict[str, str]] = None,
):
    """
    Generate CI configuration file for specific platform
    """
    try:
        result = ci_manager.generate_config(
            ci_platform=ci_platform,
            test_framework=test_framework,
            test_directory=test_directory,
            environment_vars=environment_vars,
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/validate-config")
async def validate_ci_config(ci_platform: str, config_content: str):
    """
    Validate CI configuration
    """
    try:
        result = ci_manager.validate_config(ci_platform, config_content)
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def execute_pipeline_background(pipeline_id: str):
    """
    Execute pipeline in background
    """
    try:
        pipeline = active_pipelines[pipeline_id]

        # Execute pipeline
        result = await ci_manager.execute_pipeline(pipeline_id)

        # Update pipeline status
        pipeline.status = "success" if result["success"] else "failed"
        pipeline.runs_count += 1

        # Update success rate (simplified)
        if result["success"]:
            pipeline.success_rate = (
                pipeline.success_rate * (pipeline.runs_count - 1) + 1
            ) / pipeline.runs_count
        else:
            pipeline.success_rate = (
                pipeline.success_rate * (pipeline.runs_count - 1)
            ) / pipeline.runs_count

    except Exception as e:
        pipeline = active_pipelines[pipeline_id]
        pipeline.status = "failed"
        pipeline.runs_count += 1
        pipeline.success_rate = (
            pipeline.success_rate * (pipeline.runs_count - 1)
        ) / pipeline.runs_count


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8004)
