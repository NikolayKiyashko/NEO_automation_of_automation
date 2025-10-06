# NEO Core Service v2.0.0

🚀 **Major Release: Playwright Integration** - Central AI service for analysis and decision-making in the testing automation pipeline with modern browser automation capabilities.

## Overview

NEO Core is the **central orchestrator** and **main entry point** to the NEO Framework architecture that:
- Analyzes project input data with **Playwright integration**
- Makes testing strategy decisions using **AI-powered insights**
- Coordinates other services with **unified architecture**
- Provides **comprehensive web analysis** capabilities
- Manages configuration and orchestration with **enhanced security**

## Architecture

- **FastAPI** - Web framework
- **Playwright** - Modern browser automation and web analysis
- **AI Analysis** - Enhanced AI analyzer capabilities
- **Pydantic** - Data validation
- **YAML** - Configuration management
- **Security Middleware** - Rate limiting and security

## Features

### 🚀 **New in v2.0.0 - Playwright Integration**
- **WebAnalyzer** - Comprehensive website analysis with Playwright
- **Selector Discovery** - Intelligent automatic selector detection
- **Authentication Handling** - Multi-method auth with session management
- **API Interception** - Real-time request/response monitoring
- **Performance Analysis** - Page load times, resource metrics, memory usage
- **Security Analysis** - HTTPS, mixed content, input validation detection
- **Accessibility Testing** - WCAG compliance checking
- **Test Generation** - Advanced test scenario creation

### 🔧 **Core Features**
- **AI Analysis** - Intelligent test strategy recommendations
- **Service Orchestration** - Coordinates parser, generator, runner, CI
- **Configuration Management** - Centralized settings
- **Health Monitoring** - Service status tracking
- **Comprehensive Data Processing** - Supports multiple input formats

## Input Data Formats Supported

### Main Entry Point
**Primary Endpoint:** `POST /comprehensive-analysis`

### Required Data

#### Target URL
- **Type**: String (HTTP/HTTPS URL)
- **Example**: `https://example.com`
- **Validation**: Must be valid HTTP/HTTPS URL

#### Parser Data (from NEO-Parser)
- **Type**: Dict[str, Any]
- **Source**: Result from NEO-Parser service
- **Structure**: Contains crawl_results, parse_results, performance_metrics

### Optional Data

#### Test Credentials
- **Type**: JSON Object
- **Format**: username, password, login_url, auth_type
- **Example**:
```json
{
  "username": "test@example.com",
  "password": "testpassword123",
  "login_url": "https://example.com/login",
  "auth_type": "form"
}
```

#### User Documentation
**Supported Formats:**
- **PDF** (`.pdf`) - Analytical/technical documentation
- **Word** (`.docx`, `.doc`) - Word documents
- **Excel** (`.xlsx`, `.xls`) - Excel spreadsheets
- **CSV** (`.csv`) - CSV files
- **Text** (`.txt`) - Text files
- **Markdown** (`.md`) - Markdown documents

**Examples:**
- Local file: `/path/to/analytical_docs.pdf`
- Remote URL: `https://docs.example.com/analysis`

#### Test Data
**Supported Formats:**
- **JSON** (`.json`) - JSON data files
- **CSV** (`.csv`) - CSV data files
- **Excel** (`.xlsx`, `.xls`) - Excel data files
- **YAML** (`.yaml`, `.yml`) - YAML configurations
- **XML** (`.xml`) - XML data files
- **Properties** (`.properties`) - Properties files

**Example**:
```json
{
  "users": [
    {"username": "test1", "password": "pass1"},
    {"username": "test2", "password": "pass2"}
  ],
  "test_configs": {...}
}
```

#### Design Tool URLs
- **Type**: String (URL)
- **Examples**: Figma, Sketch, Adobe XD URLs
- **Format**: `https://figma.com/file/abc123/design`

#### Project Configuration
- **Type**: Dict[str, Any]
- **Structure**:
```json
{
  "project_name": "My Test Project",
  "framework_type": "python_selenium|javascript_playwright",
  "test_types": ["e2e", "api", "unit", "load", "security"],
  "browsers": ["chrome", "firefox", "safari"],
  "parallel_execution": true,
  "ci_cd": "github_actions|gitlab_ci|jenkins"
}
```

#### Business Context
- **Type**: Dict[str, Any]
- **Structure**:
```json
{
  "business_domain": "e-commerce|finance|healthcare|education",
  "user_personas": [...],
  "critical_flows": [...],
  "business_rules": [...],
  "compliance_requirements": [...]
}
```

#### Technology Stack
- **Type**: Dict[str, Any]
- **Structure**:
```json
{
  "frontend": ["react", "vue", "angular"],
  "backend": ["node.js", "python", "java"],
  "database": ["postgresql", "mysql", "mongodb"],
  "frameworks": [...],
  "libraries": [...]
}
```

#### Team Information
- **Type**: Dict[str, Any]
- **Structure**:
```json
{
  "team_size": "small|medium|large",
  "skills": ["python", "javascript", "selenium", "playwright"],
  "experience_level": "junior|middle|senior",
  "timeline": "1-3 months|3-6 months|6+ months",
  "budget": "low|medium|high"
}
```

### File Size Limits
- **PDF**: up to 50 MB
- **Excel**: up to 25 MB
- **JSON/CSV**: up to 10 MB
- **Text/Markdown**: up to 5 MB

