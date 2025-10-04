"""
NEO Framework - Performance Tests
Comprehensive performance testing suite
"""

import pytest
import requests
import time
import asyncio
import aiohttp
import statistics
from typing import Dict, Any, List
import concurrent.futures
from pathlib import Path
import psutil
import json


class PerformanceTester:
    """Performance testing for NEO Framework"""
    
    def __init__(self):
        self.base_urls = {
            "core": "http://localhost:8000",
            "parser": "http://localhost:8001", 
            "generator": "http://localhost:8002",
            "runner": "http://localhost:8003",
            "ci": "http://localhost:8004"
        }
        
        self.performance_thresholds = {
            "response_time_p95": 2.0,    # 95th percentile < 2s
            "response_time_avg": 1.0,    # Average < 1s
            "throughput_min": 10,        # Min 10 requests/second
            "error_rate_max": 0.01,      # Max 1% error rate
            "memory_usage_max": 512,     # Max 512MB per service
            "cpu_usage_max": 0.8,        # Max 80% CPU
        }
    
    @pytest.mark.performance
    def test_response_time_benchmarks(self):
        """Test response time benchmarks for all services"""
        
        print("⚡ Testing response time benchmarks...")
        
        for service, url in self.base_urls.items():
            response_times = []
            
            # Warm up
            for _ in range(5):
                try:
                    requests.get(f"{url}/health", timeout=5)
                except:
                    pass
            
            # Measure response times
            for _ in range(100):
                try:
                    start_time = time.time()
                    response = requests.get(f"{url}/health", timeout=10)
                    end_time = time.time()
                    
                    if response.status_code == 200:
                        response_times.append(end_time - start_time)
                        
                except requests.exceptions.RequestException:
                    # Skip failed requests
                    pass
            
            if response_times:
                avg_time = statistics.mean(response_times)
                p95_time = statistics.quantiles(response_times, n=20)[18]  # 95th percentile
                p99_time = statistics.quantiles(response_times, n=100)[98]  # 99th percentile
                
                print(f"  {service}:")
                print(f"    Average: {avg_time:.3f}s")
                print(f"    95th percentile: {p95_time:.3f}s")
                print(f"    99th percentile: {p99_time:.3f}s")
                
                # Assert performance thresholds
                assert avg_time < self.performance_thresholds["response_time_avg"], \
                    f"Average response time for {service} too slow: {avg_time:.3f}s"
                
                assert p95_time < self.performance_thresholds["response_time_p95"], \
                    f"95th percentile response time for {service} too slow: {p95_time:.3f}s"
            else:
                pytest.skip(f"No successful requests for {service}")
    
    @pytest.mark.performance
    def test_throughput_benchmarks(self):
        """Test throughput benchmarks for all services"""
        
        print("[START] Testing throughput benchmarks...")
        
        for service, url in self.base_urls.items():
            successful_requests = 0
            failed_requests = 0
            
            def make_request():
                try:
                    response = requests.get(f"{url}/health", timeout=5)
                    return response.status_code == 200
                except:
                    return False
            
            # Test throughput with concurrent requests
            start_time = time.time()
            
            with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
                futures = [executor.submit(make_request) for _ in range(200)]
                
                for future in concurrent.futures.as_completed(futures):
                    if future.result():
                        successful_requests += 1
                    else:
                        failed_requests += 1
            
            end_time = time.time()
            duration = end_time - start_time
            
            total_requests = successful_requests + failed_requests
            throughput = successful_requests / duration
            error_rate = failed_requests / total_requests if total_requests > 0 else 0
            
            print(f"  {service}:")
            print(f"    Throughput: {throughput:.1f} req/s")
            print(f"    Error rate: {error_rate:.2%}")
            print(f"    Duration: {duration:.2f}s")
            
            # Assert throughput thresholds
            if successful_requests > 0:
                assert throughput >= self.performance_thresholds["throughput_min"], \
                    f"Throughput for {service} too low: {throughput:.1f} req/s"
                
                assert error_rate <= self.performance_thresholds["error_rate_max"], \
                    f"Error rate for {service} too high: {error_rate:.2%}"
    
    @pytest.mark.performance
    @pytest.mark.asyncio
    async def test_async_performance(self):
        """Test async performance with aiohttp"""
        
        print("[UPDATE] Testing async performance...")
        
        async def make_async_request(session, url):
            try:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as response:
                    return response.status == 200
            except:
                return False
        
        for service, url in self.base_urls.items():
            successful_requests = 0
            
            start_time = time.time()
            
            async with aiohttp.ClientSession() as session:
                tasks = [make_async_request(session, f"{url}/health") for _ in range(500)]
                results = await asyncio.gather(*tasks, return_exceptions=True)
                
                successful_requests = sum(1 for result in results if result is True)
            
            end_time = time.time()
            duration = end_time - start_time
            
            if successful_requests > 0:
                async_throughput = successful_requests / duration
                
                print(f"  {service} (async):")
                print(f"    Throughput: {async_throughput:.1f} req/s")
                print(f"    Duration: {duration:.2f}s")
                
                # Async should be faster than sync
                assert async_throughput >= self.performance_thresholds["throughput_min"], \
                    f"Async throughput for {service} too low: {async_throughput:.1f} req/s"
    
    @pytest.mark.performance
    def test_memory_usage(self):
        """Test memory usage of services"""
        
        print("💾 Testing memory usage...")
        
        # Get process information for services
        service_processes = {}
        
        for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'memory_info']):
            try:
                cmdline = ' '.join(proc.info['cmdline']) if proc.info['cmdline'] else ''
                
                # Look for NEO services
                for service in self.base_urls.keys():
                    if f"neo-{service}" in cmdline.lower() or f"{service}/main.py" in cmdline:
                        service_processes[service] = proc.info
                        break
                        
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        for service, proc_info in service_processes.items():
            memory_mb = proc_info['memory_info'].rss / 1024 / 1024
            
            print(f"  {service}:")
            print(f"    Memory usage: {memory_mb:.1f} MB")
            
            # Assert memory usage threshold
            assert memory_mb < self.performance_thresholds["memory_usage_max"], \
                f"Memory usage for {service} too high: {memory_mb:.1f} MB"
    
    @pytest.mark.performance
    def test_cpu_usage_under_load(self):
        """Test CPU usage under load"""
        
        print("🔥 Testing CPU usage under load...")
        
        # Get initial CPU usage
        initial_cpu = psutil.cpu_percent(interval=1)
        
        def generate_load(service_url):
            """Generate load on a service"""
            for _ in range(50):
                try:
                    requests.get(f"{service_url}/health", timeout=2)
                except:
                    pass
        
        # Generate load on all services
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(self.base_urls)) as executor:
            futures = [
                executor.submit(generate_load, url) 
                for url in self.base_urls.values()
            ]
            
            # Monitor CPU during load
            cpu_readings = []
            start_time = time.time()
            
            while time.time() - start_time < 30:  # Monitor for 30 seconds
                cpu_readings.append(psutil.cpu_percent(interval=0.1))
            
            # Wait for load generation to complete
            concurrent.futures.wait(futures)
        
        if cpu_readings:
            max_cpu = max(cpu_readings)
            avg_cpu = statistics.mean(cpu_readings)
            
            print(f"  CPU usage under load:")
            print(f"    Average: {avg_cpu:.1f}%")
            print(f"    Maximum: {max_cpu:.1f}%")
            
            # Assert CPU usage threshold
            assert max_cpu < (self.performance_thresholds["cpu_usage_max"] * 100), \
                f"CPU usage too high under load: {max_cpu:.1f}%"
    
    @pytest.mark.performance
    def test_startup_time(self):
        """Test service startup time"""
        
        print("[START] Testing startup time...")
        
        # This test assumes services are being started fresh
        # In a real scenario, you might restart Docker containers
        
        startup_times = {}
        
        for service, url in self.base_urls.items():
            start_time = time.time()
            max_wait_time = 60  # 60 seconds max
            
            while time.time() - start_time < max_wait_time:
                try:
                    response = requests.get(f"{url}/health", timeout=2)
                    if response.status_code == 200:
                        startup_time = time.time() - start_time
                        startup_times[service] = startup_time
                        break
                except:
                    pass
                
                time.sleep(0.5)
            else:
                startup_times[service] = max_wait_time  # Timeout
        
        for service, startup_time in startup_times.items():
            print(f"  {service}: {startup_time:.1f}s")
            
            # Assert startup time (30 seconds should be reasonable)
            assert startup_time < 30, f"Startup time for {service} too slow: {startup_time:.1f}s"
    
    @pytest.mark.performance
    def test_concurrent_user_simulation(self):
        """Simulate concurrent users"""
        
        print("👥 Testing concurrent user simulation...")
        
        def simulate_user_session(service_url):
            """Simulate a user session with multiple requests"""
            session = requests.Session()
            response_times = []
            
            try:
                # Simulate user workflow
                workflows = [
                    f"{service_url}/health",
                    f"{service_url}/",
                    f"{service_url}/docs" if "core" in service_url else f"{service_url}/health"
                ]
                
                for endpoint in workflows:
                    start_time = time.time()
                    try:
                        response = session.get(endpoint, timeout=5)
                        response_times.append(time.time() - start_time)
                        
                        # Small delay between requests (human-like)
                        time.sleep(0.1)
                    except:
                        pass
                
                return response_times
                
            finally:
                session.close()
        
        # Simulate 20 concurrent users
        concurrent_users = 20
        
        for service, url in self.base_urls.items():
            print(f"  Testing {service} with {concurrent_users} concurrent users...")
            
            start_time = time.time()
            
            with concurrent.futures.ThreadPoolExecutor(max_workers=concurrent_users) as executor:
                futures = [
                    executor.submit(simulate_user_session, url) 
                    for _ in range(concurrent_users)
                ]
                
                all_response_times = []
                for future in concurrent.futures.as_completed(futures):
                    try:
                        response_times = future.result()
                        all_response_times.extend(response_times)
                    except:
                        pass
            
            total_duration = time.time() - start_time
            
            if all_response_times:
                avg_response_time = statistics.mean(all_response_times)
                p95_response_time = statistics.quantiles(all_response_times, n=20)[18]
                
                print(f"    Session duration: {total_duration:.2f}s")
                print(f"    Avg response time: {avg_response_time:.3f}s")
                print(f"    95th percentile: {p95_response_time:.3f}s")
                
                # Assert performance under concurrent load
                assert avg_response_time < 3.0, \
                    f"Average response time under concurrent load too slow for {service}: {avg_response_time:.3f}s"
    
    @pytest.mark.performance
    def test_stress_test(self):
        """Stress test with high load"""
        
        print("💪 Running stress test...")
        
        # High load configuration
        high_load_config = {
            "concurrent_workers": 50,
            "requests_per_worker": 100,
            "duration_seconds": 60
        }
        
        def stress_worker(service_url, requests_count):
            """Stress test worker"""
            successful = 0
            failed = 0
            
            for _ in range(requests_count):
                try:
                    response = requests.get(f"{service_url}/health", timeout=1)
                    if response.status_code == 200:
                        successful += 1
                    else:
                        failed += 1
                except:
                    failed += 1
            
            return {"successful": successful, "failed": failed}
        
        for service, url in self.base_urls.items():
            print(f"  Stress testing {service}...")
            
            start_time = time.time()
            
            with concurrent.futures.ThreadPoolExecutor(max_workers=high_load_config["concurrent_workers"]) as executor:
                futures = [
                    executor.submit(stress_worker, url, high_load_config["requests_per_worker"]) 
                    for _ in range(high_load_config["concurrent_workers"])
                ]
                
                total_successful = 0
                total_failed = 0
                
                for future in concurrent.futures.as_completed(futures):
                    try:
                        result = future.result()
                        total_successful += result["successful"]
                        total_failed += result["failed"]
                    except:
                        total_failed += high_load_config["requests_per_worker"]
            
            duration = time.time() - start_time
            total_requests = total_successful + total_failed
            
            if total_requests > 0:
                success_rate = total_successful / total_requests
                throughput = total_successful / duration
                
                print(f"    Success rate: {success_rate:.2%}")
                print(f"    Throughput: {throughput:.1f} req/s")
                print(f"    Duration: {duration:.1f}s")
                
                # Assert stress test thresholds
                assert success_rate >= 0.90, f"Success rate under stress too low for {service}: {success_rate:.2%}"
                assert throughput >= 5, f"Throughput under stress too low for {service}: {throughput:.1f} req/s"


