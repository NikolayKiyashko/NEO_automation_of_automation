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
- **LangChain** - Document processing

## Usage

```bash
# Local development
docker-compose up neo-parser

# API call
curl -X POST "http://localhost:8001/parse-web" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "use_stealth": true}'
```

## Supported Formats

- **Web**: HTML, CSS, JavaScript
- **Documents**: PDF, Word, Excel, CSV
- **API**: Swagger, OpenAPI, Postman
- **Design**: Figma, Sketch

## Documentation

For detailed documentation, see [docs/README.md](docs/README.md)