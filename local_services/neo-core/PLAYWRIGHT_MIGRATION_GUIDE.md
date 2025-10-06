# Playwright Integration Migration Guide

## Overview

This guide documents the migration from neo-parser to integrated Playwright functionality within neo-core. The new system provides comprehensive web application analysis and test generation capabilities using modern browser automation.

## What's New

### 🚀 **Unified Architecture**
- **Single Service**: All web analysis functionality now integrated into neo-core
- **Modern Browser Automation**: Uses Playwright instead of Selenium/BeautifulSoup
- **Real Browser Testing**: Actual browser rendering and JavaScript execution
- **MCP Integration**: Works seamlessly with Playwright MCP server

### 🔍 **Enhanced Analysis Capabilities**

#### **1. Comprehensive Website Analysis**
```python
# New unified endpoint
POST /analyze-website
{
    "url": "https://example.com",
    "analysis_level": "comprehensive",  # basic, medium, comprehensive
    "auth_credentials": {
        "type": "form_login",
        "username": "user@example.com",
        "password": "password123"
    },
    "max_pages": 50,
    "headless": true
}
```

#### **2. Automatic Selector Discovery**
- **Smart Selector Generation**: Automatically finds the best selectors for elements
- **Multiple Strategies**: CSS, XPath, data attributes, text-based selectors
- **Confidence Scoring**: Ranks selectors by reliability
- **Framework Integration**: Generates locator factory code

#### **3. Authentication Handling**
- **Multiple Auth Methods**: Form login, OAuth, Basic Auth, API keys
- **Session Management**: Saves and restores authentication sessions
- **Stealth Mode**: Avoids detection by anti-bot systems

#### **4. API Interception**
- **Request/Response Monitoring**: Captures all API calls
- **Performance Metrics**: Tracks response times and success rates
- **Security Analysis**: Identifies insecure endpoints
- **Test Generation**: Creates API test scenarios

#### **5. Comprehensive Data Collection**
- **Performance Metrics**: Page load times, resource loading, memory usage
- **Security Analysis**: HTTPS, mixed content, input validation
- **Accessibility Testing**: Alt text, form labels, keyboard navigation
- **Business Logic**: Forms, buttons, navigation, user flows

## Migration Steps

### **Step 1: Update Dependencies**

```bash
cd local_services/neo-core
pip install -r requirements.txt
playwright install
```

### **Step 2: New API Endpoints**

#### **Website Analysis**
```python
# Old: neo-parser service
POST http://localhost:8001/parse-web-application

# New: neo-core integrated
POST http://localhost:8000/analyze-website
```

#### **Complete Workflow**
```python
# New: One-call solution
POST http://localhost:8000/analyze-website-and-generate-framework
{
    "analysis_request": {
        "url": "https://example.com",
        "analysis_level": "comprehensive"
    },
    "framework_type": "python",
    "output_dir": "white_rabbit"
}
```

### **Step 3: Updated Data Structure**

The new system provides much richer data:

```json
{
    "status": "success",
    "analysis_data": {
        "pages_analyzed": 15,
        "comprehensive_data": {
            "forms": [...],
            "navigation": [...],
            "interactive_elements": {...},
            "selectors": {...},
            "performance": {...},
            "security": {...},
            "accessibility": {...}
        },
        "test_scenarios": [...],
        "api_endpoints": [...],
        "business_logic_insights": {...}
    },
    "test_framework_data": {
        "site_structure": {...},
        "unique_locators": {...},
        "validation_rules": [...],
        "performance_baselines": {...}
    }
}
```

## Key Features Comparison

| Feature | neo-parser | neo-core + Playwright |
|---------|------------|----------------------|
| **Browser Support** | Selenium + BeautifulSoup | Playwright (Chrome, Firefox, Safari) |
| **JavaScript Execution** | Limited | Full support |
| **Authentication** | Basic form handling | Multiple methods + session management |
| **API Interception** | None | Full request/response monitoring |
| **Selector Discovery** | Manual | Automatic with confidence scoring |
| **Performance Analysis** | Basic | Comprehensive metrics |
| **Security Analysis** | Basic | Advanced vulnerability detection |
| **Accessibility Testing** | None | Full WCAG compliance checking |
| **Test Generation** | Basic scenarios | Comprehensive test suites |

