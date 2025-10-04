"""
NEO Framework - Performance Profiler
Advanced performance profiling and optimization system
"""

import time
import psutil
import threading
import asyncio
import statistics
from typing import Dict, Any, List, Optional, Callable
from dataclasses import dataclass, asdict
from pathlib import Path
import json
import requests
import concurrent.futures
from datetime import datetime, timedelta
import cProfile
import pstats
import tracemalloc
import gc
import sys
import os


@dataclass
class PerformanceMetrics:
    """Performance metrics data structure"""
    timestamp: str
    service_name: str
    endpoint: str
    response_time: float
    memory_usage: float
    cpu_usage: float
    request_count: int
    error_count: int
    throughput: float
    latency_p50: float
    latency_p95: float
    latency_p99: float


@dataclass
class ResourceUsage:
    """Resource usage metrics"""
    timestamp: str
    cpu_percent: float
    memory_mb: float
    memory_percent: float
    disk_io_read: int
    disk_io_write: int
    network_sent: int
    network_recv: int
    open_files: int
    threads_count: int


@dataclass
class BottleneckAnalysis:
    """Bottleneck analysis results"""
    service: str
    bottleneck_type: str
    severity: str  # low, medium, high, critical
    description: str
    impact: float  # 0.0 to 1.0
    recommendations: List[str]
    estimated_improvement: str


