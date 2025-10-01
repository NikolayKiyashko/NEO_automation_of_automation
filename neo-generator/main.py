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

# Initialize test generator
test_generator = TestGenerator()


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


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8002)
