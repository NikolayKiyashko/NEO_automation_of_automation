# NEO Framework - Complete Workflow Guide

## [TARGET] Overview

NEO Framework provides two main workflows for automated test framework generation:

1. **Create New Framework** - Generate a complete test automation framework from scratch
2. **Improve Existing Framework** - Enhance and modernize an existing test project

## [START] Quick Start

### Prerequisites
- Docker & Docker Compose installed
- OpenAI API Key configured
- Python 3.11+ (for local development)

### Start the System

```bash
# 1. Start infrastructure
docker-compose up -d

# 2. Wait for services (30 seconds)
sleep 30

# 3. Start interactive workflow
python follow_the_white_rabbit.py
```

## [INFO] Input Data Collection

### Required Fields

#### **URL** (Required)
- **Type**: String
- **Description**: Target website URL for analysis and testing
- **Example**: `https://example.com`
- **Validation**: Must be valid HTTP/HTTPS URL
- **Processing**: Used by NEO-Parser for website analysis

### Optional Fields

#### **Test Credentials** (Optional)
- **Type**: Object
- **Description**: Login credentials for authenticated testing
- **Structure**:
  ```json
  {
    "username": "test@example.com",
    "password": "testpassword123",
    "login_url": "https://example.com/login"
  }
  ```
- **Processing**: Used for authenticated testing scenarios

#### **Analytical Documentation** (Optional)
- **Type**: String (Path or URL)
- **Description**: Path or URL to analytical documentation
- **Examples**:
  - Local file: `/path/to/analytical_docs.pdf`
  - Remote URL: `https://docs.example.com/analysis`
- **Processing**: Analyzed by NEO-Core for business requirements

#### **Technical Documentation** (Optional)
- **Type**: String (Path or URL)
- **Description**: Path or URL to technical documentation
- **Examples**:
  - Local file: `/path/to/technical_specs.pdf`
  - Remote URL: `https://docs.example.com/technical`
- **Processing**: Used for API specifications and technical requirements

#### **Test Documentation** (Optional)
- **Type**: String (Path or URL)
- **Description**: Path or URL to existing test documentation
- **Examples**:
  - Local file: `/path/to/test_cases.xlsx`
  - Remote URL: `https://docs.example.com/tests`
- **Processing**: Used to understand existing test coverage

#### **Design Tool URL** (Optional)
- **Type**: String
- **Description**: URL to design tool (Figma, Sketch, etc.)
- **Example**: `https://figma.com/file/abc123/design`
- **Processing**: Used for UI/UX analysis and visual testing

#### **Test Data** (Optional)
- **Type**: String (Path)
- **Description**: Path to test data file (JSON, CSV, Excel)
- **Example**: `/path/to/test_data.json`
- **Processing**: Used for test data generation and parameterization

### Existing Project Enhancement

#### **Project Path** (Required for enhancement)
- **Type**: String
- **Description**: Absolute path to existing test automation project
- **Example**: `/home/user/existing_test_project`
- **Validation**: Directory must exist and contain test files
- **Processing**: Analyzed by NEO-Core to extract existing patterns

## [UPDATE] Workflow Scenarios

### Scenario 1: Create New Framework

#### Step 1: Data Collection
```bash
# Interactive prompts
? Choose workflow type: Create new framework
? Enter target URL: https://example.com
? Enter test credentials (optional): test@example.com:password123
? Enter analytical documentation path (optional): /docs/analysis.pdf
? Enter technical documentation path (optional): /docs/technical.pdf
? Enter test documentation path (optional): /docs/tests.xlsx
? Enter design tool URL (optional): https://figma.com/file/abc123
? Enter test data path (optional): /data/test_data.json
```

#### Step 2: Data Validation
- **NEO-Core** validates all input data
- Checks URL accessibility
- Validates file paths and URLs
- Preprocesses documentation files

#### Step 3: Website Analysis
- **NEO-Parser** crawls the website with stealth mode
- Extracts all interactive elements (forms, buttons, inputs)
- Analyzes page structure and navigation flows
- Captures screenshots of key pages
- Measures performance metrics

