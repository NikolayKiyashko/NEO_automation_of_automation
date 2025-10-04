# NEO-Parser Scripts

Scripts specific to NEO-Parser service (website parsing).

## 📋 Available Scripts

*No scripts currently available in this directory.*

## 🔧 Service Information

**NEO-Parser** is the advanced web parsing service that provides:
- Stealth parsing with undetected-chromedriver
- Multiple parsing strategies (Selenium, requests-html, cloudscraper)
- User-Agent rotation and proxy support
- Human-like behavior simulation
- Element extraction (forms, buttons, inputs, links)
- Performance analysis and page structure mapping

## 🚀 Service Details

- **Port**: 8001
- **Type**: Docker service
- **Technology**: FastAPI + Python + Selenium
- **Parsing**: Stealth mode with anti-detection

## 📁 Related Files

Main service files are located in:
- `neo-parser/` - Main service implementation (Docker)
- `scripts/system/` - System management scripts

## 🔧 Development

To work with NEO-Parser:
1. Start Docker services: `docker-compose up -d`
2. Check health: `python scripts/system/quick_health_check.py`
3. Access API: `http://localhost:8001`

## 📝 Adding Scripts

When adding NEO-Parser specific scripts:
1. Place them in this directory
2. Update this README
3. Ensure proper imports and paths
4. Test from project root directory
