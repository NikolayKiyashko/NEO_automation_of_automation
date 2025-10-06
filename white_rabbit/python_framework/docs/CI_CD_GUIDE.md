# NEO Framework CI/CD Integration Guide

## 🏗️ Architecture Overview

NEO Framework uses a **hybrid architecture** for CI/CD integration that combines persistent infrastructure with on-demand test execution:

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   CI/CD Pipeline │    │  NEO Infrastructure │    │  Test Execution │
│                 │    │                  │    │                 │
│ • Jenkins/GitLab│───▶│ • Selenium Hub   │───▶│ • Test Container│
│ • GitHub Actions│    │ • Allure Server  │    │ • Auto-cleanup  │
│ • Azure DevOps  │    │ • Always Online  │    │ • Reports       │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## 🚀 Quick Start

### 1. Start Infrastructure

```bash
# Start persistent services
./scripts/ci-cd/start-infrastructure.sh

# Check status
./scripts/ci-cd/start-infrastructure.sh --status
```

### 2. Run Tests

```bash
# Run smoke tests
./scripts/ci-cd/run-tests.sh --test-type smoke

# Run E2E tests with Firefox
./scripts/ci-cd/run-tests.sh --test-type e2e --browser firefox --workers 2

# Run performance tests
./scripts/ci-cd/run-tests.sh --test-type performance --timeout 3600
```

### 3. View Reports

- **Allure Reports**: http://localhost:5050
- **Grafana Dashboards**: http://localhost:3000 (admin/admin)
- **Prometheus Metrics**: http://localhost:9090

## 📋 Supported Test Types

| Test Type | Description | Browser Support | Parallel |
|-----------|-------------|-----------------|----------|
| `smoke` | Basic functionality tests | Chrome, Firefox | ✅ |
| `e2e` | End-to-end user journeys | Chrome, Firefox | ✅ |
| `integration` | API and service integration | N/A | ✅ |
| `performance` | Load and stress testing | N/A | ✅ |
| `security` | Security vulnerability scans | N/A | ✅ |
| `visual` | Visual regression testing | Chrome, Firefox | ✅ |
| `accessibility` | WCAG compliance testing | Chrome, Firefox | ✅ |
| `data_validation` | Data integrity and validation | N/A | ✅ |
| `ai_generated` | AI-generated test scenarios | Chrome, Firefox | ✅ |

## 🔧 CI/CD Platform Integration

### GitHub Actions

```yaml
# .github/workflows/neo-tests.yml
name: NEO Framework Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v4
    - name: Run NEO Tests
      run: |
        ./scripts/ci-cd/start-infrastructure.sh
        ./scripts/ci-cd/run-tests.sh --test-type smoke
```

### Jenkins

```groovy
// Jenkinsfile
pipeline {
    agent any
    stages {
        stage('Test') {
            steps {
                sh './scripts/ci-cd/start-infrastructure.sh'
                sh './scripts/ci-cd/run-tests.sh --test-type e2e'
            }
        }
    }
}
```

### GitLab CI

```yaml
# .gitlab-ci.yml
test:
  stage: test
  script:
    - ./scripts/ci-cd/start-infrastructure.sh
    - ./scripts/ci-cd/run-tests.sh --test-type integration
```

### Azure DevOps

```yaml
# azure-pipelines.yml
trigger:
- main

pool:
  vmImage: 'ubuntu-latest'

steps:
- script: |
    ./scripts/ci-cd/start-infrastructure.sh
    ./scripts/ci-cd/run-tests.sh --test-type smoke
  displayName: 'Run NEO Tests'
```

## 🐳 Docker Configuration

### Infrastructure Services (Always Online)

```yaml
# docker/docker-compose.ci.yml
services:
  selenium-hub:        # Selenium Grid Hub
  chrome-node-1:       # Chrome browser node
  chrome-node-2:       # Chrome browser node (scaling)
  firefox-node-1:      # Firefox browser node
  allure-server:       # Allure reporting server
  redis:              # Cache and coordination
  test-database:      # PostgreSQL test database
  prometheus:         # Metrics collection
  grafana:           # Monitoring dashboards
```

### Test Runner (On-Demand)

```yaml
test-runner:
  build:
    context: ..
    dockerfile: docker/Dockerfile.test-runner
    target: test-runner
  environment:
    - TEST_TYPE=${TEST_TYPE:-smoke}
    - BROWSER=${BROWSER:-chrome}
    - GRID_URL=http://selenium-hub:4444/wd/hub
  profiles:
    - test-execution  # Only starts when explicitly requested
```

## 📊 Monitoring and Observability

### Prometheus Metrics

- **Test Execution Metrics**: Duration, success rate, failure count
- **Selenium Grid Metrics**: Active sessions, queue length, node health
- **Infrastructure Metrics**: CPU, memory, disk usage

### Grafana Dashboards

