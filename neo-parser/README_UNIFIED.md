# NEO Unified Crawler-Parser Intelligence System

Advanced web intelligence gathering system that combines reconnaissance and data extraction into a unified platform.

## 🎯 Overview

NEO Unified Crawler-Parser is a comprehensive intelligence system that:
- **Conducts reconnaissance** - Site discovery, structure mapping, technology detection
- **Extracts data** - Comprehensive element analysis, form parsing, API discovery
- **Synthesizes intelligence** - Security assessment, performance analysis, business insights
- **Provides recommendations** - Actionable insights for optimization and security

## 🏗️ Architecture

### **Unified System Components**
```
┌─────────────────────────────────────────────────────────────┐
│                NEO Crawler-Parser                          │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────────┐  ┌─────────────────┐  │
│  │   Crawler   │  │     Parser      │  │   Intelligence  │  │
│  │ (Recon)     │◄─┤  (Data Extract) │◄─┤   (Analysis)    │  │
│  └─────────────┘  └─────────────────┘  └─────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### **Technology Stack**
- **FastAPI** - Modern web framework with async support
- **Selenium + Undetected ChromeDriver** - Stealth browser automation
- **BeautifulSoup** - Advanced HTML parsing and analysis
- **aiohttp** - Asynchronous HTTP client for crawling
- **asyncio** - Concurrent processing and job management

## 🚀 Quick Start

### **Start the Unified System**
```bash
# Start the unified crawler-parser system
python main_unified.py

# Or with Docker
docker build -t neo-crawler-parser .
docker run -p 8001:8001 neo-crawler-parser
```

### **Service will be available at:**
- **API Documentation**: http://localhost:8001/docs
- **Health Check**: http://localhost:8001/health
- **Service Stats**: http://localhost:8001/stats

## 🔍 Analysis Types

### **1. Comprehensive Analysis**
Complete intelligence gathering with full reconnaissance and data extraction:
```bash
curl -X POST "http://localhost:8001/crawl-and-parse" \
  -H "Content-Type: application/json" \
  -d '{
    "target_url": "https://example.com",
    "analysis_type": "full_intelligence",
    "max_pages": 50,
    "parse_level": "comprehensive",
    "stealth_mode": true,
    "save_screenshots": true
  }'
```

### **2. Quick Analysis**
Fast analysis for immediate insights:
```bash
curl -X POST "http://localhost:8001/quick-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "target_url": "https://example.com",
    "max_pages": 10,
    "stealth_mode": true
  }'
```

### **3. Security Analysis**
Security-focused assessment:
```bash
curl -X POST "http://localhost:8001/security-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "target_url": "https://example.com",
    "check_forms": true,
    "check_headers": true,
    "check_apis": true
  }'
```

### **4. Performance Analysis**
Performance and optimization analysis:
```bash
curl -X POST "http://localhost:8001/performance-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "target_url": "https://example.com",
    "check_accessibility": true,
    "check_load_times": true,
    "check_resources": true
  }'