#### Step 4: AI Analysis
- **NEO-Core** performs comprehensive AI analysis
- Combines website data with documentation
- Generates user stories and test scenarios
- Creates test strategy for E2E, API, Unit, Load, Security testing
- Identifies critical user journeys

#### Step 5: Framework Generation
- **NEO-Generator** creates enterprise-grade framework
- Generates 54+ template files using Jinja2
- Creates Page Object Model structure
- Sets up CI/CD pipelines (GitHub Actions, GitLab CI, Jenkins)
- Configures Docker and Kubernetes deployment
- Generates comprehensive documentation

#### Step 6: Test Execution
- **NEO-Runner** executes the generated tests
- Starts Selenium Grid infrastructure
- Runs tests in parallel across multiple browsers
- Collects results, screenshots, and videos
- Generates Allure reports

#### Step 7: Results Delivery
- Displays comprehensive test results
- Provides Allure report URLs
- Shows framework structure and documentation
- Offers next steps and recommendations

### Scenario 2: Improve Existing Framework

#### Step 1: Project Analysis
```bash
# Interactive prompts
? Choose workflow type: Improve existing framework
? Enter project path: /home/user/existing_tests
? Enter target URL: https://example.com
? Enter test credentials (optional): test@example.com:password123
```

#### Step 2: Existing Project Analysis
- **NEO-Core** analyzes the existing project structure
- Extracts current test cases and patterns
- Identifies naming conventions and coding standards
- Analyzes existing Page Objects and utilities
- Documents current test coverage

#### Step 3: Website Analysis
- **NEO-Parser** crawls the target website
- Extracts current website structure and elements
- Compares with existing test coverage
- Identifies new features and changes

#### Step 4: Comparison & Enhancement
- **NEO-Core** compares existing vs website data
- Identifies gaps in test coverage
- Suggests improvements and new test cases
- Preserves existing test logic while adding capabilities

#### Step 5: Framework Enhancement
- **NEO-Generator** enhances the existing framework
- Adds new Page Objects and test cases
- Updates CI/CD pipelines
- Improves documentation and utilities
- Maintains backward compatibility

#### Step 6: Test Execution
- **NEO-Runner** executes enhanced tests
- Validates existing functionality
- Tests new features and improvements
- Generates comparison reports

#### Step 7: Results Delivery
- Shows enhancement summary
- Displays new test cases added
- Provides migration guide
- Offers optimization recommendations

## [FIX] Service Interactions

### NEO-Core (Port 8000)
**Role**: Central orchestrator and AI analysis engine

**Responsibilities**:
- Input data validation and preprocessing
- AI-powered analysis and recommendations
- Service coordination and health monitoring
- Project analysis and enhancement
- Test strategy generation

**Key Endpoints**:
- `POST /analyze-project` - Analyze project requirements
- `POST /analyze-web-app` - Analyze web application
- `POST /generate-test-strategy` - Generate test strategy
- `POST /recommend-frameworks` - Recommend testing frameworks

### NEO-Parser (Port 8001)
**Role**: Website analysis and element extraction

**Responsibilities**:
- Stealth website crawling
- Element extraction and analysis
- Performance measurement
- Screenshot capture
- Structure mapping

**Key Endpoints**:
- `POST /parse-stealth` - Stealth website parsing
- `POST /parse-web` - Standard website parsing
- `POST /analyze-elements` - AI-powered element analysis
- `POST /optimize-stealth` - Optimize stealth strategy

### NEO-Generator (Port 8002)
**Role**: Test framework generation engine

**Responsibilities**:
- Enterprise framework generation
- Template rendering with Jinja2
- CI/CD pipeline creation
- Docker and Kubernetes configuration
- Documentation generation

**Key Endpoints**:
- `POST /generate-enterprise-framework` - Generate enterprise framework
- `POST /generate-tests` - Generate specific tests
- `POST /design-tests` - AI-powered test design
- `POST /generate-code` - AI-powered code generation

