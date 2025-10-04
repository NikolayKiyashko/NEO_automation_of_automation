# NEO Framework v2.0 - Testing Scripts

## [TARGET] Overview

This directory contains comprehensive testing scripts for validating NEO Framework v2.0 functionality, performance, and production readiness.

## [INFO] Available Testing Options

### [START] **Option 1: Quick Smoke Test (30 minutes)**
**File:** `quick_test.sh`  
**Purpose:** Rapid verification of core functionality

```bash
# Run quick smoke test
bash testing_scripts/quick_test.sh
```

**What it tests:**
- [OK] Environment prerequisites (Python, Docker, curl)
- [OK] Service health endpoints (all 5 services)
- [OK] Basic API functionality
- [OK] Dashboard accessibility
- [OK] Framework orchestrator commands
- [OK] File system integrity

**Success Criteria:** >90% tests pass
**Duration:** ~30 minutes
**Use Case:** Daily validation, CI/CD pipelines

---

### 🔬 **Option 2: Comprehensive Test Suite (2 hours)**
**File:** `comprehensive_test.py`  
**Purpose:** Full system validation with detailed reporting

```bash
# Run comprehensive tests
python3 testing_scripts/comprehensive_test.py
```

**What it tests:**
- [CHECK] **Service Health:** Async health checks for all services
- 🌐 **API Functionality:** Real API calls with complex payloads
- ⚡ **Performance Benchmarks:** Concurrent request handling
- 🔗 **Integration Workflows:** End-to-end service communication
- 🎛️ **Framework Orchestrator:** CLI command validation
- 🧪 **QA System Integration:** Quality assurance validation

**Success Criteria:** >85% tests pass, detailed metrics
**Duration:** ~2 hours
**Use Case:** Weekly validation, pre-release testing

---

### 🔥 **Option 3: Load Testing (1 hour)**
**File:** `load_test.py`  
**Purpose:** Production readiness load testing

```bash
# Run load tests
python3 testing_scripts/load_test.py --concurrent-users 50 --duration 300

# API functionality load test
python3 testing_scripts/load_test.py --test-type api --concurrent-users 20 --requests-per-user 100

# Health check load test
python3 testing_scripts/load_test.py --test-type health --concurrent-users 100 --duration 600
```

**What it tests:**
- [START] **Concurrent User Handling:** 50+ simultaneous users
- [STATS] **Response Time Metrics:** P50, P95, P99 percentiles
- [TARGET] **Throughput Analysis:** Requests per second capacity
- 💻 **System Resource Monitoring:** CPU, memory during load
- [UPDATE] **API Functionality Under Load:** Complex requests with realistic payloads
- ⚡ **Performance Degradation:** Service behavior under stress

**Success Criteria:** >95% success rate, response times <2s
**Duration:** ~1 hour
**Use Case:** Pre-production validation, capacity planning

---

### [TARGET] **Option 4: Master Test Runner (3-6 hours)**
**File:** `run_all_tests.py`  
**Purpose:** Run all test suites with comprehensive reporting

```bash
# Run all tests
python3 testing_scripts/run_all_tests.py

# Run specific test suite
python3 testing_scripts/run_all_tests.py --test-suite quick
python3 testing_scripts/run_all_tests.py --test-suite comprehensive
python3 testing_scripts/run_all_tests.py --test-suite load

# Skip long-running tests
python3 testing_scripts/run_all_tests.py --skip-long-tests
```

**What it runs:**
1. Quick Smoke Test
2. Comprehensive Test Suite
3. Load Testing
4. Quality Assurance Suite
5. Performance Analysis
6. Framework Validation

**Success Criteria:** >80% test suites pass
**Duration:** 3-6 hours depending on options
**Use Case:** Major release validation, production readiness assessment

---

## [TOOL] **Setup Instructions**

### Prerequisites

```bash
# Install Python dependencies
pip install aiohttp requests psutil

# Make scripts executable (Linux/Mac)
chmod +x testing_scripts/quick_test.sh

# Ensure NEO Framework is available
ls neo_framework_orchestrator.py
ls -la neo-core/ neo-parser/ neo-generator/ neo-runner/ neo-ci/
```

### Environment Preparation

```bash
# Option 1: Start services manually
python neo_framework_orchestrator.py start --mode development

# Option 2: Use Docker
docker-compose up -d

# Option 3: Production mode
docker-compose -f docker-compose.prod.yml up -d
```

---

## [STATS] **Test Results & Reporting**

### Output Files

Each test generates detailed reports:

- **Quick Test:** Console output + exit codes
- **Comprehensive Test:** `comprehensive_test_report_YYYYMMDD_HHMMSS.json`
- **Load Test:** `load_test_report.json`
- **Master Runner:** `master_test_report.json`

### Report Structure

```json
{
  "timestamp": "2024-12-02T10:30:00",
  "framework_version": "2.0.0",
  "summary": {
    "total_tests": 25,
    "passed": 23,
    "failed": 2,
    "success_rate": 92.0,
    "grade": "EXCELLENT"
  },
  "detailed_results": [...],
  "recommendations": [...],
  "next_steps": [...]
}
```

