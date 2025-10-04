# NEO Core Service

Central AI service for analysis and decision-making in the testing automation pipeline.

## Overview

NEO Core is the **central orchestrator** and **main entry point** to the NEO Framework architecture that:
- Analyzes project input data
- Makes testing strategy decisions
- Coordinates other services
- Provides AI-powered insights
- Manages configuration and orchestration

## Architecture

- **FastAPI** - Web framework
- **AI Analysis** - Enhanced AI analyzer capabilities
- **Pydantic** - Data validation
- **YAML** - Configuration management
- **Security Middleware** - Rate limiting and security

## Features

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

1. **`POST /comprehensive-analysis`** - Complete site analysis
2. **`POST /analyze-project`** - Project analysis
3. **`POST /analyze-web-app`** - Web application analysis
4. **`POST /generate-test-strategy`** - Test strategy generation
5. **`POST /recommend-frameworks`** - Framework recommendations
6. **`POST /analyze-security`** - Security analysis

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

## Documentation

For detailed documentation, see:
- [API Documentation](API_DOCUMENTATION.md) - Complete API reference
- [Input Data Formats Analysis](../../docs/reports/analysis/INPUT_DATA_FORMATS_SUPPORTED.md)
- [Entry Point Analysis](../../docs/reports/analysis/ENTRY_POINT_ANALYSIS.md)