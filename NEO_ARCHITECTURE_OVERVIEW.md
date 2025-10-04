# NEO Framework - Architecture Overview

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        NEO Framework                            │
│                    (Universal Testing Platform)                 │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Core Services Layer                          │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                  │
│  │ NEO-Core    │  │ NEO-Parser  │  │ NEO-Generator│                  │
│  │ (AI Analysis)│  │ (Data Extract)│ │ (Test Gen)  │                  │
│  │ Port: 8000  │  │ Port: 8001  │  │ Port: 8002  │                  │
│  │ (Local)     │  │ (Docker)    │  │ (Local)     │                  │
│  └─────────────┘  └─────────────┘  └─────────────┘                  │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Testing Components                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │                System Testing                               │ │
│  │           (system_testing/)                                 │ │
│  │                                                             │ │
│  │  Purpose: Test NEO Framework Infrastructure                │ │
│  │  Input:   Business Scenarios                               │ │
│  │  Output:  Infrastructure Validation Reports                │ │
│  │                                                             │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │ │
│  │  │ Scenario    │  │ Scenario    │  │ Demo        │        │ │
│  │  │ Manager     │  │ CLI         │  │ Scenarios   │        │ │
│  │  └─────────────┘  └─────────────┘  └─────────────┘        │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │              Enhanced Generator                              │ │
│  │              (white_rabbit/)                                │ │
│  │                                                             │ │
│  │  Purpose: Generate Tests for User Websites                 │ │
│  │  Input:   Website Data + User Requirements                 │ │
│  │  Output:  Ready-to-Run Test Projects                       │ │
│  │                                                             │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │ │
│  │  │ Test        │  │ Browser     │  │ Screenshot  │        │ │
│  │  │ Orchestrator│  │ Logger      │  │ Manager     │        │ │
│  │  └─────────────┘  └─────────────┘  └─────────────┘        │ │
│  │                                                             │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │ │
│  │  │ Allure      │  │ Base Page   │  │ Docker      │        │ │
│  │  │ Integration │  │ with Logging│  │ Integration │        │ │
│  │  └─────────────┘  └─────────────┘  └─────────────┘        │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow

### System Testing Flow
```
Business Scenarios → System Testing → NEO Services → Validation Reports
     │                    │               │                │
     ▼                    ▼               ▼                ▼
┌─────────────┐    ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ User        │    │ Scenario    │  │ NEO-Core    │  │ Infrastructure│
│ Registration│    │ Manager     │  │ NEO-Parser  │  │ Reports      │
│ E-commerce  │    │             │  │ NEO-Generator│  │ Performance  │
│ Data Analysis│   │             │  │ NEO-Runner  │  │ Validation   │
└─────────────┘    └─────────────┘  └─────────────┘  └─────────────┘
```

### Enhanced Generator Flow
```
Website Data → Enhanced Generator → Test Projects → User Tests
     │              │                    │              │
     ▼              ▼                    ▼              ▼
┌─────────────┐ ┌─────────────┐    ┌─────────────┐  ┌─────────────┐
│ Website     │ │ Core Data   │    │ Test        │  │ Unit Tests  │
│ Structure   │ │ Adapter     │    │ Orchestrator│  │ Integration │
│ Elements    │ │ White Rabbit│    │ Page Objects│  │ Load Tests  │
│ APIs        │ │ Manager     │    │ Docker      │  │ Security    │
└─────────────┘ └─────────────┘    └─────────────┘  │ E2E Tests   │
                                                    └─────────────┘
```

## 📊 Component Comparison

| Aspect | System Testing | Enhanced Generator |
|--------|---------------|-------------------|
| **Purpose** | Test NEO Framework | Generate user tests |
| **Input** | Business scenarios | Website data |
| **Output** | Infrastructure reports | Test projects |
| **Location** | `system_testing/` | `white_rabbit/` |
| **Scope** | Framework validation | User website testing |
| **Frequency** | CI/CD, maintenance | Per user request |
| **Dependencies** | All NEO services | Core + Parser + Generator |

## 🎯 Use Cases

### System Testing Use Cases
- ✅ **Infrastructure Validation** - Ensure all NEO services work correctly
- ✅ **Integration Testing** - Test service-to-service communication
- ✅ **Performance Testing** - Validate system performance under load
- ✅ **Regression Testing** - Ensure changes don't break existing functionality
- ✅ **Health Monitoring** - Continuous monitoring of system health

### Enhanced Generator Use Cases
- ✅ **Website Testing** - Generate tests for any website
- ✅ **Test Automation** - Create comprehensive test suites
- ✅ **CI/CD Integration** - Ready-to-run test projects
- ✅ **Quality Assurance** - Ensure website functionality
- ✅ **Regression Testing** - Track website changes over time

## 🚀 Getting Started

### System Testing
```bash
# Navigate to system testing
cd system_testing/

# List available scenarios
python scenario_cli.py list

# Run a scenario
python scenario_cli.py run user_registration_login_flow

# Generate report
python scenario_cli.py report --save
```

### Enhanced Generator
```bash
# Start local services
python start_local.py

# Generate test project
curl -X POST http://localhost:8002/generate-from-enhanced-core \
  -H "Content-Type: application/json" \
  -d '{"project_name": "my_website_tests", ...}'

# Run generated tests
cd white_rabbit/my_website_tests/
docker-compose up --build
```

## 📁 Directory Structure

```
NEO/
├── local_services/           # Core NEO services
│   ├── neo-core/            # AI analysis service
│   ├── neo-parser/          # Website parsing service
│   └── neo-generator/       # Test generation service
├── system_testing/          # Framework infrastructure testing
│   ├── scenario_manager.py  # Scenario orchestration
│   ├── scenario_cli.py      # Command-line interface
│   └── demo_scenarios.py    # Demonstration scenarios
├── white_rabbit/            # Generated test projects
│   └── project_name/        # Individual test projects
├── scripts/                 # Utility scripts
└── docs/                   # Documentation
```

## 🔧 Configuration

### System Testing Configuration
```python
# system_testing/scenario_manager.py
service_urls = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001", 
    "neo-generator": "http://localhost:8002",
    "neo-runner": "http://localhost:8003"
}
```

### Enhanced Generator Configuration
```python
# local_services/neo-generator/main.py
framework_config = {
    "framework_type": "enterprise",
    "testing_frameworks": ["pytest", "selenium"],
    "include_docker": True,
    "include_allure": True,
    "parallel_execution": True
}
```

## 📈 Monitoring & Reporting

### System Testing Reports
- Infrastructure health status
- Service performance metrics
- Integration test results
- Business scenario validation

### Enhanced Generator Reports
- Test execution results
- Allure test reports
- Screenshot galleries
- Performance metrics

---

**NEO Framework - Universal Testing Platform**  
*System Testing + Enhanced Generator = Complete Testing Solution*
