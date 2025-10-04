# NEO Core Service - API Documentation

## Overview

NEO Core Service is the **central orchestrator** and **main entry point** to the NEO Framework architecture. It provides comprehensive AI-powered analysis and coordinates all other services in the framework.

## Service Information

- **Port**: 8000
- **Type**: Local Service (FastAPI)
- **Role**: Central Orchestrator & AI Analysis Engine
- **Entry Point**: `POST /comprehensive-analysis`

## API Endpoints

### 1. Comprehensive Analysis (Main Endpoint)

**Endpoint**: `POST /comprehensive-analysis`

**Description**: Complete site analysis using enhanced AI analyzer. This is the main entry point for the NEO Framework workflow.

**Request Body**:
```json
{
  "parser_data": {
    "core_service_data": {
      "crawl_results": {...},
      "parse_results": {...},
      "performance_metrics": {...}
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
  }
}
```

**Response**:
```json
{
  "status": "success",
  "analysis_type": "comprehensive",
  "analysis_result": {
    "site_structure": {...},
    "unique_locators": {...},
    "test_scenarios": {...},
    "test_strategy": {...}
  },
  "generator_ready_data": {
    "site_structure": {...},
    "unique_locators": {...},
    "test_scenarios": {...},
    "test_strategy": {...}
  }
}
```

### 2. Project Analysis

**Endpoint**: `POST /analyze-project`

**Description**: Analyze project and generate test plan using AI.

**Request Body**:
```json
{
  "url": "https://example.com",
  "name": "My Project",
  "credentials": {
    "username": "test@example.com",
    "password": "testpassword123"
  },
  "documentation": {
    "analytical": "/path/to/analysis.pdf",
    "technical": "/path/to/technical.pdf"
  },
  "settings": {
    "framework_type": "python_selenium",
    "test_types": ["e2e", "api"]
  }
}
```

### 3. Web Application Analysis

**Endpoint**: `POST /analyze-web-app`

**Description**: Analyze web application using specialized AI prompts.

**Request Body**:
```json
{
  "parsed_data": {
    "elements": [...],
    "forms": [...],
    "navigation": [...]
  },
  "business_context": {
    "domain": "e-commerce",
    "critical_flows": ["login", "checkout"]
  }
}
```

### 4. Test Strategy Generation

**Endpoint**: `POST /generate-test-strategy`

**Description**: Generate comprehensive test strategy based on project requirements.

**Request Body**:
```json
{
  "technology_stack": "react + node.js",
  "application_type": "Web Application",
  "team_size": "Medium (5-10)",
  "timeline": "3-6 months",
  "budget_constraints": "Medium",
  "parsed_data": {...},
  "requirements": {...}
}
```

### 5. Framework Recommendation

**Endpoint**: `POST /recommend-frameworks`

**Description**: Recommend optimal testing frameworks based on project context.

**Request Body**:
```json
{
  "technology_stack": {
    "frontend": ["react", "vue"],
    "backend": ["node.js", "python"],
    "database": ["postgresql", "mongodb"]
  },
  "team_skills": {
    "programming": ["python", "javascript"],
    "testing": ["selenium", "playwright"],
    "experience": "intermediate"
  },
  "requirements": {
    "test_types": ["e2e", "api", "unit"],
    "parallel_execution": true,
    "ci_cd": "github_actions"
  },
  "constraints": {
    "budget": "medium",
    "timeline": "3-6 months"
  },
  "application_type": "Web Application"
}
```

### 6. Security Analysis

**Endpoint**: `POST /analyze-security`

**Description**: Analyze security aspects of the application.

**Request Body**:
```json
{
  "security_model": {
    "authentication": {...},
    "authorization": {...},
    "data_protection": {...}
  },
  "authentication": {
    "methods": ["oauth", "jwt", "session"],
    "strength": "high"
  },
  "data_handling": {
    "encryption": true,
    "pii_protection": true,
    "gdpr_compliance": true
  }
}
```

### 7. Parser Data Analysis

**Endpoint**: `POST /analyze-from-parser`

**Description**: Analyze project using data from the unified crawler-parser system.