## Usage Examples

### **Basic Website Analysis**

```python
import requests

# Analyze a website
response = requests.post("http://localhost:8000/analyze-website", json={
    "url": "https://example.com",
    "analysis_level": "comprehensive"
})

analysis_data = response.json()
print(f"Pages analyzed: {analysis_data['analysis_data']['pages_analyzed']}")
print(f"Test scenarios: {len(analysis_data['analysis_data']['test_scenarios'])}")
```

### **Authentication Analysis**

```python
# Analyze with authentication
response = requests.post("http://localhost:8000/analyze-website", json={
    "url": "https://app.example.com",
    "analysis_level": "comprehensive",
    "auth_credentials": {
        "type": "form_login",
        "username": "test@example.com",
        "password": "password123",
        "username_field": "email",
        "password_field": "password",
        "submit_button": "button[type='submit']"
    }
})
```

### **Complete Workflow**

```python
# Analyze and generate framework in one call
response = requests.post("http://localhost:8000/analyze-website-and-generate-framework", json={
    "analysis_request": {
        "url": "https://example.com",
        "analysis_level": "comprehensive"
    },
    "framework_type": "python",
    "output_dir": "generated_tests"
})

result = response.json()
print(f"Framework generated: {result['framework_generation']['status']}")
```

## Configuration

### **Environment Variables**

```bash
# Optional: Playwright configuration
PLAYWRIGHT_HEADLESS=true
PLAYWRIGHT_TIMEOUT=30000
PLAYWRIGHT_BROWSER=chromium  # chromium, firefox, webkit
```

### **Analysis Levels**

- **basic**: Essential elements only (forms, buttons, links)
- **medium**: + Performance metrics, security analysis
- **comprehensive**: + Accessibility testing, API interception, business logic analysis

## Benefits of Migration

### **1. Performance**
- **Faster Analysis**: Playwright is significantly faster than Selenium
- **Better Resource Management**: More efficient memory usage
- **Parallel Processing**: Can analyze multiple pages simultaneously

### **2. Reliability**
- **Real Browser Testing**: Actual browser rendering, not just HTML parsing
- **JavaScript Support**: Full support for modern web applications
- **Better Error Handling**: More robust error detection and recovery

### **3. Capabilities**
- **Modern Web Apps**: Full support for SPAs, PWAs, and complex applications
- **API Monitoring**: Real-time API request/response analysis
- **Security Testing**: Advanced vulnerability detection
- **Accessibility**: WCAG compliance checking

### **4. Integration**
- **Unified Service**: Single service for all web analysis needs
- **MCP Support**: Works with Playwright MCP server
- **Framework Generation**: Direct integration with test framework generation

## Troubleshooting

### **Common Issues**

1. **Playwright Installation**
   ```bash
   playwright install
   playwright install-deps
   ```

2. **Browser Detection**
   - Ensure Playwright browsers are installed
   - Check headless mode configuration
   - Verify browser permissions

3. **Authentication Issues**
   - Check credential format
   - Verify field selectors
   - Test with manual browser first

4. **Performance Issues**
   - Reduce max_pages parameter
   - Use basic analysis level
   - Enable headless mode

### **Debug Mode**

```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Run with visible browser
response = requests.post("http://localhost:8000/analyze-website", json={
    "url": "https://example.com",
    "headless": False  # Show browser window
})
```

## Next Steps

1. **Test the new system** with your existing websites
2. **Update your client code** to use new endpoints
3. **Migrate existing data** from neo-parser format
4. **Configure authentication** for protected sites
5. **Set up monitoring** for the new analysis capabilities

## Support

For issues or questions:
- Check the logs in `local_services/neo-core/logs/`
- Use the `/web-analyzer/status` endpoint for system status
- Review the generated test scenarios for analysis quality
