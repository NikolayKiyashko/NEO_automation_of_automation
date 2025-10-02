# NEO Parser Service

Web application parsing service with stealth capabilities and comprehensive data extraction.

## Overview

NEO Parser is a service that:
- Parses web applications (HTML, CSS, JavaScript)
- Processes documents (PDF, Word, Excel)
- Extracts API schemas (Swagger, OpenAPI)
- Analyzes design systems (Figma)
- Provides stealth parsing to bypass bot detection

## Architecture

- **FastAPI** - Web framework
- **BeautifulSoup** - HTML parsing
- **Selenium** - JavaScript execution
- **Undetected ChromeDriver** - Stealth browser automation
- **CloudScraper** - Cloudflare bypass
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