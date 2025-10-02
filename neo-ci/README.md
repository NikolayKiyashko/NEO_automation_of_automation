# NEO CI Service

Continuous Integration service that orchestrates the complete testing pipeline.

## Overview

NEO CI is a service that:
- Manages testing pipelines
- Integrates with Git repositories
- Provides webhook handlers
- Orchestrates all NEO services
- Generates comprehensive reports

## Architecture

- **FastAPI** - Web framework
- **Git Integration** - GitHub, GitLab, Bitbucket webhooks
- **Pipeline Management** - Multi-stage workflow orchestration
- **Service Coordination** - Manages parser, generator, runner services

## Features

- **Pipeline Automation** - Automated testing workflows
- **Git Integration** - Webhook-triggered executions
- **Multi-stage Pipelines** - Parse → Generate → Execute → Report
- **Dashboard** - Web-based pipeline monitoring
- **Notifications** - Slack, email, Teams integration

## Usage

```bash
# Local development
docker-compose up neo-ci

# Webhook endpoint
POST http://localhost:8004/webhook/git
```

## Pipeline Stages

1. **Parse** - Extract application structure (NEO Parser)
2. **Generate** - Create tests (NEO Generator)  
3. **Execute** - Run tests (NEO Runner)
4. **Analyze** - AI analysis (NEO Core)
5. **Report** - Generate reports and notifications

## Configuration

Configure pipelines via:
- Environment variables
- YAML configuration files
- API endpoints

## Integration

Supports integration with:
- **Git Providers** - GitHub, GitLab, Bitbucket
- **CI/CD Systems** - Jenkins, GitHub Actions, GitLab CI
- **Notification Systems** - Slack, Email, Teams

## Documentation

For detailed documentation, see [docs/README.md](docs/README.md)