class PerformanceProfiler:
    """Advanced performance profiling system"""
    
    def __init__(self):
        self.services = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001",
            "neo-generator": "http://localhost:8002",
            "neo-runner": "http://localhost:8003",
            "neo-ci": "http://localhost:8004"
        }
        
        self.metrics_history: List[PerformanceMetrics] = []
        self.resource_history: List[ResourceUsage] = []
        self.bottlenecks: List[BottleneckAnalysis] = []
        
        self.monitoring_active = False
        self.monitoring_thread = None
        
        # Performance thresholds
        self.thresholds = {
            "response_time_warning": 1.0,     # 1 second
            "response_time_critical": 3.0,    # 3 seconds
            "memory_warning": 256,             # 256 MB
            "memory_critical": 512,            # 512 MB
            "cpu_warning": 70,                 # 70%
            "cpu_critical": 90,                # 90%
            "error_rate_warning": 0.01,        # 1%
            "error_rate_critical": 0.05,       # 5%
        }
    
    def start_continuous_monitoring(self, interval: int = 30):
        """Start continuous performance monitoring"""
        
        if self.monitoring_active:
            return
        
        self.monitoring_active = True
        self.monitoring_thread = threading.Thread(
            target=self._monitoring_loop, 
            args=(interval,),
            daemon=True
        )
        self.monitoring_thread.start()
        
        print(f"[CHECK] Started continuous monitoring with {interval}s interval")
    
    def stop_monitoring(self):
        """Stop continuous monitoring"""
        self.monitoring_active = False
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=5)
        print("⏹️ Stopped performance monitoring")
    
    def _monitoring_loop(self, interval: int):
        """Main monitoring loop"""
        
        while self.monitoring_active:
            try:
                # Collect metrics for all services
                self._collect_service_metrics()
                
                # Collect system resource metrics
                self._collect_resource_metrics()
                
                # Analyze for bottlenecks
                self._analyze_bottlenecks()
                
                time.sleep(interval)
                
            except Exception as e:
                print(f"[WARN] Monitoring error: {e}")
                time.sleep(interval)
    
    def _collect_service_metrics(self):
        """Collect performance metrics from all services"""
        
        for service_name, base_url in self.services.items():
            try:
                # Test multiple endpoints
                endpoints = ["/health", "/", "/docs"]
                
                for endpoint in endpoints:
                    metrics = self._measure_endpoint_performance(
                        service_name, base_url, endpoint
                    )
                    if metrics:
                        self.metrics_history.append(metrics)
                        
            except Exception as e:
                print(f"[WARN] Failed to collect metrics for {service_name}: {e}")
    
    def _measure_endpoint_performance(
        self, 
        service_name: str, 
        base_url: str, 
        endpoint: str,
        num_requests: int = 10
    ) -> Optional[PerformanceMetrics]:
        """Measure performance of specific endpoint"""
        
        url = f"{base_url}{endpoint}"
        response_times = []
        error_count = 0
        
        # Memory tracking
        tracemalloc.start()
        initial_memory = tracemalloc.get_traced_memory()[0]
        
        # CPU tracking
        process = psutil.Process()
        initial_cpu_time = process.cpu_times()
        
        start_time = time.time()
        
        # Make multiple requests to get statistical data
        for _ in range(num_requests):
            try:
                request_start = time.time()
                response = requests.get(url, timeout=10)
                request_end = time.time()
                
                if response.status_code == 200:
                    response_times.append(request_end - request_start)
                else:
                    error_count += 1
                    
            except Exception:
                error_count += 1
        
        end_time = time.time()
        total_duration = end_time - start_time
        
        # Calculate final metrics
        final_memory = tracemalloc.get_traced_memory()[0]
        memory_used = (final_memory - initial_memory) / 1024 / 1024  # MB
        tracemalloc.stop()
        
        final_cpu_time = process.cpu_times()
        cpu_used = ((final_cpu_time.user - initial_cpu_time.user) + 
                   (final_cpu_time.system - initial_cpu_time.system)) / total_duration * 100
        
        if response_times:
            return PerformanceMetrics(
                timestamp=datetime.now().isoformat(),
                service_name=service_name,
                endpoint=endpoint,
                response_time=statistics.mean(response_times),
                memory_usage=memory_used,
                cpu_usage=cpu_used,
                request_count=num_requests,
                error_count=error_count,
                throughput=len(response_times) / total_duration,
                latency_p50=statistics.median(response_times),
                latency_p95=statistics.quantiles(response_times, n=20)[18] if len(response_times) >= 20 else max(response_times),
                latency_p99=statistics.quantiles(response_times, n=100)[98] if len(response_times) >= 100 else max(response_times)
            )
        
        return None
    
    def _collect_resource_metrics(self):
        """Collect system resource metrics"""
        
        try:
            # CPU metrics
            cpu_percent = psutil.cpu_percent(interval=1)
            
            # Memory metrics
            memory = psutil.virtual_memory()
            
            # Disk I/O
            disk_io = psutil.disk_io_counters()
            
            # Network I/O
            network_io = psutil.net_io_counters()
            
            # Process information
            process_count = len(psutil.pids())
            
            # File descriptors (on Unix systems)
            try:
                open_files = len(psutil.Process().open_files())
            except:
                open_files = 0
            
            resource_metrics = ResourceUsage(
                timestamp=datetime.now().isoformat(),
                cpu_percent=cpu_percent,
                memory_mb=memory.used / 1024 / 1024,
                memory_percent=memory.percent,
                disk_io_read=disk_io.read_bytes if disk_io else 0,
                disk_io_write=disk_io.write_bytes if disk_io else 0,
                network_sent=network_io.bytes_sent if network_io else 0,
                network_recv=network_io.bytes_recv if network_io else 0,
                open_files=open_files,
                threads_count=process_count
            )
            
            self.resource_history.append(resource_metrics)
            
        except Exception as e:
            print(f"[WARN] Failed to collect resource metrics: {e}")
    
    def _analyze_bottlenecks(self):
        """Analyze performance data for bottlenecks"""
        
        if len(self.metrics_history) < 10:
            return  # Need sufficient data
        
        recent_metrics = self.metrics_history[-50:]  # Last 50 measurements
        recent_resources = self.resource_history[-10:]  # Last 10 resource measurements
        
        bottlenecks = []
        
        # Analyze response time bottlenecks
        for service in self.services.keys():
            service_metrics = [m for m in recent_metrics if m.service_name == service]
            
            if service_metrics:
                avg_response_time = statistics.mean([m.response_time for m in service_metrics])
                
                if avg_response_time > self.thresholds["response_time_critical"]:
                    bottlenecks.append(BottleneckAnalysis(
                        service=service,
                        bottleneck_type="response_time",
                        severity="critical",
                        description=f"Average response time {avg_response_time:.2f}s exceeds critical threshold",
                        impact=min(avg_response_time / self.thresholds["response_time_critical"], 2.0),
                        recommendations=[
                            "Implement response caching",
                            "Optimize database queries",
                            "Add connection pooling",
                            "Consider horizontal scaling"
                        ],
                        estimated_improvement="30-50% response time reduction"
                    ))
                elif avg_response_time > self.thresholds["response_time_warning"]:
                    bottlenecks.append(BottleneckAnalysis(
                        service=service,
                        bottleneck_type="response_time",
                        severity="warning",
                        description=f"Average response time {avg_response_time:.2f}s exceeds warning threshold",
                        impact=avg_response_time / self.thresholds["response_time_warning"],
                        recommendations=[
                            "Profile slow endpoints",
                            "Optimize critical code paths",
                            "Implement basic caching"
                        ],
                        estimated_improvement="15-30% response time reduction"
                    ))
        
        # Analyze memory bottlenecks
        if recent_resources:
            avg_memory = statistics.mean([r.memory_mb for r in recent_resources])
            
            if avg_memory > self.thresholds["memory_critical"]:
                bottlenecks.append(BottleneckAnalysis(
                    service="system",
                    bottleneck_type="memory",
                    severity="critical",
                    description=f"System memory usage {avg_memory:.1f}MB exceeds critical threshold",
                    impact=avg_memory / self.thresholds["memory_critical"],
                    recommendations=[
                        "Implement memory profiling",
                        "Fix memory leaks",
                        "Optimize data structures",
                        "Add memory limits to containers"
                    ],
                    estimated_improvement="20-40% memory reduction"
                ))
            elif avg_memory > self.thresholds["memory_warning"]:
                bottlenecks.append(BottleneckAnalysis(
                    service="system",
                    bottleneck_type="memory",
                    severity="warning",
                    description=f"System memory usage {avg_memory:.1f}MB exceeds warning threshold",
                    impact=avg_memory / self.thresholds["memory_warning"],
                    recommendations=[
                        "Monitor memory usage patterns",
                        "Implement garbage collection tuning",
                        "Optimize caching strategies"
                    ],
                    estimated_improvement="10-20% memory reduction"
                ))
        
        # Analyze CPU bottlenecks
        if recent_resources:
            avg_cpu = statistics.mean([r.cpu_percent for r in recent_resources])
            
            if avg_cpu > self.thresholds["cpu_critical"]:
                bottlenecks.append(BottleneckAnalysis(
                    service="system",
                    bottleneck_type="cpu",
                    severity="critical",
                    description=f"System CPU usage {avg_cpu:.1f}% exceeds critical threshold",
                    impact=avg_cpu / self.thresholds["cpu_critical"],
                    recommendations=[
                        "Profile CPU-intensive operations",
                        "Implement async processing",
                        "Optimize algorithms",
                        "Scale horizontally"
                    ],
                    estimated_improvement="25-45% CPU reduction"
                ))
        
        # Analyze error rate bottlenecks
        for service in self.services.keys():
            service_metrics = [m for m in recent_metrics if m.service_name == service]
            
            if service_metrics:
                total_requests = sum([m.request_count for m in service_metrics])
                total_errors = sum([m.error_count for m in service_metrics])
                error_rate = total_errors / total_requests if total_requests > 0 else 0
                
                if error_rate > self.thresholds["error_rate_critical"]:
                    bottlenecks.append(BottleneckAnalysis(
                        service=service,
                        bottleneck_type="error_rate",
                        severity="critical",
                        description=f"Error rate {error_rate:.2%} exceeds critical threshold",
                        impact=error_rate / self.thresholds["error_rate_critical"],
                        recommendations=[
                            "Implement comprehensive error handling",
                            "Add retry mechanisms",
                            "Improve input validation",
                            "Monitor dependencies"
                        ],
                        estimated_improvement="50-80% error rate reduction"
                    ))
        
        # Update bottlenecks list (keep only recent ones)
        self.bottlenecks = bottlenecks
    
    def run_comprehensive_profiling(self, duration: int = 300) -> Dict[str, Any]:
        """Run comprehensive profiling for specified duration"""
        
        print(f"🔬 Starting comprehensive profiling for {duration} seconds...")
        
        # Start monitoring
        self.start_continuous_monitoring(interval=10)
        
        # Run for specified duration
        time.sleep(duration)
        
        # Stop monitoring
        self.stop_monitoring()
        
        # Generate analysis
        analysis = self.generate_performance_analysis()
        
        print("[OK] Comprehensive profiling completed")
        
        return analysis
    
    def profile_specific_service(self, service_name: str, load_test: bool = False) -> Dict[str, Any]:
        """Profile specific service with optional load testing"""
        
        if service_name not in self.services:
            raise ValueError(f"Unknown service: {service_name}")
        
        print(f"[TARGET] Profiling {service_name}...")
        
        base_url = self.services[service_name]
        results = {
            "service": service_name,
            "timestamp": datetime.now().isoformat(),
            "endpoints": {},
            "load_test": None
        }
        
        # Profile individual endpoints
        endpoints = ["/health", "/", "/docs"]
        
        for endpoint in endpoints:
            print(f"  [STATS] Testing endpoint: {endpoint}")
            
            metrics = self._measure_endpoint_performance(
                service_name, base_url, endpoint, num_requests=50
            )
            
            if metrics:
                results["endpoints"][endpoint] = asdict(metrics)
        
        # Optional load testing
        if load_test:
            print(f"  🔥 Running load test on {service_name}...")
            load_results = self._run_load_test(service_name, base_url)
            results["load_test"] = load_results
        
        return results
    
    def _run_load_test(self, service_name: str, base_url: str) -> Dict[str, Any]:
        """Run load test on specific service"""
        
        def make_request():
            try:
                start_time = time.time()
                response = requests.get(f"{base_url}/health", timeout=10)
                end_time = time.time()
                
                return {
                    "success": response.status_code == 200,
                    "response_time": end_time - start_time,
                    "status_code": response.status_code
                }
            except Exception as e:
                return {
                    "success": False,
                    "response_time": 10.0,  # Timeout
                    "error": str(e)
                }
        
        # Load test configuration
        concurrent_users = 50
        requests_per_user = 20
        
        print(f"    🔥 Load test: {concurrent_users} users, {requests_per_user} requests each")
        
        start_time = time.time()
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrent_users) as executor:
            futures = []
            
            for _ in range(concurrent_users):
                for _ in range(requests_per_user):
                    futures.append(executor.submit(make_request))
            
            results = []
            for future in concurrent.futures.as_completed(futures):
                results.append(future.result())
        
        end_time = time.time()
        total_duration = end_time - start_time
        
        # Analyze results
        successful_requests = [r for r in results if r["success"]]
        failed_requests = [r for r in results if not r["success"]]
        
        if successful_requests:
            response_times = [r["response_time"] for r in successful_requests]
            
            return {
                "duration": total_duration,
                "total_requests": len(results),
                "successful_requests": len(successful_requests),
                "failed_requests": len(failed_requests),
                "success_rate": len(successful_requests) / len(results),
                "throughput": len(successful_requests) / total_duration,
                "avg_response_time": statistics.mean(response_times),
                "min_response_time": min(response_times),
                "max_response_time": max(response_times),
                "p50_response_time": statistics.median(response_times),
                "p95_response_time": statistics.quantiles(response_times, n=20)[18] if len(response_times) >= 20 else max(response_times),
                "p99_response_time": statistics.quantiles(response_times, n=100)[98] if len(response_times) >= 100 else max(response_times)
            }
        else:
            return {
                "duration": total_duration,
                "total_requests": len(results),
                "successful_requests": 0,
                "failed_requests": len(failed_requests),
                "success_rate": 0.0,
                "error": "All requests failed"
            }
    
    def generate_performance_analysis(self) -> Dict[str, Any]:
        """Generate comprehensive performance analysis"""
        
        analysis = {
            "timestamp": datetime.now().isoformat(),
            "analysis_period": {
                "start": self.metrics_history[0].timestamp if self.metrics_history else None,
                "end": self.metrics_history[-1].timestamp if self.metrics_history else None,
                "duration_minutes": len(self.metrics_history) * 0.5 if self.metrics_history else 0  # Approximate
            },
            "service_performance": {},
            "system_resources": {},
            "bottlenecks": [asdict(b) for b in self.bottlenecks],
            "recommendations": self._generate_optimization_recommendations(),
            "performance_score": self._calculate_performance_score()
        }
        
        # Service performance analysis
        for service in self.services.keys():
            service_metrics = [m for m in self.metrics_history if m.service_name == service]
            
            if service_metrics:
                response_times = [m.response_time for m in service_metrics]
                throughputs = [m.throughput for m in service_metrics]
                error_rates = [m.error_count / m.request_count for m in service_metrics if m.request_count > 0]
                
                analysis["service_performance"][service] = {
                    "avg_response_time": statistics.mean(response_times),
                    "p95_response_time": statistics.quantiles(response_times, n=20)[18] if len(response_times) >= 20 else max(response_times),
                    "avg_throughput": statistics.mean(throughputs),
                    "avg_error_rate": statistics.mean(error_rates) if error_rates else 0,
                    "total_requests": sum([m.request_count for m in service_metrics]),
                    "total_errors": sum([m.error_count for m in service_metrics])
                }
        
        # System resource analysis
        if self.resource_history:
            cpu_usage = [r.cpu_percent for r in self.resource_history]
            memory_usage = [r.memory_mb for r in self.resource_history]
            
            analysis["system_resources"] = {
                "avg_cpu_percent": statistics.mean(cpu_usage),
                "max_cpu_percent": max(cpu_usage),
                "avg_memory_mb": statistics.mean(memory_usage),
                "max_memory_mb": max(memory_usage),
                "avg_memory_percent": statistics.mean([r.memory_percent for r in self.resource_history])
            }
        
        return analysis
    
    def _generate_optimization_recommendations(self) -> List[Dict[str, Any]]:
        """Generate optimization recommendations based on analysis"""
        
        recommendations = []
        
        # Analyze bottlenecks for recommendations
        critical_bottlenecks = [b for b in self.bottlenecks if b.severity == "critical"]
        warning_bottlenecks = [b for b in self.bottlenecks if b.severity == "warning"]
        
        if critical_bottlenecks:
            recommendations.append({
                "priority": "high",
                "category": "critical_issues",
                "title": "Address Critical Performance Bottlenecks",
                "description": f"Found {len(critical_bottlenecks)} critical performance issues",
                "actions": [b.recommendations[0] for b in critical_bottlenecks[:3]],
                "expected_impact": "30-50% performance improvement"
            })
        
        if warning_bottlenecks:
            recommendations.append({
                "priority": "medium",
                "category": "optimization",
                "title": "Optimize Performance Warnings",
                "description": f"Address {len(warning_bottlenecks)} performance warnings",
                "actions": [b.recommendations[0] for b in warning_bottlenecks[:3]],
                "expected_impact": "10-25% performance improvement"
            })
        
        # General optimization recommendations
        if self.metrics_history:
            avg_response_times = {}
            for service in self.services.keys():
                service_metrics = [m for m in self.metrics_history if m.service_name == service]
                if service_metrics:
                    avg_response_times[service] = statistics.mean([m.response_time for m in service_metrics])
            
            slowest_service = max(avg_response_times, key=avg_response_times.get) if avg_response_times else None
            
            if slowest_service and avg_response_times[slowest_service] > 0.5:
                recommendations.append({
                    "priority": "medium",
                    "category": "service_optimization",
                    "title": f"Optimize {slowest_service} Performance",
                    "description": f"Service has average response time of {avg_response_times[slowest_service]:.2f}s",
                    "actions": [
                        "Implement response caching",
                        "Profile and optimize slow endpoints",
                        "Add database connection pooling"
                    ],
                    "expected_impact": "20-40% response time improvement"
                })
        
        # Resource optimization recommendations
        if self.resource_history:
            avg_memory = statistics.mean([r.memory_mb for r in self.resource_history])
            avg_cpu = statistics.mean([r.cpu_percent for r in self.resource_history])
            
            if avg_memory > 200:  # 200MB
                recommendations.append({
                    "priority": "low",
                    "category": "resource_optimization",
                    "title": "Optimize Memory Usage",
                    "description": f"Average memory usage is {avg_memory:.1f}MB",
                    "actions": [
                        "Implement memory profiling",
                        "Optimize data structures",
                        "Add garbage collection tuning"
                    ],
                    "expected_impact": "15-30% memory reduction"
                })
            
            if avg_cpu > 50:  # 50%
                recommendations.append({
                    "priority": "low",
                    "category": "resource_optimization",
                    "title": "Optimize CPU Usage",
                    "description": f"Average CPU usage is {avg_cpu:.1f}%",
                    "actions": [
                        "Profile CPU-intensive operations",
                        "Implement async processing",
                        "Optimize algorithms"
                    ],
                    "expected_impact": "20-35% CPU reduction"
                })
        
        return recommendations
    
    def _calculate_performance_score(self) -> float:
        """Calculate overall performance score (0.0 to 1.0)"""
        
        if not self.metrics_history:
            return 0.0
        
        scores = []
        
        # Response time score
        all_response_times = [m.response_time for m in self.metrics_history]
        avg_response_time = statistics.mean(all_response_times)
        response_score = max(0, 1 - (avg_response_time / 3.0))  # 3s = 0 score
        scores.append(response_score)
        
        # Throughput score
        all_throughputs = [m.throughput for m in self.metrics_history if m.throughput > 0]
        if all_throughputs:
            avg_throughput = statistics.mean(all_throughputs)
            throughput_score = min(1.0, avg_throughput / 20.0)  # 20 req/s = 1.0 score
            scores.append(throughput_score)
        
        # Error rate score
        total_requests = sum([m.request_count for m in self.metrics_history])
        total_errors = sum([m.error_count for m in self.metrics_history])
        error_rate = total_errors / total_requests if total_requests > 0 else 0
        error_score = max(0, 1 - (error_rate / 0.05))  # 5% error rate = 0 score
        scores.append(error_score)
        
        # Resource usage score
        if self.resource_history:
            avg_cpu = statistics.mean([r.cpu_percent for r in self.resource_history])
            avg_memory = statistics.mean([r.memory_percent for r in self.resource_history])
            
            cpu_score = max(0, 1 - (avg_cpu / 100))
            memory_score = max(0, 1 - (avg_memory / 100))
            
            scores.extend([cpu_score, memory_score])
        
        return statistics.mean(scores) if scores else 0.0
    
    def save_analysis(self, filename: str = None):
        """Save performance analysis to file"""
        
        if filename is None:
            filename = f"performance_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        analysis = self.generate_performance_analysis()
        
        with open(filename, 'w') as f:
            json.dump(analysis, f, indent=2)
        
        print(f"📄 Performance analysis saved to {filename}")
        return filename


if __name__ == "__main__":
    # Example usage
    profiler = PerformanceProfiler()
    
    print("[START] Starting NEO Framework Performance Profiler")
    
    # Run comprehensive profiling for 5 minutes
    analysis = profiler.run_comprehensive_profiling(duration=300)
    
    # Save results
    profiler.save_analysis()
    
    # Display summary
    print(f"\n[STATS] Performance Analysis Summary:")
    print(f"Performance Score: {analysis['performance_score']:.2%}")
    print(f"Bottlenecks Found: {len(analysis['bottlenecks'])}")
    print(f"Recommendations: {len(analysis['recommendations'])}")
    
    # Show critical bottlenecks
    critical_bottlenecks = [b for b in analysis['bottlenecks'] if b['severity'] == 'critical']
    if critical_bottlenecks:
        print(f"\n🚨 Critical Bottlenecks:")
        for bottleneck in critical_bottlenecks:
            print(f"  - {bottleneck['service']}: {bottleneck['description']}")
    else:
        print(f"\n[OK] No critical bottlenecks found!")
