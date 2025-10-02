#!/usr/bin/env python3
"""
NEO Framework v2.0 - Simple Quick Test
Purpose: Basic health check without complex dependencies
"""

import requests
import time
import sys
import os
from pathlib import Path

# Colors for output
class Colors:
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    NC = '\033[0m'

def test_endpoint(name, url, timeout=5):
    """Test a single endpoint"""
    try:
        start_time = time.time()
        response = requests.get(url, timeout=timeout)
        duration = time.time() - start_time
        
        if response.status_code == 200:
            print(f"✅ {Colors.GREEN}PASS{Colors.NC} - {name} ({duration:.2f}s)")
            return True
        else:
            print(f"❌ {Colors.RED}FAIL{Colors.NC} - {name} - HTTP {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ {Colors.RED}FAIL{Colors.NC} - {name} - {str(e)[:50]}...")
        return False

def check_file_exists(name, path):
    """Check if a file or directory exists"""
    if Path(path).exists():
        print(f"✅ {Colors.GREEN}PASS{Colors.NC} - {name} exists")
        return True
    else:
        print(f"❌ {Colors.RED}FAIL{Colors.NC} - {name} not found")
        return False

def main():
    """Main test function"""
    print(f"{Colors.BLUE}NEO Framework v2.0 - Simple Quick Test{Colors.NC}")
    print("=" * 50)
    
    total_tests = 0
    passed_tests = 0
    
    # Test 1: Check Python
    print(f"\n{Colors.BLUE}Phase 1: Environment Check{Colors.NC}")
    print("-" * 30)
    
    try:
        python_version = sys.version
        print(f"✅ {Colors.GREEN}PASS{Colors.NC} - Python available ({python_version.split()[0]})")
        passed_tests += 1
    except:
        print(f"❌ {Colors.RED}FAIL{Colors.NC} - Python not available")
    total_tests += 1
    
    # Test 2: Check project structure
    print(f"\n{Colors.BLUE}Phase 2: Project Structure{Colors.NC}")
    print("-" * 30)
    
    important_paths = [
        ("NEO-Core", "neo-core"),
        ("NEO-Parser", "neo-parser"),
        ("NEO-Generator", "neo-generator"),
        ("NEO-Runner", "neo-runner"),
        ("NEO-CI", "neo-ci"),
        ("Docker Compose", "docker-compose.yml"),
        ("Framework Orchestrator", "neo_framework_orchestrator.py"),
        ("Testing Scripts", "testing_scripts")
    ]
    
    for name, path in important_paths:
        if check_file_exists(name, path):
            passed_tests += 1
        total_tests += 1
    
    # Test 3: Try to import basic modules
    print(f"\n{Colors.BLUE}Phase 3: Module Import Test{Colors.NC}")
    print("-" * 30)
    
    modules_to_test = [
        ("requests", "requests"),
        ("json", "json"),
        ("pathlib", "pathlib"),
        ("subprocess", "subprocess")
    ]
    
    for name, module in modules_to_test:
        try:
            __import__(module)
            print(f"✅ {Colors.GREEN}PASS{Colors.NC} - {name} module available")
            passed_tests += 1
        except ImportError:
            print(f"❌ {Colors.RED}FAIL{Colors.NC} - {name} module not available")
        total_tests += 1
    
    # Test 4: Try to connect to services (if running)
    print(f"\n{Colors.BLUE}Phase 4: Service Health Check (if running){Colors.NC}")
    print("-" * 50)
    
    services = [
        ("NEO-Core", "http://localhost:8000/health"),
        ("NEO-Parser", "http://localhost:8001/health"),
        ("NEO-Generator", "http://localhost:8002/health"),
        ("NEO-Runner", "http://localhost:8003/health"),
        ("NEO-CI", "http://localhost:8004/health")
    ]
    
    running_services = 0
    for name, url in services:
        if test_endpoint(name, url):
            passed_tests += 1
            running_services += 1
        total_tests += 1
    
    # Test 5: Check if we can start a simple service
    print(f"\n{Colors.BLUE}Phase 5: Service Start Test{Colors.NC}")
    print("-" * 30)
    
    try:
        # Try to start NEO-Core service
        import subprocess
        result = subprocess.run([
            sys.executable, "neo-core/main.py", "--help"
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0 or "usage:" in result.stdout.lower() or "help" in result.stdout.lower():
            print(f"✅ {Colors.GREEN}PASS{Colors.NC} - NEO-Core can be started")
            passed_tests += 1
        else:
            print(f"❌ {Colors.RED}FAIL{Colors.NC} - NEO-Core start failed")
    except Exception as e:
        print(f"❌ {Colors.RED}FAIL{Colors.NC} - NEO-Core start test error: {str(e)[:50]}...")
    total_tests += 1
    
    # Summary
    print(f"\n{Colors.BLUE}Test Summary{Colors.NC}")
    print("=" * 20)
    
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {Colors.GREEN}{passed_tests}{Colors.NC}")
    print(f"Failed: {Colors.RED}{total_tests - passed_tests}{Colors.NC}")
    print(f"Success Rate: {Colors.GREEN if success_rate >= 70 else Colors.RED}{success_rate:.1f}%{Colors.NC}")
    print(f"Running Services: {running_services}/5")
    
    # Recommendations
    print(f"\n{Colors.BLUE}Recommendations{Colors.NC}")
    print("-" * 15)
    
    if running_services == 0:
        print(">> No services are running. To start services:")
        print("   Option 1: python neo_framework_orchestrator.py start")
        print("   Option 2: docker-compose up -d")
    elif running_services < 5:
        print(f">> Only {running_services}/5 services running. Check service logs.")
    else:
        print(">> All services are running! Framework is ready for testing.")
    
    if success_rate >= 80:
        print(f"\n>> {Colors.GREEN}QUICK TEST PASSED{Colors.NC} - Framework structure is good!")
        if running_services >= 3:
            print(">> Ready for comprehensive testing!")
        return 0
    elif success_rate >= 60:
        print(f"\n>> {Colors.YELLOW}QUICK TEST PARTIAL{Colors.NC} - Some issues detected")
        return 1
    else:
        print(f"\n>> {Colors.RED}QUICK TEST FAILED{Colors.NC} - Significant issues detected")
        return 2

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
