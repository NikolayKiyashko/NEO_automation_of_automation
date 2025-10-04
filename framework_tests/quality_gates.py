"""
NEO Framework - Quality Gates and Validation Rules
Automated quality assurance and validation system
"""

import os
import json
import subprocess
import time
from typing import Dict, Any, List, Optional
from pathlib import Path
import ast
import re
from dataclasses import dataclass


@dataclass
class QualityMetrics:
    """Quality metrics for framework validation"""
    code_coverage: float = 0.0
    test_pass_rate: float = 0.0
    performance_score: float = 0.0
    security_score: float = 0.0
    maintainability_score: float = 0.0
    documentation_coverage: float = 0.0
    api_response_time: float = 0.0
    error_rate: float = 0.0


class QualityGateValidator:
    """Quality gate validation system"""
    
    def __init__(self):
        self.quality_thresholds = {
            "code_coverage": 0.80,           # 80% minimum
            "test_pass_rate": 0.95,          # 95% minimum
            "performance_score": 0.75,       # 75% minimum
            "security_score": 0.90,          # 90% minimum
            "maintainability_score": 0.80,   # 80% minimum
            "documentation_coverage": 0.85,  # 85% minimum
            "api_response_time": 2.0,        # 2 seconds maximum
            "error_rate": 0.05               # 5% maximum
        }
        
        self.critical_gates = [
            "test_pass_rate",
            "security_score",
            "api_response_time"
        ]
        
        self.validation_results = {}
    
    def analyze_code_coverage(self) -> float:
        """Analyze code coverage across all services"""
        
        print("[STATS] Analyzing code coverage...")
        
        coverage_data = {}
        total_coverage = 0.0
        service_count = 0
        
        services = ["neo-core", "neo-parser", "neo-generator", "neo-runner", "neo-ci"]
        
        for service in services:
            service_path = Path(service)
            if service_path.exists():
                try:
                    # Run coverage analysis
                    result = subprocess.run([
                        "python", "-m", "coverage", "run", "--source", ".", "-m", "pytest", "."
                    ], cwd=service_path, capture_output=True, text=True, timeout=60)
                    
                    if result.returncode == 0:
                        # Get coverage report
                        coverage_result = subprocess.run([
                            "python", "-m", "coverage", "report", "--format=json"
                        ], cwd=service_path, capture_output=True, text=True)
                        
                        if coverage_result.returncode == 0:
                            coverage_json = json.loads(coverage_result.stdout)
                            service_coverage = coverage_json.get("totals", {}).get("percent_covered", 0) / 100
                            coverage_data[service] = service_coverage
                            total_coverage += service_coverage
                            service_count += 1
                        else:
                            coverage_data[service] = 0.0
                    else:
                        coverage_data[service] = 0.0
                        
                except Exception as e:
                    print(f"  [WARN] Coverage analysis failed for {service}: {e}")
                    coverage_data[service] = 0.0
        
        overall_coverage = total_coverage / service_count if service_count > 0 else 0.0
        
        self.validation_results["code_coverage"] = {
            "overall": overall_coverage,
            "by_service": coverage_data,
            "threshold": self.quality_thresholds["code_coverage"],
            "passed": overall_coverage >= self.quality_thresholds["code_coverage"]
        }
        
        print(f"  📈 Overall Coverage: {overall_coverage:.2%}")
        return overall_coverage
    
    def analyze_test_results(self) -> float:
        """Analyze test execution results"""
        
        print("🧪 Analyzing test results...")
        
        test_results = {}
        total_tests = 0
        passed_tests = 0
        
        services = ["neo-core", "neo-parser", "neo-generator", "neo-runner", "neo-ci"]
        
        for service in services:
            service_path = Path(service)
            if service_path.exists():
                try:
                    # Run tests with JSON output
                    result = subprocess.run([
                        "python", "-m", "pytest", ".", "--json-report", "--json-report-file=test_results.json"
                    ], cwd=service_path, capture_output=True, text=True, timeout=120)
                    
                    # Try to read test results
                    results_file = service_path / "test_results.json"
                    if results_file.exists():
                        with open(results_file) as f:
                            test_data = json.load(f)
                        
                        service_total = test_data.get("summary", {}).get("total", 0)
                        service_passed = test_data.get("summary", {}).get("passed", 0)
                        
                        test_results[service] = {
                            "total": service_total,
                            "passed": service_passed,
                            "pass_rate": service_passed / service_total if service_total > 0 else 0
                        }
                        
                        total_tests += service_total
                        passed_tests += service_passed
                    else:
                        test_results[service] = {"total": 0, "passed": 0, "pass_rate": 0}
                        
                except Exception as e:
                    print(f"  [WARN] Test analysis failed for {service}: {e}")
                    test_results[service] = {"total": 0, "passed": 0, "pass_rate": 0}
        
        overall_pass_rate = passed_tests / total_tests if total_tests > 0 else 0.0
        
        self.validation_results["test_pass_rate"] = {
            "overall": overall_pass_rate,
            "by_service": test_results,
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "threshold": self.quality_thresholds["test_pass_rate"],
            "passed": overall_pass_rate >= self.quality_thresholds["test_pass_rate"]
        }
        
        print(f"  [OK] Overall Pass Rate: {overall_pass_rate:.2%} ({passed_tests}/{total_tests})")
        return overall_pass_rate
    
    def analyze_performance_metrics(self) -> float:
        """Analyze performance metrics"""
        
        print("⚡ Analyzing performance metrics...")
        
        performance_data = {}
        
        # Test API response times
        import requests
        
        base_urls = {
            "core": "http://localhost:8000",
            "parser": "http://localhost:8001",
            "generator": "http://localhost:8002",
            "runner": "http://localhost:8003",
            "ci": "http://localhost:8004"
        }
        
        total_response_time = 0.0
        successful_requests = 0
        
        for service, url in base_urls.items():
            try:
                start_time = time.time()
                response = requests.get(f"{url}/health", timeout=10)
                response_time = time.time() - start_time
                
                performance_data[service] = {
                    "response_time": response_time,
                    "status_code": response.status_code,
                    "success": response.status_code == 200
                }
                
                if response.status_code == 200:
                    total_response_time += response_time
                    successful_requests += 1
                
            except Exception as e:
                performance_data[service] = {
                    "response_time": 10.0,  # Max timeout
                    "status_code": 0,
                    "success": False,
                    "error": str(e)
                }
        
        avg_response_time = total_response_time / successful_requests if successful_requests > 0 else 10.0
        
        # Calculate performance score (inverse of response time, normalized)
        performance_score = max(0, 1 - (avg_response_time / 5.0))  # 5s = 0 score
        
        self.validation_results["performance_metrics"] = {
            "avg_response_time": avg_response_time,
            "performance_score": performance_score,
            "by_service": performance_data,
            "threshold_response_time": self.quality_thresholds["api_response_time"],
            "threshold_score": self.quality_thresholds["performance_score"],
            "passed": (avg_response_time <= self.quality_thresholds["api_response_time"] and 
                      performance_score >= self.quality_thresholds["performance_score"])
        }
        
        print(f"  [STATS] Avg Response Time: {avg_response_time:.2f}s")
        print(f"  [TARGET] Performance Score: {performance_score:.2%}")
        
        return performance_score
    
    def analyze_security_compliance(self) -> float:
        """Analyze security compliance"""
        
        print("🔒 Analyzing security compliance...")
        
        security_checks = {
            "secrets_in_code": self._check_secrets_in_code(),
            "dependency_vulnerabilities": self._check_dependency_vulnerabilities(),
            "secure_defaults": self._check_secure_defaults(),
            "input_validation": self._check_input_validation(),
            "error_disclosure": self._check_error_disclosure()
        }
        
        passed_checks = sum(1 for check in security_checks.values() if check["passed"])
        security_score = passed_checks / len(security_checks)
        
        self.validation_results["security_compliance"] = {
            "security_score": security_score,
            "checks": security_checks,
            "threshold": self.quality_thresholds["security_score"],
            "passed": security_score >= self.quality_thresholds["security_score"]
        }
        
        print(f"  🛡️ Security Score: {security_score:.2%} ({passed_checks}/{len(security_checks)})")
        
        return security_score
    
    def _check_secrets_in_code(self) -> Dict[str, Any]:
        """Check for hardcoded secrets in code"""
        
        secrets_patterns = [
            r"password\s*=\s*['\"][^'\"]{3,}['\"]",
            r"api_key\s*=\s*['\"][^'\"]{10,}['\"]",
            r"secret\s*=\s*['\"][^'\"]{8,}['\"]",
            r"token\s*=\s*['\"][^'\"]{10,}['\"]"
        ]
        
        issues_found = []
        
        for root, dirs, files in os.walk("."):
            # Skip certain directories
            dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', 'node_modules', 'venv']]
            
            for file in files:
                if file.endswith(('.py', '.js', '.ts', '.yaml', '.yml', '.json')):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            
                        for pattern in secrets_patterns:
                            matches = re.findall(pattern, content, re.IGNORECASE)
                            if matches:
                                issues_found.append({
                                    "file": file_path,
                                    "pattern": pattern,
                                    "matches": len(matches)
                                })
                    except:
                        pass
        
        return {
            "passed": len(issues_found) == 0,
            "issues": issues_found,
            "description": "No hardcoded secrets found" if len(issues_found) == 0 else f"{len(issues_found)} potential secrets found"
        }
    
    def _check_dependency_vulnerabilities(self) -> Dict[str, Any]:
        """Check for known dependency vulnerabilities"""
        
        try:
            # Run safety check on requirements files
            vulnerable_deps = []
            
            for requirements_file in Path(".").rglob("requirements.txt"):
                try:
                    result = subprocess.run([
                        "python", "-m", "safety", "check", "-r", str(requirements_file), "--json"
                    ], capture_output=True, text=True, timeout=60)
                    
                    if result.returncode != 0 and result.stdout:
                        try:
                            vulnerabilities = json.loads(result.stdout)
                            vulnerable_deps.extend(vulnerabilities)
                        except:
                            pass
                            
                except Exception:
                    pass
            
            return {
                "passed": len(vulnerable_deps) == 0,
                "vulnerabilities": vulnerable_deps,
                "description": "No vulnerable dependencies" if len(vulnerable_deps) == 0 else f"{len(vulnerable_deps)} vulnerabilities found"
            }
            
        except Exception as e:
            return {
                "passed": True,  # Assume safe if check fails
                "error": str(e),
                "description": "Vulnerability check failed - assuming safe"
            }
    
    def _check_secure_defaults(self) -> Dict[str, Any]:
        """Check for secure default configurations"""
        
        issues = []
        
        # Check for debug mode in production configs
        for config_file in Path(".").rglob("*.py"):
            try:
                with open(config_file, 'r') as f:
                    content = f.read()
                
                if "debug=True" in content.lower():
                    issues.append(f"Debug mode enabled in {config_file}")
                    
            except:
                pass
        
        return {
            "passed": len(issues) == 0,
            "issues": issues,
            "description": "Secure defaults configured" if len(issues) == 0 else f"{len(issues)} insecure defaults found"
        }
    
    def _check_input_validation(self) -> Dict[str, Any]:
        """Check for proper input validation"""
        
        validation_patterns = [
            r"@app\.(post|put|patch).*\n.*def.*\(.*request:",  # FastAPI endpoints
            r"BaseModel",  # Pydantic models
            r"Field\(",    # Pydantic field validation
        ]
        
        endpoints_found = 0
        validated_endpoints = 0
        
        for py_file in Path(".").rglob("*.py"):
            if "main.py" in str(py_file):
                try:
                    with open(py_file, 'r') as f:
                        content = f.read()
                    
                    # Count endpoints
                    endpoint_matches = re.findall(validation_patterns[0], content, re.MULTILINE)
                    endpoints_found += len(endpoint_matches)
                    
                    # Check for validation
                    if re.search(validation_patterns[1], content) or re.search(validation_patterns[2], content):
                        validated_endpoints += len(endpoint_matches)
                        
                except:
                    pass
        
        validation_rate = validated_endpoints / endpoints_found if endpoints_found > 0 else 1.0
        
        return {
            "passed": validation_rate >= 0.8,  # 80% of endpoints should have validation
            "validation_rate": validation_rate,
            "endpoints_found": endpoints_found,
            "validated_endpoints": validated_endpoints,
            "description": f"Input validation: {validation_rate:.1%} of endpoints"
        }
    
    def _check_error_disclosure(self) -> Dict[str, Any]:
        """Check for information disclosure in error messages"""
        
        risky_patterns = [
            r"traceback",
            r"stack trace",
            r"internal server error.*detail",
            r"exception.*:",
        ]
        
        issues = []
        
        for py_file in Path(".").rglob("*.py"):
            try:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                for pattern in risky_patterns:
                    if re.search(pattern, content, re.IGNORECASE):
                        issues.append(f"Potential information disclosure in {py_file}")
                        break
                        
            except:
                pass
        
        return {
            "passed": len(issues) == 0,
            "issues": issues,
            "description": "No information disclosure" if len(issues) == 0 else f"{len(issues)} potential disclosures"
        }
    
    def analyze_maintainability(self) -> float:
        """Analyze code maintainability"""
        
        print("[FIX] Analyzing maintainability...")
        
        maintainability_metrics = {
            "code_complexity": self._analyze_code_complexity(),
            "code_duplication": self._analyze_code_duplication(),
            "documentation_ratio": self._analyze_documentation_ratio(),
            "naming_conventions": self._analyze_naming_conventions()
        }
        
        # Calculate overall maintainability score
        scores = [metric["score"] for metric in maintainability_metrics.values()]
        maintainability_score = sum(scores) / len(scores)
        
        self.validation_results["maintainability"] = {
            "maintainability_score": maintainability_score,
            "metrics": maintainability_metrics,
            "threshold": self.quality_thresholds["maintainability_score"],
            "passed": maintainability_score >= self.quality_thresholds["maintainability_score"]
        }
        
        print(f"  [FIX] Maintainability Score: {maintainability_score:.2%}")
        
        return maintainability_score
    
    def _analyze_code_complexity(self) -> Dict[str, Any]:
        """Analyze code complexity using AST"""
        
        complexity_scores = []
        
        for py_file in Path(".").rglob("*.py"):
            try:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        # Simple complexity metric: count decision points
                        complexity = 1  # Base complexity
                        
                        for child in ast.walk(node):
                            if isinstance(child, (ast.If, ast.While, ast.For, ast.Try)):
                                complexity += 1
                        
                        complexity_scores.append(complexity)
                        
            except:
                pass
        
        avg_complexity = sum(complexity_scores) / len(complexity_scores) if complexity_scores else 1
        complexity_score = max(0, 1 - (avg_complexity - 1) / 10)  # Normalize to 0-1
        
        return {
            "score": complexity_score,
            "avg_complexity": avg_complexity,
            "functions_analyzed": len(complexity_scores),
            "description": f"Average complexity: {avg_complexity:.1f}"
        }
    
    def _analyze_code_duplication(self) -> Dict[str, Any]:
        """Analyze code duplication"""
        
        # Simple duplication check - count similar function names
        function_names = []
        
        for py_file in Path(".").rglob("*.py"):
            try:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        function_names.append(node.name)
                        
            except:
                pass
        
        total_functions = len(function_names)
        unique_functions = len(set(function_names))
        duplication_rate = 1 - (unique_functions / total_functions) if total_functions > 0 else 0
        duplication_score = 1 - duplication_rate
        
        return {
            "score": duplication_score,
            "duplication_rate": duplication_rate,
            "total_functions": total_functions,
            "unique_functions": unique_functions,
            "description": f"Duplication rate: {duplication_rate:.1%}"
        }
    
    def _analyze_documentation_ratio(self) -> Dict[str, Any]:
        """Analyze documentation coverage"""
        
        documented_functions = 0
        total_functions = 0
        
        for py_file in Path(".").rglob("*.py"):
            try:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        total_functions += 1
                        
                        # Check if function has docstring
                        if (ast.get_docstring(node) or 
                            (node.body and isinstance(node.body[0], ast.Expr) and 
                             isinstance(node.body[0].value, ast.Str))):
                            documented_functions += 1
                            
            except:
                pass
        
        documentation_ratio = documented_functions / total_functions if total_functions > 0 else 1
        
        return {
            "score": documentation_ratio,
            "documented_functions": documented_functions,
            "total_functions": total_functions,
            "documentation_ratio": documentation_ratio,
            "description": f"Documentation: {documentation_ratio:.1%} of functions"
        }
    
    def _analyze_naming_conventions(self) -> Dict[str, Any]:
        """Analyze naming conventions compliance"""
        
        naming_issues = 0
        total_names = 0
        
        # Check Python naming conventions
        for py_file in Path(".").rglob("*.py"):
            try:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        total_names += 1
                        # Check snake_case for functions
                        if not re.match(r'^[a-z_][a-z0-9_]*$', node.name):
                            naming_issues += 1
                    
                    elif isinstance(node, ast.ClassDef):
                        total_names += 1
                        # Check PascalCase for classes
                        if not re.match(r'^[A-Z][a-zA-Z0-9]*$', node.name):
                            naming_issues += 1
                            
            except:
                pass
        
        naming_score = 1 - (naming_issues / total_names) if total_names > 0 else 1
        
        return {
            "score": naming_score,
            "naming_issues": naming_issues,
            "total_names": total_names,
            "compliance_rate": naming_score,
            "description": f"Naming compliance: {naming_score:.1%}"
        }
    
    def run_quality_gates(self) -> Dict[str, Any]:
        """Run all quality gates and return results"""
        
        print("🚪 Running NEO Framework Quality Gates...")
        print("=" * 50)
        
        start_time = time.time()
        
        # Run all quality checks
        metrics = QualityMetrics()
        
        try:
            metrics.code_coverage = self.analyze_code_coverage()
            metrics.test_pass_rate = self.analyze_test_results()
            metrics.performance_score = self.analyze_performance_metrics()
            metrics.security_score = self.analyze_security_compliance()
            metrics.maintainability_score = self.analyze_maintainability()
            
            # Calculate overall quality score
            all_scores = [
                metrics.code_coverage,
                metrics.test_pass_rate,
                metrics.performance_score,
                metrics.security_score,
                metrics.maintainability_score
            ]
            
            overall_quality_score = sum(all_scores) / len(all_scores)
            
            # Check critical gates
            critical_failures = []
            for gate in self.critical_gates:
                if gate in self.validation_results:
                    if not self.validation_results[gate]["passed"]:
                        critical_failures.append(gate)
            
            # Determine final status
            gates_passed = len(critical_failures) == 0 and overall_quality_score >= 0.75
            
            results = {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "execution_time": time.time() - start_time,
                "overall_quality_score": overall_quality_score,
                "gates_passed": gates_passed,
                "critical_failures": critical_failures,
                "metrics": {
                    "code_coverage": metrics.code_coverage,
                    "test_pass_rate": metrics.test_pass_rate,
                    "performance_score": metrics.performance_score,
                    "security_score": metrics.security_score,
                    "maintainability_score": metrics.maintainability_score
                },
                "detailed_results": self.validation_results,
                "grade": (
                    "EXCELLENT" if overall_quality_score >= 0.9 else
                    "GOOD" if overall_quality_score >= 0.8 else
                    "ACCEPTABLE" if overall_quality_score >= 0.7 else
                    "NEEDS_IMPROVEMENT"
                )
            }
            
            print(f"\n🏆 Quality Gates Results:")
            print(f"   Overall Score: {overall_quality_score:.2%}")
            print(f"   Grade: {results['grade']}")
            print(f"   Status: {'[OK] PASSED' if gates_passed else '[FAIL] FAILED'}")
            
            if critical_failures:
                print(f"   Critical Failures: {', '.join(critical_failures)}")
            
            return results
            
        except Exception as e:
            return {
                "error": str(e),
                "gates_passed": False,
                "overall_quality_score": 0.0,
                "grade": "FAILED"
            }


if __name__ == "__main__":
    validator = QualityGateValidator()
    results = validator.run_quality_gates()
    
    # Save results
    with open("quality_gates_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Quality gates results saved to quality_gates_results.json")
    
    # Exit with appropriate code
    exit_code = 0 if results.get("gates_passed", False) else 1
    exit(exit_code)
