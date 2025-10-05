# Framework Migration Guide

## Overview

NEO-Core now supports **automatic analysis and migration** of existing test automation frameworks. This powerful feature allows you to:

- Analyze existing frameworks and extract all data
- Compare existing tests with AI-generated ones
- Migrate to NEO architecture while preserving all functionality
- Enhance existing tests with new AI-generated scenarios

## Supported Framework Types

### Python Frameworks
- **pytest** - Most popular Python testing framework
- **unittest** - Built-in Python testing framework
- **behave** - BDD testing framework
- **robot** - Robot Framework

### JavaScript Frameworks
- **Playwright** - Modern browser automation
- **Cypress** - End-to-end testing framework
- **Jest** - JavaScript testing framework
- **WebDriverIO** - Selenium-based automation

### Java Frameworks
- **TestNG** - Testing framework for Java
- **JUnit** - Unit testing framework
- **Selenium** - Web automation

### C# Frameworks
- **NUnit** - .NET testing framework
- **MSTest** - Microsoft testing framework

## Migration Process

### 1. **Framework Analysis**
```python
# Automatic framework detection and analysis
analyzer = ExistingFrameworkAnalyzer()
analysis = analyzer.analyze_framework("/path/to/existing/framework")
```

**Extracted Data:**
- Test cases and scenarios
- Page objects and locators
- Test data and configurations
- Utilities and helpers
- Reporting configurations
- Dependencies and structure

### 2. **Integration with AI Analysis**
```python
# Integrate existing framework with AI-generated content
analysis_result = enhanced_ai_analyzer.analyze_comprehensive_site_data(
    parser_data=parser_data,
    existing_framework_path="/path/to/existing/framework"
)
```

### 3. **Smart Comparison and Enhancement**
- **Duplicate Detection**: Identifies exact matches between existing and AI tests
- **Enrichment**: Enhances AI tests with existing test data and configurations
- **Conflict Resolution**: Handles naming conflicts intelligently
- **Migration Tracking**: Preserves all original framework information

## API Usage

### Comprehensive Analysis with Framework Migration

```bash
curl -X POST "http://localhost:8000/comprehensive-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "parser_data": {
      "core_service_data": {
        "crawl_results": {...},
        "parse_results": {...}
      }
    },
    "existing_framework_path": "/path/to/existing/framework",
    "user_documentation": {
      "analytical_docs": {...},
      "technical_docs": {...}
    }
  }'
```

### Python Example

```python
import requests

# Prepare analysis request
analysis_request = {
    "parser_data": {
        "core_service_data": {
            "crawl_results": crawl_results,
            "parse_results": parse_results
        }
    },
    "existing_framework_path": "/path/to/legacy/pytest/framework",
    "user_documentation": {
        "analytical_docs": {
            "business_rules": [
                "Users must authenticate before checkout",
                "Payment validation is required"
            ]
        }
    }
}

# Perform comprehensive analysis with migration
response = requests.post(
    "http://localhost:8000/comprehensive-analysis",
    json=analysis_request
)

result = response.json()
```

## Migration Results

### Enhanced Test Scenarios
```json
{
  "test_scenarios": [
    {
      "name": "User Login",
      "description": "User authentication flow",
      "steps": [...],
      "source": "ai_generated",
      "enriched_with_existing_framework": true,
      "original_framework": "pytest",
      "original_file": "/tests/test_login.py"
    },
    {
      "name": "Payment Processing",
      "description": "Existing payment test",
      "steps": [...],
      "source": "existing_framework",
      "framework_migrated": true,
      "original_framework": "pytest"
    }
  ]
}
```

### Integrated Locators
```json
{
  "unique_locators": [
    {
      "name": "login_button",
      "selector": "#login-btn",
      "type": "id",
      "source": "existing_framework",
      "enriched_with_existing": true,
      "original_framework": "pytest"
    }
  ]
}
```

### Migrated Configurations
```json
{
  "validation_rules": {
    "existing_framework_data": [
      {
        "type": "test_configuration",
        "config": {
          "browser": "chrome",
          "timeout": 30,
          "headless": false
        },
        "source": "existing_framework",
        "original_framework": "pytest",
        "original_file": "conftest.py"
      }
    ]
  }
}
```

## Migration Scenarios

### Scenario 1: Exact Duplicate Tests
```python
# Existing framework test
def test_user_login():
    driver.get("https://example.com/login")
    driver.find_element(By.ID, "username").send_keys("user@example.com")
    driver.find_element(By.ID, "password").send_keys("password")
    driver.find_element(By.ID, "login-btn").click()
    assert "Welcome" in driver.page_source

# AI-generated test (identical steps)
# Result: AI test enriched with existing test data and configurations
{
  "name": "test_user_login",
  "enriched_with_existing_framework": true,
  "original_framework": "pytest",
  "migration_timestamp": "2024-01-15T10:30:00"
}
```

### Scenario 2: Naming Conflicts
```python
# Existing framework: "test_checkout"
# AI-generated: "test_checkout"
# Result: AI test renamed to "AI Generated: test_checkout"
# Existing test keeps original name
```

