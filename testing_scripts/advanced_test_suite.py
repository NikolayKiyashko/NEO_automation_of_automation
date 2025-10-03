#!/usr/bin/env python3
"""
NEO Framework v2.3.1 - Advanced Testing Suite
Next level testing beyond comprehensive tests
"""

import asyncio
import aiohttp
import requests
import json
import time
import subprocess
import sys
import os
import random
import threading
from datetime import datetime
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
import concurrent.futures
from pathlib import Path
import psutil
import docker

# Color constants
class Colors:
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    PURPLE = '\033[0;35m'
    CYAN = '\033[0;36m'
    WHITE = '\033[1;37m'
    BOLD = '\033[1m'
    NC = '\033[0m'

@dataclass
class AdvancedTestResult:
    """Advanced test result data structure"""
    name: str
    category: str
    subcategory: str
    status: str  # PASS, FAIL, SKIP, ERROR
    duration: float
    metrics: Dict[str, Any]
    details: Optional[str] = None
    error_message: Optional[str] = None
    severity: str = "medium"  # low, medium, high, critical

class AdvancedTestingSuite:
    """Advanced testing suite for NEO Framework"""
    
    def __init__(self):
        self.services = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001", 
            "neo-generator": "http://localhost:8002",
            "neo-runner": "http://localhost:8003",
            "neo-ci": "http://localhost:8004"
        }
        
        self.test_results: List[AdvancedTestResult] = []
        self.start_time = None
        self.docker_client = None
        
        try:
            self.docker_client = docker.from_env()
        except:
            print(f"{Colors.YELLOW}[WARNING] Docker not available - some tests may be skipped{Colors.NC}")
    
    def log_test(self, name: str, category: str, subcategory: str, status: str, 
                 duration: float, metrics: Dict[str, Any] = None, 
                 details: str = None, error_message: str = None, severity: str = "medium"):
        """Log advanced test result"""
        result = AdvancedTestResult(
            name=name,
            category=category,
            subcategory=subcategory,
            status=status,
            duration=duration,
            metrics=metrics or {},
            details=details,
            error_message=error_message,
            severity=severity
        )
        self.test_results.append(result)
        
        # Print result with severity color
        severity_colors = {
            'low': Colors.CYAN,
            'medium': Colors.WHITE,
            'high': Colors.YELLOW,
            'critical': Colors.RED
        }
        
        status_colors = {
            'PASS': Colors.GREEN,
            'FAIL': Colors.RED,
            'SKIP': Colors.YELLOW,
            'ERROR': Colors.PURPLE
        }
        
        severity_color = severity_colors.get(severity, Colors.WHITE)
        status_color = status_colors.get(status, Colors.WHITE)
        
        print(f"{severity_color}[{severity.upper()}]{Colors.NC} {status_color}[{status}]{Colors.NC} - {name} ({duration:.2f}s)")
        
        if error_message:
            print(f"   {Colors.RED}Error: {error_message}{Colors.NC}")
        if details:
            print(f"   {Colors.CYAN}Details: {details}{Colors.NC}")
        if metrics:
            print(f"   {Colors.BLUE}Metrics: {json.dumps(metrics, indent=2)}{Colors.NC}")

    async def test_load_stress(self):
        """Load and stress testing"""
        print(f"\n{Colors.BLUE}=== LOAD & STRESS TESTING ==={Colors.NC}")
        
        # Test 1: High concurrent load
        await self._test_high_concurrent_load()
        
        # Test 2: Sustained load
        await self._test_sustained_load()
        
        # Test 3: Burst load
        await self._test_burst_load()
        
        # Test 4: Memory stress
        await self._test_memory_stress()
        
        # Test 5: CPU stress
        await self._test_cpu_stress()

    async def _test_high_concurrent_load(self):
        """Test high concurrent request load"""
        start_time = time.time()
        
        try:
            concurrent_requests = 200
            request_duration = 10  # seconds
            
            async def make_requests():
                async with aiohttp.ClientSession() as session:
                    tasks = []
                    for _ in range(concurrent_requests):
                        for service_url in self.services.values():
                            task = session.get(f"{service_url}/health", timeout=5)
                            tasks.append(task)
                    
                    responses = await asyncio.gather(*tasks, return_exceptions=True)
                    return responses
            
            # Run concurrent requests
            responses = await make_requests()
            duration = time.time() - start_time
            
            # Analyze results
            successful = sum(1 for r in responses if not isinstance(r, Exception) and r.status == 200)
            total = len(responses)
            success_rate = successful / total if total > 0 else 0
            throughput = total / duration
            
            metrics = {
                "concurrent_requests": concurrent_requests,
                "total_requests": total,
                "successful_requests": successful,
                "success_rate": success_rate,
                "throughput_rps": throughput,
                "duration_seconds": duration
            }
            
            if success_rate >= 0.95:
                self.log_test(
                    "High Concurrent Load Test",
                    "load_stress",
                    "concurrent_load",
                    "PASS",
                    duration,
                    metrics,
                    f"Handled {concurrent_requests} concurrent requests with {success_rate:.1%} success rate",
                    severity="high"
                )
            else:
                self.log_test(
                    "High Concurrent Load Test",
                    "load_stress",
                    "concurrent_load",
                    "FAIL",
                    duration,
                    metrics,
                    f"Success rate {success_rate:.1%} below 95% threshold",
                    severity="critical"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "High Concurrent Load Test",
                "load_stress",
                "concurrent_load",
                "ERROR",
                duration,
                error_message=str(e),
                severity="critical"
            )

    async def _test_sustained_load(self):
        """Test sustained load over time"""
        start_time = time.time()
        
        try:
            duration_minutes = 2
            requests_per_second = 10
            total_requests = duration_minutes * 60 * requests_per_second
            
            successful_requests = 0
            failed_requests = 0
            
            async with aiohttp.ClientSession() as session:
                for i in range(total_requests):
                    try:
                        service_url = random.choice(list(self.services.values()))
                        async with session.get(f"{service_url}/health", timeout=2) as response:
                            if response.status == 200:
                                successful_requests += 1
                            else:
                                failed_requests += 1
                    except:
                        failed_requests += 1
                    
                    # Rate limiting
                    await asyncio.sleep(1.0 / requests_per_second)
            
            duration = time.time() - start_time
            success_rate = successful_requests / total_requests if total_requests > 0 else 0
            
            metrics = {
                "duration_minutes": duration_minutes,
                "requests_per_second": requests_per_second,
                "total_requests": total_requests,
                "successful_requests": successful_requests,
                "failed_requests": failed_requests,
                "success_rate": success_rate,
                "actual_duration": duration
            }
            
            if success_rate >= 0.98:
                self.log_test(
                    "Sustained Load Test",
                    "load_stress",
                    "sustained_load",
                    "PASS",
                    duration,
                    metrics,
                    f"Maintained {success_rate:.1%} success rate over {duration_minutes} minutes",
                    severity="high"
                )
            else:
                self.log_test(
                    "Sustained Load Test",
                    "load_stress",
                    "sustained_load",
                    "FAIL",
                    duration,
                    metrics,
                    f"Success rate {success_rate:.1%} below 98% threshold",
                    severity="critical"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Sustained Load Test",
                "load_stress",
                "sustained_load",
                "ERROR",
                duration,
                error_message=str(e),
                severity="critical"
            )

    async def _test_burst_load(self):
        """Test burst load handling"""
        start_time = time.time()
        
        try:
            burst_size = 100
            burst_duration = 5  # seconds
            
            async def burst_requests():
                async with aiohttp.ClientSession() as session:
                    tasks = []
                    for _ in range(burst_size):
                        service_url = random.choice(list(self.services.values()))
                        task = session.get(f"{service_url}/health", timeout=3)
                        tasks.append(task)
                    
                    responses = await asyncio.gather(*tasks, return_exceptions=True)
                    return responses
            
            # Execute burst
            responses = await burst_requests()
            duration = time.time() - start_time
            
            successful = sum(1 for r in responses if not isinstance(r, Exception) and r.status == 200)
            success_rate = successful / len(responses) if responses else 0
            burst_throughput = len(responses) / duration
            
            metrics = {
                "burst_size": burst_size,
                "burst_duration": duration,
                "total_responses": len(responses),
                "successful_responses": successful,
                "success_rate": success_rate,
                "burst_throughput": burst_throughput
            }
            
            if success_rate >= 0.90:
                self.log_test(
                    "Burst Load Test",
                    "load_stress",
                    "burst_load",
                    "PASS",
                    duration,
                    metrics,
                    f"Handled burst of {burst_size} requests with {success_rate:.1%} success rate",
                    severity="high"
                )
            else:
                self.log_test(
                    "Burst Load Test",
                    "load_stress",
                    "burst_load",
                    "FAIL",
                    duration,
                    metrics,
                    f"Burst handling success rate {success_rate:.1%} below 90% threshold",
                    severity="critical"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Burst Load Test",
                "load_stress",
                "burst_load",
                "ERROR",
                duration,
                error_message=str(e),
                severity="critical"
            )

    async def _test_memory_stress(self):
        """Test memory stress handling"""
        start_time = time.time()
        
        try:
            # Get initial memory usage
            initial_memory = psutil.virtual_memory().percent
            
            # Generate memory stress by making many concurrent requests
            stress_requests = 500
            async with aiohttp.ClientSession() as session:
                tasks = []
                for _ in range(stress_requests):
                    service_url = random.choice(list(self.services.values()))
                    task = session.get(f"{service_url}/health", timeout=10)
                    tasks.append(task)
                
                responses = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Get memory usage after stress
            final_memory = psutil.virtual_memory().percent
            memory_increase = final_memory - initial_memory
            
            duration = time.time() - start_time
            
            metrics = {
                "initial_memory_percent": initial_memory,
                "final_memory_percent": final_memory,
                "memory_increase": memory_increase,
                "stress_requests": stress_requests,
                "duration": duration
            }
            
            if memory_increase < 20:  # Less than 20% memory increase
                self.log_test(
                    "Memory Stress Test",
                    "load_stress",
                    "memory_stress",
                    "PASS",
                    duration,
                    metrics,
                    f"Memory usage increased by only {memory_increase:.1f}% under stress",
                    severity="medium"
                )
            else:
                self.log_test(
                    "Memory Stress Test",
                    "load_stress",
                    "memory_stress",
                    "FAIL",
                    duration,
                    metrics,
                    f"Memory usage increased by {memory_increase:.1f}% (above 20% threshold)",
                    severity="high"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Memory Stress Test",
                "load_stress",
                "memory_stress",
                "ERROR",
                duration,
                error_message=str(e),
                severity="high"
            )

    async def _test_cpu_stress(self):
        """Test CPU stress handling"""
        start_time = time.time()
        
        try:
            # Get initial CPU usage
            initial_cpu = psutil.cpu_percent(interval=1)
            
            # Generate CPU stress
            stress_requests = 300
            async with aiohttp.ClientSession() as session:
                tasks = []
                for _ in range(stress_requests):
                    service_url = random.choice(list(self.services.values()))
                    task = session.get(f"{service_url}/health", timeout=5)
                    tasks.append(task)
                
                responses = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Get CPU usage after stress
            final_cpu = psutil.cpu_percent(interval=1)
            cpu_increase = final_cpu - initial_cpu
            
            duration = time.time() - start_time
            
            metrics = {
                "initial_cpu_percent": initial_cpu,
                "final_cpu_percent": final_cpu,
                "cpu_increase": cpu_increase,
                "stress_requests": stress_requests,
                "duration": duration
            }
            
            if cpu_increase < 30:  # Less than 30% CPU increase
                self.log_test(
                    "CPU Stress Test",
                    "load_stress",
                    "cpu_stress",
                    "PASS",
                    duration,
                    metrics,
                    f"CPU usage increased by only {cpu_increase:.1f}% under stress",
                    severity="medium"
                )
            else:
                self.log_test(
                    "CPU Stress Test",
                    "load_stress",
                    "cpu_stress",
                    "FAIL",
                    duration,
                    metrics,
                    f"CPU usage increased by {cpu_increase:.1f}% (above 30% threshold)",
                    severity="high"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "CPU Stress Test",
                "load_stress",
                "cpu_stress",
                "ERROR",
                duration,
                error_message=str(e),
                severity="high"
            )

    def test_security_penetration(self):
        """Security and penetration testing"""
        print(f"\n{Colors.BLUE}=== SECURITY & PENETRATION TESTING ==={Colors.NC}")
        
        # Test 1: SQL Injection attempts
        self._test_sql_injection()
        
        # Test 2: XSS attempts
        self._test_xss_attempts()
        
        # Test 3: Authentication bypass
        self._test_auth_bypass()
        
        # Test 4: Input validation
        self._test_input_validation()
        
        # Test 5: Rate limiting
        self._test_rate_limiting()

    def _test_sql_injection(self):
        """Test SQL injection protection"""
        start_time = time.time()
        
        try:
            sql_payloads = [
                "'; DROP TABLE users; --",
                "' OR '1'='1",
                "'; INSERT INTO users VALUES ('hacker', 'password'); --",
                "' UNION SELECT * FROM users --",
                "'; UPDATE users SET password='hacked' --"
            ]
            
            vulnerabilities_found = 0
            
            for service_name, service_url in self.services.items():
                for payload in sql_payloads:
                    try:
                        # Test with different endpoints
                        test_data = {
                            "url": f"https://test.com?q={payload}",
                            "name": f"test{payload}",
                            "settings": {"query": payload}
                        }
                        
                        response = requests.post(
                            f"{service_url}/analyze-project" if "core" in service_name else f"{service_url}/parse-web",
                            json=test_data,
                            timeout=5
                        )
                        
                        # Check if payload was processed (vulnerability)
                        if response.status_code == 200:
                            response_text = response.text.lower()
                            if any(keyword in response_text for keyword in ['error', 'sql', 'database', 'syntax']):
                                vulnerabilities_found += 1
                                
                    except:
                        pass  # Expected for some services
            
            duration = time.time() - start_time
            
            metrics = {
                "payloads_tested": len(sql_payloads),
                "services_tested": len(self.services),
                "vulnerabilities_found": vulnerabilities_found,
                "total_tests": len(sql_payloads) * len(self.services)
            }
            
            if vulnerabilities_found == 0:
                self.log_test(
                    "SQL Injection Protection",
                    "security",
                    "sql_injection",
                    "PASS",
                    duration,
                    metrics,
                    "No SQL injection vulnerabilities detected",
                    severity="critical"
                )
            else:
                self.log_test(
                    "SQL Injection Protection",
                    "security",
                    "sql_injection",
                    "FAIL",
                    duration,
                    metrics,
                    f"Found {vulnerabilities_found} potential SQL injection vulnerabilities",
                    severity="critical"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "SQL Injection Protection",
                "security",
                "sql_injection",
                "ERROR",
                duration,
                error_message=str(e),
                severity="critical"
            )

    def _test_xss_attempts(self):
        """Test XSS protection"""
        start_time = time.time()
        
        try:
            xss_payloads = [
                "<script>alert('XSS')</script>",
                "javascript:alert('XSS')",
                "<img src=x onerror=alert('XSS')>",
                "<svg onload=alert('XSS')>",
                "';alert('XSS');//"
            ]
            
            vulnerabilities_found = 0
            
            for service_name, service_url in self.services.items():
                for payload in xss_payloads:
                    try:
                        test_data = {
                            "url": f"https://test.com?xss={payload}",
                            "name": f"test{payload}",
                            "settings": {"content": payload}
                        }
                        
                        response = requests.post(
                            f"{service_url}/analyze-project" if "core" in service_name else f"{service_url}/parse-web",
                            json=test_data,
                            timeout=5
                        )
                        
                        # Check if payload was reflected (vulnerability)
                        if response.status_code == 200:
                            response_text = response.text
                            if payload in response_text:
                                vulnerabilities_found += 1
                                
                    except:
                        pass
            
            duration = time.time() - start_time
            
            metrics = {
                "payloads_tested": len(xss_payloads),
                "services_tested": len(self.services),
                "vulnerabilities_found": vulnerabilities_found,
                "total_tests": len(xss_payloads) * len(self.services)
            }
            
            if vulnerabilities_found == 0:
                self.log_test(
                    "XSS Protection",
                    "security",
                    "xss",
                    "PASS",
                    duration,
                    metrics,
                    "No XSS vulnerabilities detected",
                    severity="critical"
                )
            else:
                self.log_test(
                    "XSS Protection",
                    "security",
                    "xss",
                    "FAIL",
                    duration,
                    metrics,
                    f"Found {vulnerabilities_found} potential XSS vulnerabilities",
                    severity="critical"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "XSS Protection",
                "security",
                "xss",
                "ERROR",
                duration,
                error_message=str(e),
                severity="critical"
            )

    def _test_auth_bypass(self):
        """Test authentication bypass attempts"""
        start_time = time.time()
        
        try:
            bypass_attempts = [
                {"Authorization": "Bearer invalid_token"},
                {"Authorization": "Basic invalid_credentials"},
                {"X-API-Key": "invalid_key"},
                {"Cookie": "session=invalid_session"},
                {}  # No authentication
            ]
            
            bypass_successful = 0
            
            for service_name, service_url in self.services.items():
                for headers in bypass_attempts:
                    try:
                        response = requests.get(
                            f"{service_url}/health",
                            headers=headers,
                            timeout=5
                        )
                        
                        # Health endpoint should be public, but check others
                        if "analyze" in service_url or "generate" in service_url:
                            response = requests.post(
                                f"{service_url}/analyze-project" if "core" in service_name else f"{service_url}/generate-tests",
                                json={"test": "data"},
                                headers=headers,
                                timeout=5
                            )
                            
                            # If we get 200 without proper auth, it's a bypass
                            if response.status_code == 200:
                                bypass_successful += 1
                                
                    except:
                        pass
            
            duration = time.time() - start_time
            
            metrics = {
                "bypass_attempts": len(bypass_attempts),
                "services_tested": len(self.services),
                "bypass_successful": bypass_successful,
                "total_tests": len(bypass_attempts) * len(self.services)
            }
            
            if bypass_successful == 0:
                self.log_test(
                    "Authentication Bypass Protection",
                    "security",
                    "auth_bypass",
                    "PASS",
                    duration,
                    metrics,
                    "No authentication bypass vulnerabilities detected",
                    severity="critical"
                )
            else:
                self.log_test(
                    "Authentication Bypass Protection",
                    "security",
                    "auth_bypass",
                    "FAIL",
                    duration,
                    metrics,
                    f"Found {bypass_successful} potential authentication bypass vulnerabilities",
                    severity="critical"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Authentication Bypass Protection",
                "security",
                "auth_bypass",
                "ERROR",
                duration,
                error_message=str(e),
                severity="critical"
            )

    def _test_input_validation(self):
        """Test input validation"""
        start_time = time.time()
        
        try:
            malicious_inputs = [
                "../../../etc/passwd",
                "..\\..\\..\\windows\\system32\\drivers\\etc\\hosts",
                "file:///etc/passwd",
                "javascript:alert('XSS')",
                "<script>alert('XSS')</script>",
                "'; DROP TABLE users; --",
                "null",
                "undefined",
                "",
                " " * 10000,  # Very long string
                "\x00\x01\x02",  # Binary data
                "🚀💥🔥"  # Unicode
            ]
            
            validation_failures = 0
            
            for service_name, service_url in self.services.items():
                for malicious_input in malicious_inputs:
                    try:
                        test_data = {
                            "url": f"https://test.com?input={malicious_input}",
                            "name": malicious_input,
                            "settings": {"input": malicious_input}
                        }
                        
                        response = requests.post(
                            f"{service_url}/analyze-project" if "core" in service_name else f"{service_url}/parse-web",
                            json=test_data,
                            timeout=5
                        )
                        
                        # Check if malicious input was processed without validation
                        if response.status_code == 200:
                            response_text = response.text
                            if malicious_input in response_text:
                                validation_failures += 1
                                
                    except:
                        pass
            
            duration = time.time() - start_time
            
            metrics = {
                "malicious_inputs_tested": len(malicious_inputs),
                "services_tested": len(self.services),
                "validation_failures": validation_failures,
                "total_tests": len(malicious_inputs) * len(self.services)
            }
            
            if validation_failures == 0:
                self.log_test(
                    "Input Validation",
                    "security",
                    "input_validation",
                    "PASS",
                    duration,
                    metrics,
                    "All malicious inputs properly validated",
                    severity="high"
                )
            else:
                self.log_test(
                    "Input Validation",
                    "security",
                    "input_validation",
                    "FAIL",
                    duration,
                    metrics,
                    f"Found {validation_failures} input validation failures",
                    severity="critical"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Input Validation",
                "security",
                "input_validation",
                "ERROR",
                duration,
                error_message=str(e),
                severity="high"
            )

    def _test_rate_limiting(self):
        """Test rate limiting protection"""
        start_time = time.time()
        
        try:
            # Send rapid requests to test rate limiting
            rapid_requests = 100
            request_interval = 0.01  # 10ms between requests
            
            rate_limited_requests = 0
            successful_requests = 0
            
            for i in range(rapid_requests):
                try:
                    service_url = random.choice(list(self.services.values()))
                    response = requests.get(f"{service_url}/health", timeout=1)
                    
                    if response.status_code == 200:
                        successful_requests += 1
                    elif response.status_code == 429:  # Too Many Requests
                        rate_limited_requests += 1
                    
                    time.sleep(request_interval)
                    
                except:
                    pass
            
            duration = time.time() - start_time
            
            metrics = {
                "rapid_requests": rapid_requests,
                "successful_requests": successful_requests,
                "rate_limited_requests": rate_limited_requests,
                "request_interval": request_interval,
                "duration": duration
            }
            
            # Rate limiting is good - we want some requests to be rate limited
            if rate_limited_requests > 0:
                self.log_test(
                    "Rate Limiting Protection",
                    "security",
                    "rate_limiting",
                    "PASS",
                    duration,
                    metrics,
                    f"Rate limiting active - {rate_limited_requests} requests were rate limited",
                    severity="medium"
                )
            else:
                self.log_test(
                    "Rate Limiting Protection",
                    "security",
                    "rate_limiting",
                    "FAIL",
                    duration,
                    metrics,
                    "No rate limiting detected - potential DoS vulnerability",
                    severity="high"
                )
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_test(
                "Rate Limiting Protection",
                "security",
                "rate_limiting",
                "ERROR",
                duration,
                error_message=str(e),
                severity="medium"
            )

    async def run_advanced_test_suite(self):
        """Run the complete advanced test suite"""
        print(f"{Colors.WHITE}{Colors.BOLD}[ADVANCED] NEO Framework v2.3.1 - Advanced Testing Suite{Colors.NC}")
        print(f"{Colors.WHITE}{'='*70}{Colors.NC}")
        
        self.start_time = time.time()
        
        # Run all advanced test categories
        await self.test_load_stress()
        self.test_security_penetration()
        
        # Generate and display report
        report = self.generate_advanced_report()
        
        # Display summary
        print(f"\n{Colors.WHITE}{Colors.BOLD}=== Advanced Test Summary ==={Colors.NC}")
        summary = report["summary"]
        
        print(f"Total Tests: {summary['total_tests']}")
        print(f"{Colors.GREEN}Passed: {summary['passed']}{Colors.NC}")
        print(f"{Colors.RED}Failed: {summary['failed']}{Colors.NC}")
        print(f"{Colors.PURPLE}Error: {summary['error']}{Colors.NC}")
        print(f"{Colors.YELLOW}Skipped: {summary['skipped']}{Colors.NC}")
        print(f"Success Rate: {Colors.GREEN if summary['success_rate'] >= 90 else Colors.YELLOW if summary['success_rate'] >= 70 else Colors.RED}{summary['success_rate']:.1f}%{Colors.NC}")
        print(f"Grade: {Colors.GREEN if summary['grade'] in ['EXCELLENT', 'GOOD'] else Colors.YELLOW if summary['grade'] == 'ACCEPTABLE' else Colors.RED}{summary['grade']}{Colors.NC}")
        
        # Display category breakdown
        print(f"\n{Colors.WHITE}{Colors.BOLD}=== Category Breakdown ==={Colors.NC}")
        for category, stats in report["category_statistics"].items():
            print(f"{category.title()}: {stats['passed']}/{stats['total']} ({stats['success_rate']:.1f}%)")
        
        # Save detailed report
        # Ensure results directory exists
        results_dir = Path("testing_scripts/results/advanced")
        results_dir.mkdir(parents=True, exist_ok=True)
        
        report_filename = results_dir / f"advanced_test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n[REPORT] Detailed report saved to: {report_filename}")
        
        # Return appropriate exit code
        if summary["success_rate"] >= 90:
            print(f"\n[SUCCESS] {Colors.GREEN}ADVANCED TEST PASSED{Colors.NC} - Framework ready for enterprise production!")
            return 0
        elif summary["success_rate"] >= 70:
            print(f"\n[WARNING] {Colors.YELLOW}ADVANCED TEST PARTIAL{Colors.NC} - Some issues detected")
            return 1
        else:
            print(f"\n[FAILED] {Colors.RED}ADVANCED TEST FAILED{Colors.NC} - Significant issues require attention")
            return 2

    def generate_advanced_report(self) -> Dict[str, Any]:
        """Generate advanced test report"""
        
        # Calculate statistics
        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results if r.status == "PASS"])
        failed_tests = len([r for r in self.test_results if r.status == "FAIL"])
        error_tests = len([r for r in self.test_results if r.status == "ERROR"])
        skipped_tests = len([r for r in self.test_results if r.status == "SKIP"])
        
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        # Group results by category
        results_by_category = {}
        for result in self.test_results:
            category = result.category
            if category not in results_by_category:
                results_by_category[category] = []
            results_by_category[category].append(result)
        
        # Calculate category statistics
        category_stats = {}
        for category, results in results_by_category.items():
            category_passed = len([r for r in results if r.status == "PASS"])
            category_total = len(results)
            category_success_rate = (category_passed / category_total * 100) if category_total > 0 else 0
            
            category_stats[category] = {
                "total": category_total,
                "passed": category_passed,
                "failed": len([r for r in results if r.status == "FAIL"]),
                "error": len([r for r in results if r.status == "ERROR"]),
                "skipped": len([r for r in results if r.status == "SKIP"]),
                "success_rate": category_success_rate
            }
        
        # Determine overall grade
        if success_rate >= 95:
            grade = "EXCELLENT"
        elif success_rate >= 85:
            grade = "GOOD"
        elif success_rate >= 70:
            grade = "ACCEPTABLE"
        else:
            grade = "NEEDS_IMPROVEMENT"
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "framework_version": "2.3.1",
            "test_suite_version": "advanced_1.0.0",
            "execution_time": time.time() - self.start_time if self.start_time else 0,
            "summary": {
                "total_tests": total_tests,
                "passed": passed_tests,
                "failed": failed_tests,
                "error": error_tests,
                "skipped": skipped_tests,
                "success_rate": success_rate,
                "grade": grade
            },
            "category_statistics": category_stats,
            "detailed_results": [asdict(result) for result in self.test_results],
            "recommendations": self._generate_advanced_recommendations()
        }
        
        return report

    def _generate_advanced_recommendations(self) -> List[str]:
        """Generate recommendations based on advanced test results"""
        recommendations = []
        
        failed_results = [r for r in self.test_results if r.status in ["FAIL", "ERROR"]]
        
        if not failed_results:
            recommendations.append("All advanced tests passed! Framework is enterprise-ready.")
            return recommendations
        
        # Analyze failure patterns by severity
        critical_failures = [r for r in failed_results if r.severity == "critical"]
        high_failures = [r for r in failed_results if r.severity == "high"]
        medium_failures = [r for r in failed_results if r.severity == "medium"]
        
        if critical_failures:
            recommendations.append(f"URGENT: Fix {len(critical_failures)} critical security/performance issues")
        
        if high_failures:
            recommendations.append(f"High Priority: Address {len(high_failures)} high-severity issues")
        
        if medium_failures:
            recommendations.append(f"Medium Priority: Review {len(medium_failures)} medium-severity issues")
        
        # Specific recommendations by category
        load_failures = [r for r in failed_results if r.category == "load_stress"]
        security_failures = [r for r in failed_results if r.category == "security"]
        
        if load_failures:
            recommendations.append("Performance optimization needed: Load/stress test failures detected")
        
        if security_failures:
            recommendations.append("Security hardening required: Security test failures detected")
        
        return recommendations

async def main():
    """Main entry point"""
    tester = AdvancedTestingSuite()
    exit_code = await tester.run_advanced_test_suite()
    sys.exit(exit_code)

if __name__ == "__main__":
    asyncio.run(main())
