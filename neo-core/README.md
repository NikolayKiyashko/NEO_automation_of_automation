# NEO Core Service

Central AI service for analysis and decision-making in the testing automation pipeline.

## Overview

NEO Core is the central service that:
- Analyzes project input data
- Makes testing strategy decisions
- Coordinates other services
- Provides AI-powered insights
- Manages configuration and orchestration

## Architecture

- **FastAPI** - Web framework
- **OpenAI API** - AI analysis capabilities
- **Pydantic** - Data validation
- **YAML** - Configuration management

## Features

- **AI Analysis** - Intelligent test strategy recommendations
- **Service Orchestration** - Coordinates parser, generator, runner, CI
- **Configuration Management** - Centralized settings
- **Health Monitoring** - Service status tracking

## Usage

```bash
# Local development
docker-compose up neo-core

# API call
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{"project_data": {...}}'
```

## Configuration

Edit `test_config.yaml` to configure:
- OpenAI API settings
- Service endpoints
- Analysis parameters

## Documentation

For detailed documentation, see [docs/README.md](docs/README.md)