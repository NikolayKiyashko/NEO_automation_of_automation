#!/usr/bin/env python3
"""
NEO Framework - Performance Benchmarking Demo
Demonstration of performance testing capabilities
"""

import time
import json
from datetime import datetime
from pathlib import Path

from performance_benchmark import PerformanceBenchmark, BenchmarkType, MetricType


def print_header(title: str):
    """Print a formatted header"""
    print(f"\n{'='*60}")
    print(f"[PERF] {title}")
    print(f"{'='*60}")


def print_section(title: str):
    """Print a formatted section"""
    print(f"\n[INFO] {title}")
    print("-" * 40)


def demo_basic_benchmarking():
    """Demonstrate basic performance benchmarking"""
    print_header("BASIC PERFORMANCE BENCHMARKING DEMO")
    
    # Initialize performance benchmark
    benchmark = PerformanceBenchmark()
    
    # List available benchmarks
    print_section("Available Benchmarks")
    benchmarks = benchmark.list_benchmarks()
    for bench in benchmarks[:3]:  # Show first 3
        print(f"  • {bench['name']}")
        print(f"    Type: {bench['benchmark_type']}")
        print(f"    Duration: {bench['duration']}s")
        print(f"    Concurrent Users: {bench['concurrent_users']}")
        print(f"    Target: {', '.join(bench['target_services'])}")
        print()
    
    # Run a simple benchmark (dry run)
    print_section("Running Basic Load Test (Dry Run)")
    try:
        result = benchmark.run_benchmark("Basic Load Test", dry_run=True)
        print(f"  Success: {'[PASS]' if result.success else '[FAIL]'}")
        print(f"  Performance Score: {result.performance_score:.1f}/100")
        print(f"  Duration: {result.duration:.1f}s")
        print(f"  Total Requests: {result.total_requests}")
        print(f"  Successful: {result.successful_requests}")
        print(f"  Failed: {result.failed_requests}")
        
        if result.summary_stats:
            print("  Performance Metrics:")
            for key, value in result.summary_stats.items():
                if isinstance(value, float):
                    print(f"    {key}: {value:.2f}")
                else:
                    print(f"    {key}: {value}")
        
        if result.recommendations:
            print("  Recommendations:")
            for rec in result.recommendations:
                print(f"    - {rec}")
    except Exception as e:
        print(f"  Error: {e}")


def demo_benchmark_suites():
    """Demonstrate benchmark suites"""
    print_header("PERFORMANCE BENCHMARK SUITES DEMO")
    
    benchmark = PerformanceBenchmark()
    
    # Define demo suites
    suites = {
        "Basic Performance": [
            "Basic Load Test",
            "API Response Test"
        ],
        "Comprehensive Testing": [
            "Basic Load Test",
            "Stress Test",
            "API Response Test",
            "Scalability Test"
        ],
        "Extreme Testing": [
            "Basic Load Test",
            "Stress Test",
            "Spike Test",
            "Endurance Test",
            "Scalability Test"
        ]
    }
    
    for suite_name, benchmarks_list in suites.items():
        print_section(f"Suite: {suite_name}")
        print(f"  Benchmarks: {len(benchmarks_list)}")
        
        # Run suite (dry run)
        results = []
        for i, bench_name in enumerate(benchmarks_list, 1):
            print(f"    [{i}/{len(benchmarks_list)}] {bench_name}...", end=" ")
            try:
                result = benchmark.run_benchmark(bench_name, dry_run=True)
                results.append(result)
                print("[PASS]" if result.success else "[FAIL]")
            except Exception as e:
                print(f"Error: {e}")
        
        # Suite summary
        if results:
            successful = len([r for r in results if r.success])
            avg_score = sum(r.performance_score for r in results) / len(results)
            print(f"  Suite Result: {successful}/{len(results)} ({successful/len(results):.1%})")
            print(f"  Average Score: {avg_score:.1f}/100")


def demo_performance_monitoring():
    """Demonstrate performance monitoring"""
    print_header("PERFORMANCE MONITORING DEMO")
    
    benchmark = PerformanceBenchmark()
    
    # Monitor system performance
    print_section("System Performance Monitoring")
    print("Monitoring system metrics for 10 seconds...")
    
    try:
        for i in range(10):
            metrics = benchmark.system_monitor.get_system_metrics()
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"  [{timestamp}] CPU: {metrics['cpu_percent']:.1f}%, "
                  f"Memory: {metrics['memory_percent']:.1f}%, "
                  f"Disk: {metrics['disk_percent']:.1f}%")
            time.sleep(1)
    except Exception as e:
        print(f"  Error: {e}")
    
    # Show baseline metrics
    print_section("Baseline Metrics")
    baseline = benchmark.system_monitor.baseline_metrics
    print(f"  CPU: {baseline['cpu_percent']:.1f}%")
    print(f"  Memory: {baseline['memory_percent']:.1f}%")
    print(f"  Disk: {baseline['disk_percent']:.1f}%")


def demo_performance_analysis():
    """Demonstrate performance analysis"""
    print_header("PERFORMANCE ANALYSIS DEMO")
    
    benchmark = PerformanceBenchmark()
    
    # Generate performance report
    print_section("Generating Performance Report")
    report = benchmark.generate_performance_report()
    
    if "error" in report:
        print(f"  Error: {report['error']}")
    else:
        print(f"  Total Benchmarks: {report['total_benchmarks']}")
        print(f"  Successful: {report['successful_benchmarks']}")
        print(f"  Success Rate: {report['success_rate']:.1%}")
        print(f"  Average Score: {report['average_performance_score']:.1f}/100")
        
        if report['benchmarks_by_type']:
            print("  By Benchmark Type:")
            for bench_type, count in report['benchmarks_by_type'].items():
                print(f"    {bench_type}: {count}")
        
        if report['top_recommendations']:
            print("  Top Recommendations:")
            for rec, count in report['top_recommendations'][:3]:
                print(f"    - {rec} (mentioned {count} times)")
        
        if report['performance_trends']:
            trends = report['performance_trends']
            print(f"  Performance Trends:")
            print(f"    Trend: {trends['trend']}")
            print(f"    Latest Score: {trends['latest_score']:.1f}")


