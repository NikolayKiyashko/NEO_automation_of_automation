"""
NEO Framework - Integration Tests
Comprehensive testing suite for all framework components
"""

import pytest
import asyncio
import requests
import json
import time
from typing import Dict, Any, List
from pathlib import Path
import docker
import subprocess


class NEOFrameworkTester:
    """Comprehensive NEO Framework testing suite"""
    
    def __init__(self):
        self.base_urls = {
            "core": "http://localhost:8000",
            "parser": "http://localhost:8001",
            "generator": "http://localhost:8002",
            "runner": "http://localhost:8003",
            "ci": "http://localhost:8004"
        }
        self.docker_client = docker.from_env()
        self.test_results = {}
    
    def wait_for_services(self, timeout: int = 120):
        """Wait for all services to be ready"""
        
        print("[UPDATE] Waiting for NEO services to be ready...")
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            all_ready = True
            
            for service, url in self.base_urls.items():
                try:
                    response = requests.get(f"{url}/health", timeout=5)
                    if response.status_code != 200:
                        all_ready = False
                        break
                except:
                    all_ready = False
                    break
            
            if all_ready:
                print("[OK] All services are ready!")
                return True
            
            print(f"⏳ Services not ready yet... ({int(time.time() - start_time)}s)")
            time.sleep(5)
        
        raise Exception(f"Services not ready after {timeout}s timeout")
    
    def test_service_health(self) -> Dict[str, Any]:
        """Test health endpoints of all services"""
        
        print("🏥 Testing service health...")
        health_results = {}
        
        for service, url in self.base_urls.items():
            try:
                start_time = time.time()
                response = requests.get(f"{url}/health", timeout=10)
                response_time = time.time() - start_time
                
                health_results[service] = {
                    "status": "healthy" if response.status_code == 200 else "unhealthy",
                    "response_time": response_time,
                    "status_code": response.status_code,
                    "details": response.json() if response.headers.get('content-type') == 'application/json' else response.text
                }
                
                print(f"  [OK] {service}: {response.status_code} ({response_time:.2f}s)")
                
            except Exception as e:
                health_results[service] = {
                    "status": "error",
                    "error": str(e)
                }
                print(f"  [FAIL] {service}: {str(e)}")
        
        return health_results
    
    def test_service_communication(self) -> Dict[str, Any]:
        """Test communication between services"""
        
        print("🔗 Testing service communication...")
        communication_results = {}
        
        # Test NEO-Core → NEO-Parser communication
        try:
            response = requests.post(
                f"{self.base_urls['core']}/orchestrate",
                json={
                    "action": "parse_website",
                    "target_url": "https://example.com",
                    "services": ["parser"]
                },
                timeout=30
            )
            
            communication_results["core_to_parser"] = {
                "status": "success" if response.status_code == 200 else "failed",
                "response_code": response.status_code,
                "response_time": response.elapsed.total_seconds()
            }
            
        except Exception as e:
            communication_results["core_to_parser"] = {"status": "error", "error": str(e)}
        
        # Test NEO-Parser → NEO-Generator communication
        try:
            # First get parsed data
            parse_response = requests.post(
                f"{self.base_urls['parser']}/parse-web",
                json={"url": "https://example.com", "parse_level": "basic"},
                timeout=30
            )
            
            if parse_response.status_code == 200:
                parsed_data = parse_response.json()
                
                # Then send to generator
                gen_response = requests.post(
                    f"{self.base_urls['generator']}/generate-tests",
                    json={
                        "framework": "pytest",
                        "project_data": parsed_data,
                        "test_plan": {"scenarios": ["basic_navigation"]}
                    },
                    timeout=30
                )
                
                communication_results["parser_to_generator"] = {
                    "status": "success" if gen_response.status_code == 200 else "failed",
                    "response_code": gen_response.status_code,
                    "response_time": gen_response.elapsed.total_seconds()
                }
            else:
                communication_results["parser_to_generator"] = {
                    "status": "failed",
                    "error": "Parser request failed"
                }
                
        except Exception as e:
            communication_results["parser_to_generator"] = {"status": "error", "error": str(e)}
        
        return communication_results
    
    def test_ai_prompt_system(self) -> Dict[str, Any]:
        """Test AI prompt system integration"""
        
        print("[AI] Testing AI prompt system...")
        ai_results = {}
        
        # Test parser AI endpoints
        try:
            response = requests.post(
                f"{self.base_urls['parser']}/analyze-elements",
                json={
                    "elements_data": {"elements": [{"id": "test", "type": "button"}]},
                    "page_context": "login page",
                    "app_type": "web",
                    "use_ai_analysis": True
                },
                timeout=30
            )
            
            ai_results["parser_ai"] = {
                "status": "success" if response.status_code == 200 else "failed",
                "response_code": response.status_code,
                "ai_enhanced": response.json().get("ai_enhanced", False) if response.status_code == 200 else False
            }
            
        except Exception as e:
            ai_results["parser_ai"] = {"status": "error", "error": str(e)}
        
        # Test generator AI endpoints
        try:
            response = requests.post(
                f"{self.base_urls['generator']}/design-tests",
                json={
                    "app_data": {"type": "web_app", "framework": "react"},
                    "user_flows": [{"name": "login", "steps": ["navigate", "fill_form", "submit"]}],
                    "requirements": {"coverage": 0.8},
                    "framework": "pytest",
                    "use_ai_design": True
                },
                timeout=30
            )
            
            ai_results["generator_ai"] = {
                "status": "success" if response.status_code == 200 else "failed",
                "response_code": response.status_code,
                "ai_designed": response.json().get("ai_designed", False) if response.status_code == 200 else False
            }
            
        except Exception as e:
            ai_results["generator_ai"] = {"status": "error", "error": str(e)}
        
        return ai_results
    
    def test_performance_benchmarks(self) -> Dict[str, Any]:
        """Test performance benchmarks"""
        
        print("⚡ Testing performance benchmarks...")
        performance_results = {}
        
        # Test service startup time
        startup_times = {}
        for service, url in self.base_urls.items():
            start_time = time.time()
            try:
                response = requests.get(f"{url}/health", timeout=10)
                startup_times[service] = time.time() - start_time
            except:
                startup_times[service] = None
        
        performance_results["startup_times"] = startup_times
        
        # Test concurrent request handling
        concurrent_results = {}
        for service, url in self.base_urls.items():
            try:
                import concurrent.futures
                
                def make_request():
                    try:
                        response = requests.get(f"{url}/health", timeout=5)
                        return response.status_code == 200
                    except:
                        return False
                
                start_time = time.time()
                with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
                    futures = [executor.submit(make_request) for _ in range(20)]
                    results = [future.result() for future in concurrent.futures.as_completed(futures)]
                
                concurrent_results[service] = {
                    "success_rate": sum(results) / len(results),
                    "total_time": time.time() - start_time,
                    "requests_processed": len(results)
                }
                
            except Exception as e:
                concurrent_results[service] = {"error": str(e)}
        
        performance_results["concurrent_handling"] = concurrent_results
        
        return performance_results
    
    def test_docker_integration(self) -> Dict[str, Any]:
        """Test Docker integration and container health"""
        
        print("[DOCKER] Testing Docker integration...")
        docker_results = {}
        
        try:
            # Check if containers are running
            containers = self.docker_client.containers.list()
            neo_containers = [c for c in containers if 'neo' in c.name.lower()]
            
            docker_results["containers_running"] = len(neo_containers)
            docker_results["container_details"] = []
            
            for container in neo_containers:
                container_info = {
                    "name": container.name,
                    "status": container.status,
                    "image": container.image.tags[0] if container.image.tags else "unknown",
                    "ports": container.ports,
                    "health": "healthy" if container.status == "running" else "unhealthy"
                }
                docker_results["container_details"].append(container_info)
            
            # Test container resource usage
            for container in neo_containers:
                try:
                    stats = container.stats(stream=False)
                    # Add basic resource metrics
                    container_info = next(c for c in docker_results["container_details"] if c["name"] == container.name)
                    container_info["cpu_usage"] = "available"
                    container_info["memory_usage"] = "available"
                except:
                    pass
            
        except Exception as e:
            docker_results["error"] = str(e)
        
        return docker_results
    
    def run_comprehensive_test_suite(self) -> Dict[str, Any]:
        """Run complete test suite"""
        
        print("🧪 Starting NEO Framework Comprehensive Test Suite...")
        print("=" * 60)
        
        test_results = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "framework_version": "v2.1.0",
            "test_suite_version": "1.0.0"
        }
        
        try:
            # Wait for services
            self.wait_for_services()
            
            # Run all tests
            test_results["health_check"] = self.test_service_health()
            test_results["service_communication"] = self.test_service_communication()
            test_results["ai_prompt_system"] = self.test_ai_prompt_system()
            test_results["performance_benchmarks"] = self.test_performance_benchmarks()
            test_results["docker_integration"] = self.test_docker_integration()
            
            # Calculate overall score
            scores = []
            
            # Health check score
            healthy_services = sum(1 for result in test_results["health_check"].values() 
                                 if result.get("status") == "healthy")
            health_score = healthy_services / len(self.base_urls)
            scores.append(health_score)
            
            # Communication score
            successful_communications = sum(1 for result in test_results["service_communication"].values() 
                                          if result.get("status") == "success")
            comm_score = successful_communications / len(test_results["service_communication"])
            scores.append(comm_score)
            
            # AI system score
            successful_ai = sum(1 for result in test_results["ai_prompt_system"].values() 
                              if result.get("status") == "success")
            ai_score = successful_ai / len(test_results["ai_prompt_system"])
            scores.append(ai_score)
            
            overall_score = sum(scores) / len(scores)
            test_results["overall_score"] = overall_score
            test_results["grade"] = (
                "EXCELLENT" if overall_score >= 0.9 else
                "GOOD" if overall_score >= 0.7 else
                "FAIR" if overall_score >= 0.5 else
                "POOR"
            )
            
            print(f"\n🏆 Overall Test Score: {overall_score:.2%} - {test_results['grade']}")
            
        except Exception as e:
            test_results["error"] = str(e)
            test_results["overall_score"] = 0.0
            test_results["grade"] = "FAILED"
            print(f"[FAIL] Test suite failed: {str(e)}")
        
        return test_results