### API Endpoints

#### 🚀 **New in v2.0.0 - Playwright Integration**
1. **`POST /analyze-website`** - Comprehensive website analysis with Playwright
2. **`POST /analyze-website-and-generate-framework`** - Complete analysis and framework generation workflow
3. **`GET /web-analyzer/status`** - WebAnalyzer status and capabilities
4. **`POST /web-analyzer/export-data`** - Export analysis data in multiple formats

#### 🔧 **Core Endpoints**
5. **`POST /comprehensive-analysis`** - Complete site analysis
6. **`POST /analyze-project`** - Project analysis
7. **`POST /analyze-web-app`** - Web application analysis
8. **`POST /generate-test-strategy`** - Test strategy generation
9. **`POST /recommend-frameworks`** - Framework recommendations
10. **`POST /analyze-security`** - Security analysis

### Example Complete Request

```json
{
  "parser_data": {
    "core_service_data": {
      "crawl_results": {...},
      "parse_results": {...}
    }
  },
  "user_documentation": {
    "analytical_docs": "/path/to/analysis.pdf",
    "technical_docs": "/path/to/technical.xlsx",
    "test_docs": "/path/to/tests.md"
  },
  "test_data": {
    "users": "/path/to/users.json",
    "configs": "/path/to/configs.yaml"
  },
  "project_config": {
    "name": "My Test Project",
    "framework": "python_selenium",
    "test_types": ["e2e", "api"]
  }
}
```

## Usage

### 🚀 **New Playwright Integration Examples**

#### **Basic Website Analysis**
```bash
curl -X POST "http://localhost:8000/analyze-website" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "analysis_level": "comprehensive",
    "max_pages": 20,
    "headless": true
  }'
```

#### **Complete Workflow (Analysis + Framework Generation)**
```bash
curl -X POST "http://localhost:8000/analyze-website-and-generate-framework" \
  -H "Content-Type: application/json" \
  -d '{
    "analysis_request": {
      "url": "https://example.com",
      "analysis_level": "comprehensive"
    },
    "framework_type": "python",
    "output_dir": "generated_tests"
  }'
```

#### **Authentication Analysis**
```bash
curl -X POST "http://localhost:8000/analyze-website" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://app.example.com",
    "analysis_level": "comprehensive",
    "auth_credentials": {
      "type": "form_login",
      "username": "user@example.com",
      "password": "password123"
    }
  }'
```

### 🔧 **Traditional Usage**

```bash
# Start local services
python scripts/system/start_local.py

# Main API call
curl -X POST "http://localhost:8000/comprehensive-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "parser_data": {...},
    "user_documentation": {...},
    "test_data": {...}
  }'
```

## Configuration

Edit `test_config.yaml` to configure:
- AI analysis settings
- Service endpoints
- Analysis parameters
- Security middleware settings

## Service Architecture

### Central Orchestrator Role
NEO-Core serves as the **main entry point** and **central orchestrator** for the entire NEO Framework:

```
┌─────────────────────────────────────────────────────────────────┐
│                        NEO-Core                                │
│                    (Central Orchestrator)                      │
│                         Port 8000                              │
│                    ←─── ENTRY POINT ────                       │
└─────────────────────────────────────────────────────────────────┘
                                │
                ┌───────────────┼───────────────┐
                │               │               │
                ▼               ▼               ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│   NEO-Parser    │  │ NEO-Generator   │  │   Test Exec     │
│    Port 8001    │  │    Port 8002    │  │   Port 4444     │
│   (Analysis)    │  │  (Generation)   │  │  (Execution)    │
└─────────────────┘  └─────────────────┘  └─────────────────┘
```

### Workflow Coordination
1. **Receives** input data from users
2. **Coordinates** with NEO-Parser for website analysis
3. **Performs** AI analysis and creates test strategy
4. **Sends** results to NEO-Generator for framework creation
5. **Manages** test execution and result collection

## 🚀 Migration from neo-parser

### **What's New in v2.0.0**
- **Unified Architecture**: All web analysis functionality integrated into neo-core
- **Playwright Integration**: Modern browser automation replaces Selenium/BeautifulSoup
- **Enhanced Capabilities**: 3-5x faster analysis with real browser rendering
- **New API Endpoints**: Simplified workflow with comprehensive analysis

### **Migration Guide**
See [PLAYWRIGHT_MIGRATION_GUIDE.md](PLAYWRIGHT_MIGRATION_GUIDE.md) for complete migration instructions.

### **Quick Migration**
```bash
# Old: neo-parser service
POST http://localhost:8001/parse-web-application

# New: neo-core integrated
POST http://localhost:8000/analyze-website
```

## Documentation

For detailed documentation, see:
- [CHANGELOG.md](CHANGELOG.md) - Complete version history and changes
- [PLAYWRIGHT_MIGRATION_GUIDE.md](PLAYWRIGHT_MIGRATION_GUIDE.md) - Migration guide from neo-parser
- [example_usage.py](example_usage.py) - Comprehensive usage examples
- [API Documentation](API_DOCUMENTATION.md) - Complete API reference
- [Input Data Formats Analysis](../../docs/reports/analysis/INPUT_DATA_FORMATS_SUPPORTED.md)
- [Entry Point Analysis](../../docs/reports/analysis/ENTRY_POINT_ANALYSIS.md)
