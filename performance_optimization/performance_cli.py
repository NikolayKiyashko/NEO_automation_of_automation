#!/usr/bin/env python3
"""
NEO Framework - Performance Benchmarking CLI
Command-line interface for performance testing
"""

import argparse
import json
import sys
import statistics
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

from performance_benchmark import PerformanceBenchmark, BenchmarkType, MetricType


class PerformanceCLI:
    """Command-line interface for performance benchmarking"""
    
    def __init__(self):
        self.benchmark = PerformanceBenchmark()
    
    def list_benchmarks(self, args):
        """List available benchmarks"""
        benchmarks = self.benchmark.list_benchmarks()
        
        if not benchmarks:
            print("No benchmarks available")
            return
        
        print(f"\n{'='*60}")
        print("AVAILABLE PERFORMANCE BENCHMARKS")
        print(f"{'='*60}")
        
        for bench in benchmarks:
            print(f"\n[PERF] {bench['name']}")
            print(f"   Type: {bench['benchmark_type']}")
            print(f"   Duration: {bench['duration']}s")
            print(f"   Concurrent Users: {bench['concurrent_users']}")
            print(f"   Target Services: {', '.join(bench['target_services'])}")
            print(f"   Expected Throughput: {bench['expected_throughput']} req/s")
            print(f"   Max Response Time: {bench['max_response_time']}ms")
            print(f"   Max Error Rate: {bench['max_error_rate']}%")
    
    def run_benchmark(self, args):
        """Run a performance benchmark"""
        benchmark_name = args.benchmark_name
        dry_run = args.dry_run
        
        try:
            print(f"\n{'='*60}")
            print(f"RUNNING PERFORMANCE BENCHMARK: {benchmark_name}")
            print(f"{'='*60}")
            
            if dry_run:
                print("[DRY] DRY RUN MODE - No actual load will be applied")
            
            result = self.benchmark.run_benchmark(benchmark_name, dry_run=dry_run)
            
            print(f"\n[STATS] BENCHMARK RESULTS:")
            print(f"   Success: {'[PASS]' if result.success else '[FAIL]'}")
            print(f"   Duration: {result.duration:.1f}s")
            print(f"   Performance Score: {result.performance_score:.1f}/100")
            print(f"   Total Requests: {result.total_requests}")
            print(f"   Successful: {result.successful_requests}")
            print(f"   Failed: {result.failed_requests}")
            
            # Summary statistics
            if result.summary_stats:
                print(f"\n[PERF] PERFORMANCE METRICS:")
                for key, value in result.summary_stats.items():
                    if isinstance(value, float):
                        print(f"   {key}: {value:.2f}")
                    else:
                        print(f"   {key}: {value}")
            
            # Bottlenecks
            if result.bottlenecks:
                print(f"\n[WARN] BOTTLENECKS DETECTED:")
                for bottleneck in result.bottlenecks:
                    severity_icon = "[HIGH]" if bottleneck['severity'] == 'high' else "[MED]"
                    print(f"   {severity_icon} {bottleneck['type']}: {bottleneck['description']}")
            
            # Recommendations
            if result.recommendations:
                print(f"\n[TIP] RECOMMENDATIONS:")
                for rec in result.recommendations:
                    print(f"   - {rec}")
            
            # Save result to file
            if args.save:
                filename = f"performance_result_{benchmark_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, "w") as f:
                    json.dump(result.__dict__, f, indent=2, default=str)
                print(f"\n[SAVE] Result saved to: {filename}")
        
        except Exception as e:
            print(f"[ERROR] Error running benchmark: {e}")
            sys.exit(1)
    
    def show_results(self, args):
        """Show benchmark results"""
        benchmark_name = args.benchmark_name
        results = self.benchmark.get_benchmark_results(benchmark_name)
        
        if not results:
            print("No results found")
            return
        
        print(f"\n{'='*60}")
        print("PERFORMANCE BENCHMARK RESULTS")
        print(f"{'='*60}")
        
        for result in results:
            print(f"\n[PERF] Benchmark: {result['config']['name']}")
            print(f"   Start Time: {result['start_time']}")
            print(f"   End Time: {result['end_time']}")
            print(f"   Duration: {result['duration']:.1f}s")
            print(f"   Success: {'[PASS]' if result['success'] else '[FAIL]'}")
            print(f"   Performance Score: {result['performance_score']:.1f}/100")
            print(f"   Total Requests: {result['total_requests']}")
            print(f"   Successful: {result['successful_requests']}")
            print(f"   Failed: {result['failed_requests']}")
            
            if result['summary_stats']:
                stats = result['summary_stats']
                print(f"   Avg Response Time: {stats.get('avg_response_time', 0):.2f}ms")
                print(f"   Throughput: {stats.get('throughput', 0):.2f} req/s")
                print(f"   Error Rate: {stats.get('error_rate', 0):.2f}%")
    
    def generate_report(self, args):
        """Generate performance report"""
        report = self.benchmark.generate_performance_report()
        
        if "error" in report:
            print(f"[ERROR] {report['error']}")
            return
        
        print(f"\n{'='*60}")
        print("PERFORMANCE BENCHMARKING REPORT")
        print(f"{'='*60}")
        
        print(f"\n[STATS] SUMMARY:")
        print(f"   Total Benchmarks: {report['total_benchmarks']}")
        print(f"   Successful: {report['successful_benchmarks']}")
        print(f"   Success Rate: {report['success_rate']:.1%}")
        print(f"   Average Performance Score: {report['average_performance_score']:.1f}/100")
        
        if report['benchmarks_by_type']:
            print(f"\n[PERF] BY BENCHMARK TYPE:")
            for bench_type, count in report['benchmarks_by_type'].items():
                print(f"   {bench_type}: {count}")
        
        if report['top_recommendations']:
            print(f"\n[TIP] TOP RECOMMENDATIONS:")
            for rec, count in report['top_recommendations'][:5]:
                print(f"   - {rec} (mentioned {count} times)")
        
        if report['performance_trends']:
            trends = report['performance_trends']
            print(f"\n[TREND] PERFORMANCE TRENDS:")
            print(f"   Trend: {trends['trend']}")
            print(f"   Latest Score: {trends['latest_score']:.1f}")
            print(f"   Score Variance: {trends['score_variance']:.2f}")
        
        # Save report
        if args.save:
            filename = f"performance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, "w") as f:
                json.dump(report, f, indent=2)
            print(f"\n[SAVE] Report saved to: {filename}")
    
    def run_suite(self, args):
        """Run a suite of benchmarks"""
        suite_name = args.suite_name
        
        # Define benchmark suites
        suites = {
            "basic": [
                "Basic Load Test",
                "API Response Test"
            ],
            "comprehensive": [
                "Basic Load Test",
                "Stress Test",
                "API Response Test",
                "Scalability Test"
            ],
            "extreme": [
                "Basic Load Test",
                "Stress Test",
                "Spike Test",
                "Endurance Test",
                "Scalability Test"
            ]
        }
        
        if suite_name not in suites:
            print(f"Unknown suite: {suite_name}")
            print(f"Available suites: {', '.join(suites.keys())}")
            return
        
        benchmarks = suites[suite_name]
        dry_run = args.dry_run
        
        print(f"\n{'='*60}")
        print(f"RUNNING PERFORMANCE SUITE: {suite_name.upper()}")
        print(f"Benchmarks: {len(benchmarks)}")
        print(f"{'='*60}")
        
        if dry_run:
            print("[DRY] DRY RUN MODE - No actual load will be applied")
        
        results = []
        for i, bench_name in enumerate(benchmarks, 1):
            print(f"\n[{i}/{len(benchmarks)}] Running: {bench_name}")
            try:
                result = self.benchmark.run_benchmark(bench_name, dry_run=dry_run)
                results.append(result)
                print(f"   Result: {'[PASS]' if result.success else '[FAIL]'}")
                print(f"   Score: {result.performance_score:.1f}/100")
            except Exception as e:
                print(f"   Error: {e}")
        
        # Summary
        successful = len([r for r in results if r.success])
        avg_score = statistics.mean([r.performance_score for r in results]) if results else 0
        
        print(f"\n[STATS] SUITE SUMMARY:")
        print(f"   Total: {len(results)}")
        print(f"   Successful: {successful}")
        print(f"   Success Rate: {successful/len(results):.1%}" if results else "   Success Rate: N/A")
        print(f"   Average Score: {avg_score:.1f}/100")
    
    def monitor_performance(self, args):
        """Monitor system performance"""
        duration = args.duration
        interval = args.interval
        
        print(f"\n{'='*60}")
        print("SYSTEM PERFORMANCE MONITORING")
        print(f"Duration: {duration}s, Interval: {interval}s")
        print(f"{'='*60}")
        
        import time
        
        start_time = time.time()
        
        try:
            while time.time() - start_time < duration:
                metrics = self.benchmark.system_monitor.get_system_metrics()
                
                timestamp = datetime.now().strftime("%H:%M:%S")
                print(f"[{timestamp}] CPU: {metrics['cpu_percent']:.1f}%, "
                      f"Memory: {metrics['memory_percent']:.1f}%, "
                      f"Disk: {metrics['disk_percent']:.1f}%")
                
                time.sleep(interval)
        
        except KeyboardInterrupt:
            print("\n\n[STOP] Monitoring stopped by user")
    
    def compare_benchmarks(self, args):
        """Compare benchmark results"""
        benchmark_names = args.benchmark_names.split(',')
        
        print(f"\n{'='*60}")
        print("BENCHMARK COMPARISON")
        print(f"{'='*60}")
        
        comparison_data = []
        
        for bench_name in benchmark_names:
            results = self.benchmark.get_benchmark_results(bench_name)
            if results:
                latest_result = results[-1]  # Get most recent result
                comparison_data.append({
                    'name': bench_name,
                    'success': latest_result['success'],
                    'score': latest_result['performance_score'],
                    'duration': latest_result['duration'],
                    'total_requests': latest_result['total_requests'],
                    'successful_requests': latest_result['successful_requests']
                })
        
        if not comparison_data:
            print("No results found for comparison")
            return
        
        # Display comparison table
        print(f"\n{'Benchmark':<20} {'Success':<8} {'Score':<8} {'Duration':<10} {'Requests':<10}")
        print("-" * 70)
        
        for data in comparison_data:
            success_str = "[PASS]" if data['success'] else "[FAIL]"
            print(f"{data['name']:<20} {success_str:<8} {data['score']:<8.1f} "
                  f"{data['duration']:<10.1f} {data['total_requests']:<10}")
        
        # Find best performer
        if comparison_data:
            best = max(comparison_data, key=lambda x: x['score'])
            print(f"\n[WINNER] Best Performance: {best['name']} (Score: {best['score']:.1f})")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="NEO Framework Performance Benchmarking CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python performance_cli.py list
  python performance_cli.py run "Basic Load Test" --dry-run
  python performance_cli.py run "Stress Test" --save
  python performance_cli.py results
  python performance_cli.py report --save
  python performance_cli.py suite basic --dry-run
  python performance_cli.py monitor --duration 60 --interval 5
  python performance_cli.py compare "Basic Load Test,Stress Test"
        """,
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # List benchmarks
    list_parser = subparsers.add_parser("list", help="List available benchmarks")
    
    # Run benchmark
    run_parser = subparsers.add_parser("run", help="Run a performance benchmark")
    run_parser.add_argument("benchmark_name", help="Benchmark name to run")
    run_parser.add_argument(
        "--dry-run", action="store_true", help="Simulate without actual load"
    )
    run_parser.add_argument("--save", action="store_true", help="Save results to file")
    
    # Show results
    results_parser = subparsers.add_parser("results", help="Show benchmark results")
    results_parser.add_argument("--benchmark-name", help="Filter by benchmark name")
    
    # Generate report
    report_parser = subparsers.add_parser("report", help="Generate performance report")
    report_parser.add_argument(
        "--save", action="store_true", help="Save report to file"
    )
    
    # Run suite
    suite_parser = subparsers.add_parser("suite", help="Run a suite of benchmarks")
    suite_parser.add_argument(
        "suite_name",
        choices=["basic", "comprehensive", "extreme"],
        help="Suite name to run",
    )
    suite_parser.add_argument(
        "--dry-run", action="store_true", help="Simulate without actual load"
    )
    
    # Monitor performance
    monitor_parser = subparsers.add_parser("monitor", help="Monitor system performance")
    monitor_parser.add_argument(
        "--duration", type=int, default=60, help="Monitoring duration in seconds"
    )
    monitor_parser.add_argument(
        "--interval", type=int, default=5, help="Check interval in seconds"
    )
    
    # Compare benchmarks
    compare_parser = subparsers.add_parser("compare", help="Compare benchmark results")
    compare_parser.add_argument(
        "benchmark_names", help="Comma-separated list of benchmark names to compare"
    )
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    cli = PerformanceCLI()
    
    try:
        if args.command == "list":
            cli.list_benchmarks(args)
        elif args.command == "run":
            cli.run_benchmark(args)
        elif args.command == "results":
            cli.show_results(args)
        elif args.command == "report":
            cli.generate_report(args)
        elif args.command == "suite":
            cli.run_suite(args)
        elif args.command == "monitor":
            cli.monitor_performance(args)
        elif args.command == "compare":
            cli.compare_benchmarks(args)
    
    except KeyboardInterrupt:
        print("\n\n[STOP] Operation cancelled by user")
    except Exception as e:
        print(f"[ERROR] Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
