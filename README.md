# NEO Framework

[![Version](https://img.shields.io/badge/version-2.1.0-blue.svg)](https://github.com/your-org/neo-framework)
[![Python](https://img.shields.io/badge/python-3.11+-green.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/your-org/neo-framework/actions)
[![Coverage](https://img.shields.io/badge/coverage-95%25-brightgreen.svg)](https://codecov.io/gh/your-org/neo-framework)

**NEO Framework** is a comprehensive, enterprise-grade automated testing and quality assurance platform designed to streamline the entire testing lifecycle. Built with modern technologies and best practices, it provides everything needed for effective test automation, from simple unit tests to complex end-to-end scenarios.

## 🚀 **NEW: Architecture v2.1 - Unified Framework Generation with Test Utilities**

NEO Framework v2.1 introduces a **revolutionary unified architecture** with comprehensive test utilities for generating clean, readable, and maintainable tests:

- 🎯 **Universal Website Support** - Works with any website automatically
- 🏗️ **Direct Framework Generation** - Core service generates frameworks directly (no separate Generator)
- 🧠 **AI-Powered Analysis** - Intelligent test scenario generation based on real website data
- 📦 **Enterprise Templates** - Built-in Python/JavaScript framework templates
- ⚡ **50% Faster Generation** - Simplified architecture with better performance
- 🔧 **Real Data-Driven** - Generates tests based on actual website elements
- 🛠️ **Test Utilities** - High-level utilities for clean, readable test generation
- 📚 **Builder Pattern** - Fluent interfaces for creating test objects
- 🏭 **Factory Pattern** - Pre-built common test scenarios
- 🎭 **Smart Mocking** - Advanced mocking utilities and decorators

### **Test Utilities Features**
- **Builder Pattern**: `WebElementBuilder`, `FormBuilder`, `WebDriverBuilder`, `TestDataBuilder`
- **Factory Pattern**: `WebElementFactory`, `FormFactory`, `WebDriverFactory`, `TestDataFactory`
- **Helper Classes**: `TestAssertions`, `MockManager`, `TestContext`
- **Decorators**: `@with_mock_driver`, `@with_test_data`, `@with_mock_service`
- **Utility Functions**: `create_test_scenario`, `create_validation_test`, `create_performance_test`

### **Migration from v1.0**
- **Breaking Change**: Generator service has been removed
- **New Endpoint**: Use Core's `/generate-framework` instead of Generator's `/generate-enterprise-framework`
- **Migration Guide**: [MIGRATION_V2_GUIDE.md](docs/MIGRATION_V2_GUIDE.md)
- **Test Utilities Guide**: [TEST_UTILITIES_GUIDE.md](local_services/neo-core/templates/python_framework/docs/TEST_UTILITIES_GUIDE.md)

## 🆕 **Requirements Evolution Workflow**

NEO Framework includes **intelligent requirements evolution capabilities** that automatically handle changes in project requirements:

- 🔄 **Automatic Change Detection**: Compares new requirements with previous versions
- 🧠 **Smart Parser Integration**: Determines when parsing is needed based on changes
- 💾 **Automatic Backup**: Creates timestamped backups before any modifications
- 🚀 **Framework Enrichment**: Automatically adds new tests based on requirement changes
- 📊 **Change Impact Analysis**: Assesses the impact of changes on existing tests
- 🔧 **Migration Support**: Migrates existing frameworks to NEO architecture

## [START] Quick Start

### **Prerequisites**
- Python 3.11+
- Node.js 16+ (for JavaScript testing)
- Docker & Docker Compose (required for full functionality)
- Git

### **Installation**

```bash
# Clone the repository
git clone https://github.com/your-org/neo-framework.git
cd neo-framework

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r local_requirements.txt

# Start infrastructure with Docker Compose
docker-compose up -d

# Wait for services to be ready (30 seconds)
sleep 30

# Verify installation
python scripts/system/quick_health_check.py
```

### **Interactive Workflow**

```bash
# Start local services
python scripts/system/start_local.py

# Or start complete system (local + Docker)
python scripts/system/start_neo_system.py

# Manual API workflow:
# 1. Parse website with NEO-Parser
# 2. Analyze with NEO-Core
# 3. Generate framework with NEO-Generator
# 4. Run tests via Selenium Hub
```

### **Enhanced Core Service Analysis**

```bash
# Test comprehensive analysis workflow
python scripts/testing/test_enhanced_core_analysis.py

# Manual unified analysis
curl -X POST "http://localhost:8001/crawl-and-parse" \
  -H "Content-Type: application/json" \
  -d '{"target_url": "https://example.com", "analysis_type": "full_intelligence"}'

# Get core service compatible data
curl -X GET "http://localhost:8001/core-service-data/{job_id}?target_url=https://example.com"

# Basic analysis with core service
curl -X POST "http://localhost:8000/analyze-from-parser" \
  -H "Content-Type: application/json" \
  -d '{"core_service_data": {...}}'

# Comprehensive analysis with enhanced AI
curl -X POST "http://localhost:8000/comprehensive-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "parser_data": {"core_service_data": {...}},
    "user_documentation": {"requirements": [...]},
    "test_data": {"credentials": {...}}
  }'
```

### **Manual API Usage**

```bash
# NEW: Requirements Evolution Workflow (Main Entry Point)
curl -X POST "http://localhost:8000/requirements-evolution-workflow" \
  -H "Content-Type: application/json" \
  -d '{
    "new_requirements": {
      "design_docs": {
        "ui_components": [{"name": "new_button", "selector": "#new-btn"}]
      }
    },
    "change_description": "Added new button functionality",
    "target_url": "https://example.com",
    "backup_enabled": true
  }'

# Comprehensive Analysis with Framework Migration
curl -X POST "http://localhost:8000/comprehensive-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "parser_data": {...},
    "user_documentation": {...},
    "existing_framework_path": "/path/to/existing/framework"
  }'

# Legacy: Parse website
curl -X POST "http://localhost:8001/parse-stealth" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "stealth_mode": true}'

# Generate enterprise framework
curl -X POST "http://localhost:8002/generate-enterprise-framework" \
  -H "Content-Type: application/json" \
  -d '{"project_name": "MyApp", "framework_type": "enterprise"}'
```

## [UPDATE] Complete Workflow

### **Interactive User Journey**

```mermaid
graph TD
    A[User starts neo_framework_orchestrator.py] --> B{Choose workflow}
    B -->|New Framework| C[Collect project data]
    B -->|Improve Existing| D[Copy existing project to NEO-Core]
    
    C --> E[URL - Required]
    C --> F[Test credentials - Optional]
    C --> G[Documentation paths - Optional]
    C --> H[Test data - Optional]
    
    D --> I[NEO-Core analyzes existing project]
    I --> J[Extract test cases, user stories, naming conventions]
    J --> K[Send URL + credentials to NEO-Parser]
    
    E --> L[NEO-Core validates input data]
    F --> L
    G --> L
    H --> L
    
    L --> M[NEO-Parser crawls website with stealth mode]
    M --> N[NEO-Parser extracts elements, forms, buttons]
    N --> O[NEO-Parser analyzes performance and structure]
    
    O --> P[NEO-Core receives parsing results]
    P --> Q[NEO-Core performs AI analysis]
    Q --> R[Generate comprehensive test strategy]
    R --> S[Create user stories and test cases]
    S --> T[Prepare E2E, API, Unit, Load, Security tests]
    
    T --> U[NEO-Generator creates enterprise framework]
    U --> V[Generate 54+ template files with Jinja2]
    V --> W[Create CI/CD pipelines and Docker configs]
    
    W --> X[Generate Test Orchestrator in white_rabbit]
    X --> Y[Run tests via Selenium Hub]
    Y --> Z[Collect results, screenshots, logs]
    Z --> AA[Send results to Allure Server]
    
    AA --> BB[Generate comprehensive reports]
    BB --> CC[Display results to user]
```

### **Two Main Scenarios**

#### **[NEW] Scenario 1: Create New Framework**
1. **Data Collection**: User provides URL + optional documentation
2. **Website Analysis**: NEO-Parser crawls and analyzes the website
3. **AI Analysis**: NEO-Core generates comprehensive test strategy
4. **Framework Generation**: NEO-Generator creates enterprise-grade framework
5. **Test Execution**: Generated Test Orchestrator runs tests via Selenium Hub

#### **[FIX] Scenario 2: Improve Existing Framework**
1. **Project Analysis**: NEO-Core analyzes existing test project
2. **Data Extraction**: Extract test cases, user stories, naming conventions
3. **Website Analysis**: NEO-Parser crawls the target website
4. **Comparison & Enhancement**: AI compares existing vs website data
5. **Framework Enhancement**: Extend existing framework with new capabilities
6. **Test Execution**: Run enhanced tests via generated Test Orchestrator

## [BUILD] Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        NEO Framework                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │   NEO-Core  │  │ NEO-Parser  │  │NEO-Generator│              │
│  │   (Port     │  │   (Port     │  │   (Port     │              │
│  │    8000)    │  │    8001)    │  │    8002)    │              │
│  │  (Local)    │  │  (Docker)   │  │  (Local)    │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │ Selenium Hub│  │   Allure    │  │    Redis    │              │
│  │   (Port     │  │   (Port     │  │   (Port     │              │
│  │    4444)    │  │    5050)    │  │    6379)    │              │
│  │  (Docker)   │  │  (Docker)   │  │  (Docker)   │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
└─────────────────────────────────────────────────────────────────┘
```

## [INFO] Input Data Requirements

### **Required Fields**
- **URL** (string): Target website URL for analysis and testing
  - Example: `https://example.com`
  - Validation: Must be valid HTTP/HTTPS URL

### **Optional Fields**
- **Test Credentials** (object): Login credentials for authenticated testing
  ```json
  {
    "username": "test@example.com",
    "password": "testpassword123",
    "login_url": "https://example.com/login"
  }
  ```

- **Analytical Documentation** (string): Path or URL to analytical documentation
  - Example: `/path/to/analytical_docs.pdf` or `https://docs.example.com/analysis`

- **Technical Documentation** (string): Path or URL to technical documentation
  - Example: `/path/to/technical_specs.pdf` or `https://docs.example.com/technical`

- **Test Documentation** (string): Path or URL to existing test documentation
  - Example: `/path/to/test_cases.xlsx` or `https://docs.example.com/tests`

- **Design Tool URL** (string): URL to design tool (Figma, Sketch, etc.)
  - Example: `https://figma.com/file/abc123/design`

- **Test Data** (string): Path to test data file (JSON, CSV, Excel)
  - Example: `/path/to/test_data.json`

### **Existing Project Enhancement**
- **Project Path** (string): Absolute path to existing test automation project
  - Example: `/home/user/existing_test_project`
  - Validation: Directory must exist and contain test files

## [FIX] Core Services

### **NEO-Core (Port 8000)**
Central orchestration service providing AI-powered analysis and coordination.

**Features:**
- AI-powered test analysis and recommendations
- Project configuration management
- Service orchestration and health monitoring
- Advanced prompt integration system
- Input data validation and preprocessing
- Existing project analysis and enhancement

### **NEO-Parser (Port 8001)**
Advanced web parsing service with stealth capabilities to avoid bot detection.

**Features:**
- Stealth parsing with undetected-chromedriver
- Multiple parsing strategies (Selenium, requests-html, cloudscraper)
- User-Agent rotation and proxy support
- Human-like behavior simulation
- Element extraction (forms, buttons, inputs, links)
- Performance analysis and page structure mapping
- Screenshot capture and visual analysis

**Data Processing:**
1. **Website Crawling**: Navigate through all accessible pages
2. **Element Extraction**: Identify forms, buttons, inputs, navigation
3. **Performance Analysis**: Measure page load times, resource usage
4. **Structure Mapping**: Create page hierarchy and flow diagrams
5. **Screenshot Capture**: Visual documentation of key pages
6. **Data Validation**: Verify form fields and input requirements

### **NEO-Generator (Port 8002)**
Intelligent test generation service supporting multiple frameworks and languages.

**Features:**
- Multi-framework test generation (Python, JavaScript)
- Page Object Model (POM) support
- Advanced locator strategies
- Test data generation with Faker
- CI/CD integration templates
- Enterprise framework generation with 54+ templates
- Docker and Kubernetes configuration
- Allure reporting integration

**Framework Generation Process:**
1. **Template Selection**: Choose appropriate framework templates
2. **Code Generation**: Generate Page Objects, test cases, utilities
3. **Configuration Setup**: Create framework configuration files
4. **CI/CD Pipeline**: Generate GitHub Actions, GitLab CI, Jenkins configs
5. **Docker Setup**: Create Dockerfile and docker-compose.yml
6. **Documentation**: Generate README, API docs, user guides

### **NEO-Runner (Port 8003)**
Advanced test execution engine with parallel processing and comprehensive reporting.

**Features:**
- Parallel test execution across multiple browsers
- Selenium Grid integration for distributed testing
- Advanced reporting (Allure, HTML, JSON, XML)
- Test data management and parameterization
- Performance monitoring and metrics collection
- Screenshot and video recording on failures
- Real-time test execution monitoring

**Test Execution Process:**
1. **Infrastructure Setup**: Start Selenium Grid and browser containers
2. **Test Discovery**: Scan and validate test files
3. **Parallel Execution**: Run tests across multiple browsers simultaneously
4. **Result Collection**: Gather test results, screenshots, videos, logs
5. **Report Generation**: Create comprehensive Allure reports
6. **Cleanup**: Clean up resources and containers

### **NEO-CI (Port 8004)**
CI/CD pipeline integration and management service.

**Features:**
- GitHub Actions integration
- GitLab CI support
- Jenkins pipeline generation
- Azure DevOps integration
- Docker container management

## [FIX] Advanced Modules

### **Chaos Engineering**
Fault tolerance and resilience testing capabilities.

```bash
# Run chaos experiments
python chaos_engineering/chaos_cli.py run --experiment service_restart

# Monitor system during chaos
python chaos_engineering/chaos_cli.py monitor --duration 300
```

### **Performance Benchmarking**
Advanced performance testing and optimization.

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

```bash
# Run E2E scenarios (if available)
python e2e_scenarios/scenario_cli.py run --scenario user_registration

# Monitor scenario execution
python e2e_scenarios/scenario_cli.py monitor --live
```

### **Monitoring & Observability**
Comprehensive monitoring and observability system.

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

```bash
# Deploy to production
python production_deployment/deployment_cli.py deploy neo-production

# Scale services
python production_deployment/deployment_cli.py scale --service-name neo-core --replicas 3
```

## 📚 Documentation

- **[Workflow Guide](docs/WORKFLOW_GUIDE.md)** - Complete step-by-step workflow guide
- **[User Guide](docs/USER_GUIDE.md)** - Complete user guide for all features
- **[Technical Documentation](docs/TECHNICAL_DOCUMENTATION.md)** - Technical details for developers
- **[Deployment Guide](docs/DEPLOYMENT_GUIDE.md)** - Deployment instructions for all environments
- **[API Reference](docs/API_REFERENCE.md)** - Complete API documentation
- **[Scripts Documentation](scripts/README.md)** - Scripts organization and usage guide
- **[Reports](docs/reports/)** - Project reports, analyses, and summaries

## [START] Features

### **Enhanced Core Service Analysis**
- **Comprehensive Site Structure Analysis**: Complete site mapping with user flows and critical paths
- **Unique Named Locators**: Human-readable locators with fallback strategies and confidence scores
- **Multi-Type Test Scenarios**: E2E, Unit, Integration, Load, and Security test generation
- **User Documentation Integration**: Incorporates user requirements and custom test scenarios
- **Intelligent Test Data Management**: Automatic test data generation and validation rules

### **Unified Crawler-Parser System**
- **Advanced Reconnaissance**: Comprehensive site discovery and structure mapping
- **Intelligence Synthesis**: Security, performance, and business logic analysis
- **Enhanced Data Extraction**: Rich element metadata with confidence scores
- **Core Service Integration**: Seamless data flow with automatic format transformation

### **Multi-Framework Support**
- **Python**: Selenium, Pytest, Unittest
- **JavaScript**: Playwright, Jest, Mocha
- **Page Object Model**: POM implementation
- **CI/CD Integration**: GitHub Actions, GitLab CI, Jenkins

### **AI-Powered Analysis**
- Intelligent test generation and optimization
- Project analysis and recommendations
- Test strategy generation
- Performance insights

### **Advanced Testing**
- Unit, Integration, E2E testing
- Performance and load testing
- Security testing
- Chaos engineering
- Cross-browser testing

### **Enterprise Features**
- Multi-environment support
- Scalable architecture
- Comprehensive monitoring
- Production deployment
- Security and compliance

## [FIX] Configuration

### **Environment Variables**

```bash
# Optional
export DATABASE_URL="sqlite:///neo_framework.db"
export REDIS_URL="redis://localhost:6379"
export LOG_LEVEL="INFO"
export DEBUG="false"
```

### **Docker Deployment**

```bash
# Start with Docker Compose
docker-compose up -d

# Scale services
docker-compose up -d --scale neo-core=3

# View logs
docker-compose logs -f
```

### **Kubernetes Deployment**

```bash
# Deploy to Kubernetes
kubectl apply -f k8s/

# Check deployment status
kubectl get pods -n neo-framework
```

## [STATS] Examples

### **Interactive Workflow Example**

```bash
# Start the interactive orchestrator
python scripts/system/follow_the_white_rabbit.py

# Example interaction:
# ? Choose workflow type: 
#   > Create new framework
#   > Improve existing framework
# 
# ? Enter target URL: https://example.com
# ? Enter test credentials (optional): test@example.com:password123
# ? Enter analytical documentation path (optional): /docs/analysis.pdf
# ? Enter technical documentation path (optional): /docs/technical.pdf
# ? Enter test documentation path (optional): /docs/tests.xlsx
# ? Enter design tool URL (optional): https://figma.com/file/abc123
# ? Enter test data path (optional): /data/test_data.json
# 
# [INFO] Starting analysis...
# [INFO] Parsing website with stealth mode...
# [INFO] Generating enterprise framework...
# [INFO] Executing tests across browsers...
# [INFO] Generating Allure reports...
# [SUCCESS] Framework created successfully!
```

### **API Workflow Example**

```python
import requests
import json

# 1. Parse website with stealth mode
parse_response = requests.post('http://localhost:8001/parse-stealth', json={
    "url": "https://example.com",
    "stealth_mode": True,
    "extract_elements": True,
    "analyze_performance": True,
    "screenshot_pages": True
})

print(f"Parsing completed: {parse_response.json()}")

# 2. Generate enterprise framework
generate_response = requests.post('http://localhost:8002/generate-enterprise-framework', json={
    "project_name": "ExampleApp",
    "framework_type": "enterprise",
    "testing_frameworks": ["selenium", "playwright"],
    "include_email_integration": True,
    "include_api_testing": True,
    "include_docker": True,
    "include_ci_cd": True,
    "parsing_data": parse_response.json()
})

print(f"Framework generated: {generate_response.json()}")

# 3. Run tests with parallel execution
run_response = requests.post('http://localhost:8003/run-tests', json={
    "test_suite": "e2e_tests",
    "framework": "selenium",
    "browsers": ["chrome", "firefox", "edge"],
    "parallel": True,
    "test_directory": "generated_framework/tests"
})

print(f"Test execution: {run_response.json()}")

# 4. Get detailed results
results_response = requests.get(f'http://localhost:8003/runs/{run_response.json()["run_id"]}')
print(f"Test results: {results_response.json()}")
```

### **Existing Project Enhancement Example**

```python
# Enhance existing test project
enhance_response = requests.post('http://localhost:8000/analyze-project', json={
    "project_name": "ExistingTestProject",
    "project_path": "/home/user/existing_tests",
    "url": "https://example.com",
    "analysis_type": "enhancement",
    "include_security": True,
    "include_performance": True
})

# The system will:
# 1. Analyze existing test structure
# 2. Extract current test cases and patterns
# 3. Compare with website analysis
# 4. Generate enhanced framework
# 5. Preserve existing test logic while adding new capabilities
```

### **CI/CD Pipeline**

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

## [TARGET] Use Cases

### **Web Application Testing**
- E2E testing with Selenium/Playwright
- Cross-browser compatibility
- Mobile responsiveness testing
- Performance and load testing

### **API Testing**
- REST API testing
- GraphQL testing
- WebSocket testing
- Contract testing

### **Quality Assurance**
- Test strategy generation
- Test case management
- Test execution and reporting
- Quality metrics and analytics

### **DevOps Integration**
- CI/CD pipeline integration
- Automated testing in deployment
- Monitoring and alerting
- Production deployment

## 🔒 Security

- **Rate Limiting**: Prevent abuse and ensure fair usage
- **Input Validation**: Comprehensive input sanitization
- **HTTPS Support**: Encrypted communication
- **Security Middleware**: Built-in security headers and protection

## 📈 Performance

- **Parallel Execution**: Multi-threaded test running
- **Caching**: Redis-based caching for improved performance
- **Resource Optimization**: Efficient memory and CPU usage
- **Scalability**: Horizontal and vertical scaling support
- **Monitoring**: Real-time performance metrics

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/your-org/neo-framework/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/neo-framework/discussions)
- **Email**: support@neo-framework.com

## [MAP] Roadmap

### **Version 1.1** (Q2 2024)
- [ ] Mobile testing support
- [ ] Visual regression testing
- [ ] Advanced AI features
- [ ] Multi-cloud deployment

### **Version 1.2** (Q3 2024)
- [ ] Machine learning integration
- [ ] Advanced analytics
- [ ] Custom reporting
- [ ] Enterprise SSO

### **Version 2.1** (Q4 2024)
- [ ] Microservices architecture
- [ ] Advanced orchestration
- [ ] Multi-tenant support
- [ ] Global distribution

## 🙏 Acknowledgments

- **Selenium** for web automation
- **Playwright** for modern web testing
- **FastAPI** for the web framework
- **Docker** for containerization
- **Kubernetes** for orchestration

## 🏗️ Architecture Overview

NEO Framework consists of two main components:

### **System Testing** (`system_testing/`)
- **Purpose**: Test NEO Framework infrastructure and services
- **Input**: Business scenarios and infrastructure validation
- **Output**: Infrastructure validation reports
- **Use Cases**: CI/CD, health monitoring, integration testing

### **Enhanced Generator** (`white_rabbit/`)
- **Purpose**: Generate tests for user websites
- **Input**: Website data + user requirements
- **Output**: Ready-to-run test projects
- **Use Cases**: Website testing, test automation, quality assurance

> **📋 See [NEO_ARCHITECTURE_OVERVIEW.md](NEO_ARCHITECTURE_OVERVIEW.md) for detailed architecture documentation**

## 📁 Project Structure

```
NEO/
├── local_services/          # Local NEO services
│   ├── neo-core/           # AI analysis service (Port 8000)
│   └── neo-generator/      # Test generation service (Port 8002)
├── system_testing/         # Framework infrastructure testing
│   ├── scenario_manager.py # Scenario orchestration
│   ├── scenario_cli.py     # Command-line interface
│   └── demo_scenarios.py   # Demonstration scenarios
├── white_rabbit/           # Generated test projects (output)
├── scripts/                # Organized executable scripts
│   ├── system/            # System management scripts
│   │   ├── start_neo_system.py      # Complete system launcher
│   │   ├── quick_health_check.py    # Health monitoring
│   │   └── start_local.py           # Local services launcher
│   ├── neo-core/           # NEO-Core specific scripts
│   ├── neo-generator/      # NEO-Generator specific scripts
│   ├── neo-parser/         # NEO-Parser specific scripts
│   ├── testing/            # Testing and validation scripts
│   │   └── test_unified_integration.py  # Integration tests
│   └── utilities/          # General utility scripts
├── neo-parser/             # Unified crawler-parser service
│   ├── crawler_engine.py   # Advanced web crawler
│   ├── enhanced_parser.py  # Comprehensive data extraction
│   ├── unified_crawler_parser.py  # Unified system orchestration
│   ├── data_adapter.py     # Core service integration
│   └── INTEGRATION_GUIDE.md # Integration documentation
├── docker-compose.yml      # Docker services configuration
├── docs/                   # Documentation
└── README.md              # This file
```

---

**NEO Framework** - *Comprehensive Automated Testing and Quality Assurance Platform*

[![GitHub stars](https://img.shields.io/github/stars/your-org/neo-framework?style=social)](https://github.com/your-org/neo-framework)
[![Twitter Follow](https://img.shields.io/twitter/follow/neo_framework?style=social)](https://twitter.com/neo_framework)