# Pytest integration
@pytest.fixture
def framework_tester():
    """Pytest fixture for framework tester"""
    return NEOFrameworkTester()


def test_neo_framework_health(framework_tester):
    """Test NEO framework health"""
    results = framework_tester.test_service_health()
    
    # Assert all services are healthy
    for service, result in results.items():
        assert result.get("status") == "healthy", f"Service {service} is not healthy: {result}"


def test_neo_framework_communication(framework_tester):
    """Test NEO framework service communication"""
    results = framework_tester.test_service_communication()
    
    # Assert communication works
    for comm, result in results.items():
        assert result.get("status") == "success", f"Communication {comm} failed: {result}"


def test_neo_ai_prompt_system(framework_tester):
    """Test NEO AI prompt system"""
    results = framework_tester.test_ai_prompt_system()
    
    # Assert AI system works
    for ai_test, result in results.items():
        assert result.get("status") == "success", f"AI test {ai_test} failed: {result}"


def test_neo_performance_benchmarks(framework_tester):
    """Test NEO performance benchmarks"""
    results = framework_tester.test_performance_benchmarks()
    
    # Assert performance meets requirements
    startup_times = results.get("startup_times", {})
    for service, startup_time in startup_times.items():
        if startup_time:
            assert startup_time < 30, f"Service {service} startup time too slow: {startup_time}s"
    
    # Assert concurrent handling
    concurrent_results = results.get("concurrent_handling", {})
    for service, result in concurrent_results.items():
        if "success_rate" in result:
            assert result["success_rate"] >= 0.8, f"Service {service} concurrent success rate too low: {result['success_rate']}"


if __name__ == "__main__":
    # Run comprehensive test suite
    tester = NEOFrameworkTester()
    results = tester.run_comprehensive_test_suite()
    
    # Save results
    with open("framework_test_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Test results saved to framework_test_results.json")
    print(f"[TARGET] Final Score: {results.get('overall_score', 0):.2%} - {results.get('grade', 'UNKNOWN')}")
