"""
Advanced Performance Monitoring Engine
Comprehensive performance testing with real-time metrics and analysis
"""
import asyncio
import psutil
import time
import json
import requests
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from enum import Enum
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
import threading
import queue
import statistics
from concurrent.futures import ThreadPoolExecutor
import matplotlib.pyplot as plt
import pandas as pd
from prometheus_client import Counter, Histogram, Gauge, start_http_server


class MetricType(Enum):
    RESPONSE_TIME = "response_time"
    THROUGHPUT = "throughput"
    CPU_USAGE = "cpu_usage"
    MEMORY_USAGE = "memory_usage"
    NETWORK_IO = "network_io"
    DISK_IO = "disk_io"
    ERROR_RATE = "error_rate"
    CONCURRENT_USERS = "concurrent_users"


@dataclass
class PerformanceMetric:
    timestamp: float
    metric_type: MetricType
    value: float
    tags: Dict[str, str]
    metadata: Dict[str, Any]


@dataclass
class PerformanceThreshold:
    metric_type: MetricType
    warning_threshold: float
    critical_threshold: float
    unit: str
    description: str


@dataclass
class LoadTestResult:
    test_name: str
    duration: float
    total_requests: int
    successful_requests: int
    failed_requests: int
    average_response_time: float
    p95_response_time: float
    p99_response_time: float
    throughput: float
    error_rate: float
    metrics: List[PerformanceMetric]


