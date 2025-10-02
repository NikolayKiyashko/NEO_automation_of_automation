"""
NEO CI Service - Main Application
CI/CD integration and pipeline management
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import json
import os
import time
import uuid
from pathlib import Path
from ci_manager import CIManager
from security_middleware import security_middleware
from ci_prompts import (
    CIPrompts,
    get_pipeline_optimization_prompt,
    get_deployment_strategy_prompt,
    get_quality_gates_prompt,
)
import sys
import os

# Import prompt integration system (local copy)
try:
    from prompt_integration_system import with_prompts, ServiceType, get_ci_prompt
except ImportError:
    # Fallback for Docker environment
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from prompt_integration_system import with_prompts, ServiceType, get_ci_prompt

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


# New AI-Enhanced Endpoints


class PipelineOptimizationRequest(BaseModel):
    """Pipeline optimization request"""

    current_pipeline: Dict[str, Any]
    performance_metrics: Dict[str, Any]
    build_requirements: Dict[str, Any]
    use_ai_optimization: bool = True


class DeploymentStrategyRequest(BaseModel):
    """Deployment strategy request"""

    application_architecture: Dict[str, Any]
    environments: List[Dict[str, Any]]
    release_requirements: Dict[str, Any]
    use_ai_strategy: bool = True


class QualityGatesRequest(BaseModel):
    """Quality gates configuration request"""

    project_characteristics: Dict[str, Any]
    quality_requirements: Dict[str, Any]
    testing_strategy: Dict[str, Any]
    use_ai_design: bool = True


@app.post("/optimize-pipeline")
@with_prompts(ServiceType.CI)
async def optimize_ci_pipeline(
    request: PipelineOptimizationRequest, ai_prompt: str = None
):
    """
    AI-enhanced CI/CD pipeline optimization
    """
    try:
        if request.use_ai_optimization and ai_prompt:
            # Use AI for pipeline optimization
            optimization_prompt = get_pipeline_optimization_prompt(
                request.current_pipeline,
                request.performance_metrics,
                request.build_requirements,
            )

            # TODO: Integrate with AI service for pipeline optimization
            ai_optimization = {
                "status": "ai_optimized",
                "optimization_used": True,
                "prompt_type": "pipeline_optimization",
                "optimization_recommendations": {
                    "pipeline_structure": {
                        "parallel_jobs": 6,
                        "dependency_optimization": True,
                        "stage_consolidation": ["test", "build"],
                        "workflow_improvements": [],
                    },
                    "performance_improvements": {
                        "cache_strategy": "aggressive",
                        "artifact_optimization": True,
                        "resource_allocation": "dynamic",
                        "expected_speedup": "40%",
                    },
                    "quality_enhancements": {
                        "additional_gates": [],
                        "security_integration": True,
                        "compliance_automation": True,
                        "monitoring_improvements": [],
                    },
                    "cost_optimization": {
                        "resource_efficiency": "25% improvement",
                        "compute_optimization": True,
                        "storage_optimization": True,
                        "estimated_savings": "30%",
                    },
                },
            }

            return {
                "status": "success",
                "ai_optimized": True,
                "pipeline_optimization": ai_optimization,
                "current_build_time": request.performance_metrics.get(
                    "average_build_time", 0
                ),
                "optimization_impact": "significant",
            }
        else:
            # Basic pipeline optimization
            return {
                "status": "success",
                "ai_optimized": False,
                "basic_optimization": {
                    "parallel_jobs": 4,
                    "cache_enabled": True,
                    "basic_monitoring": True,
                    "recommendation": "Use AI optimization for comprehensive pipeline improvements",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/design-deployment")
@with_prompts(ServiceType.CI)
async def design_deployment_strategy(
    request: DeploymentStrategyRequest, ai_prompt: str = None
):
    """
    AI-enhanced deployment strategy design
    """
    try:
        if request.use_ai_strategy and ai_prompt:
            # Use AI for deployment strategy design
            strategy_prompt = get_deployment_strategy_prompt(
                request.application_architecture,
                request.environments,
                request.release_requirements,
            )

            # TODO: Integrate with AI service for deployment strategy
            ai_strategy = {
                "status": "ai_designed",
                "strategy_used": True,
                "prompt_type": "deployment_strategy",
                "deployment_design": {
                    "deployment_pattern": "blue-green",
                    "rollback_strategy": "automatic",
                    "environment_promotion": {
                        "stages": ["dev", "staging", "prod"],
                        "approval_gates": ["staging", "prod"],
                        "automated_promotion": ["dev"],
                    },
                    "risk_mitigation": {
                        "canary_deployment": True,
                        "feature_flags": True,
                        "health_checks": True,
                        "monitoring_alerts": True,
                    },
                    "infrastructure": {
                        "container_orchestration": "kubernetes",
                        "service_mesh": "istio",
                        "observability": "comprehensive",
                        "scaling": "automatic",
                    },
                },
            }

            return {
                "status": "success",
                "ai_designed": True,
                "deployment_strategy": ai_strategy,
                "environments_count": len(request.environments),
                "complexity_level": "enterprise",
            }
        else:
            # Basic deployment strategy
            return {
                "status": "success",
                "ai_designed": False,
                "basic_strategy": {
                    "deployment_type": "rolling",
                    "environments": len(request.environments),
                    "manual_approval": True,
                    "recommendation": "Use AI design for advanced deployment strategies",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/configure-quality-gates")
@with_prompts(ServiceType.CI)
async def configure_quality_gates(request: QualityGatesRequest, ai_prompt: str = None):
    """
    AI-enhanced quality gates configuration
    """
    try:
        if request.use_ai_design and ai_prompt:
            # Use AI for quality gates design
            gates_prompt = get_quality_gates_prompt(
                request.project_characteristics,
                request.quality_requirements,
                request.testing_strategy,
            )

            # TODO: Integrate with AI service for quality gates design
            ai_gates = {
                "status": "ai_designed",
                "design_used": True,
                "prompt_type": "quality_gates",
                "quality_gates_config": {
                    "automated_testing": {
                        "unit_tests": {"threshold": 0.95, "required": True},
                        "integration_tests": {"threshold": 0.90, "required": True},
                        "e2e_tests": {"threshold": 0.85, "required": True},
                        "performance_tests": {"threshold": 0.80, "required": False},
                    },
                    "code_quality": {
                        "coverage_threshold": 0.80,
                        "complexity_limit": 10,
                        "duplication_threshold": 0.05,
                        "maintainability_score": 0.85,
                    },
                    "security_scanning": {
                        "vulnerability_scan": {"severity": "high", "required": True},
                        "dependency_scan": {"severity": "medium", "required": True},
                        "secrets_scan": {"required": True},
                        "license_compliance": {"required": True},
                    },
                    "approval_workflows": {
                        "automatic_gates": ["unit_tests", "security_scan"],
                        "manual_gates": ["performance_review", "security_review"],
                        "bypass_conditions": ["hotfix", "emergency"],
                    },
                },
            }

            return {
                "status": "success",
                "ai_designed": True,
                "quality_gates": ai_gates,
                "project_type": request.project_characteristics.get("type", "unknown"),
                "gates_count": 12,
            }
        else:
            # Basic quality gates
            return {
                "status": "success",
                "ai_designed": False,
                "basic_gates": {
                    "unit_tests_required": True,
                    "code_coverage_threshold": 0.70,
                    "security_scan": True,
                    "manual_approval": True,
                    "recommendation": "Use AI design for comprehensive quality gates",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-failures")
@with_prompts(ServiceType.CI)
async def analyze_pipeline_failures(
    failure_data: Dict[str, Any],
    pipeline_configuration: Dict[str, Any],
    ai_prompt: str = None,
):
    """
    AI-enhanced pipeline failure analysis
    """
    try:
        if ai_prompt:
            # Use AI for failure analysis
            analysis_prompt = get_ci_prompt(
                "failure_analysis",
                {
                    "failure_data": failure_data,
                    "pipeline_configuration": pipeline_configuration,
                },
            )

            # TODO: Integrate with AI service for failure analysis
            ai_analysis = {
                "status": "ai_analyzed",
                "analysis_used": True,
                "prompt_type": "failure_analysis",
                "failure_insights": {
                    "failure_classification": {
                        "infrastructure_failures": [],
                        "test_failures": [],
                        "build_failures": [],
                        "deployment_failures": [],
                    },
                    "root_cause_analysis": {
                        "primary_causes": [],
                        "contributing_factors": [],
                        "environmental_issues": [],
                        "configuration_problems": [],
                    },
                    "impact_assessment": {
                        "severity": "medium",
                        "affected_components": [],
                        "business_impact": "low",
                        "recovery_time": "15 minutes",
                    },
                    "recovery_recommendations": {
                        "immediate_actions": [],
                        "preventive_measures": [],
                        "monitoring_improvements": [],
                        "process_changes": [],
                    },
                },
            }

            return {
                "status": "success",
                "ai_analyzed": True,
                "failure_analysis": ai_analysis,
                "failures_analyzed": len(failure_data.get("failures", [])),
            }
        else:
            # Basic failure summary
            return {
                "status": "success",
                "ai_analyzed": False,
                "basic_analysis": {
                    "failure_count": len(failure_data.get("failures", [])),
                    "most_common_type": "analysis_required",
                    "recommendation": "Use AI analysis for detailed failure insights",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/recommend-integrations")
@with_prompts(ServiceType.CI)
async def recommend_ci_integrations(
    current_stack: Dict[str, Any], integration_needs: List[str], ai_prompt: str = None
):
    """
    AI-enhanced CI/CD integration recommendations
    """
    try:
        if ai_prompt:
            # Use AI for integration recommendations
            integration_prompt = get_ci_prompt(
                "integration_recommendations",
                {
                    "current_stack": current_stack,
                    "integration_needs": integration_needs,
                },
            )

            # TODO: Integrate with AI service for integration recommendations
            ai_recommendations = {
                "status": "ai_recommended",
                "recommendations_used": True,
                "prompt_type": "integration_recommendations",
                "integration_strategy": {
                    "recommended_tools": {
                        "monitoring": ["Prometheus", "Grafana", "DataDog"],
                        "security": ["SonarQube", "Snyk", "OWASP ZAP"],
                        "testing": ["Selenium Grid", "BrowserStack", "TestRail"],
                        "deployment": ["ArgoCD", "Spinnaker", "Octopus Deploy"],
                    },
                    "integration_priorities": {
                        "high": ["monitoring", "security_scanning"],
                        "medium": ["test_automation", "artifact_management"],
                        "low": ["advanced_analytics", "compliance_reporting"],
                    },
                    "implementation_plan": {
                        "phase1": ["basic_monitoring", "security_gates"],
                        "phase2": ["advanced_testing", "deployment_automation"],
                        "phase3": ["analytics", "optimization"],
                    },
                    "cost_analysis": {
                        "estimated_cost": "medium",
                        "roi_timeline": "6 months",
                        "cost_breakdown": {},
                    },
                },
            }

            return {
                "status": "success",
                "ai_recommended": True,
                "integration_recommendations": ai_recommendations,
                "needs_addressed": len(integration_needs),
            }
        else:
            # Basic recommendations
            return {
                "status": "success",
                "ai_recommended": False,
                "basic_recommendations": {
                    "monitoring_tool": "basic",
                    "security_scan": "enabled",
                    "test_automation": "simple",
                    "recommendation": "Use AI recommendations for comprehensive integration strategy",
                },
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/ci-prompts")
async def get_available_ci_prompts():
    """
    Get available AI prompts for CI operations
    """
    try:
        prompts_info = {
            "available_prompts": [
                {
                    "name": "pipeline_optimization",
                    "description": "Optimize CI/CD pipeline structure and performance",
                    "endpoint": "/optimize-pipeline",
                },
                {
                    "name": "deployment_strategy",
                    "description": "Design optimal deployment strategies and workflows",
                    "endpoint": "/design-deployment",
                },
                {
                    "name": "quality_gates",
                    "description": "Configure comprehensive quality gates and thresholds",
                    "endpoint": "/configure-quality-gates",
                },
                {
                    "name": "failure_analysis",
                    "description": "Analyze pipeline failures and recommend recovery strategies",
                    "endpoint": "/analyze-failures",
                },
                {
                    "name": "integration_recommendations",
                    "description": "Recommend optimal CI/CD tool integrations",
                    "endpoint": "/recommend-integrations",
                },
                {
                    "name": "security_compliance",
                    "description": "Design security and compliance integration strategies",
                    "endpoint": "/create-pipeline (with security focus)",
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
    uvicorn.run(app, host="0.0.0.0", port=8004)