### NEO-Runner (Port 8003)
**Role**: Test execution and reporting engine

**Responsibilities**:
- Parallel test execution
- Selenium Grid management
- Result collection and reporting
- Performance monitoring
- Allure report generation

**Key Endpoints**:
- `POST /run-tests` - Execute tests
- `GET /runs/{run_id}` - Get test results
- `POST /optimize-execution` - Optimize execution strategy
- `POST /analyze-results` - AI-powered result analysis

### NEO-CI (Port 8004)
**Role**: CI/CD integration and management

**Responsibilities**:
- CI/CD pipeline generation
- Platform integration (GitHub, GitLab, Jenkins)
- Deployment configuration
- Quality gates setup

**Key Endpoints**:
- `POST /pipelines` - Create CI/CD pipeline
- `POST /generate-config` - Generate CI configuration
- `POST /optimize-pipeline` - Optimize pipeline performance

## [STATS] Data Flow

### Input Data Processing
```
User Input → NEO-Core Validation → Data Preprocessing → Service Distribution
```

### Website Analysis Flow
```
URL + Credentials → NEO-Parser → Stealth Crawling → Element Extraction → Performance Analysis → Results
```

### Framework Generation Flow
```
Analysis Results → NEO-Generator → Template Selection → Code Generation → CI/CD Setup → Framework
```

### Test Execution Flow
```
Generated Framework → NEO-Runner → Selenium Grid → Parallel Execution → Result Collection → Allure Reports
```

## 🚨 Error Handling

### Input Validation Errors
- Invalid URL format
- File path not found
- Unreachable URLs
- Invalid credentials format

### Service Communication Errors
- Service unavailable
- Timeout errors
- Authentication failures
- Rate limiting

### Test Execution Errors
- Browser startup failures
- Test execution timeouts
- Element not found errors
- Network connectivity issues

### Recovery Strategies
- Automatic retry with exponential backoff
- Fallback to alternative parsing strategies
- Graceful degradation of features
- Comprehensive error logging and reporting

## 📈 Performance Optimization

### Parallel Processing
- Concurrent service execution
- Parallel test execution across browsers
- Asynchronous API calls
- Background task processing

### Caching Strategies
- Redis-based result caching
- Template compilation caching
- Browser session reuse
- Static asset caching

### Resource Management
- Docker container lifecycle management
- Memory usage optimization
- CPU resource allocation
- Network bandwidth optimization

## 🔒 Security Considerations

### Data Protection
- Secure credential handling
- Encrypted data transmission
- Secure file storage
- Access control and authentication

### Network Security
- HTTPS enforcement
- Certificate validation
- Proxy support for corporate networks
- Firewall configuration

### Privacy Compliance
- GDPR compliance
- Data anonymization
- Secure data disposal
- Audit logging

## 📚 Best Practices

### Input Data Quality
- Provide comprehensive documentation
- Use valid and accessible URLs
- Include realistic test credentials
- Organize test data properly

### Framework Maintenance
- Regular framework updates
- Test case review and optimization
- Performance monitoring
- Security vulnerability scanning

### CI/CD Integration
- Automated testing in pipelines
- Quality gates enforcement
- Deployment automation
- Monitoring and alerting

## 🆘 Troubleshooting

### Common Issues
1. **Services not starting**: Check Docker and port availability
2. **Parsing failures**: Verify URL accessibility and credentials
3. **Test execution errors**: Check browser drivers and Selenium Grid
4. **Generation failures**: Verify template files and permissions

### Debug Mode
```bash
# Enable debug logging
export DEBUG=true
export LOG_LEVEL=DEBUG

# Start services with debug output
python follow_the_white_rabbit.py --debug
```

### Health Checks
```bash
# Check service health
python quick_health_check.py

# Check specific service
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8003/health
curl http://localhost:8004/health
```

## 📞 Support

For additional help and support:
- **Documentation**: [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/your-org/neo-framework/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/neo-framework/discussions)
- **Email**: support@neo-framework.com
