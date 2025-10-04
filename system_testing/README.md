# NEO Framework - System Testing & Infrastructure Validation

**SYSTEM TESTING** - Advanced business scenario testing and validation system for NEO Framework infrastructure and services.

> **⚠️ IMPORTANT**: This is **NOT** the same as Enhanced Generator!
> - **System Testing** → Tests the NEO Framework infrastructure itself
> - **Enhanced Generator** → Generates tests for user websites

## 🏗️ Architecture Overview

### **System Testing vs Enhanced Generator**

| Component | Purpose | Input | Output | Location |
|-----------|---------|-------|--------|----------|
| **System Testing** | Test NEO Framework infrastructure | Business scenarios | Infrastructure validation reports | `system_testing/` |
| **Enhanced Generator** | Generate tests for user websites | Website data + user requirements | Ready-to-run test projects | `white_rabbit/` |

### **System Testing Workflow**
```
Business Scenarios → System Testing → NEO Services → Validation Reports
```

### **Enhanced Generator Workflow**
```
Website Data → Enhanced Generator → Test Projects → User Tests
```

## [START] Features

### **[INFO] Business Scenario Types**
- **User Registration & Login Flow** - Complete user onboarding process
- **E-commerce Purchase Flow** - End-to-end shopping experience
- **Data Analysis Flow** - Complex data processing and analysis
- **Error Recovery Flow** - System resilience and recovery testing
- **Performance Under Load Flow** - Load testing and performance validation

### **[TOOL] Advanced Capabilities**
- **Step Dependencies** - Define complex step relationships
- **Data Extraction** - Extract and share data between steps
- **Parallel Execution** - Run independent steps concurrently
- **Retry Logic** - Automatic retry with configurable attempts
- **Validation Rules** - Custom validation for each step
- **Business Value Scoring** - Measure scenario business impact (0-100)
- **Performance Metrics** - Track execution times and resource usage
- **Error Recovery** - Graceful handling of failures
- **Comprehensive Reporting** - Detailed analysis and recommendations

### **[FIX] CLI Interface**
- **List Scenarios** - View all available scenarios
- **Run Scenarios** - Execute individual scenarios or suites
- **Monitor Execution** - Real-time scenario monitoring
- **Compare Results** - Compare scenario performance
- **Validate Configuration** - Check scenario configuration
- **Generate Reports** - Comprehensive analysis reports

## 📁 File Structure

```
e2e_scenarios/
├── scenario_manager.py      # Core scenario management logic
├── scenario_cli.py          # Command-line interface
├── demo_scenarios.py        # Demonstration script
└── README.md               # This documentation
```

## [START] Quick Start

### **1. List Available Scenarios**
```bash
python scenario_cli.py list
```

### **2. Run a Scenario (Dry Run)**
```bash
python scenario_cli.py run user_registration_login_flow --dry-run
```

### **3. Run a Scenario Suite**
```bash
python scenario_cli.py suite basic --dry-run
```

### **4. Generate Report**
```bash
python scenario_cli.py report --save
```

### **5. Monitor Scenarios**
```bash
python scenario_cli.py monitor --duration 60 --interval 5
```

## [STATS] Scenario Types

### **User Registration & Login Flow**
- **Purpose**: Test complete user onboarding process
- **Steps**: 5 steps
- **Duration**: ~3 minutes
- **Services**: neo-core, neo-generator, neo-parser, neo-runner
- **Business Value**: High (user acquisition)

### **E-commerce Purchase Flow**
- **Purpose**: Test end-to-end shopping experience
- **Steps**: 5 steps
- **Duration**: ~5 minutes
- **Services**: neo-parser, neo-generator, neo-runner, neo-ci, neo-core
- **Business Value**: Very High (revenue generation)

### **Data Analysis Flow**
- **Purpose**: Test complex data processing workflows
- **Steps**: 5 steps
- **Duration**: ~10 minutes
- **Services**: neo-parser, neo-generator, neo-runner, neo-ci, neo-core
- **Business Value**: High (data insights)

### **Error Recovery Flow**
- **Purpose**: Test system resilience and recovery
- **Steps**: 5 steps
- **Duration**: ~4 minutes
- **Services**: neo-parser, neo-core, neo-ci, neo-runner, neo-generator
- **Business Value**: Critical (system reliability)

### **Performance Under Load Flow**
- **Purpose**: Test system performance under load
- **Steps**: 5 steps
- **Duration**: ~15 minutes
- **Services**: neo-core, neo-generator, neo-runner, neo-parser
- **Business Value**: High (scalability)

## [FIX] CLI Commands

### **List Scenarios**
```bash
python scenario_cli.py list
```
Shows all available scenarios with details.

### **Run Scenario**
```bash
python scenario_cli.py run <scenario_id> [--dry-run] [--save]
```
- `--dry-run`: Simulate without actual requests
- `--save`: Save results to JSON file

### **Show Results**
```bash
python scenario_cli.py results [--scenario-id <id>]
```
Display scenario execution results.

### **Generate Report**
```bash
python scenario_cli.py report [--save]
```
Generate comprehensive scenario analysis report.

### **Run Suite**
```bash
python scenario_cli.py suite <suite_name> [--dry-run]
```
Available suites:
- `basic`: User registration + E-commerce
- `comprehensive`: All scenarios except performance
- `extreme`: All scenarios including performance