```

## 📊 Job Management

### **Check Job Status**
```bash
curl "http://localhost:8001/status/{job_id}"
```

### **Get Intelligence Report**
```bash
curl "http://localhost:8001/report/{job_id}"
```

### **Health Check**
```bash
curl "http://localhost:8001/health"
```

## 🎯 Crawler Capabilities

### **Reconnaissance Features**
- **Site Discovery**: Comprehensive URL crawling and mapping
- **Structure Analysis**: Page hierarchy and navigation patterns
- **Technology Detection**: Framework, CMS, and library identification
- **Security Reconnaissance**: Authentication and security mechanisms

### **Stealth Features**
- **Anti-Detection**: Undetected ChromeDriver with advanced evasion
- **Rate Limiting**: Intelligent delays and request throttling
- **Proxy Support**: Multiple proxy rotation capabilities
- **Behavior Simulation**: Human-like browsing patterns

## 📊 Parser Capabilities

### **Element Extraction**
- **Form Analysis**: Input fields, validation rules, submission handlers
- **Navigation Elements**: Menus, links, and navigation patterns
- **Interactive Elements**: Buttons, clickable elements, event handlers
- **Data Elements**: Tables, data containers, and structured content

### **Advanced Analysis**
- **API Discovery**: REST endpoints, GraphQL, AJAX calls
- **Security Analysis**: CSRF protection, authentication mechanisms
- **Performance Metrics**: Load times, accessibility scores
- **Content Analysis**: Text structure, media assets, resources

## 🧠 Intelligence Synthesis

### **Security Assessment**
- **Vulnerability Detection**: Security gaps and potential issues
- **Authentication Analysis**: Login mechanisms and session management
- **CSRF Protection**: Token validation and form security
- **Security Headers**: Missing or misconfigured security headers

### **Performance Analysis**
- **Load Time Analysis**: Page performance metrics
- **Accessibility Assessment**: WCAG compliance and usability
- **Resource Optimization**: Asset loading and optimization opportunities
- **User Experience**: Navigation patterns and interaction flows

### **Business Intelligence**
- **Form Analysis**: Data collection and business process insights
- **API Mapping**: Service integration and data flow analysis
- **User Journeys**: Navigation patterns and user workflows
- **Content Strategy**: Content structure and optimization opportunities

## 📈 Output Formats

### **Intelligence Reports**
```json
{
  "job_id": "uuid",
  "target_url": "https://example.com",
  "analysis_type": "full_intelligence",
  "status": "completed",
  "site_intelligence": {
    "total_pages": 25,
    "technology_stack": {...},
    "navigation_patterns": [...]
  },
  "security_assessment": {
    "security_score": 85,
    "security_issues": [...],
    "recommendations": [...]
  },
  "performance_analysis": {
    "average_load_time": 2.1,
    "accessibility_score": 0.92,
    "optimization_opportunities": [...]
  },
  "confidence_score": 0.89,
  "execution_time": 45.2
}
```

### **File Outputs**
- **JSON Reports**: Comprehensive intelligence data
- **Screenshots**: Page captures for visual analysis
- **HTML Files**: Saved page sources for offline analysis
- **Summary Reports**: Human-readable analysis summaries

## ⚙️ Configuration

### **Stealth Configuration**
```python
stealth_config = StealthConfig(
    use_stealth=True,
    max_pages=50,
    max_depth=3,
    delay_range=(1, 3),
    user_agents=["chrome", "firefox", "safari"],
    proxy_rotation=True,
    simulate_human_behavior=True
)
```

### **Parse Levels**
- **BASIC**: Essential element extraction
- **STANDARD**: Comprehensive analysis with form parsing
- **DEEP**: Advanced analysis with interaction patterns
- **COMPREHENSIVE**: Full intelligence synthesis

### **Analysis Types**
- **RECONNAISSANCE_ONLY**: Site discovery and mapping
- **PARSING_ONLY**: Data extraction without crawling
- **FULL_INTELLIGENCE**: Complete analysis pipeline
- **SECURITY_FOCUSED**: Security assessment priority
- **PERFORMANCE_FOCUSED**: Performance optimization focus

## 🔧 Advanced Features

### **Concurrent Processing**
- **Async Operations**: Non-blocking job execution
- **Background Tasks**: Long-running analysis jobs
- **Job Queue**: Multiple concurrent analyses
- **Progress Tracking**: Real-time job status updates

### **Data Persistence**
- **Job Management**: Persistent job tracking
- **Result Storage**: Comprehensive report archiving
- **File Management**: Organized output file structure
- **Metadata Tracking**: Detailed execution metrics

### **Error Handling**
- **Graceful Degradation**: Partial results on failures
- **Retry Mechanisms**: Automatic retry for transient failures
- **Error Reporting**: Detailed error analysis and reporting
- **Fallback Strategies**: Alternative analysis methods

## 📚 API Reference

### **Core Endpoints**

#### **POST /crawl-and-parse**
Start comprehensive intelligence analysis
- **Parameters**: target_url, analysis_type, max_pages, parse_level
- **Response**: Job status with job_id
- **Use Case**: Complete site intelligence gathering

#### **POST /quick-analysis**
Fast analysis for immediate insights
- **Parameters**: target_url, max_pages, stealth_mode
- **Response**: Analysis result with summary and recommendations
- **Use Case**: Quick security and performance assessment

#### **POST /security-analysis**
Security-focused assessment
- **Parameters**: target_url, check_forms, check_headers, check_apis
- **Response**: Security assessment with vulnerability analysis
- **Use Case**: Security auditing and compliance checking

#### **POST /performance-analysis**
Performance and optimization analysis
- **Parameters**: target_url, check_accessibility, check_load_times
- **Response**: Performance metrics with optimization recommendations
- **Use Case**: Performance optimization and UX improvement

#### **GET /status/{job_id}**
Check job execution status
- **Parameters**: job_id
- **Response**: Current status and progress
- **Use Case**: Job monitoring and progress tracking

#### **GET /report/{job_id}**
Get comprehensive intelligence report
- **Parameters**: job_id
- **Response**: Complete analysis results
- **Use Case**: Retrieve detailed intelligence data

### **Utility Endpoints**

#### **GET /health**
Service health check
- **Response**: Service status and capabilities
- **Use Case**: Service monitoring and availability

#### **GET /stats**
Service statistics and metrics
- **Response**: Job statistics and performance metrics
- **Use Case**: Service monitoring and analytics

## 🚀 Use Cases

### **Security Auditing**
- **Vulnerability Assessment**: Identify security gaps and vulnerabilities
- **Authentication Analysis**: Evaluate login mechanisms and session management
- **Compliance Checking**: Verify security headers and best practices
- **Penetration Testing**: Reconnaissance for security testing

### **Performance Optimization**
- **Load Time Analysis**: Identify performance bottlenecks
- **Accessibility Assessment**: Ensure WCAG compliance
- **Resource Optimization**: Optimize asset loading and caching
- **User Experience**: Improve navigation and interaction patterns

### **Business Intelligence**
- **Competitive Analysis**: Analyze competitor websites and strategies
- **Technology Assessment**: Identify technology stacks and frameworks
- **User Journey Mapping**: Understand navigation and user flows
- **Content Strategy**: Optimize content structure and presentation

### **Development Support**
- **API Discovery**: Map API endpoints and data flows
- **Form Analysis**: Understand data collection and validation
- **Integration Planning**: Identify integration points and requirements
- **Testing Support**: Generate test data and scenarios

## 🔒 Security Considerations

### **Stealth and Anti-Detection**
- **Bot Detection Evasion**: Advanced techniques to avoid detection
- **Rate Limiting**: Respectful crawling with intelligent delays
- **Proxy Rotation**: Distribute requests across multiple IPs
- **User Agent Rotation**: Vary browser signatures

### **Data Privacy**
- **No Data Storage**: Analysis results are not permanently stored
- **Secure Processing**: All analysis is performed in isolated environments
- **Access Control**: API access controls and authentication
- **Audit Logging**: Comprehensive logging for security auditing

### **Ethical Usage**
- **Terms of Service**: Respect website terms and robots.txt
- **Rate Limiting**: Avoid overwhelming target servers
- **Public Data Only**: Only analyze publicly accessible content
- **Responsible Disclosure**: Report security issues responsibly

## 📖 Documentation

### **Architecture Documentation**
- [Crawler-Parser Architecture](CRAWLER_PARSER_ARCHITECTURE.md)
- [API Reference](docs/API_REFERENCE.md)
- [Configuration Guide](docs/CONFIGURATION.md)

### **Examples and Tutorials**
- [Quick Start Guide](docs/QUICK_START.md)
- [Advanced Usage](docs/ADVANCED_USAGE.md)
- [Integration Examples](docs/INTEGRATION_EXAMPLES.md)

### **Development**
- [Contributing Guide](CONTRIBUTING.md)
- [Development Setup](docs/DEVELOPMENT.md)
- [Testing Guide](docs/TESTING.md)

## 🤝 Contributing

We welcome contributions to improve the NEO Unified Crawler-Parser system:

1. **Bug Reports**: Report issues and bugs
2. **Feature Requests**: Suggest new capabilities
3. **Code Contributions**: Submit improvements and new features
4. **Documentation**: Help improve documentation and examples

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Selenium** - Web browser automation
- **BeautifulSoup** - HTML parsing and analysis
- **FastAPI** - Modern web framework
- **Undetected ChromeDriver** - Stealth browser automation
- **aiohttp** - Asynchronous HTTP client

---

**NEO Unified Crawler-Parser Intelligence System** - *Advanced web intelligence gathering for the modern web*
