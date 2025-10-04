#!/usr/bin/env python3
"""
NEO Framework v2.0 - Load Testing Script
Purpose: Production readiness load testing with detailed metrics
"""

import asyncio
import aiohttp
import time
import json
import statistics
import sys
from datetime import datetime
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
import argparse
import concurrent.futures
import psutil
import threading
import queue

@dataclass
class LoadTestResult:
    """Load test result data structure"""
    timestamp: str
    service: str
    endpoint: str
    response_time: float
    status_code: int
    success: bool
    error_message: Optional[str] = None

@dataclass
class LoadTestSummary:
    """Load test summary statistics"""
    service: str
    total_requests: int
    successful_requests: int
    failed_requests: int
    success_rate: float
    avg_response_time: float
    min_response_time: float
    max_response_time: float
    p50_response_time: float
    p95_response_time: float
    p99_response_time: float
    throughput: float
    errors: Dict[str, int]

class NEOFrameworkLoadTester:
    """Advanced load testing for NEO Framework"""
    
    def __init__(self):
        self.services = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001",
            "neo-generator": "http://localhost:8002", 
            "neo-runner": "http://localhost:8003",
            "neo-ci": "http://localhost:8004"
        }
        
        self.results: List[LoadTestResult] = []
        self.system_metrics = []
        self.monitoring_active = False
        
    def start_system_monitoring(self):
        """Start system resource monitoring"""
        self.monitoring_active = True
        self.monitoring_thread = threading.Thread(target=self._monitor_system_resources, daemon=True)
        self.monitoring_thread.start()
    
    def stop_system_monitoring(self):
        """Stop system resource monitoring"""
        self.monitoring_active = False
    
    def _monitor_system_resources(self):
        """Monitor system resources during load test"""
        while self.monitoring_active:
            try:
                cpu_percent = psutil.cpu_percent(interval=1)
                memory = psutil.virtual_memory()
                
                self.system_metrics.append({
                    "timestamp": datetime.now().isoformat(),
                    "cpu_percent": cpu_percent,
                    "memory_percent": memory.percent,
                    "memory_used_mb": memory.used / 1024 / 1024,
                    "memory_available_mb": memory.available / 1024 / 1024
                })
                
                time.sleep(5)  # Monitor every 5 seconds
            except Exception as e:
                print(f"System monitoring error: {e}")
    
    async def make_request(self, session: aiohttp.ClientSession, service: str, endpoint: str, 
                          method: str = "GET", payload: Dict = None) -> LoadTestResult:
        """Make a single HTTP request"""
        
        url = f"{self.services[service]}{endpoint}"
        start_time = time.time()
        
        try:
            if method.upper() == "POST" and payload:
                async with session.post(url, json=payload, timeout=30) as response:
                    response_time = time.time() - start_time
                    return LoadTestResult(
                        timestamp=datetime.now().isoformat(),
                        service=service,
                        endpoint=endpoint,
                        response_time=response_time,
                        status_code=response.status,
                        success=response.status == 200
                    )
            else:
                async with session.get(url, timeout=30) as response:
                    response_time = time.time() - start_time
                    return LoadTestResult(
                        timestamp=datetime.now().isoformat(),
                        service=service,
                        endpoint=endpoint,
                        response_time=response_time,
                        status_code=response.status,
                        success=response.status == 200
                    )
                    
        except asyncio.TimeoutError:
            response_time = time.time() - start_time
            return LoadTestResult(
                timestamp=datetime.now().isoformat(),
                service=service,
                endpoint=endpoint,
                response_time=response_time,
                status_code=0,
                success=False,
                error_message="Request timeout"
            )
        except Exception as e:
            response_time = time.time() - start_time
            return LoadTestResult(
                timestamp=datetime.now().isoformat(),
                service=service,
                endpoint=endpoint,
                response_time=response_time,
                status_code=0,
                success=False,
                error_message=str(e)
            )
    
    async def run_health_check_load_test(self, concurrent_users: int = 50, 
                                       duration_seconds: int = 300) -> List[LoadTestResult]:
        """Run health check load test"""
        
        print(f"🔥 Running health check load test:")
        print(f"   Concurrent users: {concurrent_users}")
        print(f"   Duration: {duration_seconds} seconds")
        print(f"   Services: {len(self.services)}")
        
        results = []
        start_time = time.time()
        
        # Start system monitoring
        self.start_system_monitoring()
        
        try:
            async with aiohttp.ClientSession() as session:
                while time.time() - start_time < duration_seconds:
                    # Create tasks for concurrent requests
                    tasks = []
                    
                    for _ in range(concurrent_users):
                        # Distribute requests across all services
                        for service_name in self.services.keys():
                            task = self.make_request(session, service_name, "/health")
                            tasks.append(task)
                    
                    # Execute all requests concurrently
                    batch_results = await asyncio.gather(*tasks, return_exceptions=True)
                    
                    # Process results
                    for result in batch_results:
                        if isinstance(result, LoadTestResult):
                            results.append(result)
                        elif isinstance(result, Exception):
                            # Handle exceptions
                            results.append(LoadTestResult(
                                timestamp=datetime.now().isoformat(),
                                service="unknown",
                                endpoint="/health",
                                response_time=0,
                                status_code=0,
                                success=False,
                                error_message=str(result)
                            ))
                    
                    # Small delay between batches
                    await asyncio.sleep(0.1)
                    
                    # Progress indicator
                    elapsed = time.time() - start_time
                    if int(elapsed) % 30 == 0:  # Every 30 seconds
                        completed_requests = len(results)
                        current_rps = completed_requests / elapsed if elapsed > 0 else 0
                        print(f"   Progress: {elapsed:.0f}s - {completed_requests} requests - {current_rps:.1f} RPS")
        
        finally:
            self.stop_system_monitoring()
        
        return results
    
    async def run_api_functionality_load_test(self, concurrent_users: int = 20,
                                            requests_per_user: int = 50) -> List[LoadTestResult]:
        """Run API functionality load test with realistic payloads"""
        
        print(f"[START] Running API functionality load test:")
        print(f"   Concurrent users: {concurrent_users}")
        print(f"   Requests per user: {requests_per_user}")
        
        results = []
        
        # Define realistic test payloads
        test_scenarios = [
            {
                "service": "neo-core",
                "endpoint": "/analyze-project",
                "method": "POST",
                "payload": {
                    "project_type": "web",
                    "description": "Load test project analysis",
                    "requirements": ["performance", "security"]
                }
            },
            {
                "service": "neo-parser", 
                "endpoint": "/parse-web",
                "method": "POST",
                "payload": {
                    "url": "https://httpbin.org/get",
                    "parse_level": "basic"
                }
            },
            {
                "service": "neo-generator",
                "endpoint": "/generate-tests",
                "method": "POST", 
                "payload": {
                    "framework": "pytest",
                    "project_data": {"name": "load_test"},
                    "test_plan": {"scenarios": ["basic"]}
                }
            }
        ]
        
        async with aiohttp.ClientSession() as session:
            # Create tasks for all users
            tasks = []
            
            for user_id in range(concurrent_users):
                for request_id in range(requests_per_user):
                    # Cycle through test scenarios
                    scenario = test_scenarios[request_id % len(test_scenarios)]
                    
                    task = self.make_request(
                        session,
                        scenario["service"],
                        scenario["endpoint"],
                        scenario["method"],
                        scenario.get("payload")
                    )
                    tasks.append(task)
            
            print(f"   Executing {len(tasks)} total requests...")
            
            # Execute all requests
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Filter out exceptions and convert to LoadTestResult objects
            valid_results = []
            for result in results:
                if isinstance(result, LoadTestResult):
                    valid_results.append(result)
        
        return valid_results
    
    def analyze_results(self, results: List[LoadTestResult]) -> Dict[str, LoadTestSummary]:
        """Analyze load test results and generate summary statistics"""
        
        # Group results by service
        results_by_service = {}
        for result in results:
            service = result.service
            if service not in results_by_service:
                results_by_service[service] = []
            results_by_service[service].append(result)
        
        # Calculate statistics for each service
        summaries = {}
        
        for service, service_results in results_by_service.items():
            successful_results = [r for r in service_results if r.success]
            failed_results = [r for r in service_results if not r.success]
            
            total_requests = len(service_results)
            successful_requests = len(successful_results)
            failed_requests = len(failed_results)
            success_rate = successful_requests / total_requests if total_requests > 0 else 0
            
            # Response time statistics (only for successful requests)
            if successful_results:
                response_times = [r.response_time for r in successful_results]
                avg_response_time = statistics.mean(response_times)
                min_response_time = min(response_times)
                max_response_time = max(response_times)
                p50_response_time = statistics.median(response_times)
                
                # Calculate percentiles
                if len(response_times) >= 20:
                    p95_response_time = statistics.quantiles(response_times, n=20)[18]  # 95th percentile
                else:
                    p95_response_time = max_response_time
                
                if len(response_times) >= 100:
                    p99_response_time = statistics.quantiles(response_times, n=100)[98]  # 99th percentile
                else:
                    p99_response_time = max_response_time
            else:
                avg_response_time = 0
                min_response_time = 0
                max_response_time = 0
                p50_response_time = 0
                p95_response_time = 0
                p99_response_time = 0
            
            # Calculate throughput (requests per second)
            if service_results:
                test_duration = max([
                    datetime.fromisoformat(r.timestamp) for r in service_results
                ]) - min([
                    datetime.fromisoformat(r.timestamp) for r in service_results
                ])
                throughput = total_requests / test_duration.total_seconds() if test_duration.total_seconds() > 0 else 0
            else:
                throughput = 0
            
            # Collect error statistics
            errors = {}
            for result in failed_results:
                error_key = result.error_message or f"HTTP_{result.status_code}"
                errors[error_key] = errors.get(error_key, 0) + 1
            
            summaries[service] = LoadTestSummary(
                service=service,
                total_requests=total_requests,
                successful_requests=successful_requests,
                failed_requests=failed_requests,
                success_rate=success_rate,
                avg_response_time=avg_response_time,
                min_response_time=min_response_time,
                max_response_time=max_response_time,
                p50_response_time=p50_response_time,
                p95_response_time=p95_response_time,
                p99_response_time=p99_response_time,
                throughput=throughput,
                errors=errors
            )
        
        return summaries
    
    def generate_load_test_report(self, results: List[LoadTestResult], 
                                summaries: Dict[str, LoadTestSummary]) -> Dict[str, Any]:
        """Generate comprehensive load test report"""
        
        # Calculate overall statistics
        total_requests = len(results)
        successful_requests = len([r for r in results if r.success])
        failed_requests = total_requests - successful_requests
        overall_success_rate = successful_requests / total_requests if total_requests > 0 else 0
        
        # System resource analysis
        system_analysis = {}
        if self.system_metrics:
            cpu_values = [m["cpu_percent"] for m in self.system_metrics]
            memory_values = [m["memory_percent"] for m in self.system_metrics]
            
            system_analysis = {
                "avg_cpu_percent": statistics.mean(cpu_values),
                "max_cpu_percent": max(cpu_values),
                "avg_memory_percent": statistics.mean(memory_values),
                "max_memory_percent": max(memory_values),
                "samples_collected": len(self.system_metrics)
            }
        
        # Performance assessment
        performance_grade = "EXCELLENT"
        issues = []
        
        for service, summary in summaries.items():
            if summary.success_rate < 0.95:
                performance_grade = "NEEDS_IMPROVEMENT"
                issues.append(f"{service}: Low success rate ({summary.success_rate:.1%})")
            
            if summary.avg_response_time > 2.0:
                if performance_grade == "EXCELLENT":
                    performance_grade = "GOOD"
                issues.append(f"{service}: High average response time ({summary.avg_response_time:.2f}s)")
            
            if summary.p95_response_time > 5.0:
                performance_grade = "NEEDS_IMPROVEMENT"
                issues.append(f"{service}: High P95 response time ({summary.p95_response_time:.2f}s)")
        
        # Generate recommendations
        recommendations = []
        
        if overall_success_rate < 0.95:
            recommendations.append("Investigate and fix service reliability issues")
        
        if system_analysis.get("max_cpu_percent", 0) > 80:
            recommendations.append("Consider CPU optimization or horizontal scaling")
        
        if system_analysis.get("max_memory_percent", 0) > 80:
            recommendations.append("Optimize memory usage or increase available memory")
        
        for service, summary in summaries.items():
            if summary.avg_response_time > 1.0:
                recommendations.append(f"Optimize {service} response time (current: {summary.avg_response_time:.2f}s)")
        
        if not recommendations:
            recommendations.append("Performance meets all targets - system is production ready!")
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "framework_version": "2.0.0",
            "load_test_summary": {
                "total_requests": total_requests,
                "successful_requests": successful_requests,
                "failed_requests": failed_requests,
                "overall_success_rate": overall_success_rate,
                "performance_grade": performance_grade
            },
            "service_summaries": {service: asdict(summary) for service, summary in summaries.items()},
            "system_resource_analysis": system_analysis,
            "performance_issues": issues,
            "recommendations": recommendations,
            "detailed_results": [asdict(result) for result in results[:1000]]  # Limit to first 1000 for file size
        }
        
        return report
    
    def display_results(self, summaries: Dict[str, LoadTestSummary], report: Dict[str, Any]):
        """Display load test results in a formatted way"""
        
        print(f"\n[TARGET] Load Test Results Summary")
        print("=" * 50)
        
        # Overall statistics
        overall = report["load_test_summary"]
        print(f"Total Requests: {overall['total_requests']}")
        print(f"Successful: {overall['successful_requests']} ({overall['overall_success_rate']:.1%})")
        print(f"Failed: {overall['failed_requests']}")
        print(f"Performance Grade: {overall['performance_grade']}")
        
        # Service-by-service breakdown
        print(f"\n[STATS] Service Performance Breakdown")
        print("-" * 50)
        
        for service, summary in summaries.items():
            print(f"\n{service.upper()}:")
            print(f"  Success Rate: {summary.success_rate:.1%}")
            print(f"  Avg Response Time: {summary.avg_response_time:.3f}s")
            print(f"  P95 Response Time: {summary.p95_response_time:.3f}s")
            print(f"  Throughput: {summary.throughput:.1f} req/s")
            
            if summary.errors:
                print(f"  Errors: {dict(list(summary.errors.items())[:3])}")  # Show top 3 errors
        
        # System resources
        if "system_resource_analysis" in report and report["system_resource_analysis"]:
            system = report["system_resource_analysis"]
            print(f"\n💻 System Resource Usage")
            print("-" * 30)
            print(f"CPU: Avg {system['avg_cpu_percent']:.1f}%, Max {system['max_cpu_percent']:.1f}%")
            print(f"Memory: Avg {system['avg_memory_percent']:.1f}%, Max {system['max_memory_percent']:.1f}%")
        
        # Recommendations
        if report["recommendations"]:
            print(f"\n💡 Recommendations")
            print("-" * 20)
            for i, rec in enumerate(report["recommendations"], 1):
                print(f"{i}. {rec}")