### **Monitor Scenarios**
```bash
python scenario_cli.py monitor [--duration <seconds>] [--interval <seconds>]
```
Real-time monitoring of scenario execution.

### **Compare Scenarios**
```bash
python scenario_cli.py compare <scenario_id1>,<scenario_id2>,...
```
Compare performance of multiple scenarios.

### **Validate Scenario**
```bash
python scenario_cli.py validate <scenario_id>
```
Validate scenario configuration and dependencies.

## 📈 Business Value Scoring

The system calculates a **Business Value Score** (0-100) based on:

### **Base Score (0-100)**
- **Completion Rate**: Percentage of steps completed successfully
- **Scenario Type Bonus**: Additional points based on business importance
- **Error Penalty**: Deduction for failed steps

### **Scenario Type Bonuses**
- **User Registration**: +10 points
- **E-commerce Purchase**: +15 points
- **Data Analysis**: +20 points
- **Error Recovery**: +25 points
- **Performance Under Load**: +30 points

### **Score Interpretation**
- **90-100**: Excellent business value
- **70-89**: Good business value
- **50-69**: Fair business value (needs improvement)
- **0-49**: Poor business value (requires attention)

## [UPDATE] Step Dependencies

Scenarios support complex step dependencies:

```python
ScenarioStep(
    id="step_3",
    name="Process Payment",
    dependencies=["step_1", "step_2"],  # Depends on steps 1 and 2
    # ... other configuration
)
```

## [STATS] Data Extraction

Steps can extract and share data:

```python
ScenarioStep(
    id="step_2",
    name="Generate User Data",
    data_extraction={
        "user_credentials": "data.generated_tests",
        "test_data": "data.test_plan"
    }
)
```

## [START] Parallel Execution

Enable parallel execution for independent steps:

```python
BusinessScenario(
    id="data_analysis_flow",
    parallel_execution=True,  # Enable parallel execution
    # ... other configuration
)
```

## [INFO] Validation Rules

Define custom validation for each step:

```python
ScenarioStep(
    id="step_1",
    name="Validate Response",
    validation_rules=[
        {"field": "status_code", "expected": 200},
        {"field": "data.success", "expected": True}
    ]
)
```

## [FIX] Configuration

### **Service URLs**
```python
service_urls = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001",
    "neo-generator": "http://localhost:8002",
    "neo-runner": "http://localhost:8003",
    "neo-ci": "http://localhost:8004"
}
```

### **Step Configuration**
```python
ScenarioStep(
    id="step_1",
    name="API Call",
    service="neo-core",
    endpoint="/health",
    method="GET",
    expected_status=200,
    timeout=30,
    retry_count=3
)
```

## [STATS] Performance Metrics

The system tracks various performance metrics:

- **Total Execution Time**: Overall scenario duration
- **Average Step Time**: Mean step execution time
- **Max/Min Step Time**: Step execution time bounds
- **Success Rate**: Percentage of successful steps
- **Error Rate**: Percentage of failed steps

## [TARGET] Best Practices

### **1. Scenario Design**
- Keep scenarios focused on specific business workflows
- Use clear, descriptive step names
- Define appropriate timeouts and retry counts
- Leverage step dependencies for complex workflows

### **2. Data Management**
- Extract relevant data for use in subsequent steps
- Use meaningful data extraction keys
- Validate extracted data before use

### **3. Error Handling**
- Implement appropriate retry logic
- Define clear error messages
- Use validation rules to catch issues early

### **4. Performance**
- Enable parallel execution where possible
- Set appropriate timeouts
- Monitor resource usage during execution

### **5. Reporting**
- Generate regular reports to track trends
- Use business value scores to prioritize improvements
- Monitor scenario execution patterns

## [START] Demo

Run the demonstration script:

```bash
python demo_scenarios.py
```

This will showcase:
- Basic scenario execution
- Scenario suites
- Monitoring capabilities
- Analysis and reporting
- Advanced features
- Validation and comparison

## [FIX] Troubleshooting

### **Common Issues**

1. **Service Unavailable**
   - Check if NEO services are running
   - Verify service URLs in configuration
   - Check network connectivity

2. **Step Dependencies**
   - Ensure all dependency steps exist
   - Check for circular dependencies
   - Validate step execution order

3. **Timeout Errors**
   - Increase timeout values for slow operations
   - Check service performance
   - Consider parallel execution

4. **Data Extraction Failures**
   - Verify data extraction paths
   - Check response structure
   - Validate data types

### **Debug Mode**

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📈 Future Enhancements

- **Visual Scenario Builder**: GUI for creating scenarios
- **Scenario Templates**: Pre-built scenario templates
- **Integration Testing**: Cross-service integration scenarios
- **Load Testing**: Scenario-based load testing
- **AI-Powered Optimization**: AI-driven scenario optimization
- **Real-time Dashboards**: Live scenario monitoring
- **Scenario Versioning**: Version control for scenarios
- **Team Collaboration**: Multi-user scenario development

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add your scenario or enhancement
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is part of the NEO Framework and follows the same licensing terms.

---

**NEO Framework - End-to-End Business Scenarios Testing**  
*Advanced business scenario testing and validation system*
