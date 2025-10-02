# NEO Runner Service

Test execution service that runs generated tests across different frameworks and environments.

## Overview

NEO Runner is a service that:
- Executes tests from multiple frameworks
- Manages test environments
- Collects and aggregates results
- Provides parallel execution capabilities
- Generates comprehensive reports

## Architecture

- **FastAPI** - Web framework
- **Docker** - Containerized execution
- **Multi-framework support** - Jest, Playwright, Pytest, Selenium

## Supported Test Types

### JavaScript
- **Jest** - Unit and integration tests
- **Playwright** - E2E browser automation

### Python
- **Pytest** - Unit and integration tests
- **Selenium** - E2E browser automation

## Usage

```bash
# Local development
docker-compose up neo-runner

# API call
curl -X POST "http://localhost:8003/run-tests" \
  -H "Content-Type: application/json" \
  -d '{"framework": "jest", "test_path": "/tests"}'
```

## Features

- **Parallel Execution** - Run multiple test suites simultaneously
- **Environment Isolation** - Each test run in clean environment
- **Result Aggregation** - Unified reporting across frameworks
- **Real-time Status** - Live execution monitoring

## Result Format

```json
{
  "run_id": "unique_id",
  "framework": "jest|playwright|pytest|selenium",
  "status": "success|failure|error",
  "tests_total": 10,
  "tests_passed": 8,
  "tests_failed": 2,
  "execution_time": "30.5s",
  "results": [...],
  "logs": [...]
}
```

## Documentation

For detailed documentation, see [docs/README.md](docs/README.md)