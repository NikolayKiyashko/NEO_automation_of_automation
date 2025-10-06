# NEO Core Service - Version Information

## Current Version: 2.0.0

**Release Date:** January 6, 2025
**Release Type:** Major Release
**Codename:** Playwright Integration

## Version History

### v2.0.0 (2025-01-06) - Major Release: Playwright Integration
- **Status:** ✅ Released
- **Type:** Major Release
- **Breaking Changes:** Yes
- **Migration Required:** Yes (from neo-parser)

#### Key Features Added:
- 🚀 **Playwright Integration** - Modern browser automation
- 🔍 **WebAnalyzer** - Comprehensive website analysis
- 🎯 **Selector Discovery** - Intelligent selector detection
- 🔐 **Authentication Handling** - Multi-method auth support
- 📡 **API Interception** - Real-time request/response monitoring
- 📊 **Data Collection** - Performance, security, accessibility analysis
- 🧪 **Test Generation** - Advanced test scenario creation

#### Performance Improvements:
- **3-5x Faster** analysis compared to neo-parser
- **Real Browser Rendering** instead of HTML parsing
- **Better Memory Usage** and resource management
- **Parallel Processing** capabilities

#### Breaking Changes:
- neo-parser dependency removed
- New API endpoint structure
- Enhanced data models
- Updated authentication system

### v1.0.0 (2024-12-01) - Initial Release
- **Status:** ✅ Released
- **Type:** Initial Release
- **Breaking Changes:** No
- **Migration Required:** No

#### Key Features:
- Basic AI-powered test generation
- Framework generation capabilities
- Security middleware
- Basic web application analysis

## Version Compatibility

### API Compatibility Matrix

| Version | API Version | Playwright | neo-parser | Breaking Changes |
|---------|-------------|------------|------------|------------------|
| 2.0.0   | v2          | ✅ Yes     | ❌ No      | Yes              |
| 1.0.0   | v1          | ❌ No      | ✅ Yes     | No               |

### Migration Path

```
v1.0.0 (neo-parser) → v2.0.0 (Playwright Integration)
```

**Migration Steps:**
1. Update API endpoints
2. Install Playwright dependencies
3. Update client code
4. Configure authentication
5. Test new functionality

## Dependencies

### v2.0.0 Dependencies
- **Python:** >= 3.8
- **FastAPI:** 0.104.1
- **Playwright:** >= 1.40.0
- **Pydantic:** >= 2.8.0
- **OpenAI:** >= 1.6.1

### v1.0.0 Dependencies
- **Python:** >= 3.8
- **FastAPI:** 0.104.1
- **Pydantic:** >= 2.8.0
- **OpenAI:** >= 1.6.1

## Installation

### v2.0.0 Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install

# Start service
python main.py
```

### v1.0.0 Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Start service
python main.py
```

## Configuration

### v2.0.0 Configuration
```yaml
# Environment variables
PLAYWRIGHT_HEADLESS=true
PLAYWRIGHT_TIMEOUT=30000
PLAYWRIGHT_BROWSER=chromium
```

### v1.0.0 Configuration
```yaml
# Basic configuration
AI_ANALYZER_ENABLED=true
SECURITY_MIDDLEWARE_ENABLED=true
```

## Upgrade Instructions

### From v1.0.0 to v2.0.0

1. **Backup Current Installation**
   ```bash
   cp -r local_services/neo-core local_services/neo-core-backup
   ```

2. **Update Dependencies**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

3. **Update Client Code**
   - Change API endpoints from neo-parser to neo-core
   - Update data models to new structure
   - Configure authentication if needed

4. **Test New Functionality**
   ```bash
   python example_usage.py
   ```

5. **Verify Migration**
   - Check service status: `GET /web-analyzer/status`
   - Run basic analysis: `POST /analyze-website`
   - Test complete workflow: `POST /analyze-website-and-generate-framework`

## Support

### v2.0.0 Support
- **Documentation:** [PLAYWRIGHT_MIGRATION_GUIDE.md](PLAYWRIGHT_MIGRATION_GUIDE.md)
- **Examples:** [example_usage.py](example_usage.py)
- **Changelog:** [CHANGELOG.md](CHANGELOG.md)

### v1.0.0 Support
- **Documentation:** [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
- **Legacy Support:** Available until v3.0.0

## Roadmap

### v2.1.0 (Planned)
- AI-powered analysis enhancements
- Visual regression testing
- Enhanced CI/CD integration

### v2.2.0 (Planned)
- Mobile device testing support
- Load testing integration
- Advanced reporting capabilities

### v3.0.0 (Future)
- Complete architecture redesign
- Microservices architecture
- Cloud-native deployment

## Release Notes

### v2.0.0 Release Notes
- **Major Features:** Playwright integration, unified architecture
- **Performance:** 3-5x faster analysis
- **Security:** Enhanced authentication and security analysis
- **Usability:** Simplified API and comprehensive documentation
- **Compatibility:** Breaking changes from v1.0.0

### v1.0.0 Release Notes
- **Initial Release:** Basic AI-powered test generation
- **Core Features:** Framework generation, security middleware
- **Architecture:** Central orchestrator design
- **Documentation:** Basic API documentation

## Contact

For version-related questions or issues:
- **GitHub Issues:** Create an issue in the repository
- **Documentation:** Check the migration guide and examples
- **Support:** Review the troubleshooting section in the migration guide
