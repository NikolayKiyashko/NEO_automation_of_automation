# NEO Framework - Quality Assurance Suite

Comprehensive testing and quality assurance system for the NEO Framework.

## [TARGET] Overview

This Quality Assurance suite provides enterprise-grade testing and validation for the NEO Framework, ensuring reliability, security, performance, and maintainability.

## 🧪 Test Categories

### 1. Integration Tests (`test_integration.py`)
- **Service Health Checks** - Verify all services are running and healthy
- **Service Communication** - Test inter-service communication
- **AI Prompt System** - Validate AI integration and prompt system
- **Performance Benchmarks** - Basic performance validation
- **Docker Integration** - Container health and resource usage

### 2. Security Tests (`test_security.py`)
- **Authentication & Authorization** - API security validation
- **Input Validation** - SQL injection, XSS, command injection protection
- **Secrets Exposure** - Check for exposed credentials
- **CORS Configuration** - Cross-origin request security
- **Error Information Disclosure** - Prevent sensitive data leaks
- **Dependency Vulnerabilities** - Known security issues in dependencies
- **Rate Limiting** - DoS protection validation

### 3. Performance Tests (`test_performance.py`)
- **Response Time Benchmarks** - Latency measurements
- **Throughput Testing** - Requests per second capacity
- **Concurrent User Simulation** - Multi-user load testing
- **Resource Usage Monitoring** - Memory and CPU utilization
- **Stress Testing** - High-load resilience
- **Startup Time Validation** - Service initialization performance

### 4. Quality Gates (`quality_gates.py`)
- **Code Coverage Analysis** - Test coverage across services
- **Code Quality Metrics** - Maintainability and complexity
- **Security Compliance** - Automated security validation
- **Documentation Coverage** - API and code documentation
- **Naming Conventions** - Code style compliance
- **Dependency Security** - Vulnerability scanning

## [START] Quick Start

### Prerequisites

```bash
# Install test dependencies
pip install -r requirements.txt

# Ensure NEO services are running
docker-compose up -d
```

### Run Complete QA Suite

```bash
# Run all tests with setup
python run_quality_assurance.py

# Run without environment setup
python run_quality_assurance.py --skip-setup
```

### Run Specific Test Categories

```bash
# Integration tests only
python run_quality_assurance.py --integration-only

# Security tests only
python run_quality_assurance.py --security-only

# Performance tests only
python run_quality_assurance.py --performance-only

# Quality gates only
python run_quality_assurance.py --quality-gates-only
```

### Run Individual Test Files

```bash
# Integration tests
pytest test_integration.py -v

# Security tests
pytest test_security.py -v -m security

# Performance tests
pytest test_performance.py -v -m performance

# Quality gates
python quality_gates.py
```

## [STATS] Quality Thresholds

### Performance Thresholds
- **Response Time (95th percentile)**: < 2.0 seconds
- **Response Time (Average)**: < 1.0 second
- **Throughput**: ≥ 10 requests/second
- **Error Rate**: ≤ 1%
- **Memory Usage**: ≤ 512MB per service
- **CPU Usage**: ≤ 80%

### Quality Gates Thresholds
- **Code Coverage**: ≥ 80%
- **Test Pass Rate**: ≥ 95%
- **Security Score**: ≥ 90%
- **Maintainability Score**: ≥ 80%
- **Documentation Coverage**: ≥ 85%

## [INFO] Test Results

### Result Files
- `qa_comprehensive_report.json` - Complete QA results
- `integration_results.json` - Integration test details
- `security_results.json` - Security test details
- `performance_results.json` - Performance test details
- `quality_gates_results.json` - Quality gates analysis
- `test_report.html` - HTML test report
- `coverage_html/` - Code coverage report

### Grade System
- **EXCELLENT**: ≥ 90% pass rate, ≥ 90% quality score
- **GOOD**: ≥ 80% pass rate, ≥ 80% quality score
- **ACCEPTABLE**: ≥ 70% pass rate, ≥ 70% quality score
- **NEEDS_IMPROVEMENT**: Below acceptable thresholds

## [FIX] Configuration

