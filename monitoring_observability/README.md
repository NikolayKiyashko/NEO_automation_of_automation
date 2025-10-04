# NEO Framework - Advanced Monitoring & Observability

Comprehensive monitoring, logging, and observability system for enterprise applications.

## [START] Features

### **[STATS] Metric Collection**
- **System Metrics** - CPU, Memory, Disk, Network I/O
- **Application Metrics** - Response times, Error rates, Service status
- **Network Metrics** - Latency, Connection failures, Throughput
- **Database Metrics** - Connection counts, Query times, Performance
- **Custom Metrics** - User-defined metrics and measurements

### **🚨 Alert Management**
- **Threshold Alerts** - Configurable threshold-based alerts
- **Anomaly Detection** - AI-powered anomaly detection
- **Pattern Recognition** - Pattern-based alert rules
- **Severity Levels** - Critical, High, Medium, Low, Info
- **Alert Lifecycle** - Firing, Resolved, Acknowledged states

### **🏥 Service Health Monitoring**
- **Health Checks** - Automated service health validation
- **Uptime Tracking** - Service availability monitoring
- **Response Time** - Performance measurement
- **Error Rate** - Failure rate tracking
- **Dependency Monitoring** - Service dependency health

### **📈 Dashboards & Visualization**
- **System Dashboard** - Infrastructure metrics
- **Application Dashboard** - Service performance
- **Business Dashboard** - Business-critical metrics
- **Custom Dashboards** - User-defined dashboards
- **Real-time Updates** - Live data visualization

### **[INFO] Reporting & Analytics**
- **Comprehensive Reports** - Detailed monitoring reports
- **Trend Analysis** - Historical data analysis
- **Performance Insights** - Performance recommendations
- **Capacity Planning** - Resource utilization analysis
- **SLA Monitoring** - Service level agreement tracking

### **[FIX] CLI Interface**
- **Start/Stop Monitoring** - Control monitoring system
- **View Metrics** - Browse collected metrics
- **Manage Alerts** - Alert configuration and management
- **Health Status** - Service health information
- **Generate Reports** - Create monitoring reports
- **Live Monitoring** - Real-time monitoring display

## 📁 File Structure

```
monitoring_observability/
├── monitoring_manager.py      # Core monitoring management logic
├── monitoring_cli.py          # Command-line interface
├── demo_monitoring.py         # Demonstration script
└── README.md                 # This documentation
```

## [START] Quick Start

### **1. Start Monitoring**
```bash
python monitoring_cli.py start --interval 30 --duration 60
```

### **2. View Metrics**
```bash
python monitoring_cli.py metrics --service neo-core --limit 10
```

### **3. Check Alerts**
```bash
python monitoring_cli.py alerts --status firing --severity critical
```

### **4. View Service Health**
```bash
python monitoring_cli.py health --service neo-core
```

### **5. Generate Dashboard**
```bash
python monitoring_cli.py dashboard --type system --save
```

### **6. Generate Report**
```bash
python monitoring_cli.py report --save
```

## [STATS] Metric Types

### **System Metrics**
- **cpu_usage_percent** - CPU utilization percentage
- **memory_usage_percent** - Memory utilization percentage
- **disk_usage_percent** - Disk utilization percentage
- **network_bytes_sent** - Network bytes sent
- **network_bytes_recv** - Network bytes received

### **Application Metrics**
- **response_time_ms** - Service response time
- **service_status** - Service availability (1=up, 0=down)
- **error_rate_percent** - Error rate percentage
- **request_count** - Total request count
- **active_connections** - Active connection count

### **Network Metrics**
- **network_latency_ms** - Network latency
- **connection_failures** - Connection failure count
- **throughput_mbps** - Network throughput
- **packet_loss_percent** - Packet loss percentage

### **Database Metrics**
- **database_connections** - Active database connections
- **database_query_time_ms** - Database query time
- **database_errors** - Database error count
- **cache_hit_rate** - Cache hit rate percentage

## 🚨 Alert Rules

### **Predefined Alert Rules**
- **high_cpu_usage** - CPU usage above 80%
- **high_memory_usage** - Memory usage above 85%
- **high_disk_usage** - Disk usage above 90%
- **service_down** - Service is down
- **high_response_time** - Response time above 5 seconds
- **high_error_rate** - Error rate above 5%
- **network_latency** - Network latency above 1 second
- **connection_failures** - Too many connection failures

### **Alert Severity Levels**
- **CRITICAL** - Immediate attention required
- **HIGH** - High priority issue
- **MEDIUM** - Medium priority issue
- **LOW** - Low priority issue
- **INFO** - Informational alert

## [FIX] CLI Commands

### **Start Monitoring**
```bash
python monitoring_cli.py start [--interval <seconds>] [--duration <seconds>]
```
- `--interval`: Monitoring interval in seconds (default: 30)
- `--duration`: Monitoring duration in seconds (0 = infinite)

### **Stop Monitoring**
```bash
python monitoring_cli.py stop
```

### **View Metrics**
```bash
python monitoring_cli.py metrics [--metric-name <name>] [--service <service>] [--limit <number>]
```
- `--metric-name`: Filter by metric name
- `--service`: Filter by service
- `--limit`: Limit number of results (default: 50)

### **View Alerts**
```bash
python monitoring_cli.py alerts [--status <status>] [--severity <severity>] [--service <service>]
```
- `--status`: Filter by alert status (firing, resolved)
- `--severity`: Filter by alert severity
- `--service`: Filter by service