class AdvancedPerformanceMonitor:
    """
    Advanced performance monitoring with real-time metrics collection
    """
    
    def __init__(self, options: Dict[str, Any] = None):
        self.options = {
            "metrics_port": 9090,
            "collection_interval": 1.0,
            "enable_prometheus": True,
            "enable_real_time_monitoring": True,
            "enable_alerting": True,
            "thresholds": self._load_default_thresholds(),
            ...options
        }
        
        self.metrics_queue = queue.Queue()
        self.is_monitoring = False
        self.monitoring_thread = None
        self.metrics_buffer = []
        
        # Prometheus metrics
        if self.options["enable_prometheus"]:
            self._setup_prometheus_metrics()
        
        # Performance thresholds
        self.thresholds = self.options["thresholds"]
        
        # Real-time monitoring
        self.real_time_metrics = {}
        self.alert_callbacks = []
        
    def _load_default_thresholds(self) -> List[PerformanceThreshold]:
        """Load default performance thresholds"""
        return [
            PerformanceThreshold(
                metric_type=MetricType.RESPONSE_TIME,
                warning_threshold=1000,
                critical_threshold=3000,
                unit="ms",
                description="API response time"
            ),
            PerformanceThreshold(
                metric_type=MetricType.CPU_USAGE,
                warning_threshold=70.0,
                critical_threshold=90.0,
                unit="%",
                description="CPU usage percentage"
            ),
            PerformanceThreshold(
                metric_type=MetricType.MEMORY_USAGE,
                warning_threshold=80.0,
                critical_threshold=95.0,
                unit="%",
                description="Memory usage percentage"
            ),
            PerformanceThreshold(
                metric_type=MetricType.ERROR_RATE,
                warning_threshold=1.0,
                critical_threshold=5.0,
                unit="%",
                description="Error rate percentage"
            )
        ]
    
    def _setup_prometheus_metrics(self):
        """Setup Prometheus metrics"""
        self.prometheus_metrics = {
            "response_time": Histogram('api_response_time_seconds', 'API response time', ['endpoint', 'method']),
            "request_total": Counter('api_requests_total', 'Total API requests', ['endpoint', 'method', 'status']),
            "cpu_usage": Gauge('system_cpu_usage_percent', 'CPU usage percentage'),
            "memory_usage": Gauge('system_memory_usage_percent', 'Memory usage percentage'),
            "throughput": Gauge('api_throughput_rps', 'API throughput in requests per second', ['endpoint']),
            "error_rate": Gauge('api_error_rate_percent', 'API error rate percentage', ['endpoint'])
        }
    
    async def start_monitoring(self):
        """Start real-time performance monitoring"""
        if self.is_monitoring:
            return
        
        self.is_monitoring = True
        
        # Start Prometheus server
        if self.options["enable_prometheus"]:
            start_http_server(self.options["metrics_port"])
        
        # Start monitoring thread
        self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
        self.monitoring_thread.start()
        
        print(f"Performance monitoring started on port {self.options['metrics_port']}")
    
    async def stop_monitoring(self):
        """Stop performance monitoring"""
        self.is_monitoring = False
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=5)
        
        print("Performance monitoring stopped")
    
    def _monitoring_loop(self):
        """Main monitoring loop"""
        while self.is_monitoring:
            try:
                # Collect system metrics
                self._collect_system_metrics()
                
                # Process queued metrics
                self._process_metrics_queue()
                
                # Check thresholds and trigger alerts
                self._check_thresholds()
                
                time.sleep(self.options["collection_interval"])
                
            except Exception as e:
                print(f"Error in monitoring loop: {e}")
    
    def _collect_system_metrics(self):
        """Collect system performance metrics"""
        try:
            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=None)
            self._record_metric(MetricType.CPU_USAGE, cpu_percent, {"source": "system"})
            
            # Memory usage
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            self._record_metric(MetricType.MEMORY_USAGE, memory_percent, {"source": "system"})
            
            # Disk I/O
            disk_io = psutil.disk_io_counters()
            if disk_io:
                self._record_metric(MetricType.DISK_IO, disk_io.read_bytes, {"type": "read"})
                self._record_metric(MetricType.DISK_IO, disk_io.write_bytes, {"type": "write"})
            
            # Network I/O
            network_io = psutil.net_io_counters()
            if network_io:
                self._record_metric(MetricType.NETWORK_IO, network_io.bytes_sent, {"type": "sent"})
                self._record_metric(MetricType.NETWORK_IO, network_io.bytes_recv, {"type": "received"})
                
        except Exception as e:
            print(f"Error collecting system metrics: {e}")
    
    def _record_metric(self, metric_type: MetricType, value: float, tags: Dict[str, str], metadata: Dict[str, Any] = None):
        """Record a performance metric"""
        metric = PerformanceMetric(
            timestamp=time.time(),
            metric_type=metric_type,
            value=value,
            tags=tags,
            metadata=metadata or {}
        )
        
        # Add to queue for processing
        self.metrics_queue.put(metric)
        
        # Update real-time metrics
        if self.options["enable_real_time_monitoring"]:
            key = f"{metric_type.value}_{json.dumps(tags, sort_keys=True)}"
            self.real_time_metrics[key] = metric
    
    def _process_metrics_queue(self):
        """Process queued metrics"""
        while not self.metrics_queue.empty():
            try:
                metric = self.metrics_queue.get_nowait()
                self.metrics_buffer.append(metric)
                
                # Update Prometheus metrics
                if self.options["enable_prometheus"]:
                    self._update_prometheus_metrics(metric)
                
            except queue.Empty:
                break
            except Exception as e:
                print(f"Error processing metric: {e}")
    
    def _update_prometheus_metrics(self, metric: PerformanceMetric):
        """Update Prometheus metrics"""
        try:
            if metric.metric_type == MetricType.RESPONSE_TIME:
                endpoint = metric.tags.get("endpoint", "unknown")
                method = metric.tags.get("method", "unknown")
                self.prometheus_metrics["response_time"].labels(endpoint=endpoint, method=method).observe(metric.value / 1000.0)
            
            elif metric.metric_type == MetricType.CPU_USAGE:
                self.prometheus_metrics["cpu_usage"].set(metric.value)
            
            elif metric.metric_type == MetricType.MEMORY_USAGE:
                self.prometheus_metrics["memory_usage"].set(metric.value)
                
        except Exception as e:
            print(f"Error updating Prometheus metrics: {e}")
    
    def _check_thresholds(self):
        """Check performance thresholds and trigger alerts"""
        if not self.options["enable_alerting"]:
            return
        
        for threshold in self.thresholds:
            # Get current metric value
            current_value = self._get_current_metric_value(threshold.metric_type)
            
            if current_value is not None:
                if current_value >= threshold.critical_threshold:
                    self._trigger_alert(threshold, current_value, "CRITICAL")
                elif current_value >= threshold.warning_threshold:
                    self._trigger_alert(threshold, current_value, "WARNING")
    
    def _get_current_metric_value(self, metric_type: MetricType) -> Optional[float]:
        """Get current value for a metric type"""
        # Look for the most recent metric of this type
        for metric in reversed(self.metrics_buffer):
            if metric.metric_type == metric_type:
                return metric.value
        return None
    
    def _trigger_alert(self, threshold: PerformanceThreshold, current_value: float, severity: str):
        """Trigger performance alert"""
        alert = {
            "timestamp": time.time(),
            "severity": severity,
            "metric_type": threshold.metric_type.value,
            "current_value": current_value,
            "threshold_value": threshold.warning_threshold if severity == "WARNING" else threshold.critical_threshold,
            "unit": threshold.unit,
            "description": threshold.description
        }
        
        # Call registered alert callbacks
        for callback in self.alert_callbacks:
            try:
                callback(alert)
            except Exception as e:
                print(f"Error in alert callback: {e}")
    
    def add_alert_callback(self, callback):
        """Add alert callback function"""
        self.alert_callbacks.append(callback)
    
    async def measure_api_performance(self, url: str, method: str = "GET", 
                                    headers: Dict[str, str] = None, 
                                    data: Any = None,
                                    iterations: int = 1) -> Dict[str, Any]:
        """Measure API performance"""
        response_times = []
        success_count = 0
        error_count = 0
        
        for i in range(iterations):
            start_time = time.time()
            
            try:
                if method.upper() == "GET":
                    response = requests.get(url, headers=headers, timeout=30)
                elif method.upper() == "POST":
                    response = requests.post(url, headers=headers, json=data, timeout=30)
                elif method.upper() == "PUT":
                    response = requests.put(url, headers=headers, json=data, timeout=30)
                elif method.upper() == "DELETE":
                    response = requests.delete(url, headers=headers, timeout=30)
                else:
                    raise ValueError(f"Unsupported HTTP method: {method}")
                
                end_time = time.time()
                response_time = (end_time - start_time) * 1000  # Convert to milliseconds
                response_times.append(response_time)
                
                # Record metric
                self._record_metric(
                    MetricType.RESPONSE_TIME, 
                    response_time,
                    {"endpoint": url, "method": method, "status": str(response.status_code)}
                )
                
                if response.status_code < 400:
                    success_count += 1
                else:
                    error_count += 1
                    
            except Exception as e:
                error_count += 1
                print(f"Error measuring API performance: {e}")
        
        # Calculate statistics
        if response_times:
            avg_response_time = statistics.mean(response_times)
            p95_response_time = self._calculate_percentile(response_times, 95)
            p99_response_time = self._calculate_percentile(response_times, 99)
            throughput = success_count / (sum(response_times) / 1000) if response_times else 0
        else:
            avg_response_time = p95_response_time = p99_response_time = throughput = 0
        
        error_rate = (error_count / iterations) * 100 if iterations > 0 else 0
        
        return {
            "url": url,
            "method": method,
            "iterations": iterations,
            "success_count": success_count,
            "error_count": error_count,
            "average_response_time": avg_response_time,
            "p95_response_time": p95_response_time,
            "p99_response_time": p99_response_time,
            "throughput": throughput,
            "error_rate": error_rate,
            "response_times": response_times
        }
    
    async def load_test_api(self, url: str, concurrent_users: int, 
                          duration_seconds: int, method: str = "GET",
                          headers: Dict[str, str] = None, 
                          data: Any = None) -> LoadTestResult:
        """Perform load test on API endpoint"""
        start_time = time.time()
        end_time = start_time + duration_seconds
        
        results = []
        success_count = 0
        error_count = 0
        
        def make_request():
            nonlocal success_count, error_count
            request_start = time.time()
            
            try:
                if method.upper() == "GET":
                    response = requests.get(url, headers=headers, timeout=30)
                elif method.upper() == "POST":
                    response = requests.post(url, headers=headers, json=data, timeout=30)
                else:
                    raise ValueError(f"Unsupported method: {method}")
                
                request_end = time.time()
                response_time = (request_end - request_start) * 1000
                results.append(response_time)
                
                if response.status_code < 400:
                    success_count += 1
                else:
                    error_count += 1
                    
            except Exception as e:
                error_count += 1
                print(f"Request error: {e}")
        
        # Run concurrent requests
        with ThreadPoolExecutor(max_workers=concurrent_users) as executor:
            futures = []
            
            while time.time() < end_time:
                # Submit new requests up to concurrent limit
                while len(futures) < concurrent_users and time.time() < end_time:
                    future = executor.submit(make_request)
                    futures.append(future)
                
                # Remove completed futures
                futures = [f for f in futures if not f.done()]
                
                time.sleep(0.1)  # Small delay to prevent overwhelming
            
            # Wait for remaining requests
            for future in futures:
                future.result()
        
        actual_duration = time.time() - start_time
        total_requests = success_count + error_count
        
        # Calculate final metrics
        if results:
            avg_response_time = statistics.mean(results)
            p95_response_time = self._calculate_percentile(results, 95)
            p99_response_time = self._calculate_percentile(results, 99)
            throughput = total_requests / actual_duration
        else:
            avg_response_time = p95_response_time = p99_response_time = throughput = 0
        
        error_rate = (error_count / total_requests) * 100 if total_requests > 0 else 0
        
        # Create performance metrics
        metrics = [
            PerformanceMetric(
                timestamp=start_time,
                metric_type=MetricType.RESPONSE_TIME,
                value=avg_response_time,
                tags={"test_type": "load_test", "endpoint": url},
                metadata={"duration": actual_duration, "concurrent_users": concurrent_users}
            ),
            PerformanceMetric(
                timestamp=start_time,
                metric_type=MetricType.THROUGHPUT,
                value=throughput,
                tags={"test_type": "load_test", "endpoint": url},
                metadata={"duration": actual_duration, "concurrent_users": concurrent_users}
            ),
            PerformanceMetric(
                timestamp=start_time,
                metric_type=MetricType.ERROR_RATE,
                value=error_rate,
                tags={"test_type": "load_test", "endpoint": url},
                metadata={"duration": actual_duration, "concurrent_users": concurrent_users}
            )
        ]
        
        return LoadTestResult(
            test_name=f"load_test_{url}",
            duration=actual_duration,
            total_requests=total_requests,
            successful_requests=success_count,
            failed_requests=error_count,
            average_response_time=avg_response_time,
            p95_response_time=p95_response_time,
            p99_response_time=p99_response_time,
            throughput=throughput,
            error_rate=error_rate,
            metrics=metrics
        )
    
    async def monitor_browser_performance(self, driver: WebDriver, test_name: str) -> Dict[str, Any]:
        """Monitor browser performance during test execution"""
        performance_data = {
            "test_name": test_name,
            "start_time": time.time(),
            "navigation_timing": {},
            "resource_timing": {},
            "memory_usage": {},
            "cpu_usage": []
        }
        
        try:
            # Get navigation timing
            nav_timing = driver.execute_script("""
                var timing = performance.timing;
                return {
                    navigationStart: timing.navigationStart,
                    loadEventEnd: timing.loadEventEnd,
                    domContentLoadedEventEnd: timing.domContentLoadedEventEnd,
                    responseStart: timing.responseStart,
                    responseEnd: timing.responseEnd
                };
            """)
            performance_data["navigation_timing"] = nav_timing
            
            # Get resource timing
            resource_timing = driver.execute_script("""
                var resources = performance.getEntriesByType('resource');
                return resources.map(r => ({
                    name: r.name,
                    duration: r.duration,
                    transferSize: r.transferSize,
                    responseTime: r.responseEnd - r.responseStart
                }));
            """)
            performance_data["resource_timing"] = resource_timing
            
            # Monitor memory usage
            memory_info = driver.execute_script("""
                if (performance.memory) {
                    return {
                        usedJSHeapSize: performance.memory.usedJSHeapSize,
                        totalJSHeapSize: performance.memory.totalJSHeapSize,
                        jsHeapSizeLimit: performance.memory.jsHeapSizeLimit
                    };
                }
                return null;
            """)
            performance_data["memory_usage"] = memory_info
            
            # Record browser performance metrics
            if nav_timing:
                load_time = nav_timing["loadEventEnd"] - nav_timing["navigationStart"]
                self._record_metric(
                    MetricType.RESPONSE_TIME,
                    load_time,
                    {"source": "browser", "test": test_name},
                    {"navigation_timing": nav_timing}
                )
            
        except Exception as e:
            print(f"Error monitoring browser performance: {e}")
            performance_data["error"] = str(e)
        
        performance_data["end_time"] = time.time()
        return performance_data
    
    def _calculate_percentile(self, values: List[float], percentile: int) -> float:
        """Calculate percentile of values"""
        if not values:
            return 0.0
        
        sorted_values = sorted(values)
        index = int((percentile / 100.0) * len(sorted_values))
        index = min(index, len(sorted_values) - 1)
        
        return sorted_values[index]
    
    def generate_performance_report(self, results: List[LoadTestResult]) -> str:
        """Generate comprehensive performance report"""
        try:
            report_data = {
                "summary": {
                    "total_tests": len(results),
                    "total_requests": sum(r.total_requests for r in results),
                    "total_successful": sum(r.successful_requests for r in results),
                    "total_failed": sum(r.failed_requests for r in results),
                    "average_response_time": statistics.mean([r.average_response_time for r in results]) if results else 0,
                    "average_throughput": statistics.mean([r.throughput for r in results]) if results else 0,
                    "average_error_rate": statistics.mean([r.error_rate for r in results]) if results else 0
                },
                "test_results": [asdict(result) for result in results],
                "recommendations": self._generate_recommendations(results)
            }
            
            # Save report
            report_path = f"performance_report_{int(time.time())}.json"
            with open(report_path, 'w') as f:
                json.dump(report_data, f, indent=2)
            
            # Generate charts
            self._generate_performance_charts(results)
            
            return report_path
            
        except Exception as e:
            print(f"Error generating performance report: {e}")
            return ""
    
    def _generate_recommendations(self, results: List[LoadTestResult]) -> List[str]:
        """Generate performance optimization recommendations"""
        recommendations = []
        
        for result in results:
            if result.average_response_time > 2000:
                recommendations.append(f"High response time detected for {result.test_name}: {result.average_response_time:.2f}ms. Consider optimizing backend performance.")
            
            if result.error_rate > 5:
                recommendations.append(f"High error rate for {result.test_name}: {result.error_rate:.2f}%. Investigate and fix error causes.")
            
            if result.throughput < 10:
                recommendations.append(f"Low throughput for {result.test_name}: {result.throughput:.2f} req/s. Consider scaling infrastructure.")
        
        return recommendations
    
    def _generate_performance_charts(self, results: List[LoadTestResult]):
        """Generate performance visualization charts"""
        try:
            # Response time chart
            plt.figure(figsize=(12, 8))
            
            test_names = [r.test_name for r in results]
            response_times = [r.average_response_time for r in results]
            throughputs = [r.throughput for r in results]
            error_rates = [r.error_rate for r in results]
            
            # Create subplots
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
            
            # Response time
            ax1.bar(test_names, response_times)
            ax1.set_title('Average Response Time')
            ax1.set_ylabel('Response Time (ms)')
            ax1.tick_params(axis='x', rotation=45)
            
            # Throughput
            ax2.bar(test_names, throughputs)
            ax2.set_title('Throughput')
            ax2.set_ylabel('Requests/Second')
            ax2.tick_params(axis='x', rotation=45)
            
            # Error rate
            ax3.bar(test_names, error_rates)
            ax3.set_title('Error Rate')
            ax3.set_ylabel('Error Rate (%)')
            ax3.tick_params(axis='x', rotation=45)
            
            # Combined metrics
            ax4.plot(test_names, response_times, 'o-', label='Response Time (ms)')
            ax4_twin = ax4.twinx()
            ax4_twin.plot(test_names, throughputs, 's-', color='red', label='Throughput (req/s)')
            ax4.set_title('Response Time vs Throughput')
            ax4.set_ylabel('Response Time (ms)')
            ax4_twin.set_ylabel('Throughput (req/s)')
            ax4.tick_params(axis='x', rotation=45)
            
            plt.tight_layout()
            plt.savefig('performance_charts.png', dpi=300, bbox_inches='tight')
            plt.close()
            
        except Exception as e:
            print(f"Error generating performance charts: {e}")
    
    def get_real_time_metrics(self) -> Dict[str, Any]:
        """Get current real-time metrics"""
        return {
            "timestamp": time.time(),
            "metrics": {k: asdict(v) for k, v in self.real_time_metrics.items()},
            "buffer_size": len(self.metrics_buffer)
        }
    
    def export_metrics(self, file_path: str):
        """Export all collected metrics to file"""
        try:
            export_data = {
                "export_timestamp": time.time(),
                "options": self.options,
                "thresholds": [asdict(t) for t in self.thresholds],
                "metrics": [asdict(m) for m in self.metrics_buffer]
            }
            
            with open(file_path, 'w') as f:
                json.dump(export_data, f, indent=2)
                
            print(f"Metrics exported to {file_path}")
            
        except Exception as e:
            print(f"Error exporting metrics: {e}")
