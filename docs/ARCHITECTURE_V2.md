# NEO Framework Architecture v2.1

## Overview

NEO Framework v2.1 introduces a **unified architecture** where the Core service directly generates enterprise test frameworks, eliminating the need for a separate Generator service. This architecture provides universal website support, intelligent test generation, and enterprise-grade framework templates.

## Architecture Changes

### Before (v1.0)
```
Parser → Core → Generator → Framework
```

### After (v2.0)
```
Parser → Core → Framework (direct generation)
```

## Key Components

### 1. Core Service (`local_services/neo-core/`)

The Core service now handles:
- **AI Analysis** - Website analysis and test planning
- **Framework Generation** - Direct generation of enterprise frameworks
- **Template Management** - Built-in enterprise framework templates

#### New Features:
- `FrameworkGenerator` class for universal framework generation
- Enterprise framework templates (Python/JavaScript)
- `/generate-framework` endpoint
- Universal website support

### 2. Framework Templates (`local_services/neo-core/templates/`)

Enterprise framework templates are now embedded in Core:
- `python_framework/` - Complete Python/Selenium enterprise framework
- `javascript_framework/` - Complete JavaScript/Playwright enterprise framework

### 3. Generated Framework Structure

**Output Location**: `white_rabbit/` (project root directory)

```
white_rabbit/
├── src/
│   ├── pages/
│   │   ├── {website}_page.py      # Page Objects with real locators
│   │   └── base_page.py           # Enterprise base page
│   ├── locators/
│   │   └── locator_factory.py     # Smart locator management
│   ├── utils/
│   │   ├── screenshot_manager.py  # Screenshot automation
│   │   ├── wait_conditions.py     # Advanced waits
│   │   └── driver_factory.py      # Driver management
│   └── config/
│       ├── settings.py            # Framework configuration
│       └── environments.py        # Environment management
├── tests/
│   ├── smoke/                     # Smoke tests
│   ├── e2e/                       # End-to-end tests
│   ├── visual/                    # Visual regression tests
│   ├── integration/               # API integration tests
│   ├── performance/               # Performance tests
│   └── security/                  # Security tests
├── reports/                       # Test reports directory
├── docker/                        # Docker configuration
├── scripts/                       # Utility scripts
├── pytest.ini                    # Pytest configuration
├── requirements.txt               # Python dependencies
└── README.md                      # Framework documentation
```

## Framework Generation Process

### 1. Website Analysis
- **Parser** extracts real website elements (forms, buttons, inputs)
- **Core** analyzes structure and generates test scenarios
- **AI** creates intelligent test plans

### 2. Framework Generation
- **Template Selection** - Choose Python or JavaScript framework
- **Page Object Creation** - Generate Page Objects with real locators
- **Test Generation** - Create tests based on actual website functionality
- **Configuration** - Set up pytest, Allure, and other tools

### 3. Generated Features

#### Page Objects
```python
class NkiyashkoRuPage(BasePage):
    """Page Object Model for nkiyashko.ru website"""
    
    def __init__(self, driver):
        super().__init__(driver)
        self.telegram_id_field = self.locator_factory.create_locator(
            strategy="name", value="telegram_id"
        )
        self.comment_field = self.locator_factory.create_locator(
            strategy="name", value="comment"
        )
        self.summa_field = self.locator_factory.create_locator(
            strategy="name", value="summa"
        )
```

#### Test Structure
```python
@pytest.mark.smoke
@pytest.mark.e2e
@allure.feature("Smoke Tests")
class TestNkiyashkoRuSmoke:
    """Smoke tests for nkiyashko.ru"""
    
    @allure.severity(allure.severity_level.CRITICAL)
    def test_page_loads_successfully(self):
        """Test that the main page loads without errors"""
        with allure.step("Navigate to page"):
            self.page.navigate_to_page()
```

## API Endpoints

### Core Service Endpoints

#### `/generate-framework` (POST)
Generates enterprise test framework based on parsing data.

**Request:**
```json
{
    "parsing_data": {
        "forms": [...],
        "buttons": [...],
        "inputs": [...],
        "page_info": {...}
    },
    "test_plan": {
        "test_scenarios": [...],
        "business_rules": [...]
    },
    "framework_type": "python",
    "output_dir": "white_rabbit"
}
```