### Scenario 3: New Test Enhancement
```python
# Existing framework has basic tests
# AI generates comprehensive test suite
# Result: All tests preserved, AI tests add new coverage
{
  "total_scenarios": 45,
  "ai_generated_scenarios": 30,
  "existing_framework_scenarios": 15,
  "enriched_scenarios": 8,
  "migrated_scenarios": 15
}
```

## Framework-Specific Analysis

### Pytest Framework
```python
# Detects pytest.ini, conftest.py, test_*.py files
# Extracts:
# - Fixtures and parametrized tests
# - Markers and tags
# - Configuration settings
# - Test data from fixtures
```

### Playwright Framework
```javascript
// Detects playwright.config.js, *.spec.js files
// Extracts:
// - Test functions and steps
// - Page objects and locators
// - Browser configurations
// - Screenshot and video settings
```

### Cypress Framework
```javascript
// Detects cypress.json, cypress/ directory
// Extracts:
// - Test files and commands
// - Custom commands
// - Fixtures and test data
// - Configuration settings
```

## Migration Benefits

### 1. **Zero Data Loss**
- All existing tests preserved
- All configurations migrated
- All test data transferred
- Complete traceability maintained

### 2. **Enhanced Coverage**
- AI generates additional test scenarios
- Existing tests enriched with new validations
- Comprehensive test suite created
- Better edge case coverage

### 3. **Modern Architecture**
- Migrate to NEO's advanced architecture
- Keep existing functionality
- Add new capabilities (AI testing, visual regression, etc.)
- Improved maintainability

### 4. **Intelligent Integration**
- Smart duplicate detection
- Automatic conflict resolution
- Seamless data integration
- Preserved metadata and traceability

## Migration Workflow

### Step 1: Framework Analysis
```bash
# NEO automatically detects framework type
# Extracts all data and structure
# Converts to NEO format
```

### Step 2: Site Analysis
```bash
# Parse target application
# Generate AI test scenarios
# Create unique locators
```

### Step 3: Smart Integration
```bash
# Compare existing vs AI tests
# Resolve conflicts and duplicates
# Enrich with additional data
```

### Step 4: Framework Generation
```bash
# Generate new framework in white_rabbit/
# Migrate all existing functionality
# Add new AI-generated capabilities
```

### Step 5: Validation
```bash
# Verify all tests migrated
# Check configuration compatibility
# Validate test data integrity
```

## Example Migration: Pytest to NEO

### Before Migration
```
legacy_framework/
├── conftest.py
├── pytest.ini
├── tests/
│   ├── test_login.py
│   ├── test_checkout.py
│   └── test_payment.py
├── pages/
│   ├── login_page.py
│   └── checkout_page.py
└── test_data/
    └── users.json
```

### After Migration
```
white_rabbit/
├── src/
│   ├── pages/
│   │   ├── login_page.py (migrated + enhanced)
│   │   └── checkout_page.py (migrated + enhanced)
│   ├── tests/
│   │   ├── e2e/
│   │   │   ├── test_login.py (migrated)
│   │   │   ├── test_checkout.py (migrated)
│   │   │   └── test_payment.py (migrated)
│   │   └── ai_generated/
│   │       └── test_new_scenarios.py (new)
│   ├── utils/
│   │   └── migrated_utilities.py
│   └── config/
│       └── settings.py (migrated + enhanced)
├── test_data/
│   ├── users.json (migrated)
│   └── new_test_data.json (generated)
├── docker/
│   └── docker-compose.yml (enhanced)
└── reports/
    └── allure/ (enhanced reporting)
```

## Best Practices

### 1. **Pre-Migration Preparation**
- Backup existing framework
- Document current test coverage
- Identify critical test scenarios
- Prepare test data mappings

### 2. **Migration Validation**
- Compare test counts before/after
- Verify all locators migrated
- Check configuration compatibility
- Validate test data integrity

### 3. **Post-Migration Optimization**
- Review AI-generated tests
- Optimize test execution order
- Configure new reporting features
- Set up CI/CD integration

### 4. **Team Training**
- Train team on new architecture
- Explain new capabilities
- Document migration changes
- Provide troubleshooting guides

## Troubleshooting

### Common Issues

#### Framework Not Detected
```python
# Check framework structure
# Ensure required files exist
# Verify file naming conventions
```

#### Test Data Not Migrated
```python
# Check file formats supported
# Verify data structure
# Use manual mapping if needed
```

#### Configuration Conflicts
```python
# Review configuration priorities
# Check for naming conflicts
# Use manual override if needed
```

### Support and Documentation

- **Framework Analysis Logs**: Check logs for detailed extraction information
- **Migration Reports**: Review migration statistics and conflicts
- **Validation Results**: Verify all data migrated correctly
- **Troubleshooting Guides**: Step-by-step problem resolution

## Conclusion

Framework migration in NEO-Core provides a seamless way to modernize existing test automation while preserving all functionality and adding powerful new capabilities. The intelligent analysis and integration ensure zero data loss while dramatically improving test coverage and maintainability.