@pytest.mark.performance
def test_framework_performance_report():
    """Generate comprehensive performance report"""
    
    print("[STATS] Generating performance report...")
    
    tester = PerformanceTester()
    
    # Collect all performance metrics
    performance_report = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "framework_version": "v2.1.0",
        "test_configuration": {
            "concurrent_users": 20,
            "stress_workers": 50,
            "measurement_duration": 60
        },
        "thresholds": tester.performance_thresholds,
        "results": {}
    }
    
    # Run performance tests and collect results
    for service, url in tester.base_urls.items():
        try:
            # Quick performance check
            response_times = []
            for _ in range(10):
                start_time = time.time()
                response = requests.get(f"{url}/health", timeout=5)
                if response.status_code == 200:
                    response_times.append(time.time() - start_time)
            
            if response_times:
                performance_report["results"][service] = {
                    "avg_response_time": statistics.mean(response_times),
                    "min_response_time": min(response_times),
                    "max_response_time": max(response_times),
                    "status": "healthy"
                }
            else:
                performance_report["results"][service] = {
                    "status": "unhealthy",
                    "error": "No successful requests"
                }
                
        except Exception as e:
            performance_report["results"][service] = {
                "status": "error",
                "error": str(e)
            }
    
    # Save performance report
    with open("performance_report.json", "w") as f:
        json.dump(performance_report, f, indent=2)
    
    print("📄 Performance report saved to performance_report.json")
    
    # Assert overall performance
    healthy_services = sum(1 for result in performance_report["results"].values() 
                          if result.get("status") == "healthy")
    
    assert healthy_services >= len(tester.base_urls) * 0.8, \
        f"Too many services performing poorly: {healthy_services}/{len(tester.base_urls)}"


if __name__ == "__main__":
    # Run performance tests
    pytest.main([__file__, "-v", "--tb=short", "-m", "performance"])