### **View Service Health**
```bash
python monitoring_cli.py health [--service <service>]
```
- `--service`: Show specific service health

### **Generate Dashboard**
```bash
python monitoring_cli.py dashboard --type <type> [--save]
```
- `--type`: Dashboard type (system, application, business)
- `--save`: Save dashboard to file

### **Generate Report**
```bash
python monitoring_cli.py report [--save]
```
- `--save`: Save report to file

### **Add Alert Rule**
```bash
python monitoring_cli.py add-rule --rule-id <id> --metric-name <name> --threshold <value> --severity <level> --description <text> --service <service>
```

### **Test Alert Rule**
```bash
python monitoring_cli.py test-alert --rule-id <id>
```

### **Live Monitoring**
```bash
python monitoring_cli.py live [--interval <seconds>] [--duration <seconds>]
```
- `--interval`: Update interval in seconds (default: 5)
- `--duration`: Monitoring duration in seconds (0 = infinite)

### **Cleanup Data**
```bash
python monitoring_cli.py cleanup [--days <number>]
```
- `--days`: Keep data newer than this many days (default: 7)

## 📈 Dashboard Types

### **System Dashboard**
- CPU usage graphs
- Memory utilization charts
- Disk usage indicators
- Network I/O metrics
- System resource trends

### **Application Dashboard**
- Service health status
- Response time graphs
- Error rate charts
- Request volume trends
- Performance metrics

### **Business Dashboard**
- System uptime
- Performance indicators
- Active alerts
- SLA compliance
- Business metrics

## 🏥 Service Health Monitoring

### **Health Check Types**
- **HTTP Health Checks** - REST API endpoint checks
- **Database Health Checks** - Database connectivity
- **Dependency Checks** - External service dependencies
- **Custom Health Checks** - User-defined checks

### **Health Status Levels**
- **HEALTHY** - Service is operating normally
- **DEGRADED** - Service is partially functional
- **UNHEALTHY** - Service is not functioning
- **UNKNOWN** - Health status cannot be determined

### **Health Metrics**
- **Uptime Percentage** - Service availability
- **Response Time** - Average response time
- **Error Rate** - Percentage of failed requests
- **Last Check** - Timestamp of last health check

## [STATS] Data Management

### **Database Schema**
- **metrics** - Store monitoring metrics
- **alerts** - Store alert information
- **service_health** - Store service health status
- **logs** - Store log entries

### **Data Retention**
- **Metrics** - 24 hours (configurable)
- **Alerts** - Indefinite (with status tracking)
- **Service Health** - 24 hours (configurable)
- **Logs** - 24 hours (configurable)

### **Data Cleanup**
- Automatic cleanup of old data
- Configurable retention periods
- Database optimization
- Storage management

## [TARGET] Best Practices

### **1. Metric Collection**
- Collect relevant metrics for your use case
- Use appropriate metric types (counter, gauge, histogram)
- Add meaningful labels and metadata
- Set appropriate collection intervals

### **2. Alert Configuration**
- Set realistic thresholds
- Use appropriate severity levels
- Avoid alert fatigue
- Implement alert escalation

### **3. Dashboard Design**
- Focus on key metrics
- Use appropriate visualizations
- Keep dashboards simple and clear
- Update dashboards regularly

### **4. Health Monitoring**
- Implement comprehensive health checks
- Monitor dependencies
- Set up proper alerting
- Track SLA compliance

### **5. Data Management**
- Configure appropriate retention periods
- Regular data cleanup
- Monitor storage usage
- Optimize database performance

## [START] Demo

Run the demonstration script:

```bash
python demo_monitoring.py
```

This will showcase:
- Basic monitoring capabilities
- Metric collection
- Service health monitoring
- Alert system
- Dashboard generation
- Report generation
- Live monitoring
- Metric analysis
- Alert management
- Data management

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

### **Alert Rules**
```python
alert_rules = {
    "high_cpu_usage": {
        "metric_name": "cpu_usage_percent",
        "threshold": 80.0,
        "severity": AlertSeverity.HIGH,
        "description": "CPU usage is above 80%",
        "service": "system"
    }
}
```

### **Monitoring Intervals**
- **System Metrics** - 30 seconds
- **Application Metrics** - 30 seconds
- **Network Metrics** - 60 seconds
- **Database Metrics** - 120 seconds

## [FIX] Troubleshooting

### **Common Issues**

1. **Service Unavailable**
   - Check if NEO services are running
   - Verify service URLs in configuration
   - Check network connectivity

2. **High Alert Volume**
   - Adjust alert thresholds
   - Implement alert suppression
   - Review alert rules

3. **Performance Issues**
   - Increase monitoring intervals
   - Reduce metric collection
   - Optimize database queries

4. **Data Storage**
   - Adjust retention periods
   - Clean up old data
   - Monitor storage usage

### **Debug Mode**

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📈 Future Enhancements

- **Machine Learning** - AI-powered anomaly detection
- **Advanced Analytics** - Statistical analysis and forecasting
- **Custom Visualizations** - User-defined charts and graphs
- **Integration APIs** - Third-party system integration
- **Mobile App** - Mobile monitoring interface
- **Real-time Streaming** - Live data streaming
- **Advanced Alerting** - Complex alert rules and workflows
- **Performance Optimization** - Enhanced performance monitoring

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add your monitoring enhancement
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is part of the NEO Framework and follows the same licensing terms.

---

**NEO Framework - Advanced Monitoring & Observability**  
*Comprehensive monitoring, logging, and observability system*
