# NEO Framework - Chaos Engineering Module

Advanced fault tolerance and resilience testing system for the NEO Framework.

## 🔥 Overview

The Chaos Engineering module provides comprehensive testing capabilities to ensure system resilience and fault tolerance. It simulates various failure scenarios and monitors system behavior to identify weaknesses and improve reliability.

## [START] Features

### Core Capabilities
- **Service Restart Testing** - Test service recovery after restarts
- **Resource Pressure Testing** - Simulate high CPU and memory usage
- **Network Chaos** - Test behavior under network latency and packet loss
- **Container Chaos** - Randomly kill containers to test auto-recovery
- **Cascade Failure Testing** - Simulate cascading failures across services
- **Automated Recovery** - Test and validate recovery mechanisms

### Advanced Features
- **Scheduled Experiments** - Run chaos experiments on schedule
- **Health-Based Chaos** - Trigger experiments based on system health
- **Load-Based Chaos** - Run experiments under high system load
- **Continuous Chaos** - Run random experiments continuously
- **Comprehensive Reporting** - Detailed analysis and recommendations

## 📁 Module Structure

```
chaos_engineering/
├── chaos_manager.py          # Core chaos management
├── chaos_cli.py             # Command-line interface
├── chaos_integration.py     # Framework integration
├── demo_chaos.py           # Demonstration script
└── README.md               # This file
```

## [TOOL] Installation

The chaos engineering module requires additional dependencies:

```bash
pip install psutil docker
```

## [TARGET] Quick Start

### 1. List Available Experiments

```bash
python chaos_engineering/chaos_cli.py list
```

### 2. Run a Simple Experiment (Dry Run)

```bash
python chaos_engineering/chaos_cli.py run service_restart_neo_core --dry-run
```

### 3. Run an Actual Experiment

```bash
python chaos_engineering/chaos_cli.py run service_restart_neo_core
```

### 4. Run a Chaos Suite

```bash
python chaos_engineering/chaos_cli.py suite basic --dry-run
```

### 5. Monitor System Health

```bash
python chaos_engineering/chaos_cli.py monitor --duration 60 --interval 5
```

### 6. Generate Report

```bash
python chaos_engineering/chaos_cli.py report --save
```

## 🧪 Available Experiments

### Service Restart Experiments
- **service_restart_neo_core** - Restart NEO Core service
- **service_restart_all** - Restart all NEO services simultaneously

### Resource Pressure Experiments
- **memory_pressure_high** - Simulate high memory usage
- **cpu_pressure_spike** - Simulate high CPU usage

### Network Chaos Experiments
- **network_latency_high** - Simulate high network latency
- **network_packet_loss** - Simulate packet loss

### Container Chaos Experiments
- **container_kill_random** - Randomly kill containers

### Cascade Failure Experiments
- **cascade_failure_core_down** - Simulate core service failure

## [STATS] Experiment Suites

### Basic Suite
- Service restart testing
- Memory pressure testing

### Comprehensive Suite
- All basic tests
- CPU pressure testing
- Network latency testing

### Extreme Suite
- All comprehensive tests
- Container kill testing
- Cascade failure testing

## [FIX] Configuration

### Experiment Configuration

Each experiment can be configured with:

```python
experiment = ChaosExperiment(
    id="custom_experiment",
    name="Custom Chaos Test",
    description="Custom chaos experiment",
    chaos_type=ChaosType.SERVICE_RESTART,
    target_services=["neo-core"],
    duration=30,  # seconds
    intensity=0.5,  # 0.0 to 1.0
    recovery_time=10,  # seconds
    auto_recovery=True,
    success_criteria={
        "max_downtime": 15,
        "recovery_success_rate": 0.95
    }
)
```

### Auto-Chaos Configuration

```python
chaos_integration = ChaosIntegration()
chaos_integration.enable_auto_chaos({
    "daily": ["service_restart_neo_core", "memory_pressure_high"],
    "weekly": ["service_restart_all", "cascade_failure_core_down"],
    "interval_hours": 24
})
```

## 📈 Monitoring and Reporting

### Real-time Monitoring

```python
# Monitor system health
health = chaos_manager.system_monitor.get_system_health()
print(f"Healthy services: {health['healthy_services']}/{health['total_services']}")
```

### Generate Reports

```python
# Generate comprehensive report
report = chaos_manager.generate_chaos_report()
print(f"Success rate: {report['success_rate']:.1%}")
```

### Export Data

```python
# Export all chaos data
chaos_integration.export_chaos_data("chaos_data.json")
```

## 🎭 Demo Script

Run the comprehensive demo:

```bash
python chaos_engineering/demo_chaos.py
```

This will demonstrate:
- Basic chaos experiments
- Experiment suites
- Integration features
- Monitoring capabilities
- Reporting features

## 🔒 Safety Features

### Dry Run Mode
All experiments can be run in dry-run mode for safety:

```bash
python chaos_engineering/chaos_cli.py run <experiment_id> --dry-run
```

### Auto-Recovery
Experiments include automatic recovery mechanisms to restore system state.

### Health Checks
Pre and post-experiment health checks ensure system stability.

## [INFO] Best Practices

### 1. Start with Dry Runs
Always test experiments in dry-run mode first.

### 2. Use Appropriate Intensity
Start with low intensity (0.1-0.3) and gradually increase.

### 3. Monitor System Health
Keep an eye on system metrics during experiments.

### 4. Schedule Experiments
Run experiments during low-traffic periods.

### 5. Document Results
Keep detailed records of experiment results and learnings.

## 🚨 Troubleshooting

### Common Issues

1. **Docker Not Available**
   - Install Docker or use dry-run mode
   - Check Docker daemon status

2. **Permission Denied**
   - Run with appropriate permissions
   - Check Docker access rights

3. **Service Unavailable**
   - Ensure NEO services are running
   - Check service health endpoints

4. **Experiment Fails**
   - Check experiment prerequisites
   - Verify target services are available

### Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🔮 Future Enhancements

- **Machine Learning Integration** - AI-powered experiment selection
- **Custom Chaos Types** - User-defined chaos scenarios
- **Real-time Dashboards** - Web-based monitoring interface
- **Integration with CI/CD** - Automated chaos testing in pipelines
- **Cloud Chaos** - Cloud-specific failure scenarios

## 📚 API Reference

### ChaosManager Class

```python
chaos_manager = ChaosManager()

# Add experiment
chaos_manager.add_experiment(experiment)

# Run experiment
result = chaos_manager.run_experiment(experiment_id, dry_run=False)

# Get results
results = chaos_manager.get_experiment_results()

# Generate report
report = chaos_manager.generate_chaos_report()
```

### ChaosIntegration Class

```python
chaos_integration = ChaosIntegration()

# Enable auto-chaos
chaos_integration.enable_auto_chaos()

# Schedule experiment
chaos_integration.schedule_experiment(experiment_id, "now")

# Generate dashboard data
dashboard_data = chaos_integration.generate_chaos_dashboard_data()
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add your chaos experiments
4. Test thoroughly
5. Submit a pull request

## 📄 License

This module is part of the NEO Framework and follows the same license terms.

---

**🔥 Happy Chaos Engineering! 🔥**

*Remember: The goal is not to break things, but to make them more resilient.*
