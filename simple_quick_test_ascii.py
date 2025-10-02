#!/usr/bin/env python3
"""
NEO Framework v2.0 - Simple Quick Test (ASCII only)
Purpose: Basic health check without Unicode characters for Windows PowerShell
"""

import requests
import time
import sys
import os
from pathlib import Path

def test_endpoint(name, url, timeout=5):
    """Test a single endpoint"""
    try:
        start_time = time.time()
        response = requests.get(url, timeout=timeout)
        duration = time.time() - start_time
        
        if response.status_code == 200:
            print(f"[PASS] {name} ({duration:.2f}s)")
            return True
        else:
            print(f"[FAIL] {name} - HTTP {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"[FAIL] {name} - {str(e)[:50]}...")
        return False

def check_file_exists(name, path):
    """Check if a file or directory exists"""
    if Path(path).exists():
        print(f"[PASS] {name} exists")
        return True
    else:
        print(f"[FAIL] {name} not found")
        return False

def main():
    """Main test function"""
    print("NEO Framework v2.0 - Simple Quick Test")
    print("=" * 50)
    
    total_tests = 0
    passed_tests = 0
    
    # Test 1: Check Python
    print("\nPhase 1: Environment Check")
    print("-" * 30)
    
    try:
        python_version = sys.version
        print(f"[PASS] Python available ({python_version.split()[0]})")
        passed_tests += 1
    except:
        print("[FAIL] Python not available")
    total_tests += 1
    
    # Test 2: Check project structure
    print("\nPhase 2: Project Structure")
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
    print("\nPhase 3: Module Import Test")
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
            print(f"[PASS] {name} module available")
            passed_tests += 1
        except ImportError:
            print(f"[FAIL] {name} module not available")
        total_tests += 1
    
    # Test 4: Try to connect to services (if running)
    print("\nPhase 4: Service Health Check (if running)")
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
    print("\nPhase 5: Service Start Test")
    print("-" * 30)
    
    try:
        # Try to start NEO-Core service
        import subprocess
        result = subprocess.run([
            sys.executable, "neo-core/main.py", "--help"
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0 or "usage:" in result.stdout.lower() or "help" in result.stdout.lower():
            print("[PASS] NEO-Core can be started")
            passed_tests += 1
        else:
            print("[FAIL] NEO-Core start failed")
    except Exception as e:
        print(f"[FAIL] NEO-Core start test error: {str(e)[:50]}...")
    total_tests += 1
    
    # Summary
    print("\nTest Summary")
    print("=" * 20)
    
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {success_rate:.1f}%")
    print(f"Running Services: {running_services}/5")
    
    # Recommendations
    print("\nRecommendations")
    print("-" * 15)
    
    if running_services == 0:
        print(">> No services are running. To start services:")
        print("   Option 1: python neo_framework_orchestrator.py start")
        print("   Option 2: docker-compose up -d")
        print("   Option 3: Start individual services:")
        print("     cd neo-core && python main.py")
        print("     cd neo-parser && python main.py")
        print("     (in separate terminals)")
    elif running_services < 5:
        print(f">> Only {running_services}/5 services running. Check service logs.")
    else:
        print(">> All services are running! Framework is ready for testing.")
    
    # Additional recommendations based on test results
    if total_tests - passed_tests > 0:
        print("\n>> Issues detected:")
        if not Path("neo-core").exists():
            print("   - NEO-Core directory missing")
        if not Path("docker-compose.yml").exists():
            print("   - Docker Compose configuration missing")
        if running_services == 0:
            print("   - No services are currently running")
    
    # Next steps
    print("\nNext Steps")
    print("-" * 10)
    
    if success_rate >= 80:
        print(">> QUICK TEST PASSED - Framework structure is good!")
        if running_services >= 3:
            print(">> Ready for comprehensive testing!")
            print("   Run: python testing_scripts/comprehensive_test.py")
        else:
            print(">> Start services first, then run comprehensive tests")
        return 0
    elif success_rate >= 60:
        print(">> QUICK TEST PARTIAL - Some issues detected")
        print(">> Fix the issues above and re-run the test")
        return 1
    else:
        print(">> QUICK TEST FAILED - Significant issues detected")
        print(">> Check project structure and dependencies")
        return 2

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