### Pytest Configuration (`pytest.ini`)
```ini
[tool:pytest]
testpaths = .
addopts = --verbose --tb=short --cov=. --cov-report=html
markers =
    integration: Integration tests
    security: Security tests
    performance: Performance tests
    critical: Critical functionality tests
```

### Environment Variables
```bash
# Service URLs (default: localhost)
NEO_CORE_URL=http://localhost:8000
NEO_PARSER_URL=http://localhost:8001
NEO_GENERATOR_URL=http://localhost:8002
NEO_RUNNER_URL=http://localhost:8003
NEO_CI_URL=http://localhost:8004

# Test Configuration
QA_TIMEOUT=300
QA_CONCURRENT_USERS=20
QA_STRESS_WORKERS=50
```

## [TOOL] Extending Tests

### Adding New Test Categories

1. Create new test file: `test_<category>.py`
2. Use appropriate pytest markers
3. Follow naming conventions: `test_<functionality>`
4. Add to `run_quality_assurance.py`

### Custom Quality Gates

```python
# In quality_gates.py
def custom_quality_check(self) -> Dict[str, Any]:
    """Custom quality validation"""
    # Implementation here
    return {
        "passed": True,
        "score": 0.95,
        "description": "Custom check passed"
    }
```

### Performance Benchmarks

```python
@pytest.mark.performance
def test_custom_performance():
    """Custom performance test"""
    # Measure custom metrics
    assert metric < threshold
```

## 📈 Continuous Integration

### GitHub Actions Integration

```yaml
name: Quality Assurance
on: [push, pull_request]

jobs:
  qa:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Start NEO services
        run: docker-compose up -d
      - name: Run QA Suite
        run: |
          cd framework_tests
          python run_quality_assurance.py
```

### Quality Gate Enforcement

```bash
# In CI/CD pipeline
python run_quality_assurance.py
exit_code=$?

if [ $exit_code -eq 0 ]; then
    echo "[OK] Quality gates passed - deployment approved"
else
    echo "[FAIL] Quality gates failed - blocking deployment"
    exit 1
fi
```

## [CHECK] Troubleshooting

### Common Issues

1. **Services Not Running**
   ```bash
   docker-compose up -d
   # Wait 30 seconds for startup
   ```

2. **Test Dependencies Missing**
   ```bash
   pip install -r requirements.txt
   ```

3. **Permission Issues**
   ```bash
   # On Linux/Mac
   sudo chown -R $USER:$USER .
   ```

4. **Docker Issues**
   ```bash
   docker-compose down
   docker-compose up -d --build
   ```

### Debug Mode

```bash
# Run with verbose output
pytest -v -s test_integration.py

# Run single test
pytest -v -s test_integration.py::test_neo_framework_health

# Debug quality gates
python quality_gates.py --debug
```

## 📚 Best Practices

### Test Development
1. **Isolation** - Tests should not depend on each other
2. **Repeatability** - Tests should produce consistent results
3. **Fast Execution** - Keep tests efficient
4. **Clear Assertions** - Use descriptive error messages
5. **Proper Cleanup** - Clean up resources after tests

### Quality Gates
1. **Gradual Improvement** - Increase thresholds over time
2. **Meaningful Metrics** - Focus on actionable quality indicators
3. **Balanced Approach** - Don't over-optimize single metrics
4. **Regular Review** - Update thresholds based on project evolution

### Security Testing
1. **Regular Updates** - Keep vulnerability databases current
2. **Comprehensive Coverage** - Test all attack vectors
3. **Real-world Scenarios** - Use realistic attack patterns
4. **False Positive Management** - Validate and document exceptions

## 📞 Support

For issues with the QA suite:

1. Check service logs: `docker-compose logs <service>`
2. Verify service health: `curl http://localhost:8000/health`
3. Review test output: Check generated JSON reports
4. Run individual test categories to isolate issues

## [UPDATE] Updates

The QA suite is continuously improved. Check for updates:

- New test categories
- Enhanced quality gates
- Performance optimizations
- Security test improvements

---

**NEO Framework QA Suite v1.0.0** - Enterprise-grade quality assurance for test automation frameworks.
