# Changelog

All notable changes to NEO Core Service will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-01-06

### 🚀 Major Release: Playwright Integration

This major release introduces comprehensive Playwright integration, replacing the external neo-parser dependency with a unified, modern web analysis solution.

### ✨ Added

#### **New Core Components**
- **WebAnalyzer** (`web_analyzer.py`) - Main class for comprehensive website analysis
- **PlaywrightUtils** (`playwright_utils.py`) - Playwright browser management utilities
- **SelectorDiscovery** (`selector_discovery.py`) - Intelligent selector discovery and mapping
- **AuthHandler** (`auth_handler.py`) - Multi-method authentication handling
- **APIInterceptor** (`api_interceptor.py`) - Real-time API request/response monitoring
- **DataCollector** (`data_collector.py`) - Comprehensive data collection system
- **TestGenerator** (`test_generator.py`) - Advanced test scenario generation

#### **New API Endpoints**
- `POST /analyze-website` - Comprehensive website analysis with Playwright
- `POST /analyze-website-and-generate-framework` - Complete analysis and framework generation workflow
- `GET /web-analyzer/status` - WebAnalyzer status and capabilities
- `POST /web-analyzer/export-data` - Export analysis data in multiple formats

#### **Enhanced Data Models**
- `WebAnalysisRequest` - Rich analysis request with authentication support
- `WebAnalysisResponse` - Comprehensive response with test framework data
- Enhanced error handling and validation across all endpoints

#### **Authentication Support**
- **Form Login** - Traditional username/password authentication
- **OAuth** - Google, GitHub, Microsoft OAuth flows
- **Basic Auth** - HTTP Basic Authentication
- **API Key** - API key-based authentication
- **Custom Auth** - Custom authentication scripts
- **Session Management** - Save and restore authentication sessions

#### **Analysis Capabilities**
- **Multi-page Discovery** - Automatic discovery and analysis of all website pages
- **Real Browser Testing** - Full JavaScript execution and modern web app support
- **Performance Analysis** - Page load times, resource metrics, memory usage
- **Security Analysis** - HTTPS enforcement, mixed content detection, input validation
- **Accessibility Testing** - WCAG compliance checking, keyboard navigation
- **API Monitoring** - Real-time request/response interception and analysis

#### **Selector Intelligence**
- **Smart Discovery** - Automatic detection of best selectors for elements
- **Multiple Strategies** - CSS, XPath, data attributes, text-based selectors
- **Confidence Scoring** - Reliability ranking of discovered selectors
- **Framework Integration** - Automatic generation of locator factory code

#### **Test Generation**
- **Comprehensive Scenarios** - UI, API, performance, security, accessibility tests
- **Framework Support** - Playwright, Selenium, pytest code generation
- **Priority-based Organization** - High, medium, low priority test categorization
- **Export Capabilities** - JSON, YAML data export formats

### 🔄 Changed

#### **Architecture Changes**
- **Unified Service** - All web analysis functionality integrated into neo-core
- **Modern Browser Automation** - Playwright replaces Selenium/BeautifulSoup
- **MCP Integration** - Seamless integration with Playwright MCP server
- **Real Browser Rendering** - Actual browser rendering instead of HTML parsing

#### **Performance Improvements**
- **3-5x Faster Analysis** - Playwright significantly outperforms Selenium
- **Better Memory Usage** - More efficient resource management
- **Parallel Processing** - Simultaneous analysis of multiple pages
- **Higher Accuracy** - Real browser rendering vs HTML parsing

#### **Enhanced Reliability**
- **Better Error Handling** - More robust error detection and recovery
- **Stealth Mode** - Anti-detection capabilities for bot protection
- **Modern Web App Support** - Full SPA/PWA support with JavaScript execution

### 📚 Documentation

#### **New Documentation**
- `PLAYWRIGHT_MIGRATION_GUIDE.md` - Complete migration guide from neo-parser
- `example_usage.py` - Comprehensive usage examples
- `MIGRATION_PLAN_COMPLETE.md` - Migration completion documentation

#### **Updated Documentation**
- Enhanced API documentation with new endpoints
- Updated requirements.txt with Playwright dependencies
- Comprehensive troubleshooting guides

### 🛠️ Technical Details

#### **Dependencies Added**
- `playwright>=1.40.0` - Modern browser automation
- `beautifulsoup4==4.12.2` - HTML parsing support
- `lxml==4.9.3` - XML/HTML processing
- `cryptography>=41.0.0` - Security utilities

#### **Configuration Options**
- `PLAYWRIGHT_HEADLESS` - Browser headless mode configuration
- `PLAYWRIGHT_TIMEOUT` - Analysis timeout settings
- `PLAYWRIGHT_BROWSER` - Browser selection (chromium, firefox, webkit)

### 🔧 Migration Guide

#### **From neo-parser to neo-core**
1. Update API endpoints from neo-parser to neo-core
2. Install new dependencies: `pip install -r requirements.txt`
3. Install Playwright browsers: `playwright install`
4. Update client code to use new data structures
5. Configure authentication for protected sites

#### **API Changes**
```python
# Old: neo-parser
POST http://localhost:8001/parse-web-application

# New: neo-core
POST http://localhost:8000/analyze-website
```

### 🎯 Use Cases

#### **Web Application Testing**
- Complete website analysis and test generation
- Authentication flow testing
- API endpoint discovery and testing
- Performance and security analysis

#### **Test Framework Generation**
- Automatic test framework creation
- Locator factory generation
- Test scenario organization
- Multi-framework support (Playwright, Selenium, pytest)

#### **Quality Assurance**
- Accessibility compliance checking
- Security vulnerability detection
- Performance baseline establishment
- Business logic validation

### 🚨 Breaking Changes

- **neo-parser dependency removed** - All functionality now integrated
- **API endpoint changes** - New endpoint structure and data models
- **Data format changes** - Enhanced data structures with additional fields
- **Authentication changes** - New authentication model and methods

### 🔮 Future Roadmap

- AI-powered analysis enhancements
- Visual regression testing capabilities
- Load testing integration
- Mobile device testing support
- Enhanced CI/CD integration

---

## [1.0.0] - 2024-12-01

### Initial Release
- Basic AI-powered test generation
- Framework generation capabilities
- Security middleware
- Basic web application analysis

---

## Version History

- **v2.0.0** - Major release with Playwright integration
- **v1.0.0** - Initial release with basic functionality

## Support

For questions or issues related to this release:
- Check the migration guide: `PLAYWRIGHT_MIGRATION_GUIDE.md`
- Review usage examples: `example_usage.py`
- Consult the API documentation in the code
- Check logs in `logs/` directory
