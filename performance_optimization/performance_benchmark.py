#!/usr/bin/env python3
"""
NEO Framework - Performance Benchmarking System
Advanced performance testing and optimization
"""

import asyncio
import time
import psutil
import threading
import statistics
import json
import requests
import subprocess
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from pathlib import Path
import logging
from enum import Enum
import concurrent.futures
import numpy as np
from collections import defaultdict, deque
import matplotlib.pyplot as plt
import seaborn as sns

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BenchmarkType(Enum):
    """Types of performance benchmarks"""

    LOAD_TEST = "load_test"
    STRESS_TEST = "stress_test"
    SPIKE_TEST = "spike_test"
    VOLUME_TEST = "volume_test"
    ENDURANCE_TEST = "endurance_test"
    SCALABILITY_TEST = "scalability_test"
    MEMORY_TEST = "memory_test"
    CPU_TEST = "cpu_test"
    NETWORK_TEST = "network_test"
    DATABASE_TEST = "database_test"
    API_RESPONSE_TEST = "api_response_test"
    CONCURRENT_TEST = "concurrent_test"


class MetricType(Enum):
    """Types of performance metrics"""

    RESPONSE_TIME = "response_time"
    THROUGHPUT = "throughput"
    CPU_USAGE = "cpu_usage"
    MEMORY_USAGE = "memory_usage"
    DISK_USAGE = "disk_usage"
    NETWORK_LATENCY = "network_latency"
    ERROR_RATE = "error_rate"
    CONCURRENT_USERS = "concurrent_users"
    REQUEST_RATE = "request_rate"
    SUCCESS_RATE = "success_rate"


@dataclass
class BenchmarkConfig:
    """Configuration for performance benchmark"""

    name: str
    benchmark_type: BenchmarkType
    target_services: List[str]
    duration: int  # seconds
    concurrent_users: int
    ramp_up_time: int  # seconds
    ramp_down_time: int  # seconds
    test_data_size: str  # small, medium, large
    expected_throughput: float  # requests per second
    max_response_time: float  # milliseconds
    max_error_rate: float  # percentage
    warm_up_time: int = 30  # seconds
    cooldown_time: int = 30  # seconds
    sampling_interval: int = 1  # seconds
    custom_metrics: List[str] = None

    def __post_init__(self):
        if self.custom_metrics is None:
            self.custom_metrics = []


@dataclass
class PerformanceMetric:
    """Single performance metric measurement"""

    timestamp: str
    metric_type: MetricType
    value: float
    unit: str
    service: str = None
    endpoint: str = None
    user_id: str = None
    request_id: str = None
    metadata: Dict[str, Any] = None

    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


@dataclass
class BenchmarkResult:
    """Result of a performance benchmark"""

    config: BenchmarkConfig
    start_time: str
    end_time: str
    duration: float
    total_requests: int
    successful_requests: int
    failed_requests: int
    metrics: List[PerformanceMetric]
    summary_stats: Dict[str, Any]
    bottlenecks: List[Dict[str, Any]]
    recommendations: List[str]
    success: bool
    performance_score: float  # 0-100