def demo_advanced_benchmarking():
    """Demonstrate advanced benchmarking features"""
    print_header("ADVANCED BENCHMARKING DEMO")
    
    benchmark = PerformanceBenchmark()
    
    # Show all benchmark types
    print_section("Available Benchmark Types")
    benchmark_types = set()
    for bench in benchmark.list_benchmarks():
        benchmark_types.add(bench['benchmark_type'])
    
    for bench_type in sorted(benchmark_types, key=lambda x: x.value):
        print(f"  • {bench_type}")
    
    # Demonstrate different benchmark types
    print_section("Benchmark Type Demonstrations")
    
    benchmark_demos = [
        ("Load Test", "Basic Load Test"),
        ("Stress Test", "Stress Test"),
        ("Spike Test", "Spike Test"),
        ("Endurance Test", "Endurance Test"),
        ("Scalability Test", "Scalability Test"),
        ("API Response Test", "API Response Test")
    ]
    
    for demo_name, bench_name in benchmark_demos:
        print(f"  {demo_name}:")
        try:
            result = benchmark.run_benchmark(bench_name, dry_run=True)
            print(f"    Success: {'[PASS]' if result.success else '[FAIL]'}")
            print(f"    Score: {result.performance_score:.1f}/100")
            print(f"    Duration: {result.duration:.1f}s")
        except Exception as e:
            print(f"    Error: {e}")


def demo_performance_metrics():
    """Demonstrate performance metrics"""
    print_header("PERFORMANCE METRICS DEMO")
    
    benchmark = PerformanceBenchmark()
    
    # Show metric types
    print_section("Available Metric Types")
    metric_types = [
        "Response Time",
        "Throughput", 
        "CPU Usage",
        "Memory Usage",
        "Disk Usage",
        "Network Latency",
        "Error Rate",
        "Concurrent Users",
        "Request Rate",
        "Success Rate"
    ]
    
    for metric_type in metric_types:
        print(f"  • {metric_type}")
    
    # Demonstrate metric collection
    print_section("Metric Collection Demo")
    print("Collecting sample metrics...")
    
    try:
        # Run a quick benchmark to collect metrics
        result = benchmark.run_benchmark("API Response Test", dry_run=True)
        
        if result.metrics:
            print(f"  Collected {len(result.metrics)} metrics")
            
            # Group metrics by type
            by_type = {}
            for metric in result.metrics:
                metric_type = metric.metric_type.value
                if metric_type not in by_type:
                    by_type[metric_type] = []
                by_type[metric_type].append(metric.value)
            
            print("  Metric Summary:")
            for metric_type, values in by_type.items():
                if values:
                    avg_value = sum(values) / len(values)
                    print(f"    {metric_type}: {avg_value:.2f} (avg)")
        else:
            print("  No metrics collected")
    
    except Exception as e:
        print(f"  Error: {e}")


def demo_performance_optimization():
    """Demonstrate performance optimization features"""
    print_header("PERFORMANCE OPTIMIZATION DEMO")
    
    benchmark = PerformanceBenchmark()
    
    # Show optimization recommendations
    print_section("Optimization Recommendations")
    
    # Run a benchmark to get recommendations
    try:
        result = benchmark.run_benchmark("Stress Test", dry_run=True)
        
        if result.bottlenecks:
            print("  Bottlenecks Detected:")
            for bottleneck in result.bottlenecks:
                severity_icon = "[HIGH]" if bottleneck['severity'] == 'high' else "[MED]"
                print(f"    {severity_icon} {bottleneck['type']}: {bottleneck['description']}")
        
        if result.recommendations:
            print("  Optimization Recommendations:")
            for rec in result.recommendations:
                print(f"    - {rec}")
        
        # Performance score analysis
        print(f"  Performance Score: {result.performance_score:.1f}/100")
        if result.performance_score >= 90:
            print("    [EXCELLENT] Performance is excellent")
        elif result.performance_score >= 70:
            print("    [GOOD] Performance is good")
        elif result.performance_score >= 50:
            print("    [FAIR] Performance needs improvement")
        else:
            print("    [POOR] Performance requires immediate attention")
    
    except Exception as e:
        print(f"  Error: {e}")


def main():
    """Main demo function"""
    print("[PERF] NEO Framework Performance Benchmarking Demo")
    print("This demo showcases performance testing capabilities")
    print("All benchmarks run in DRY RUN mode for safety")
    
    try:
        # Run all demos
        demo_basic_benchmarking()
        demo_benchmark_suites()
        demo_performance_monitoring()
        demo_performance_analysis()
        demo_advanced_benchmarking()
        demo_performance_metrics()
        demo_performance_optimization()
        
        print_header("DEMO COMPLETED")
        print("[PASS] All performance benchmarking demos completed successfully!")
        print("[TIP] Try running actual benchmarks with: python performance_cli.py run <benchmark_name>")
        print("[STATS] Generate reports with: python performance_cli.py report")
        print("[MONITOR] Monitor system with: python performance_cli.py monitor")
        
    except KeyboardInterrupt:
        print("\n[STOP] Demo stopped by user")
    except Exception as e:
        print(f"\n[ERROR] Demo error: {e}")


if __name__ == "__main__":
    main()