**Response:**
```json
{
    "status": "success",
    "website": "nkiyashko.ru",
    "framework_type": "python",
    "output_directory": "white_rabbit",
    "generated_files": [...],
    "total_files": 25,
    "features": [
        "Page Object Model",
        "Allure Reporting",
        "Screenshot Management",
        "Smart Locators",
        "Wait Conditions",
        "Test Data Management",
        "Visual Testing",
        "Performance Monitoring",
        "Security Testing"
    ]
}
```

## Framework Features

### Enterprise-Grade Features
- **Page Object Model** with real website locators
- **Pytest Integration** with markers (@smoke, @e2e, @forms, @visual)
- **Allure Reporting** with step descriptions and screenshots
- **Smart Locators** via LocatorFactory
- **Advanced Waits** and error handling
- **Screenshot Management** for debugging
- **Test Data Management** with smart data generation
- **Visual Testing** with regression capabilities
- **Performance Monitoring** and metrics
- **Security Testing** with vulnerability scanning

### Test Categories
- **Smoke Tests** - Basic functionality verification
- **E2E Tests** - Complete user journeys
- **Visual Tests** - UI regression testing
- **Integration Tests** - API and database testing
- **Performance Tests** - Load and stress testing
- **Security Tests** - Vulnerability and penetration testing

## Configuration

### Pytest Configuration
```ini
[tool:pytest]
testpaths = src/tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    --strict-markers
    --strict-config
    --verbose
    --tb=short
    --alluredir=reports/allure
    --html=reports/html/report.html
    --self-contained-html
markers =
    smoke: marks tests as smoke tests
    e2e: marks tests as end-to-end tests
    forms: marks tests as form tests
    visual: marks tests as visual tests
    regression: marks tests as regression tests
    slow: marks tests as slow running
```

### Allure Integration
- Automatic step descriptions
- Screenshot attachments
- Test categorization
- Detailed reporting

## Migration Guide

### From v1.0 to v2.0

1. **Remove Generator Service**
   - Generator service is no longer needed
   - Update workflow scripts to use Core's `/generate-framework` endpoint

2. **Update Workflow**
   - Change from `POST /generate-enterprise-framework` (Generator)
   - To `POST /generate-framework` (Core)

3. **New Request Format**
   - Use `parsing_data` and `test_plan` instead of `project_data`
   - Specify `framework_type` and `output_dir`

### Breaking Changes
- Generator service endpoints are deprecated
- Request format changed for framework generation
- Template location moved to Core service

## Benefits

### Performance
- **Faster Generation** - Single service instead of two
- **Reduced Latency** - Direct generation without inter-service calls
- **Better Resource Usage** - Consolidated processing

### Maintainability
- **Simplified Architecture** - Fewer moving parts
- **Centralized Logic** - All generation logic in one place
- **Easier Debugging** - Single service to monitor

### Scalability
- **Containerization Ready** - Templates embedded in Core
- **Universal Support** - Works with any website
- **Enterprise Templates** - Professional-grade frameworks

### Quality
- **Real Data Driven** - Uses actual website elements
- **Intelligent Generation** - AI-powered test scenarios
- **Enterprise Standards** - Professional framework structure

## Future Enhancements

### Planned Features
- **Multi-Language Support** - More framework types
- **Custom Templates** - User-defined templates
- **Cloud Integration** - Cloud-based generation
- **Advanced AI** - Enhanced test scenario generation
- **Real-Time Updates** - Live framework updates

### Roadmap
- **v2.1** - JavaScript framework improvements
- **v2.2** - Custom template support
- **v2.3** - Cloud deployment options
- **v3.0** - Advanced AI integration

## Support

### Documentation
- [API Reference](API_REFERENCE.md)
- [Workflow Guide](WORKFLOW_GUIDE.md)
- [User Guide](USER_GUIDE.md)

### Examples
- See `white_rabbit/` directory for generated framework example
- Check `scripts/testing/test_neo_workflow.py` for usage examples

---

**Version:** 2.0  
**Last Updated:** December 2024  
**Status:** Production Ready
