# NEO Framework

Universal AI-powered testing automation framework with support for Python+Selenium and JavaScript+Playwright.

## 🚀 Features

- **AI Analysis** of web applications and documentation
- **Automated Test Generation** across multiple technology stacks
- **Comprehensive Parsing** of HTML, CSS, JavaScript, APIs, and documents
- **Multi-Framework Support** for Python+Selenium and JavaScript+Playwright
- **CI/CD Integration** with GitHub Actions, Jenkins, GitLab CI
- **Professional Reporting** with detailed monitoring and analytics

## 🏗️ Architecture

The NEO Framework consists of 5 microservices:

### NEO Parser (Port 8001)
- **Web Application Parsing** with stealth capabilities
- **Document Processing** (PDF, Word, Excel)
- **API Schema Extraction** (Swagger, OpenAPI)
- **Bot Detection Bypass** using advanced techniques

### NEO Core (Port 8000)
- **Central Orchestration** and service coordination
- **AI-Powered Analysis** using OpenAI API
- **Configuration Management** and decision-making
- **Health Monitoring** across all services

### NEO Generator (Port 8002)
- **Multi-Framework Test Generation**
  - JavaScript: Jest (unit), Playwright (E2E)
  - Python: Pytest (unit), Selenium (E2E)
- **Template-Based Approach** with Jinja2
- **Best Practices** implementation

### NEO Runner (Port 8003)
- **Test Execution Engine** with parallel processing
- **Result Aggregation** across frameworks
- **Real-time Monitoring** and status reporting
- **Environment Management** and isolation

### NEO CI (Port 8004)
- **Pipeline Orchestration** and workflow management
- **Git Integration** with webhook support
- **Continuous Testing** automation
- **Notification Systems** integration

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Git
- OpenAI API key (for AI features)

### Installation

```bash
# Clone repository
git clone <repository-url>
cd NEO

# Set environment variables
export OPENAI_API_KEY="your-api-key"

# Start all services
docker-compose up
```

### Verify Installation

```bash
# Check service health
curl http://localhost:8000/health  # NEO Core
curl http://localhost:8001/health  # NEO Parser
curl http://localhost:8002/health  # NEO Generator
curl http://localhost:8003/health  # NEO Runner
curl http://localhost:8004/health  # NEO CI
```

## 📖 Usage Examples

### Parse Web Application
```bash
curl -X POST "http://localhost:8001/parse-web" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "parse_level": "medium",
    "use_stealth": true
  }'
```

### Generate Tests
```bash
curl -X POST "http://localhost:8002/generate-tests" \
  -H "Content-Type: application/json" \
  -d '{
    "framework": "jest",
    "test_data": {...}
  }'
```

### Run Tests
```bash
curl -X POST "http://localhost:8003/run-tests" \
  -H "Content-Type: application/json" \
  -d '{
    "framework": "jest",
    "test_path": "/tests"
  }'
```

## 🛠️ Technology Stack

### Backend
- **Python 3.11+** - Primary language
- **FastAPI** - Web framework
- **Docker** - Containerization
- **Pydantic** - Data validation

### Parsing & Automation
- **Selenium + Undetected ChromeDriver** - Stealth browser automation
- **BeautifulSoup** - HTML parsing
- **CloudScraper** - Anti-bot protection bypass
- **Requests-HTML** - JavaScript rendering

### AI & Templates
- **OpenAI API** - AI analysis and insights
- **Jinja2** - Template engine
- **LangChain** - Document processing

### Testing Frameworks
- **Jest** - JavaScript unit and integration tests
- **Playwright** - JavaScript E2E browser tests
- **Pytest** - Python unit and integration tests
- **Selenium** - Python E2E browser tests

## 📁 Project Structure

```
NEO/
├── neo-core/           # Central orchestration service
├── neo-parser/         # Web parsing and data extraction
├── neo-generator/      # Test generation engine
├── neo-runner/         # Test execution service
├── neo-ci/            # CI/CD pipeline management
├── data/              # Centralized data storage
├── docs/              # Project documentation
└── docker-compose.yml # Service orchestration
```

## 🔧 Configuration

### Environment Variables
```bash
# Core service
OPENAI_API_KEY=your-openai-api-key
LOG_LEVEL=INFO

# Parser service (optional)
USE_PROXY=false
HEADLESS_MODE=true
```

### Service Configuration
Each service has its own configuration files:
- `neo-core/test_config.yaml` - Core service settings
- `neo-parser/requirements.txt` - Parser dependencies
- `neo-generator/templates/` - Test templates
- `neo-runner/` - Execution configurations

## 📊 Data Management

The framework includes a comprehensive data management system:

### Directory Structure
```
data/
├── parsing_results/    # Web parsing results
│   ├── sessions/      # Daily session data
│   ├── reports/       # Analysis reports
│   └── exports/       # CSV/JSON exports
├── logs/              # Service logs
└── cache/             # Temporary cache
```

### Data Manager Features
- Automatic session organization
- CSV export capabilities
- Cache management with TTL
- Cleanup of old files
- Storage statistics

## 🧪 Testing

### Run Integration Tests
```bash
# Test individual services
cd neo-parser && python test_stealth_parser.py
cd neo-generator && python test_generator.py

# Test service communication
python integration_test.py
```

### Test Real Websites
```bash
cd neo-parser
python test_and_save_results.py
```

## 📈 Monitoring & Logging

### Health Checks
All services provide health check endpoints at `/health`

### Logging
- Centralized logging in `data/logs/`
- Daily log rotation
- Structured JSON logging
- Error tracking and alerting

### Metrics
- Service response times
- Success/failure rates
- Resource utilization
- Test execution statistics

## 🔒 Security

### API Security
- Input validation with Pydantic
- CORS configuration
- Rate limiting capabilities
- Error handling without information leakage

### Data Protection
- Secure configuration management
- No sensitive data in logs
- Encrypted data storage options
- Access control mechanisms

## 🚀 Deployment

### Development
```bash
docker-compose up
```

### Production
- Use production Docker Compose configuration
- Set up reverse proxy (Nginx)
- Configure SSL certificates
- Set up monitoring and alerting
- Implement backup strategies

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: See `docs/` directory
- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions

## 🎯 Roadmap

- [ ] Visual regression testing
- [ ] Mobile app testing support
- [ ] Advanced AI test maintenance
- [ ] Cloud platform integrations
- [ ] Performance testing automation

---

**NEO Framework** - Transforming test automation through AI-powered intelligence and multi-framework support.