- **Test Execution Dashboard**: Real-time test results
- **Infrastructure Dashboard**: Service health and performance
- **Historical Trends**: Test trends over time

### Allure Reports

- **Test Results**: Detailed test execution reports
- **Screenshots**: Visual evidence of test failures
- **Video Recordings**: Test execution videos
- **Environment Info**: Browser versions, test data

## 🔄 Workflow Examples

### 1. Continuous Integration

```bash
# On every commit
./scripts/ci-cd/run-tests.sh --test-type smoke --timeout 600
```

### 2. Pull Request Validation

```bash
# On pull requests
./scripts/ci-cd/run-tests.sh --test-type e2e --browser chrome --workers 4
./scripts/ci-cd/run-tests.sh --test-type integration
```

### 3. Release Testing

```bash
# Before release
./scripts/ci-cd/run-tests.sh --test-type smoke
./scripts/ci-cd/run-tests.sh --test-type e2e
./scripts/ci-cd/run-tests.sh --test-type performance --timeout 3600
./scripts/ci-cd/run-tests.sh --test-type security
./scripts/ci-cd/run-tests.sh --test-type visual
./scripts/ci-cd/run-tests.sh --test-type accessibility
```

### 4. Nightly Regression

```bash
# Scheduled nightly
./scripts/ci-cd/run-tests.sh --test-type regression --timeout 7200
```

## 🛠️ Advanced Configuration

### Environment Variables

```bash
# Test configuration
export TEST_TYPE=e2e
export BROWSER=chrome
export HEADLESS=true
export PARALLEL_WORKERS=4
export TIMEOUT=1800

# Infrastructure configuration
export SELENIUM_HUB_URL=http://localhost:4444/wd/hub
export ALLURE_SERVER_URL=http://localhost:5050
export REDIS_URL=redis://localhost:6379
export DATABASE_URL=postgresql://test_user:test_password@localhost:5432/test_db
```

### Custom Test Execution

```bash
# Run specific test files
./scripts/ci-cd/run-tests.sh --test-type e2e --test-pattern "test_login*"

# Run with custom markers
./scripts/ci-cd/run-tests.sh --test-type smoke --markers "not slow"

# Run with custom data
./scripts/ci-cd/run-tests.sh --test-type e2e --test-data "production"
```

## 🔧 Troubleshooting

### Common Issues

#### 1. Infrastructure Not Ready

```bash
# Check service status
./scripts/ci-cd/start-infrastructure.sh --status

# Restart services
./scripts/ci-cd/start-infrastructure.sh --restart
```

#### 2. Test Timeout

```bash
# Increase timeout
./scripts/ci-cd/run-tests.sh --test-type e2e --timeout 3600
```

#### 3. Browser Connection Issues

```bash
# Check Selenium Grid
curl http://localhost:4444/wd/hub/status

# Check browser nodes
docker-compose -f docker/docker-compose.ci.yml ps
```

#### 4. Allure Report Issues

```bash
# Check Allure Server
curl http://localhost:5050

# Manually generate report
allure generate reports/allure/ -o reports/manual-report
```

### Logs and Debugging

```bash
# View service logs
docker-compose -f docker/docker-compose.ci.yml logs selenium-hub
docker-compose -f docker/docker-compose.ci.yml logs allure-server

# View test execution logs
docker logs neo-test-runner

# Debug mode
DEBUG=true ./scripts/ci-cd/run-tests.sh --test-type smoke
```

## 📈 Performance Optimization

### Scaling

```bash
# Increase browser nodes
docker-compose -f docker/docker-compose.ci.yml up -d --scale chrome-node=4

# Increase parallel workers
./scripts/ci-cd/run-tests.sh --test-type e2e --workers 8
```

### Resource Limits

```yaml
# docker-compose.ci.yml
services:
  chrome-node:
    deploy:
      resources:
        limits:
          memory: 2G
        reservations:
          memory: 1G
```

### Caching

```bash
# Cache Docker images
docker-compose -f docker/docker-compose.ci.yml pull

# Cache test dependencies
pip install --cache-dir .cache/pip -r requirements.txt
```

## 🔒 Security Considerations

### Network Security

- All services run in isolated Docker network
- No external ports exposed except for monitoring
- Test data is ephemeral and cleaned up after execution

### Secrets Management

```bash
# Use environment variables for secrets
export DATABASE_PASSWORD="secure_password"
export API_KEY="secure_api_key"
```

### Test Data

- Use test-specific databases
- Clean up test data after execution
- No production data in test environments

## 📚 Additional Resources

- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Selenium Grid Documentation](https://selenium-python.readthedocs.io/)
- [Allure Framework Documentation](https://docs.qameta.io/allure/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)

## 🤝 Support

For issues and questions:

1. Check the troubleshooting section
2. Review logs and error messages
3. Check infrastructure status
4. Contact the development team

---

**NEO Framework CI/CD Integration** - Making automated testing simple and scalable! 🚀