### Grade System

- **EXCELLENT:** ≥95% success rate - Production ready
- **GOOD:** ≥85% success rate - Minor issues
- **ACCEPTABLE:** ≥70% success rate - Needs attention
- **NEEDS_IMPROVEMENT:** <70% success rate - Not ready

---

## [TARGET] **Recommended Testing Workflow**

### For Development
```bash
# Daily quick validation
bash testing_scripts/quick_test.sh

# Weekly comprehensive testing
python3 testing_scripts/comprehensive_test.py
```

### For Staging
```bash
# Full validation before production
python3 testing_scripts/run_all_tests.py --test-suite all

# Load testing
python3 testing_scripts/load_test.py --concurrent-users 100
```

### For Production Deployment
```bash
# Complete production readiness check
python3 testing_scripts/run_all_tests.py

# Verify specific performance targets
python3 testing_scripts/load_test.py --test-type both --concurrent-users 200
```

### For CI/CD Integration
```bash
# Fast pipeline validation
python3 testing_scripts/run_all_tests.py --skip-long-tests

# Nightly comprehensive testing
python3 testing_scripts/run_all_tests.py --test-suite all
```

---

## [FIX] **Customization Options**

### Environment Variables

```bash
# Service URLs (if different from defaults)
export NEO_CORE_URL=http://localhost:8000
export NEO_PARSER_URL=http://localhost:8001
export NEO_GENERATOR_URL=http://localhost:8002
export NEO_RUNNER_URL=http://localhost:8003
export NEO_CI_URL=http://localhost:8004

# Test configuration
export TEST_TIMEOUT=300
export LOAD_TEST_USERS=50
export LOAD_TEST_DURATION=300
```

### Command Line Options

```bash
# Load test customization
python3 testing_scripts/load_test.py \
  --test-type both \
  --concurrent-users 100 \
  --duration 600 \
  --requests-per-user 200 \
  --output custom_load_report.json

# Master runner customization
python3 testing_scripts/run_all_tests.py \
  --test-suite comprehensive \
  --load-test-users 75 \
  --output custom_master_report.json
```

---

## 🚨 **Troubleshooting**

### Common Issues

#### 1. Services Not Responding
```bash
# Check service status
python neo_framework_orchestrator.py health

# Restart services
python neo_framework_orchestrator.py restart

# Check Docker containers
docker-compose ps
```

#### 2. Test Script Permissions
```bash
# Make executable (Linux/Mac)
chmod +x testing_scripts/quick_test.sh

# Run with explicit interpreter
bash testing_scripts/quick_test.sh
```

#### 3. Python Dependencies Missing
```bash
# Install required packages
pip install -r requirements.txt

# Or install individually
pip install aiohttp requests psutil
```

#### 4. Load Test Failures
```bash
# Reduce load for testing
python3 testing_scripts/load_test.py --concurrent-users 10

# Check system resources
top
htop
```

### Debug Mode

```bash
# Enable verbose output
export DEBUG=1
python3 testing_scripts/comprehensive_test.py

# Check specific service logs
docker-compose logs neo-core
```

---

## 📈 **Performance Targets**

### Response Time Targets
- **Average:** <1.0 seconds
- **P95:** <2.0 seconds
- **P99:** <5.0 seconds

### Throughput Targets
- **Minimum:** 10 requests/second per service
- **Target:** 50+ requests/second per service
- **Load Test:** Handle 100+ concurrent users

### Resource Usage Targets
- **CPU:** <70% average, <90% peak
- **Memory:** <256MB per service average
- **Success Rate:** >95% under normal load

### System Health Targets
- **Service Availability:** >99.9%
- **Error Rate:** <1% under normal conditions
- **Recovery Time:** <2 minutes after restart

---

## [UPDATE] **Continuous Testing**

### Automated Scheduling

```bash
# Daily quick tests (cron example)
0 8 * * * cd /path/to/neo && bash testing_scripts/quick_test.sh

# Weekly comprehensive tests
0 2 * * 1 cd /path/to/neo && python3 testing_scripts/comprehensive_test.py

# Monthly load tests
0 3 1 * * cd /path/to/neo && python3 testing_scripts/load_test.py
```

### CI/CD Integration

```yaml
# GitHub Actions example
name: NEO Framework Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Quick Test
        run: bash testing_scripts/quick_test.sh
      - name: Comprehensive Test
        run: python3 testing_scripts/comprehensive_test.py
```

---

## 📞 **Support**

### Getting Help

1. **Check logs:** Review test output and service logs
2. **Verify setup:** Ensure all prerequisites are met
3. **Run diagnostics:** Use framework orchestrator health checks
4. **Check documentation:** Review main NEO Framework docs

### Reporting Issues

When reporting test failures, include:
- Test script used and command line arguments
- Complete error output
- System information (OS, Python version)
- Service status and logs
- Generated test reports

---

**NEO Framework v2.0 Testing Scripts** - Ensuring Enterprise-Grade Quality! [START]
