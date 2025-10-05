# NEO Framework - API Reference

Comprehensive API documentation for all NEO Framework services.

## [INFO] Table of Contents

1. [Overview](#overview)
2. [Authentication](#authentication)
3. [NEO-Core API](#neo-core-api)
4. [NEO-Parser API](#neo-parser-api)
5. [NEO-Generator API](#neo-generator-api)
6. [NEO-Runner API](#neo-runner-api)
7. [NEO-CI API](#neo-ci-api)
8. [Advanced Modules API](#advanced-modules-api)
9. [Error Codes](#error-codes)
10. [Rate Limiting](#rate-limiting)

## [CHECK] Overview

The NEO Framework provides a comprehensive REST API for automated testing and quality assurance. All services follow RESTful principles and return JSON responses.

### **Base URLs**

| Service | Development | Production |
|---------|-------------|------------|
| NEO-Core | `http://localhost:8000` | `https://api.neo-framework.com/core` |
| NEO-Parser | `http://localhost:8001` | `https://api.neo-framework.com/parser` |
| NEO-Generator | `http://localhost:8002` | `https://api.neo-framework.com/generator` |
| NEO-Runner | `http://localhost:8003` | `https://api.neo-framework.com/runner` |
| NEO-CI | `http://localhost:8004` | `https://api.neo-framework.com/ci` |

### **Common Headers**

```http
Content-Type: application/json
Accept: application/json
Authorization: Bearer <token>
X-Request-ID: <uuid>
X-Client-Version: 1.0.0
```

### **Response Format**

**Success Response**:
```json
{
  "status": "success",
  "data": {
    // Response data
  },
  "metadata": {
    "request_id": "uuid",
    "timestamp": "2024-01-01T00:00:00Z",
    "execution_time": 1.23
  }
}
```

**Error Response**:
```json
{
  "status": "error",
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message",
    "details": {
      "field": "Additional error details"
    }
  },
  "metadata": {
    "request_id": "uuid",
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

## 🔐 Authentication

### **API Key Authentication**

```http
Authorization: Bearer your_api_key_here
```

### **JWT Token Authentication**

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### **Getting an API Key**

```bash
# Register for API key
curl -X POST https://api.neo-framework.com/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "secure_password"
  }'

# Login to get token
curl -X POST https://api.neo-framework.com/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "secure_password"
  }'
```

## [AI] NEO-Core API

**Base URL**: `http://localhost:8000`

### **Health Check**

**GET** `/health`

Check service health status.

**Response**:
```json
{
  "status": "success",
  "data": {
    "service": "neo-core",
    "status": "healthy",
    "version": "1.0.0",
    "uptime": 3600.5,
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

### **Comprehensive Analysis**

**POST** `/comprehensive-analysis`

Perform comprehensive analysis with user documentation and existing framework integration.

**Request Body**:
```json
{
  "parser_data": {
    "url": "https://example.com",
    "crawl_results": {...},
    "parse_results": {...}
  },
  "user_documentation": {
    "analytical_docs": {...},
    "technical_docs": {...},
    "test_docs": {...}
  },
  "test_data": {...},
  "existing_framework_path": "/path/to/existing/framework"
}
```

### **Requirements Evolution Workflow**

**POST** `/requirements-evolution-workflow`

Complete workflow for handling requirements changes with intelligent processing.

**Request Body**:
```json
{
  "new_requirements": {
    "design_docs": {...},
    "analytical_docs": {...},
    "technical_docs": {...}
  },
  "change_description": "Added express checkout functionality",
  "target_url": "https://example.com",
  "white_rabbit_path": "white_rabbit",
  "backup_enabled": true
}
```

### **Process Requirements Changes**

**POST** `/process-requirements-changes`

Process changes in requirements and update framework accordingly.

**Request Body**:
```json
{
  "new_documentation": {...},
  "change_description": "Updated business rules",
  "existing_framework_path": "/path/to/framework",
  "update_mode": "incremental"
}
```

### **Legacy Analyze Project**

**POST** `/analyze`

Analyze a project and generate recommendations (legacy endpoint).

**Request Body**:
```json
{
  "url": "https://example.com",
  "name": "My Project",
  "description": "A sample web application",
  "analysis_type": "comprehensive",
  "options": {
    "include_security": true,
    "include_performance": true,
    "include_accessibility": false
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "analysis_id": "uuid",
    "status": "completed",
    "project": {
      "name": "My Project",
      "url": "https://example.com",
      "type": "web_application"
    },
    "recommendations": [
      {
        "type": "test_strategy",
        "priority": "high",
        "title": "Implement E2E Testing",
        "description": "Add comprehensive end-to-end testing for critical user flows",
        "impact": "high",
        "effort": "medium"
      }
    ],
    "metrics": {
      "complexity_score": 7.5,
      "test_coverage": 0.0,
      "risk_level": "medium",
      "estimated_testing_time": "2-3 weeks"
    },
    "generated_at": "2024-01-01T00:00:00Z"
  }
}
```

### **Generate Test Strategy**

**POST** `/generate-test-strategy`

Generate a comprehensive test strategy for a project.

**Request Body**:
```json
{
  "project_type": "web_application",
  "frameworks": ["python_selenium", "javascript_playwright"],
  "requirements": {
    "performance": true,
    "security": true,
    "accessibility": false,
    "mobile": true
  },
  "timeline": "4 weeks",
  "team_size": 3
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "strategy_id": "uuid",
    "test_plan": {
      "unit_tests": {
        "framework": "pytest",
        "coverage_target": 80,
        "estimated_time": "1 week"
      },
      "integration_tests": {
        "framework": "pytest",
        "api_tests": true,
        "database_tests": true,
        "estimated_time": "1 week"
      },
      "e2e_tests": {
        "framework": "selenium",
        "browsers": ["chrome", "firefox", "safari"],
        "mobile_testing": true,
        "estimated_time": "2 weeks"
      },
      "performance_tests": {
        "framework": "locust",
        "load_testing": true,
        "stress_testing": true,
        "estimated_time": "1 week"
      }
    },
    "resources": {
      "developers": 2,
      "qa_engineers": 1,
      "devops_engineers": 1
    },
    "timeline": "4 weeks",
    "budget_estimate": "$50,000"
  }
}
```

### **Get Analysis Types**

**GET** `/analysis-types`

Get available analysis types.

**Response**:
```json
{
  "status": "success",
  "data": {
    "analysis_types": [
      {
        "id": "comprehensive",
        "name": "Comprehensive Analysis",
        "description": "Full project analysis including all aspects",
        "estimated_time": "30-60 minutes"
      },
      {
        "id": "quick",
        "name": "Quick Analysis",
        "description": "Fast analysis focusing on critical issues",
        "estimated_time": "5-10 minutes"
      },
      {
        "id": "security",
        "name": "Security Analysis",
        "description": "Security-focused analysis and recommendations",
        "estimated_time": "15-30 minutes"
      }
    ]
  }
}
```

## [CHECK] NEO-Parser API

**Base URL**: `http://localhost:8001`

### **Health Check**

**GET** `/health`

Check service health status.

**Response**:
```json
{
  "status": "success",
  "data": {
    "service": "neo-parser",
    "status": "healthy",
    "version": "1.0.0",
    "browsers_available": ["chrome", "firefox", "safari"],
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

### **Parse Website**

**POST** `/parse`

Parse a website with various options.

**Request Body**:
```json
{
  "url": "https://example.com",
  "stealth_mode": true,
  "extract_elements": true,
  "screenshot": false,
  "wait_time": 5,
  "user_agent": "custom",
  "proxy": {
    "host": "proxy.example.com",
    "port": 8080,
    "username": "user",
    "password": "pass"
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "parse_id": "uuid",
    "status": "completed",
    "url": "https://example.com",
    "title": "Example Domain",
    "meta": {
      "description": "This domain is for use in illustrative examples",
      "keywords": "example, domain",
      "viewport": "width=device-width, initial-scale=1"
    },
    "elements": [
      {
        "tag": "button",
        "text": "Click me",
        "attributes": {
          "id": "submit-btn",
          "class": "btn btn-primary",
          "type": "submit"
        },
        "xpath": "//button[@id='submit-btn']",
        "css_selector": "#submit-btn",
        "position": {
          "x": 100,
          "y": 200,
          "width": 120,
          "height": 40
        }
      }
    ],
    "forms": [
      {
        "id": "contact-form",
        "action": "/submit",
        "method": "POST",
        "fields": [
          {
            "name": "email",
            "type": "email",
            "required": true,
            "placeholder": "Enter your email"
          }
        ]
      }
    ],
    "links": [
      {
        "text": "Home",
        "href": "/",
        "external": false
      }
    ],
    "images": [
      {
        "src": "/logo.png",
        "alt": "Company Logo",
        "width": 200,
        "height": 100
      }
    ],
    "screenshots": [],
    "metadata": {
      "load_time": 2.5,
      "element_count": 15,
      "form_count": 1,
      "link_count": 8,
      "image_count": 3,
      "page_size": 1024
    },
    "parsed_at": "2024-01-01T00:00:00Z"
  }
}
```

### **Parse with Stealth Mode**

**POST** `/parse-stealth`

Advanced stealth parsing to avoid bot detection.

**Request Body**:
```json
{
  "url": "https://example.com",
  "stealth_options": {
    "user_agent_rotation": true,
    "proxy_rotation": true,
    "human_behavior": true,
    "random_delays": true
  },
  "extraction_options": {
    "elements": true,
    "forms": true,
    "links": true,
    "images": true,
    "text_content": true
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "parse_id": "uuid",
    "status": "completed",
    "stealth_metrics": {
      "detection_risk": "low",
      "user_agent_used": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
      "proxy_used": "proxy1.example.com:8080",
      "request_delay": 2.3
    },
    "elements": [
      // Extracted elements
    ],
    "parsed_at": "2024-01-01T00:00:00Z"
  }
}
```

### **Get Parsing Results**

**GET** `/parsing-results/{parse_id}`

Get results from a previous parsing operation.

**Response**:
```json
{
  "status": "success",
  "data": {
    "parse_id": "uuid",
    "status": "completed",
    "results": {
      // Parsing results
    },
    "created_at": "2024-01-01T00:00:00Z",
    "completed_at": "2024-01-01T00:01:00Z"
  }
}
```

## [BUILD] NEO-Generator API

**Base URL**: `http://localhost:8002`

### **Health Check**

**GET** `/health`

Check service health status.

**Response**:
```json
{
  "status": "success",
  "data": {
    "service": "neo-generator",
    "status": "healthy",
    "version": "1.0.0",
    "supported_frameworks": ["python_selenium", "javascript_playwright", "python_pytest", "javascript_jest"],
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

### **Generate Tests**

**POST** `/generate`

Generate tests for a specific framework.

**Request Body**:
```json
{
  "framework": "python_selenium",
  "test_type": "e2e",
  "url": "https://example.com",
  "data": {
    "pages": ["home", "login", "dashboard"],
    "elements": [
      {
        "page": "home",
        "element": "login_button",
        "locator": "//button[@id='login-btn']",
        "action": "click"
      }
    ],
    "test_data": {
      "valid_user": {
        "email": "test@example.com",
        "password": "password123"
      }
    }
  },
  "options": {
    "page_object_model": true,
    "data_driven": true,
    "parallel_execution": true
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "generation_id": "uuid",
    "status": "completed",
    "framework": "python_selenium",
    "test_type": "e2e",
    "tests": {
      "test_home_page.py": "def test_home_page():\n    # Generated test code\n    pass",
      "test_login_page.py": "def test_login_page():\n    # Generated test code\n    pass",
      "test_dashboard.py": "def test_dashboard():\n    # Generated test code\n    pass",
      "conftest.py": "# Pytest configuration\nimport pytest\nfrom selenium import webdriver",
      "requirements.txt": "selenium==4.15.0\npytest==7.4.0\npytest-html==3.2.0"
    },
    "dependencies": ["selenium", "pytest", "pytest-html"],
    "configuration": {
      "browser": "chrome",
      "headless": true,
      "timeout": 30,
      "implicit_wait": 10
    },
    "file_count": 5,
    "estimated_execution_time": "5 minutes",
    "generated_at": "2024-01-01T00:00:00Z"
  }
}
```

### **Generate Enterprise Tests**

**POST** `/generate-enterprise`

Generate enterprise-grade tests with advanced features.

**Request Body**:
```json
{
  "framework": "python_selenium",
  "test_type": "e2e",
  "url": "https://example.com",
  "enterprise_features": {
    "page_object_model": true,
    "data_driven_testing": true,
    "parallel_execution": true,
    "cross_browser_testing": true,
    "mobile_testing": true,
    "api_testing": true,
    "performance_testing": true,
    "security_testing": true
  },
  "ci_cd_integration": {
    "github_actions": true,
    "jenkins": false,
    "gitlab_ci": false
  },
  "reporting": {
    "allure": true,
    "html": true,
    "json": true,
    "junit": true
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "generation_id": "uuid",
    "status": "completed",
    "enterprise_features": {
      "page_object_model": true,
      "data_driven_testing": true,
      "parallel_execution": true,
      "cross_browser_testing": true,
      "mobile_testing": true,
      "api_testing": true,
      "performance_testing": true,
      "security_testing": true
    },
    "generated_files": {
      "tests/": "Test files directory",
      "pages/": "Page Object Model classes",
      "data/": "Test data files",
      "utils/": "Utility functions",
      "config/": "Configuration files",
      "reports/": "Report templates",
      ".github/workflows/": "GitHub Actions workflows",
      "docker-compose.yml": "Docker configuration",
      "requirements.txt": "Python dependencies",
      "pytest.ini": "Pytest configuration"
    },
    "ci_cd_files": [
      ".github/workflows/test.yml",
      "Jenkinsfile",
      ".gitlab-ci.yml"
    ],
    "documentation": {
      "README.md": "Project documentation",
      "TESTING_GUIDE.md": "Testing guide",
      "API_DOCUMENTATION.md": "API documentation"
    },
    "file_count": 25,
    "estimated_setup_time": "2-3 hours",
    "generated_at": "2024-01-01T00:00:00Z"
  }
}
```

### **Get Available Templates**

**GET** `/templates`

Get available test templates.

**Response**:
```json
{
  "status": "success",
  "data": {
    "templates": [
      {
        "id": "python_selenium_e2e",
        "name": "Python Selenium E2E Tests",
        "framework": "python_selenium",
        "test_type": "e2e",
        "description": "End-to-end tests using Python and Selenium",
        "features": ["page_object_model", "data_driven", "parallel_execution"]
      },
      {
        "id": "javascript_playwright_e2e",
        "name": "JavaScript Playwright E2E Tests",
        "framework": "javascript_playwright",
        "test_type": "e2e",
        "description": "End-to-end tests using JavaScript and Playwright",
        "features": ["page_object_model", "data_driven", "parallel_execution"]
      }
    ]
  }
}
```

## 🏃 NEO-Runner API

**Base URL**: `http://localhost:8003`

### **Health Check**

**GET** `/health`

Check service health status.

**Response**:
```json
{
  "status": "success",
  "data": {
    "service": "neo-runner",
    "status": "healthy",
    "version": "1.0.0",
    "browsers_available": ["chrome", "firefox", "safari", "edge"],
    "execution_engines": ["selenium", "playwright", "pytest", "jest"],
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

### **Run Tests**

**POST** `/run-tests`

Execute a test suite.

**Request Body**:
```json
{
  "test_suite": "e2e_tests",
  "browsers": ["chrome", "firefox"],
  "parallel": true,
  "workers": 4,
  "timeout": 300,
  "options": {
    "headless": true,
    "screenshot_on_failure": true,
    "video_recording": false,
    "debug_mode": false
  },
  "environment": {
    "base_url": "https://example.com",
    "test_data": {
      "user": "test@example.com",
      "password": "password123"
    }
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "execution_id": "uuid",
    "status": "completed",
    "test_suite": "e2e_tests",
    "browsers": ["chrome", "firefox"],
    "parallel": true,
    "workers": 4,
    "results": {
      "total_tests": 10,
      "passed": 8,
      "failed": 2,
      "skipped": 0,
      "duration": 45.2,
      "success_rate": 80.0
    },
    "browser_results": {
      "chrome": {
        "passed": 8,
        "failed": 2,
        "duration": 42.1
      },
      "firefox": {
        "passed": 7,
        "failed": 3,
        "duration": 48.3
      }
    },
    "failed_tests": [
      {
        "test_name": "test_login_invalid_credentials",
        "browser": "chrome",
        "error": "AssertionError: Expected 'Invalid credentials' but got 'Login failed'",
        "screenshot": "/screenshots/test_login_invalid_credentials_chrome.png"
      }
    ],
    "reports": {
      "html": "/reports/report.html",
      "json": "/reports/results.json",
      "allure": "/reports/allure",
      "junit": "/reports/junit.xml"
    },
    "artifacts": {
      "screenshots": "/artifacts/screenshots/",
      "videos": "/artifacts/videos/",
      "logs": "/artifacts/logs/"
    },
    "started_at": "2024-01-01T00:00:00Z",
    "completed_at": "2024-01-01T00:01:00Z"
  }
}
```

### **Run Parallel Tests**

**POST** `/run-parallel`

Execute tests in parallel across multiple browsers.

**Request Body**:
```json
{
  "test_suite": "e2e_tests",
  "browsers": ["chrome", "firefox", "safari", "edge"],
  "max_workers": 8,
  "test_distribution": "balanced",
  "options": {
    "headless": true,
    "screenshot_on_failure": true,
    "video_recording": true
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "execution_id": "uuid",
    "status": "completed",
    "parallel_execution": true,
    "max_workers": 8,
    "test_distribution": "balanced",
    "results": {
      "total_tests": 40,
      "passed": 35,
      "failed": 5,
      "skipped": 0,
      "duration": 120.5,
      "success_rate": 87.5
    },
    "worker_results": [
      {
        "worker_id": 1,
        "browser": "chrome",
        "tests_executed": 10,
        "passed": 9,
        "failed": 1,
        "duration": 30.2
      }
    ],
    "performance_metrics": {
      "total_execution_time": 120.5,
      "average_test_time": 3.0,
      "parallel_efficiency": 85.0,
      "resource_utilization": 78.0
    }
  }
}
```

### **Get Test Results**

**GET** `/test-results/{execution_id}`

Get results from a test execution.

**Response**:
```json
{
  "status": "success",
  "data": {
    "execution_id": "uuid",
    "status": "completed",
    "results": {
      // Test results
    },
    "reports": {
      // Report URLs
    },
    "artifacts": {
      // Artifact URLs
    }
  }
}
```

## [FIX] NEO-CI API

**Base URL**: `http://localhost:8004`

### **Health Check**

**GET** `/health`

Check service health status.

**Response**:
```json
{
  "status": "success",
  "data": {
    "service": "neo-ci",
    "status": "healthy",
    "version": "1.0.0",
    "supported_platforms": ["github_actions", "gitlab_ci", "jenkins", "azure_devops"],
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

### **Create Pipeline**

**POST** `/create-pipeline`

Create a CI/CD pipeline for a project.

**Request Body**:
```json
{
  "platform": "github_actions",
  "project_type": "web_application",
  "frameworks": ["python_selenium", "javascript_playwright"],
  "options": {
    "test_on_push": true,
    "test_on_pr": true,
    "deploy_on_merge": true,
    "notifications": {
      "slack": true,
      "email": true,
      "webhook": "https://hooks.slack.com/your-webhook"
    }
  },
  "environment": {
    "node_version": "18",
    "python_version": "3.11",
    "browsers": ["chrome", "firefox"]
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "pipeline_id": "uuid",
    "platform": "github_actions",
    "status": "created",
    "files": {
      ".github/workflows/test.yml": "# GitHub Actions workflow\nname: Test Suite\non: [push, pull_request]\n\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n    - uses: actions/checkout@v2\n    - name: Set up Python\n      uses: actions/setup-python@v2\n      with:\n        python-version: 3.11\n    - name: Install dependencies\n      run: pip install -r requirements.txt\n    - name: Run tests\n      run: pytest tests/",
      "Jenkinsfile": "# Jenkins pipeline\npipeline {\n  agent any\n  stages {\n    stage('Test') {\n      steps {\n        sh 'pytest tests/'\n      }\n    }\n  }\n}",
      ".gitlab-ci.yml": "# GitLab CI configuration\ntest:\n  script:\n    - pip install -r requirements.txt\n    - pytest tests/"
    },
    "configuration": {
      "test_on_push": true,
      "test_on_pr": true,
      "deploy_on_merge": true,
      "notifications": {
        "slack": true,
        "email": true
      }
    },
    "estimated_setup_time": "30 minutes",
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

### **Get Pipelines**

**GET** `/pipelines`

Get list of available pipelines.

**Response**:
```json
{
  "status": "success",
  "data": {
    "pipelines": [
      {
        "pipeline_id": "uuid",
        "platform": "github_actions",
        "project_type": "web_application",
        "status": "active",
        "created_at": "2024-01-01T00:00:00Z",
        "last_run": "2024-01-01T12:00:00Z"
      }
    ]
  }
}
```

### **Trigger Build**

**POST** `/trigger-build`

Trigger a build process.

**Request Body**:
```json
{
  "pipeline_id": "uuid",
  "branch": "main",
  "environment": "staging",
  "options": {
    "run_tests": true,
    "run_linting": true,
    "run_security_scan": true,
    "deploy": false
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "build_id": "uuid",
    "pipeline_id": "uuid",
    "status": "triggered",
    "branch": "main",
    "environment": "staging",
    "build_url": "https://github.com/user/repo/actions/runs/123456",
    "estimated_duration": "15 minutes",
    "triggered_at": "2024-01-01T00:00:00Z"
  }
}
```

## [FIX] Advanced Modules API

### **Chaos Engineering API**

**Base URL**: `http://localhost:8000/chaos`

#### **Run Chaos Experiment**

**POST** `/experiments`

Run a chaos engineering experiment.

**Request Body**:
```json
{
  "experiment_type": "service_restart",
  "target_service": "neo-core",
  "duration": 300,
  "options": {
    "restart_count": 3,
    "interval": 60
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "experiment_id": "uuid",
    "experiment_type": "service_restart",
    "target_service": "neo-core",
    "status": "running",
    "duration": 300,
    "started_at": "2024-01-01T00:00:00Z",
    "estimated_completion": "2024-01-01T00:05:00Z"
  }
}
```

### **Performance Benchmarking API**

**Base URL**: `http://localhost:8000/performance`

#### **Run Performance Benchmark**

**POST** `/benchmarks`

Run a performance benchmark.

**Request Body**:
```json
{
  "benchmark_type": "load_test",
  "target_url": "https://example.com",
  "configuration": {
    "users": 100,
    "duration": 300,
    "ramp_up": 60
  }
}
```

**Response**:
```json
{
  "status": "success",
  "data": {
    "benchmark_id": "uuid",
    "benchmark_type": "load_test",
    "status": "running",
    "configuration": {
      "users": 100,
      "duration": 300,
      "ramp_up": 60
    },
    "started_at": "2024-01-01T00:00:00Z",
    "estimated_completion": "2024-01-01T00:05:00Z"
  }
}
```

### **Monitoring API**

**Base URL**: `http://localhost:8000/monitoring`

#### **Get Metrics**

**GET** `/metrics`

Get monitoring metrics.

**Query Parameters**:
- `service`: Service name (optional)
- `metric_type`: Metric type (optional)
- `start_time`: Start time (ISO format)
- `end_time`: End time (ISO format)

**Response**:
```json
{
  "status": "success",
  "data": {
    "metrics": [
      {
        "name": "cpu_usage_percent",
        "value": 45.2,
        "metric_type": "gauge",
        "service": "neo-core",
        "timestamp": "2024-01-01T00:00:00Z"
      }
    ],
    "summary": {
      "total_metrics": 150,
      "time_range": "1 hour",
      "services_monitored": 5
    }
  }
}
```

## [FAIL] Error Codes

### **HTTP Status Codes**

| Code | Status | Description |
|------|--------|-------------|
| 200 | OK | Request successful |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid request data |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | Access denied |
| 404 | Not Found | Resource not found |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server error |
| 502 | Bad Gateway | Service unavailable |
| 503 | Service Unavailable | Service temporarily unavailable |

### **Error Codes**

| Code | Description | Resolution |
|------|-------------|------------|
| `INVALID_REQUEST` | Invalid request data | Check request format |
| `AUTHENTICATION_FAILED` | Authentication failed | Check credentials |
| `AUTHORIZATION_FAILED` | Access denied | Check permissions |
| `RESOURCE_NOT_FOUND` | Resource not found | Check resource ID |
| `RATE_LIMIT_EXCEEDED` | Rate limit exceeded | Wait and retry |
| `SERVICE_UNAVAILABLE` | Service unavailable | Check service status |
| `VALIDATION_ERROR` | Validation failed | Check input data |
| `EXECUTION_FAILED` | Execution failed | Check logs for details |
| `TIMEOUT_ERROR` | Request timeout | Increase timeout or retry |
| `QUOTA_EXCEEDED` | Quota exceeded | Check usage limits |

### **Error Response Example**

```json
{
  "status": "error",
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request data",
    "details": {
      "field": "url",
      "issue": "Invalid URL format",
      "expected": "Valid HTTP/HTTPS URL"
    }
  },
  "metadata": {
    "request_id": "uuid",
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

## ⚡ Rate Limiting

### **Rate Limits**

| Endpoint | Limit | Window |
|----------|-------|--------|
| `/health` | 1000/min | 1 minute |
| `/analyze` | 10/min | 1 minute |
| `/parse` | 50/min | 1 minute |
| `/generate` | 5/min | 1 minute |
| `/run-tests` | 2/min | 1 minute |
| `/create-pipeline` | 10/min | 1 minute |

### **Rate Limit Headers**

```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1640995200
X-RateLimit-Window: 60
```

### **Rate Limit Exceeded Response**

```json
{
  "status": "error",
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Rate limit exceeded",
    "details": {
      "limit": 1000,
      "remaining": 0,
      "reset_time": "2024-01-01T00:01:00Z"
    }
  }
}
```

---

**NEO Framework - API Reference**  
*Comprehensive API documentation for all services*