async def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="NEO Framework Load Testing")
    parser.add_argument("--test-type", choices=["health", "api", "both"], default="both",
                       help="Type of load test to run")
    parser.add_argument("--concurrent-users", type=int, default=50,
                       help="Number of concurrent users")
    parser.add_argument("--duration", type=int, default=300,
                       help="Test duration in seconds (for health test)")
    parser.add_argument("--requests-per-user", type=int, default=50,
                       help="Requests per user (for API test)")
    parser.add_argument("--output", default="load_test_report.json",
                       help="Output report filename")
    
    args = parser.parse_args()
    
    tester = NEOFrameworkLoadTester()
    all_results = []
    
    print(f"[START] NEO Framework v2.0 - Load Testing Suite")
    print("=" * 50)
    
    try:
        if args.test_type in ["health", "both"]:
            print(f"\n1️⃣ Running Health Check Load Test...")
            health_results = await tester.run_health_check_load_test(
                concurrent_users=args.concurrent_users,
                duration_seconds=args.duration
            )
            all_results.extend(health_results)
            print(f"   Completed: {len(health_results)} requests")
        
        if args.test_type in ["api", "both"]:
            print(f"\n2️⃣ Running API Functionality Load Test...")
            api_results = await tester.run_api_functionality_load_test(
                concurrent_users=args.concurrent_users // 2,  # Reduce load for complex requests
                requests_per_user=args.requests_per_user
            )
            all_results.extend(api_results)
            print(f"   Completed: {len(api_results)} requests")
        
        # Analyze results
        print(f"\n📈 Analyzing results...")
        summaries = tester.analyze_results(all_results)
        
        # Generate report
        report = tester.generate_load_test_report(all_results, summaries)
        
        # Display results
        tester.display_results(summaries, report)
        
        # Save report
        with open(args.output, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n📄 Detailed report saved to: {args.output}")
        
        # Determine exit code based on performance
        performance_grade = report["load_test_summary"]["performance_grade"]
        
        if performance_grade == "EXCELLENT":
            print(f"\n[SUCCESS] Load test PASSED - System ready for production!")
            return 0
        elif performance_grade == "GOOD":
            print(f"\n[OK] Load test PASSED with minor issues - System mostly ready")
            return 0
        else:
            print(f"\n[WARN] Load test revealed performance issues - Review recommendations")
            return 1
    
    except KeyboardInterrupt:
        print(f"\n⏹️ Load test interrupted by user")
        return 130
    except Exception as e:
        print(f"\n[FAIL] Load test failed with error: {e}")
        return 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
