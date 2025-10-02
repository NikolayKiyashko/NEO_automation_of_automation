"""
NEO Generator Service - Main Application
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from jinja2 import Environment, FileSystemLoader
import json
from test_generator import TestGenerator
from enterprise_framework_generator import EnterpriseFrameworkGenerator, FrameworkConfig, FrameworkType, TestingFramework

app = FastAPI(
    title="NEO Generator Service",
    description="Test generation service for multiple stacks",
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

# Jinja2 environment
env = Environment(loader=FileSystemLoader("templates"))

# Initialize generators
test_generator = TestGenerator()
enterprise_generator = EnterpriseFrameworkGenerator()


class GenerateRequest(BaseModel):
    """Test generation request model"""

    stack: str  # python, javascript
    test_type: str  # e2e, api, load, security
    data: Dict[str, Any]
    output_path: Optional[str] = "./tests"


class GeneratedTest(BaseModel):
    """Generated test model"""

    filename: str
    content: str
    test_type: str
    stack: str


class EnterpriseFrameworkRequest(BaseModel):
    """Enterprise framework generation request model"""
    
    project_name: str
    framework_type: str = "enterprise"
    testing_frameworks: List[str] = ["pytest", "selenium"]
    
    # Feature flags
    include_email_integration: bool = True
    include_api_testing: bool = True
    include_mobile_testing: bool = False
    include_performance_testing: bool = True
    include_security_testing: bool = True
    include_visual_testing: bool = False
    
    # Infrastructure
    include_docker: bool = True
    include_kubernetes: bool = False
    include_ci_cd: bool = True
    ci_platforms: List[str] = ["github_actions", "gitlab_ci"]
    
    # Reporting
    include_allure: bool = True
    include_html_reports: bool = True
    include_slack_notifications: bool = False
    include_email_notifications: bool = False
    
    # Database
    include_database_testing: bool = False
    database_type: str = "postgresql"
    
    # Environment configuration
    environments: List[str] = ["local", "dev", "staging", "prod"]
    browsers: List[str] = ["chrome", "firefox", "edge"]
    
    # Parallel execution
    parallel_execution: bool = True
    max_workers: int = 4
    
    # Output configuration
    output_dir: str = "generated_framework"
    
    # Optional project analysis data
    project_data: Optional[Dict[str, Any]] = None
    test_plan: Optional[Dict[str, Any]] = None


class EnterpriseFrameworkResponse(BaseModel):
    """Enterprise framework generation response model"""
    
    success: bool
    framework_type: str
    project_name: str
    output_directory: str
    generated_files: List[str]
    components_generated: int
    features: List[str]
    error: Optional[str] = None


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-generator"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO Generator Service", "version": "0.1.0", "status": "running"}


@app.post("/generate-tests")
async def generate_tests(request: GenerateRequest):
    """
    Generate tests based on stack and type
    """
    try:
        generated_tests = []

        if request.stack == "python" and request.test_type == "e2e":
            # Generate Python + Selenium E2E tests
            template = env.get_template("python_e2e_test.py.j2")
            content = template.render(
                project_name=request.data.get("project_name", "TestProject"),
                test_scenarios=request.data.get("test_scenarios", []),
                elements=request.data.get("elements", {}),
            )

            generated_tests.append(
                GeneratedTest(
                    filename="test_e2e.py",
                    content=content,
                    test_type="e2e",
                    stack="python",
                )
            )

        elif request.stack == "javascript" and request.test_type == "e2e":
            # Generate JavaScript + Playwright E2E tests
            template = env.get_template("javascript_e2e_test.js.j2")
            content = template.render(
                project_name=request.data.get("project_name", "TestProject"),
                test_scenarios=request.data.get("test_scenarios", []),
                elements=request.data.get("elements", {}),
            )

            generated_tests.append(
                GeneratedTest(
                    filename="test_e2e.spec.js",
                    content=content,
                    test_type="e2e",
                    stack="javascript",
                )
            )

        elif request.test_type == "api":
            # Generate API tests
            if request.stack == "python":
                template = env.get_template("python_api_test.py.j2")
            else:
                template = env.get_template("javascript_api_test.js.j2")

            content = template.render(
                endpoints=request.data.get("api_endpoints", []),
                base_url=request.data.get("base_url", "https://api.example.com"),
            )

            generated_tests.append(
                GeneratedTest(
                    filename=f"test_api.{'py' if request.stack == 'python' else 'js'}",
                    content=content,
                    test_type="api",
                    stack=request.stack,
                )
            )

        return {
            "status": "success",
            "generated_tests": [test.dict() for test in generated_tests],
            "total_files": len(generated_tests),
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-advanced-tests")
async def generate_advanced_tests(
    project_data: Dict[str, Any],
    test_plan: Dict[str, Any],
    framework: str = "python_selenium",
    output_dir: str = "generated_tests",
):
    """
    Generate tests using advanced test generator
    """
    try:
        result = test_generator.generate_tests(
            project_data=project_data,
            test_plan=test_plan,
            framework=framework,
            output_dir=output_dir,
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/frameworks")
async def list_frameworks():
    """
    List supported test frameworks
    """
    return {"frameworks": test_generator.frameworks}


@app.get("/templates")
async def list_templates():
    """
    List available test templates
    """
    return {
        "templates": [
            {
                "name": "python_e2e_test.py.j2",
                "stack": "python",
                "type": "e2e",
                "description": "Python + Selenium E2E test template",
            },
            {
                "name": "javascript_e2e_test.js.j2",
                "stack": "javascript",
                "type": "e2e",
                "description": "JavaScript + Playwright E2E test template",
            },
            {
                "name": "python_pytest_test.py.j2",
                "stack": "python",
                "type": "pytest",
                "description": "Python + Pytest test template",
            },
            {
                "name": "javascript_jest_test.js.j2",
                "stack": "javascript",
                "type": "jest",
                "description": "JavaScript + Jest test template",
            },
        ]
    }


@app.post("/generate-enterprise-framework", response_model=EnterpriseFrameworkResponse)
async def generate_enterprise_framework(request: EnterpriseFrameworkRequest):
    """
    Generate complete enterprise test automation framework
    
    Creates a full-featured test automation framework with:
    - Page Object Model with smart locators
    - Advanced driver management
    - Email verification integration
    - CI/CD pipeline templates
    - Docker containerization
    - Comprehensive reporting
    - Performance and security testing
    """
    try:
        # Convert request to FrameworkConfig
        config = FrameworkConfig(
            project_name=request.project_name,
            framework_type=FrameworkType(request.framework_type),
            testing_frameworks=[TestingFramework(fw) for fw in request.testing_frameworks],
            include_email_integration=request.include_email_integration,
            include_api_testing=request.include_api_testing,
            include_mobile_testing=request.include_mobile_testing,
            include_performance_testing=request.include_performance_testing,
            include_security_testing=request.include_security_testing,
            include_visual_testing=request.include_visual_testing,
            include_docker=request.include_docker,
            include_kubernetes=request.include_kubernetes,
            include_ci_cd=request.include_ci_cd,
            ci_platforms=request.ci_platforms,
            include_allure=request.include_allure,
            include_html_reports=request.include_html_reports,
            include_slack_notifications=request.include_slack_notifications,
            include_email_notifications=request.include_email_notifications,
            include_database_testing=request.include_database_testing,
            database_type=request.database_type,
            environments=request.environments,
            browsers=request.browsers,
            parallel_execution=request.parallel_execution,
            max_workers=request.max_workers
        )
        
        # Generate enterprise framework
        result = enterprise_generator.generate_enterprise_framework(
            config=config,
            output_dir=request.output_dir,
            project_data=request.project_data,
            test_plan=request.test_plan
        )
        
        if result["success"]:
            return EnterpriseFrameworkResponse(
                success=True,
                framework_type=result["framework_type"],
                project_name=result["project_name"],
                output_directory=result["output_directory"],
                generated_files=result["generated_files"],
                components_generated=result["components_generated"],
                features=result["features"]
            )
        else:
            raise HTTPException(status_code=500, detail=result.get("error", "Framework generation failed"))
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/framework-types")
async def get_framework_types():
    """Get available framework types"""
    return {
        "framework_types": [ft.value for ft in FrameworkType],
        "testing_frameworks": [tf.value for tf in TestingFramework],
        "default_features": {
            "email_integration": True,
            "api_testing": True,
            "mobile_testing": False,
            "performance_testing": True,
            "security_testing": True,
            "visual_testing": False,
            "docker": True,
            "ci_cd": True,
            "allure_reporting": True
        }
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8002)
