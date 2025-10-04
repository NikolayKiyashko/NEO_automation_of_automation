# NEO Framework - Complete User Guide

Comprehensive guide to using the NEO Framework for automated testing and quality assurance.

## [INFO] Table of Contents

1. [Introduction](#introduction)
2. [Quick Start](#quick-start)
3. [Core Services](#core-services)
4. [Advanced Modules](#advanced-modules)
5. [CLI Reference](#cli-reference)
6. [Configuration](#configuration)
7. [Best Practices](#best-practices)
8. [Troubleshooting](#troubleshooting)
9. [Examples](#examples)
10. [API Reference](#api-reference)

## [START] Introduction

The NEO Framework is a comprehensive, enterprise-grade automated testing and quality assurance platform designed to streamline the entire testing lifecycle. Built with modern technologies and best practices, it provides everything needed for effective test automation, from simple unit tests to complex end-to-end scenarios.

### **Key Features**
- **Multi-Framework Support** - Python, JavaScript, Selenium, Playwright, Pytest, Jest
- **AI-Powered Analysis** - Intelligent test generation and optimization
- **Advanced Monitoring** - Real-time observability and performance tracking
- **Production Ready** - Enterprise deployment and scaling capabilities
- **Comprehensive Testing** - Unit, Integration, E2E, Performance, Security, Chaos Engineering

### **Architecture Overview**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   NEO-Core      │    │   NEO-Parser    │    │ NEO-Generator   │
│   AI Analysis   │◄──►│  Web Parsing    │◄──►│ Test Generation │
│   Orchestration │    │  Stealth Mode   │    │ Multi-Framework │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   NEO-Runner    │    │     NEO-CI      │    │  Advanced       │
│ Test Execution  │    │ CI/CD Pipeline  │    │   Modules       │
│ Multi-Platform  │    │ Integration     │    │ Monitoring, etc │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## [START] Quick Start

### **Prerequisites**
- Python 3.11+
- Node.js 16+ (for JavaScript testing)
- Docker (optional, for containerized deployment)
- Git

### **Installation**

1. **Clone the Repository**
```bash
git clone https://github.com/your-org/neo-framework.git
cd neo-framework
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Start Services**
```bash
python start_services.py
```

5. **Verify Installation**
```bash
python quick_health_check.py
```

### **First Test**

1. **Generate a Test**
```bash
python neo-generator/main.py
```

2. **Run the Test**
```bash
python neo-runner/main.py
```

3. **View Results**
```bash
python neo-core/main.py
```

## [BUILD] Core Services

### **NEO-Core (Port 8000)**
The central orchestration service that provides AI-powered analysis and coordination.

**Key Features:**
- AI-powered test analysis and recommendations
- Project configuration management
- Service orchestration and health monitoring
- Advanced prompt integration system

**API Endpoints:**
- `GET /health` - Service health check
- `POST /analyze` - Analyze project and generate recommendations
- `POST /analyze-web-app` - Analyze web application
- `POST /generate-test-strategy` - Generate comprehensive test strategy
- `GET /analysis-types` - Get available analysis types

**Example Usage:**
```python
import requests

# Analyze a project
response = requests.post('http://localhost:8000/analyze', json={
    "url": "https://example.com",
    "name": "My Project",
    "description": "A sample web application"
})

analysis = response.json()
print(f"Analysis ID: {analysis['analysis_id']}")
```

### **NEO-Parser (Port 8001)**
Advanced web parsing service with stealth capabilities to avoid bot detection.

**Key Features:**
- Stealth parsing with undetected-chromedriver
- Multiple parsing strategies (Selenium, requests-html, cloudscraper)
- User-Agent rotation and proxy support
- Human-like behavior simulation

**API Endpoints:**
- `GET /health` - Service health check
- `POST /parse` - Parse website with stealth mode
- `POST /parse-stealth` - Advanced stealth parsing
- `GET /parsing-results` - Get parsing results
- `POST /analyze-elements` - Analyze page elements

**Example Usage:**
```python
import requests

# Parse a website
response = requests.post('http://localhost:8001/parse', json={
    "url": "https://example.com",
    "stealth_mode": True,
    "extract_elements": True
})

result = response.json()
print(f"Parsed {len(result['elements'])} elements")
```

### **NEO-Generator (Port 8002)**
Intelligent test generation service supporting multiple frameworks and languages.

**Key Features:**
- Multi-framework test generation (Python, JavaScript)
- Page Object Model (POM) support
- Advanced locator strategies
- Test data generation with Faker
- CI/CD integration templates

**API Endpoints:**
- `GET /health` - Service health check
- `POST /generate` - Generate tests for specific framework
- `POST /generate-enterprise` - Generate enterprise-grade tests
- `GET /templates` - Get available test templates
- `POST /validate-tests` - Validate generated tests

**Example Usage:**
```python
import requests

# Generate Python tests
response = requests.post('http://localhost:8002/generate', json={
    "framework": "python_selenium",
    "test_type": "e2e",
    "url": "https://example.com",
    "data": {
        "pages": ["home", "login", "dashboard"]
    }
})

tests = response.json()
print(f"Generated {len(tests['tests'])} test files")
```

### **NEO-Runner (Port 8003)**
Advanced test execution engine with parallel processing and comprehensive reporting.

**Key Features:**
- Parallel test execution
- Multi-browser support
- Advanced reporting (Allure, HTML, JSON)
- Test data management
- Performance monitoring

**API Endpoints:**
- `GET /health` - Service health check
- `POST /run-tests` - Execute test suite
- `GET /test-results` - Get test execution results
- `POST /run-parallel` - Run tests in parallel
- `GET /performance-metrics` - Get performance data

**Example Usage:**
```python
import requests

# Run tests
response = requests.post('http://localhost:8003/run-tests', json={
    "test_suite": "e2e_tests",
    "browsers": ["chrome", "firefox"],
    "parallel": True
})

result = response.json()
print(f"Tests completed: {result['status']}")
```

### **NEO-CI (Port 8004)**
CI/CD pipeline integration and management service.

**Key Features:**
- GitHub Actions integration
- GitLab CI support
- Jenkins pipeline generation
- Azure DevOps integration
- Docker container management

**API Endpoints:**
- `GET /health` - Service health check
- `POST /create-pipeline` - Create CI/CD pipeline
- `GET /pipelines` - List available pipelines
- `POST /trigger-build` - Trigger build process
- `GET /build-status` - Get build status

**Example Usage:**
```python
import requests

# Create CI pipeline
response = requests.post('http://localhost:8004/create-pipeline', json={
    "platform": "github_actions",
    "project_type": "web_application",
    "frameworks": ["python_selenium", "javascript_playwright"]
})

pipeline = response.json()
print(f"Pipeline created: {pipeline['pipeline_id']}")
```

## [FIX] Advanced Modules

### **Chaos Engineering**
Fault tolerance and resilience testing capabilities.

**Features:**
- Service restart simulation
- Memory and CPU pressure testing
- Network latency injection
- Container kill experiments
- Cascade failure simulation

**Usage:**
```bash
# Run chaos experiments
python chaos_engineering/chaos_cli.py run --experiment service_restart

# Monitor system during chaos
python chaos_engineering/chaos_cli.py monitor --duration 300
```

### **Performance Benchmarking**
Advanced performance testing and optimization.

**Features:**
- Load testing with multiple patterns
- Stress testing and bottleneck detection
- Performance metrics collection
- System resource monitoring
- Optimization recommendations

**Usage:**
```bash
# Check system health and performance
python scripts/system/quick_health_check.py

# Monitor service performance
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health
```

### **End-to-End Scenarios**
Complex business scenario testing and validation.

**Features:**
- Multi-step business workflows
- Data extraction and validation
- Parallel execution support
- Business value scoring
- Scenario dependency management

**Usage:**
```bash
# Run E2E scenarios
python e2e_scenarios/scenario_cli.py run --scenario user_registration

# Monitor scenario execution
python e2e_scenarios/scenario_cli.py monitor --live
```

### **Monitoring & Observability**
Comprehensive monitoring and observability system.

**Features:**
- Real-time metrics collection
- Alert management and notification
- Service health monitoring
- Dashboard generation
- Performance analytics

**Usage:**
```bash
# Check system health
python scripts/system/quick_health_check.py

# View service status
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health
```

### **Production Deployment**
Enterprise deployment and scaling management.

**Features:**
- Multi-environment support
- Rolling deployments
- Auto-scaling capabilities
- Kubernetes integration
- Docker Compose generation

**Usage:**
```bash
# Deploy to production
python production_deployment/deployment_cli.py deploy neo-production

# Scale services
python production_deployment/deployment_cli.py scale --service-name neo-core --replicas 3
```

## [FIX] CLI Reference

### **Service Management**
```bash
# Start all services
python start_services.py

# Start specific service
python neo-core/main.py

# Check service health
python quick_health_check.py

# Stop services
python stop_services.py
```

### **Test Generation**
```bash
# Generate Python tests
python neo-generator/main.py --framework python_selenium

# Generate JavaScript tests
python neo-generator/main.py --framework javascript_playwright

# Generate enterprise tests
python neo-generator/main.py --enterprise --framework python_pytest
```

### **Test Execution**
```bash
# Run all tests
python neo-runner/main.py

# Run specific test suite
python neo-runner/main.py --suite e2e_tests

# Run with specific browser
python neo-runner/main.py --browser chrome

# Run in parallel
python neo-runner/main.py --parallel --workers 4
```

### **Web Parsing**
```bash
# Parse website
python neo-parser/main.py --url https://example.com

# Parse with stealth mode
python neo-parser/main.py --url https://example.com --stealth

# Parse and extract elements
python neo-parser/main.py --url https://example.com --extract-elements
```

### **AI Analysis**
```bash
# Analyze project
python neo-core/main.py --analyze --url https://example.com

# Generate test strategy
python neo-core/main.py --strategy --project-type web_application

# Get recommendations
python neo-core/main.py --recommendations --framework python_selenium
```

## ⚙️ Configuration

### **Environment Variables**
```bash
# Core service configuration
export NEO_CORE_PORT=8000
export NEO_PARSER_PORT=8001
export NEO_GENERATOR_PORT=8002
export NEO_RUNNER_PORT=8003
export NEO_CI_PORT=8004

# AI configuration
export OPENAI_API_KEY=your_openai_api_key
export OPENAI_MODEL=gpt-4

# Database configuration
export DATABASE_URL=sqlite:///neo_framework.db

# Monitoring configuration
export MONITORING_ENABLED=true
export ALERT_WEBHOOK_URL=https://hooks.slack.com/your-webhook
```

### **Service Configuration Files**

**neo-core/config.yaml**
```yaml
ai:
  provider: openai
  model: gpt-4
  temperature: 0.7
  max_tokens: 2000

monitoring:
  enabled: true
  interval: 30
  alert_threshold: 80

logging:
  level: INFO
  format: json
  file: logs/neo-core.log
```

**neo-parser/config.yaml**
```yaml
stealth:
  enabled: true
  user_agent_rotation: true
  proxy_support: false
  human_behavior: true

parsing:
  timeout: 30
  retries: 3
  extract_elements: true
  screenshot: false

browser:
  headless: true
  window_size: "1920,1080"
  disable_images: false
```

### **Docker Configuration**

**docker-compose.yml**
```yaml
version: '3.8'
services:
  neo-core:
    build: ./neo-core
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    volumes:
      - ./data:/app/data

  neo-parser:
    build: ./neo-parser
    ports:
      - "8001:8001"
    volumes:
      - ./data:/app/data

  neo-generator:
    build: ./neo-generator
    ports:
      - "8002:8002"
    volumes:
      - ./data:/app/data

  neo-runner:
    build: ./neo-runner
    ports:
      - "8003:8003"
    volumes:
      - ./data:/app/data

  neo-ci:
    build: ./neo-ci
    ports:
      - "8004:8004"
    volumes:
      - ./data:/app/data
```

## [TARGET] Best Practices

### **1. Test Organization**
- Use Page Object Model (POM) for maintainable tests
- Organize tests by feature or user journey
- Keep test data separate from test logic
- Use descriptive test names and documentation

### **2. Configuration Management**
- Use environment-specific configuration files
- Store sensitive data in environment variables
- Implement configuration validation
- Use version control for configuration files

### **3. CI/CD Integration**
- Run tests on every commit
- Use parallel execution for faster feedback
- Implement proper test reporting
- Set up notification for test failures

### **4. Monitoring and Observability**
- Monitor test execution performance
- Track test stability and flakiness
- Set up alerts for critical failures
- Use dashboards for test metrics

### **5. Security**
- Use secure credential management
- Implement proper access controls
- Scan for vulnerabilities regularly
- Follow security best practices

## [FIX] Troubleshooting

### **Common Issues**

1. **Service Won't Start**
   - Check port availability
   - Verify dependencies are installed
   - Check configuration files
   - Review service logs

2. **Tests Failing**
   - Verify test data and environment
   - Check element locators
   - Review browser compatibility
   - Check network connectivity

3. **Performance Issues**
   - Monitor resource usage
   - Optimize test execution
   - Use parallel execution
   - Review test data size

4. **AI Analysis Issues**
   - Verify OpenAI API key
   - Check API rate limits
   - Review prompt configuration
   - Check network connectivity

### **Debug Mode**

Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### **Health Checks**

Check service health:
```bash
# Check all services
python quick_health_check.py

# Check specific service
curl http://localhost:8000/health
```

## 📚 Examples

### **Example 1: Complete E2E Test Flow**

```python
# 1. Parse website
import requests

parse_response = requests.post('http://localhost:8001/parse', json={
    "url": "https://example.com",
    "stealth_mode": True,
    "extract_elements": True
})

# 2. Generate tests
generate_response = requests.post('http://localhost:8002/generate', json={
    "framework": "python_selenium",
    "test_type": "e2e",
    "url": "https://example.com",
    "data": parse_response.json()
})

# 3. Run tests
run_response = requests.post('http://localhost:8003/run-tests', json={
    "test_suite": "e2e_tests",
    "browsers": ["chrome"],
    "parallel": False
})

# 4. Analyze results
analysis_response = requests.post('http://localhost:8000/analyze', json={
    "url": "https://example.com",
    "name": "Example Project",
    "test_results": run_response.json()
})
```

### **Example 2: CI/CD Pipeline**

```yaml
# .github/workflows/neo-testing.yml
name: NEO Framework Testing

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Start NEO services
      run: |
        python start_services.py &
        sleep 30
    
    - name: Run tests
      run: |
        python neo-runner/main.py --suite all_tests
    
    - name: Generate report
      run: |
        python neo-core/main.py --report --save
```

### **Example 3: Custom Test Generation**

```python
# custom_test_generator.py
from neo_generator.test_generator import TestGenerator

# Initialize generator
generator = TestGenerator()

# Generate custom tests
tests = generator.generate_tests(
    framework="python_selenium",
    test_type="api",
    data={
        "endpoints": [
            {"url": "/api/users", "method": "GET"},
            {"url": "/api/users", "method": "POST"},
            {"url": "/api/users/{id}", "method": "PUT"},
            {"url": "/api/users/{id}", "method": "DELETE"}
        ],
        "test_data": {
            "valid_user": {"name": "John Doe", "email": "john@example.com"},
            "invalid_user": {"name": "", "email": "invalid-email"}
        }
    }
)

# Save generated tests
for test_file, content in tests.items():
    with open(f"generated_tests/{test_file}", "w") as f:
        f.write(content)
```

## 📖 API Reference

### **NEO-Core API**

#### **POST /analyze**
Analyze project and generate recommendations.

**Request:**
```json
{
  "url": "https://example.com",
  "name": "My Project",
  "description": "A sample web application"
}
```

**Response:**
```json
{
  "analysis_id": "uuid",
  "status": "completed",
  "recommendations": [
    {
      "type": "test_strategy",
      "priority": "high",
      "description": "Implement comprehensive E2E testing"
    }
  ],
  "metrics": {
    "complexity_score": 7.5,
    "test_coverage": 0.0,
    "risk_level": "medium"
  }
}
```

#### **POST /generate-test-strategy**
Generate comprehensive test strategy.

**Request:**
```json
{
  "project_type": "web_application",
  "frameworks": ["python_selenium", "javascript_playwright"],
  "requirements": {
    "performance": true,
    "security": true,
    "accessibility": false
  }
}
```

**Response:**
```json
{
  "strategy_id": "uuid",
  "test_plan": {
    "unit_tests": {...},
    "integration_tests": {...},
    "e2e_tests": {...},
    "performance_tests": {...},
    "security_tests": {...}
  },
  "timeline": "4 weeks",
  "resources": ["2 developers", "1 QA engineer"]
}
```

### **NEO-Parser API**

#### **POST /parse**
Parse website with various options.

**Request:**
```json
{
  "url": "https://example.com",
  "stealth_mode": true,
  "extract_elements": true,
  "screenshot": false,
  "wait_time": 5
}
```

**Response:**
```json
{
  "parse_id": "uuid",
  "status": "completed",
  "url": "https://example.com",
  "title": "Example Domain",
  "elements": [
    {
      "tag": "button",
      "text": "Click me",
      "attributes": {"id": "submit-btn", "class": "btn-primary"},
      "xpath": "//button[@id='submit-btn']",
      "css_selector": "#submit-btn"
    }
  ],
  "screenshots": [],
  "metadata": {
    "load_time": 2.5,
    "element_count": 15,
    "forms": 1,
    "links": 8
  }
}
```

### **NEO-Generator API**

#### **POST /generate**
Generate tests for specific framework.

**Request:**
```json
{
  "framework": "python_selenium",
  "test_type": "e2e",
  "url": "https://example.com",
  "data": {
    "pages": ["home", "login", "dashboard"],
    "elements": [...],
    "test_data": {...}
  }
}
```

**Response:**
```json
{
  "generation_id": "uuid",
  "status": "completed",
  "tests": {
    "test_home_page.py": "def test_home_page():...",
    "test_login_page.py": "def test_login_page():...",
    "test_dashboard.py": "def test_dashboard():..."
  },
  "dependencies": ["selenium", "pytest"],
  "configuration": {
    "browser": "chrome",
    "headless": true,
    "timeout": 30
  }
}
```

### **NEO-Runner API**

#### **POST /run-tests**
Execute test suite.

**Request:**
```json
{
  "test_suite": "e2e_tests",
  "browsers": ["chrome", "firefox"],
  "parallel": true,
  "workers": 4,
  "timeout": 300
}
```

**Response:**
```json
{
  "execution_id": "uuid",
  "status": "completed",
  "results": {
    "total_tests": 10,
    "passed": 8,
    "failed": 2,
    "skipped": 0,
    "duration": 45.2
  },
  "browsers": {
    "chrome": {"passed": 8, "failed": 2},
    "firefox": {"passed": 7, "failed": 3}
  },
  "reports": {
    "html": "/reports/report.html",
    "json": "/reports/results.json",
    "allure": "/reports/allure"
  }
}
```

---

**NEO Framework - Complete User Guide**  
*Comprehensive guide to automated testing and quality assurance*