class PerformanceBenchmark:
    """Advanced Performance Benchmarking System"""

    def __init__(self):
        self.benchmarks: Dict[str, BenchmarkConfig] = {}
        self.results: List[BenchmarkResult] = []
        self.monitoring_active = False
        self.system_monitor = SystemPerformanceMonitor()
        self.load_generator = LoadGenerator()
        self.analyzer = PerformanceAnalyzer()

        # Initialize predefined benchmarks
        self._initialize_predefined_benchmarks()

    def _initialize_predefined_benchmarks(self):
        """Initialize predefined performance benchmarks"""

        # Load Test - Basic load testing
        self.add_benchmark(
            BenchmarkConfig(
                name="Basic Load Test",
                benchmark_type=BenchmarkType.LOAD_TEST,
                target_services=["neo-core", "neo-parser"],
                duration=300,  # 5 minutes
                concurrent_users=10,
                ramp_up_time=60,
                ramp_down_time=60,
                test_data_size="medium",
                expected_throughput=50.0,
                max_response_time=2000.0,
                max_error_rate=1.0,
            )
        )

        # Stress Test - High load testing
        self.add_benchmark(
            BenchmarkConfig(
                name="Stress Test",
                benchmark_type=BenchmarkType.STRESS_TEST,
                target_services=["neo-core", "neo-parser", "neo-generator"],
                duration=600,  # 10 minutes
                concurrent_users=50,
                ramp_up_time=120,
                ramp_down_time=120,
                test_data_size="large",
                expected_throughput=100.0,
                max_response_time=5000.0,
                max_error_rate=5.0,
            )
        )

        # Spike Test - Sudden load spikes
        self.add_benchmark(
            BenchmarkConfig(
                name="Spike Test",
                benchmark_type=BenchmarkType.SPIKE_TEST,
                target_services=["neo-runner", "neo-ci"],
                duration=180,  # 3 minutes
                concurrent_users=100,
                ramp_up_time=10,  # Very fast ramp up
                ramp_down_time=10,
                test_data_size="small",
                expected_throughput=200.0,
                max_response_time=3000.0,
                max_error_rate=10.0,
            )
        )

        # Endurance Test - Long duration testing
        self.add_benchmark(
            BenchmarkConfig(
                name="Endurance Test",
                benchmark_type=BenchmarkType.ENDURANCE_TEST,
                target_services=[
                    "neo-core",
                    "neo-parser",
                    "neo-generator",
                    "neo-runner",
                    "neo-ci",
                ],
                duration=3600,  # 1 hour
                concurrent_users=20,
                ramp_up_time=300,
                ramp_down_time=300,
                test_data_size="medium",
                expected_throughput=30.0,
                max_response_time=1000.0,
                max_error_rate=0.5,
            )
        )

        # Scalability Test - Test scaling capabilities
        self.add_benchmark(
            BenchmarkConfig(
                name="Scalability Test",
                benchmark_type=BenchmarkType.SCALABILITY_TEST,
                target_services=["neo-core", "neo-parser"],
                duration=900,  # 15 minutes
                concurrent_users=200,
                ramp_up_time=300,
                ramp_down_time=300,
                test_data_size="large",
                expected_throughput=150.0,
                max_response_time=2000.0,
                max_error_rate=2.0,
            )
        )

        # API Response Test - Focus on API performance
        self.add_benchmark(
            BenchmarkConfig(
                name="API Response Test",
                benchmark_type=BenchmarkType.API_RESPONSE_TEST,
                target_services=["neo-core"],
                duration=600,  # 10 minutes
                concurrent_users=30,
                ramp_up_time=60,
                ramp_down_time=60,
                test_data_size="small",
                expected_throughput=80.0,
                max_response_time=500.0,
                max_error_rate=0.1,
            )
        )

    def add_benchmark(self, config: BenchmarkConfig):
        """Add a new performance benchmark"""
        self.benchmarks[config.name] = config
        logger.info(f"Added benchmark: {config.name}")

    def list_benchmarks(self) -> List[Dict[str, Any]]:
        """List all available benchmarks"""
        return [asdict(config) for config in self.benchmarks.values()]

    def run_benchmark(
        self, benchmark_name: str, dry_run: bool = False
    ) -> BenchmarkResult:
        """Run a performance benchmark"""
        if benchmark_name not in self.benchmarks:
            raise ValueError(f"Benchmark {benchmark_name} not found")

        config = self.benchmarks[benchmark_name]

        logger.info(f"Starting benchmark: {config.name}")

        if dry_run:
            return self._simulate_benchmark(config)

        # Run benchmark
        start_time = datetime.now()
        metrics = []

        try:
            # Warm-up phase
            logger.info("Warming up system...")
            self._warm_up_system(config)

            # Start monitoring
            self.monitoring_active = True
            monitor_thread = threading.Thread(
                target=self._monitor_system_performance, args=(config, metrics)
            )
            monitor_thread.start()

            # Ramp up phase
            logger.info("Ramping up load...")
            self._ramp_up_load(config)

            # Main test phase
            logger.info("Running main test phase...")
            self._run_main_test(config, metrics)

            # Ramp down phase
            logger.info("Ramping down load...")
            self._ramp_down_load(config)

            # Stop monitoring
            self.monitoring_active = False
            monitor_thread.join()

            # Cooldown phase
            logger.info("Cooldown phase...")
            time.sleep(config.cooldown_time)

        except Exception as e:
            logger.error(f"Benchmark failed: {e}")
            self.monitoring_active = False

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Analyze results
        summary_stats = self.analyzer.calculate_summary_stats(metrics)
        bottlenecks = self.analyzer.identify_bottlenecks(metrics, config)
        recommendations = self.analyzer.generate_recommendations(
            metrics, config, bottlenecks
        )

        # Calculate performance score
        performance_score = self._calculate_performance_score(summary_stats, config)

        # Determine success
        success = self._evaluate_benchmark_success(summary_stats, config)

        result = BenchmarkResult(
            config=config,
            start_time=start_time.isoformat(),
            end_time=end_time.isoformat(),
            duration=duration,
            total_requests=summary_stats.get("total_requests", 0),
            successful_requests=summary_stats.get("successful_requests", 0),
            failed_requests=summary_stats.get("failed_requests", 0),
            metrics=metrics,
            summary_stats=summary_stats,
            bottlenecks=bottlenecks,
            recommendations=recommendations,
            success=success,
            performance_score=performance_score,
        )

        self.results.append(result)
        return result

    def _simulate_benchmark(self, config: BenchmarkConfig) -> BenchmarkResult:
        """Simulate benchmark execution (dry run)"""
        start_time = datetime.now()

        # Simulate benchmark duration
        time.sleep(min(config.duration, 10))  # Max 10 seconds for simulation

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Generate simulated metrics
        metrics = []
        for i in range(10):  # 10 simulated data points
            timestamp = (start_time + timedelta(seconds=i)).isoformat()
            metrics.append(
                PerformanceMetric(
                    timestamp=timestamp,
                    metric_type=MetricType.RESPONSE_TIME,
                    value=100.0 + i * 10,  # Simulated response time
                    unit="ms",
                    service="neo-core",
                )
            )

        # Simulated summary stats
        summary_stats = {
            "total_requests": 100,
            "successful_requests": 95,
            "failed_requests": 5,
            "avg_response_time": 150.0,
            "max_response_time": 200.0,
            "min_response_time": 100.0,
            "throughput": 50.0,
            "error_rate": 5.0,
        }

        result = BenchmarkResult(
            config=config,
            start_time=start_time.isoformat(),
            end_time=end_time.isoformat(),
            duration=duration,
            total_requests=100,
            successful_requests=95,
            failed_requests=5,
            metrics=metrics,
            summary_stats=summary_stats,
            bottlenecks=[],
            recommendations=["Simulation completed successfully"],
            success=True,
            performance_score=85.0,
        )

        return result

    def _warm_up_system(self, config: BenchmarkConfig):
        """Warm up the system before testing"""
        logger.info(f"Warming up system for {config.warm_up_time} seconds...")

        # Send light load to warm up services
        for service in config.target_services:
            try:
                url = f"http://localhost:{self._get_service_port(service)}/health"
                for _ in range(5):
                    requests.get(url, timeout=5)
                    time.sleep(1)
            except Exception as e:
                logger.warning(f"Warm-up failed for {service}: {e}")

        time.sleep(config.warm_up_time)

    def _ramp_up_load(self, config: BenchmarkConfig):
        """Gradually increase load"""
        logger.info(f"Ramping up load over {config.ramp_up_time} seconds...")

        # Gradually increase concurrent users
        max_users = config.concurrent_users
        ramp_steps = 10
        users_per_step = max_users // ramp_steps

        for step in range(ramp_steps):
            current_users = users_per_step * (step + 1)
            logger.info(f"Ramp step {step + 1}/{ramp_steps}: {current_users} users")

            # Send load for this step
            self._send_load(config, current_users, config.ramp_up_time // ramp_steps)

    def _run_main_test(self, config: BenchmarkConfig, metrics: List[PerformanceMetric]):
        """Run the main test phase"""
        logger.info(f"Running main test for {config.duration} seconds...")

        start_time = time.time()
        while time.time() - start_time < config.duration:
            # Send load
            self._send_load(config, config.concurrent_users, 1)
            time.sleep(config.sampling_interval)

    def _ramp_down_load(self, config: BenchmarkConfig):
        """Gradually decrease load"""
        logger.info(f"Ramping down load over {config.ramp_down_time} seconds...")

        # Gradually decrease concurrent users
        max_users = config.concurrent_users
        ramp_steps = 10
        users_per_step = max_users // ramp_steps

        for step in range(ramp_steps):
            current_users = max_users - (users_per_step * step)
            logger.info(
                f"Ramp down step {step + 1}/{ramp_steps}: {current_users} users"
            )

            # Send load for this step
            self._send_load(config, current_users, config.ramp_down_time // ramp_steps)

    def _send_load(self, config: BenchmarkConfig, concurrent_users: int, duration: int):
        """Send load to target services"""
        with concurrent.futures.ThreadPoolExecutor(
            max_workers=concurrent_users
        ) as executor:
            futures = []

            for _ in range(concurrent_users):
                for service in config.target_services:
                    future = executor.submit(self._make_request, service, config)
                    futures.append(future)

            # Wait for requests to complete or timeout
            concurrent.futures.wait(futures, timeout=duration)

    def _make_request(self, service: str, config: BenchmarkConfig) -> PerformanceMetric:
        """Make a single request to a service"""
        start_time = time.time()

        try:
            port = self._get_service_port(service)
            url = f"http://localhost:{port}/health"

            response = requests.get(url, timeout=10)
            response_time = (time.time() - start_time) * 1000  # Convert to ms

            return PerformanceMetric(
                timestamp=datetime.now().isoformat(),
                metric_type=MetricType.RESPONSE_TIME,
                value=response_time,
                unit="ms",
                service=service,
                endpoint="/health",
                metadata={
                    "status_code": response.status_code,
                    "success": response.status_code == 200,
                },
            )

        except Exception as e:
            response_time = (time.time() - start_time) * 1000

            return PerformanceMetric(
                timestamp=datetime.now().isoformat(),
                metric_type=MetricType.RESPONSE_TIME,
                value=response_time,
                unit="ms",
                service=service,
                endpoint="/health",
                metadata={"error": str(e), "success": False},
            )

    def _get_service_port(self, service: str) -> int:
        """Get port number for a service"""
        ports = {
            "neo-core": 8000,
            "neo-parser": 8001,
            "neo-generator": 8002,
            "neo-runner": 8003,
            "neo-ci": 8004,
        }
        return ports.get(service, 8000)

    def _monitor_system_performance(
        self, config: BenchmarkConfig, metrics: List[PerformanceMetric]
    ):
        """Monitor system performance during benchmark"""
        while self.monitoring_active:
            try:
                # Get system metrics
                system_metrics = self.system_monitor.get_system_metrics()

                # Add CPU usage metric
                metrics.append(
                    PerformanceMetric(
                        timestamp=datetime.now().isoformat(),
                        metric_type=MetricType.CPU_USAGE,
                        value=system_metrics["cpu_percent"],
                        unit="%",
                        metadata=system_metrics,
                    )
                )

                # Add memory usage metric
                metrics.append(
                    PerformanceMetric(
                        timestamp=datetime.now().isoformat(),
                        metric_type=MetricType.MEMORY_USAGE,
                        value=system_metrics["memory_percent"],
                        unit="%",
                        metadata=system_metrics,
                    )
                )

                time.sleep(config.sampling_interval)

            except Exception as e:
                logger.error(f"Monitoring error: {e}")
                time.sleep(1)

    def _calculate_performance_score(
        self, summary_stats: Dict[str, Any], config: BenchmarkConfig
    ) -> float:
        """Calculate overall performance score (0-100)"""
        score = 100.0

        # Response time score
        avg_response_time = summary_stats.get("avg_response_time", 0)
        if avg_response_time > config.max_response_time:
            score -= min(50, (avg_response_time - config.max_response_time) / 100)

        # Throughput score
        throughput = summary_stats.get("throughput", 0)
        if throughput < config.expected_throughput:
            score -= min(
                30,
                (config.expected_throughput - throughput)
                / config.expected_throughput
                * 30,
            )

        # Error rate score
        error_rate = summary_stats.get("error_rate", 0)
        if error_rate > config.max_error_rate:
            score -= min(20, (error_rate - config.max_error_rate) * 4)

        return max(0, min(100, score))

    def _evaluate_benchmark_success(
        self, summary_stats: Dict[str, Any], config: BenchmarkConfig
    ) -> bool:
        """Evaluate if benchmark was successful"""
        # Check response time
        avg_response_time = summary_stats.get("avg_response_time", 0)
        if avg_response_time > config.max_response_time:
            return False

        # Check error rate
        error_rate = summary_stats.get("error_rate", 0)
        if error_rate > config.max_error_rate:
            return False

        # Check throughput (optional)
        throughput = summary_stats.get("throughput", 0)
        if throughput < config.expected_throughput * 0.8:  # Allow 20% below expected
            return False

        return True

    def get_benchmark_results(
        self, benchmark_name: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Get benchmark results"""
        if benchmark_name:
            return [asdict(r) for r in self.results if r.config.name == benchmark_name]
        return [asdict(r) for r in self.results]

    def generate_performance_report(self) -> Dict[str, Any]:
        """Generate comprehensive performance report"""
        if not self.results:
            return {"error": "No benchmark results available"}

        # Calculate overall statistics
        total_benchmarks = len(self.results)
        successful_benchmarks = len([r for r in self.results if r.success])
        success_rate = (
            successful_benchmarks / total_benchmarks if total_benchmarks > 0 else 0
        )

        # Calculate average performance score
        avg_performance_score = statistics.mean(
            [r.performance_score for r in self.results]
        )

        # Group by benchmark type
        by_type = defaultdict(list)
        for result in self.results:
            by_type[result.config.benchmark_type.value].append(result)

        # Generate recommendations
        all_recommendations = []
        for result in self.results:
            all_recommendations.extend(result.recommendations)

        # Remove duplicates and count frequency
        recommendation_counts = defaultdict(int)
        for rec in all_recommendations:
            recommendation_counts[rec] += 1

        # Sort by frequency
        top_recommendations = sorted(
            recommendation_counts.items(), key=lambda x: x[1], reverse=True
        )[:10]

        return {
            "timestamp": datetime.now().isoformat(),
            "total_benchmarks": total_benchmarks,
            "successful_benchmarks": successful_benchmarks,
            "success_rate": success_rate,
            "average_performance_score": avg_performance_score,
            "benchmarks_by_type": {k: len(v) for k, v in by_type.items()},
            "top_recommendations": top_recommendations,
            "recent_results": [asdict(r) for r in self.results[-5:]],
            "performance_trends": self._calculate_performance_trends(),
        }

    def _calculate_performance_trends(self) -> Dict[str, Any]:
        """Calculate performance trends over time"""
        if len(self.results) < 2:
            return {"trend": "insufficient_data"}

        # Sort results by start time
        sorted_results = sorted(self.results, key=lambda r: r.start_time)

        # Calculate trend in performance scores
        scores = [r.performance_score for r in sorted_results]

        if len(scores) >= 2:
            # Simple linear trend calculation
            x = list(range(len(scores)))
            slope = np.polyfit(x, scores, 1)[0]

            if slope > 1:
                trend = "improving"
            elif slope < -1:
                trend = "declining"
            else:
                trend = "stable"
        else:
            trend = "insufficient_data"

        return {
            "trend": trend,
            "latest_score": scores[-1] if scores else 0,
            "score_variance": statistics.variance(scores) if len(scores) > 1 else 0,
        }


class SystemPerformanceMonitor:
    """System performance monitoring"""

    def __init__(self):
        self.baseline_metrics = self._get_baseline_metrics()

    def _get_baseline_metrics(self) -> Dict[str, Any]:
        """Get baseline system metrics"""
        return {
            "cpu_percent": psutil.cpu_percent(),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_percent": psutil.disk_usage("/").percent,
            "timestamp": datetime.now().isoformat(),
        }

    def get_system_metrics(self) -> Dict[str, Any]:
        """Get current system metrics"""
        try:
            return {
                "cpu_percent": psutil.cpu_percent(),
                "memory_percent": psutil.virtual_memory().percent,
                "disk_percent": psutil.disk_usage("/").percent,
                "network_io": psutil.net_io_counters()._asdict(),
                "timestamp": datetime.now().isoformat(),
            }
        except Exception as e:
            logger.error(f"Failed to get system metrics: {e}")
            return self.baseline_metrics


class LoadGenerator:
    """Load generation utilities"""

    def __init__(self):
        self.active_loads = {}

    def generate_load(self, target: str, load_config: Dict[str, Any]):
        """Generate load on target"""
        # Implementation would go here
        pass


class PerformanceAnalyzer:
    """Performance analysis utilities"""

    def calculate_summary_stats(
        self, metrics: List[PerformanceMetric]
    ) -> Dict[str, Any]:
        """Calculate summary statistics from metrics"""
        if not metrics:
            return {}

        # Group metrics by type
        by_type = defaultdict(list)
        for metric in metrics:
            by_type[metric.metric_type.value].append(metric.value)

        summary = {}

        # Response time statistics
        if MetricType.RESPONSE_TIME.value in by_type:
            response_times = by_type[MetricType.RESPONSE_TIME.value]
            summary.update(
                {
                    "avg_response_time": statistics.mean(response_times),
                    "max_response_time": max(response_times),
                    "min_response_time": min(response_times),
                    "median_response_time": statistics.median(response_times),
                    "p95_response_time": np.percentile(response_times, 95),
                    "p99_response_time": np.percentile(response_times, 99),
                }
            )

        # Throughput calculation
        if MetricType.RESPONSE_TIME.value in by_type:
            total_requests = len(by_type[MetricType.RESPONSE_TIME.value])
            # Assuming 1-minute time window for throughput calculation
            summary["throughput"] = total_requests / 60.0  # requests per second

        # Success/error rate
        successful_requests = len(
            [m for m in metrics if m.metadata.get("success", True)]
        )
        total_requests = len(metrics)
        summary.update(
            {
                "total_requests": total_requests,
                "successful_requests": successful_requests,
                "failed_requests": total_requests - successful_requests,
                "error_rate": (
                    ((total_requests - successful_requests) / total_requests * 100)
                    if total_requests > 0
                    else 0
                ),
            }
        )

        # CPU and Memory usage
        if MetricType.CPU_USAGE.value in by_type:
            cpu_usage = by_type[MetricType.CPU_USAGE.value]
            summary.update(
                {
                    "avg_cpu_usage": statistics.mean(cpu_usage),
                    "max_cpu_usage": max(cpu_usage),
                }
            )

        if MetricType.MEMORY_USAGE.value in by_type:
            memory_usage = by_type[MetricType.MEMORY_USAGE.value]
            summary.update(
                {
                    "avg_memory_usage": statistics.mean(memory_usage),
                    "max_memory_usage": max(memory_usage),
                }
            )

        return summary

    def identify_bottlenecks(
        self, metrics: List[PerformanceMetric], config: BenchmarkConfig
    ) -> List[Dict[str, Any]]:
        """Identify performance bottlenecks"""
        bottlenecks = []

        # Analyze response times
        response_times = [
            m.value for m in metrics if m.metric_type == MetricType.RESPONSE_TIME
        ]
        if response_times:
            avg_response_time = statistics.mean(response_times)
            if (
                avg_response_time > config.max_response_time * 0.8
            ):  # 80% of max threshold
                bottlenecks.append(
                    {
                        "type": "response_time",
                        "severity": (
                            "high"
                            if avg_response_time > config.max_response_time
                            else "medium"
                        ),
                        "description": f"Average response time {avg_response_time:.1f}ms exceeds threshold",
                        "recommendation": "Optimize service performance or increase resources",
                    }
                )

        # Analyze error rates
        total_requests = len(
            [m for m in metrics if m.metric_type == MetricType.RESPONSE_TIME]
        )
        failed_requests = len(
            [
                m
                for m in metrics
                if m.metric_type == MetricType.RESPONSE_TIME
                and not m.metadata.get("success", True)
            ]
        )
        if total_requests > 0:
            error_rate = (failed_requests / total_requests) * 100
            if error_rate > config.max_error_rate * 0.8:  # 80% of max threshold
                bottlenecks.append(
                    {
                        "type": "error_rate",
                        "severity": (
                            "high" if error_rate > config.max_error_rate else "medium"
                        ),
                        "description": f"Error rate {error_rate:.1f}% exceeds threshold",
                        "recommendation": "Investigate and fix service errors",
                    }
                )

        # Analyze resource usage
        cpu_usage = [m.value for m in metrics if m.metric_type == MetricType.CPU_USAGE]
        if cpu_usage and max(cpu_usage) > 80:
            bottlenecks.append(
                {
                    "type": "cpu_usage",
                    "severity": "high" if max(cpu_usage) > 90 else "medium",
                    "description": f"CPU usage reached {max(cpu_usage):.1f}%",
                    "recommendation": "Scale up CPU resources or optimize code",
                }
            )

        memory_usage = [
            m.value for m in metrics if m.metric_type == MetricType.MEMORY_USAGE
        ]
        if memory_usage and max(memory_usage) > 80:
            bottlenecks.append(
                {
                    "type": "memory_usage",
                    "severity": "high" if max(memory_usage) > 90 else "medium",
                    "description": f"Memory usage reached {max(memory_usage):.1f}%",
                    "recommendation": "Scale up memory resources or optimize memory usage",
                }
            )

        return bottlenecks

    def generate_recommendations(
        self,
        metrics: List[PerformanceMetric],
        config: BenchmarkConfig,
        bottlenecks: List[Dict[str, Any]],
    ) -> List[str]:
        """Generate performance recommendations"""
        recommendations = []

        # Add recommendations based on bottlenecks
        for bottleneck in bottlenecks:
            recommendations.append(bottleneck["recommendation"])

        # Add general recommendations based on performance
        response_times = [
            m.value for m in metrics if m.metric_type == MetricType.RESPONSE_TIME
        ]
        if response_times:
            avg_response_time = statistics.mean(response_times)
            if avg_response_time < config.max_response_time * 0.5:
                recommendations.append(
                    "Performance is excellent - consider increasing load capacity"
                )
            elif avg_response_time > config.max_response_time:
                recommendations.append(
                    "Critical performance issues - immediate optimization required"
                )

        # Add resource recommendations
        cpu_usage = [m.value for m in metrics if m.metric_type == MetricType.CPU_USAGE]
        if cpu_usage and statistics.mean(cpu_usage) < 30:
            recommendations.append("CPU usage is low - system can handle more load")

        memory_usage = [
            m.value for m in metrics if m.metric_type == MetricType.MEMORY_USAGE
        ]
        if memory_usage and statistics.mean(memory_usage) < 50:
            recommendations.append("Memory usage is low - system can handle more load")

        # Remove duplicates
        return list(set(recommendations))


if __name__ == "__main__":
    # Example usage
    benchmark = PerformanceBenchmark()

    print("Available Performance Benchmarks:")
    for bench in benchmark.list_benchmarks():
        print(f"- {bench['name']}: {bench['benchmark_type']}")

    # Run a simple benchmark
    print("\nRunning Basic Load Test (dry run)...")
    result = benchmark.run_benchmark("Basic Load Test", dry_run=True)
    print(f"Result: {result.success}")
    print(f"Performance Score: {result.performance_score:.1f}")
    print(f"Recommendations: {result.recommendations}")
