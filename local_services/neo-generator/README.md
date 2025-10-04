# NEO Generator Service

Test generation service supporting multiple frameworks and technology stacks.

## Overview

NEO Generator is a service that:
- Generates E2E tests (Python+Selenium, JavaScript+Playwright)
- Creates API tests (REST, GraphQL)
- Produces load tests (Locust, K6)
- Supports unit tests (Jest, Pytest)

## Architecture

- **FastAPI** - Web framework
- **Jinja2** - Template engine
- **Multiple frameworks** - Jest, Playwright, Pytest, Selenium

## Supported Frameworks

### JavaScript
- **Jest** - Unit and integration tests
- **Playwright** - E2E browser tests

### Python
- **Pytest** - Unit and integration tests
- **Selenium** - E2E browser tests

## Usage

```bash
# Local development
docker-compose up neo-generator

# API call
curl -X POST "http://localhost:8002/generate-tests" \
  -H "Content-Type: application/json" \
  -d '{"framework": "jest", "test_data": {...}}'
```

## Templates

Test templates are located in `templates/`:
- `javascript_jest_test.js.j2`
- `javascript_e2e_test.js.j2`
- `python_pytest_test.py.j2`
- `python_e2e_test.py.j2`

## Generated Output

Tests are generated in framework-specific directories with:
- Test files
- Configuration files
- Dependencies (package.json/requirements.txt)
- README with execution instructions

## Documentation

For detailed documentation, see [docs/README.md](docs/README.md)