**Request Body**:
```json
{
  "crawl_results": {
    "pages_analyzed": 25,
    "elements_found": 150,
    "performance_metrics": {...}
  },
  "parse_results": {
    "interactive_elements": [...],
    "form_fields": [...],
    "api_endpoints": [...]
  }
}
```

## Input Data Formats Supported

### Documentation Formats
- **PDF** (`.pdf`) - up to 50 MB
- **Word** (`.docx`, `.doc`) - up to 25 MB
- **Excel** (`.xlsx`, `.xls`) - up to 25 MB
- **CSV** (`.csv`) - up to 10 MB
- **Text** (`.txt`) - up to 5 MB
- **Markdown** (`.md`) - up to 5 MB

### Test Data Formats
- **JSON** (`.json`) - up to 10 MB
- **CSV** (`.csv`) - up to 10 MB
- **Excel** (`.xlsx`, `.xls`) - up to 25 MB
- **YAML** (`.yaml`, `.yml`) - up to 10 MB
- **XML** (`.xml`) - up to 10 MB
- **Properties** (`.properties`) - up to 5 MB

### Configuration Formats
- **YAML** (`.yaml`, `.yml`) - up to 10 MB
- **JSON** (`.json`) - up to 10 MB
- **INI** (`.ini`) - up to 5 MB
- **ENV** (`.env`) - up to 5 MB

## Error Handling

### Common Error Responses

#### 400 Bad Request
```json
{
  "detail": "Invalid request data",
  "errors": ["field1 is required", "field2 must be valid URL"]
}
```

#### 429 Rate Limit Exceeded
```json
{
  "detail": "Rate limit exceeded",
  "retry_after": 60
}
```

#### 500 Internal Server Error
```json
{
  "detail": "Analysis failed: [error message]"
}
```

#### 503 Service Unavailable
```json
{
  "detail": "Enhanced AI Analyzer not available. Please use /analyze-from-parser endpoint."
}
```

## Security Features

### Rate Limiting
- **Default**: 100 requests per minute per IP
- **Headers**: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`

### Security Headers
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Strict-Transport-Security: max-age=31536000`

### Input Validation
- **URL Validation**: Must be valid HTTP/HTTPS URL
- **File Path Validation**: Must exist and be readable
- **Size Limits**: Enforced per file type
- **Content Type Validation**: Based on file extension

## Usage Examples

### Basic Usage
```bash
curl -X POST "http://localhost:8000/comprehensive-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "parser_data": {
      "core_service_data": {
        "crawl_results": {...},
        "parse_results": {...}
      }
    }
  }'
```

### With Documentation
```bash
curl -X POST "http://localhost:8000/comprehensive-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "parser_data": {...},
    "user_documentation": {
      "analytical_docs": "/path/to/analysis.pdf",
      "technical_docs": "/path/to/technical.xlsx"
    },
    "test_data": {
      "users": "/path/to/users.json"
    }
  }'
```

### Framework Recommendation
```bash
curl -X POST "http://localhost:8000/recommend-frameworks" \
  -H "Content-Type: application/json" \
  -d '{
    "technology_stack": {
      "frontend": ["react"],
      "backend": ["node.js"]
    },
    "team_skills": {
      "programming": ["javascript"],
      "testing": ["selenium"]
    },
    "requirements": {
      "test_types": ["e2e", "api"]
    }
  }'
```

## Health Check

**Endpoint**: `GET /health`

**Response**:
```json
{
  "message": "NEO Core Service",
  "version": "0.1.0",
  "status": "running",
  "ai_available": true,
  "enhanced_ai_available": true
}
```

## Service Dependencies

### Required Services
- **NEO-Parser** (Port 8001) - For website analysis data
- **NEO-Generator** (Port 8002) - For framework generation

### Optional Services
- **Redis** (Port 6379) - For caching
- **Allure** (Port 5050) - For test reporting
- **Selenium Hub** (Port 4444) - For test execution

## Configuration

### Environment Variables
- `LOG_LEVEL` - Logging level (default: INFO)
- `DEBUG` - Debug mode (default: false)
- `RATE_LIMIT_PER_MINUTE` - Rate limit (default: 100)
- `MAX_FILE_SIZE_MB` - Maximum file size (default: 50)

### Configuration File
Edit `test_config.yaml` to configure:
- AI analysis settings
- Service endpoints
- Analysis parameters
- Security middleware settings
