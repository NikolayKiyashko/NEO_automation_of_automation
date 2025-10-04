#!/usr/bin/env python3
"""
NEO Framework - System Testing & Infrastructure Validation
Complex business scenario testing and validation for NEO Framework services
"""

import asyncio
import time
import json
import requests
import threading
import uuid
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from pathlib import Path
import logging
from enum import Enum
import concurrent.futures
from collections import defaultdict, deque
import random
import string

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ScenarioType(Enum):
    """Types of business scenarios"""

    USER_REGISTRATION = "user_registration"
    USER_LOGIN = "user_login"
    ECOMMERCE_PURCHASE = "ecommerce_purchase"
    DATA_ANALYSIS = "data_analysis"
    API_INTEGRATION = "api_integration"
    WORKFLOW_ORCHESTRATION = "workflow_orchestration"
    MULTI_SERVICE_INTERACTION = "multi_service_interaction"
    ERROR_RECOVERY = "error_recovery"
    PERFORMANCE_UNDER_LOAD = "performance_under_load"
    SECURITY_VALIDATION = "security_validation"


class StepStatus(Enum):
    """Status of scenario steps"""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


class ScenarioStatus(Enum):
    """Status of scenarios"""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class ScenarioStep:
    """Individual step in a business scenario"""

    id: str
    name: str
    description: str
    service: str
    endpoint: str
    method: str  # GET, POST, PUT, DELETE
    payload: Dict[str, Any] = None
    expected_status: int = 200
    expected_response: Dict[str, Any] = None
    timeout: int = 30
    retry_count: int = 3
    dependencies: List[str] = None  # Step IDs this step depends on
    validation_rules: List[Dict[str, Any]] = None
    data_extraction: Dict[str, str] = None  # Extract data from response
    status: StepStatus = StepStatus.PENDING
    result: Dict[str, Any] = None
    error_message: str = None
    execution_time: float = 0.0
    retry_attempts: int = 0

    def __post_init__(self):
        if self.payload is None:
            self.payload = {}
        if self.dependencies is None:
            self.dependencies = []
        if self.validation_rules is None:
            self.validation_rules = []
        if self.data_extraction is None:
            self.data_extraction = {}


@dataclass
class BusinessScenario:
    """Complete business scenario definition"""

    id: str
    name: str
    description: str
    scenario_type: ScenarioType
    steps: List[ScenarioStep]
    prerequisites: List[str] = None
    expected_duration: int = 300  # seconds
    max_retries: int = 2
    parallel_execution: bool = False
    data_cleanup: bool = True
    status: ScenarioStatus = ScenarioStatus.PENDING
    created_at: str = None
    updated_at: str = None

    def __post_init__(self):
        if self.prerequisites is None:
            self.prerequisites = []
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
        if self.updated_at is None:
            self.updated_at = datetime.now().isoformat()


@dataclass
class ScenarioResult:
    """Result of scenario execution"""

    scenario_id: str
    scenario_name: str
    start_time: str
    end_time: str
    duration: float
    status: ScenarioStatus
    success: bool
    steps_completed: int
    steps_failed: int
    steps_skipped: int
    total_steps: int
    step_results: List[Dict[str, Any]]
    extracted_data: Dict[str, Any]
    errors: List[str]
    performance_metrics: Dict[str, Any]
    business_value_score: float  # 0-100
    recommendations: List[str]


class ScenarioManager:
    """Advanced Business Scenario Testing Manager"""

    def __init__(self):
        self.scenarios: Dict[str, BusinessScenario] = {}
        self.results: List[ScenarioResult] = []
        self.running_scenarios: Dict[str, threading.Thread] = {}
        self.data_context: Dict[str, Any] = {}  # Shared data between steps
        self.service_urls = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001",
            "neo-generator": "http://localhost:8002",
        }

        # Initialize predefined scenarios
        self._initialize_predefined_scenarios()

    def _initialize_predefined_scenarios(self):
        """Initialize predefined business scenarios"""

        # User Registration & Login Flow
        self.add_scenario(
            BusinessScenario(
                id="user_registration_login_flow",
                name="User Registration and Login Flow",
                description="Complete user registration and login process",
                scenario_type=ScenarioType.USER_REGISTRATION,
                steps=[
                    ScenarioStep(
                        id="step_1",
                        name="Check System Health",
                        description="Verify all services are healthy",
                        service="neo-core",
                        endpoint="/health",
                        method="GET",
                        expected_status=200,
                    ),
                    ScenarioStep(
                        id="step_2",
                        name="Generate Test User Data",
                        description="Generate test user credentials",
                        service="neo-generator",
                        endpoint="/generate-tests",
                        method="POST",
                        payload={
                            "stack": "python",
                            "test_type": "e2e",
                            "data": {
                                "name": "user_registration_test",
                                "type": "web_application",
                                "test_plan": {
                                    "scenarios": ["user_registration"],
                                    "coverage_level": "basic",
                                },
                            },
                        },
                        data_extraction={"user_data": "data.generated_tests"},
                    ),
                    ScenarioStep(
                        id="step_3",
                        name="Parse Registration Form",
                        description="Parse user registration form elements",
                        service="neo-parser",
                        endpoint="/parse-web",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org/forms/post",
                            "parse_type": "forms",
                            "extract_elements": True,
                        },
                        data_extraction={"form_elements": "data.elements"},
                    ),
                    ScenarioStep(
                        id="step_4",
                        name="Execute Registration Test",
                        description="Execute user registration test",
                        service="neo-generator",
                        endpoint="/generate-enterprise-framework",
                        method="POST",
                        payload={
                            "test_type": "e2e",
                            "test_files": ["user_registration_test"],
                            "browser": "chrome",
                            "headless": True,
                        },
                        dependencies=["step_2", "step_3"],
                    ),
                    ScenarioStep(
                        id="step_5",
                        name="Validate Registration Success",
                        description="Validate user registration was successful",
                        service="neo-core",
                        endpoint="/analyze-project",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org",
                            "name": "registration_validation",
                            "settings": {"parsing_level": "basic"},
                        },
                        dependencies=["step_4"],
                    ),
                ],
                expected_duration=180,
            )
        )

        # E-commerce Purchase Flow
        self.add_scenario(
            BusinessScenario(
                id="ecommerce_purchase_flow",
                name="E-commerce Purchase Flow",
                description="Complete e-commerce purchase process",
                scenario_type=ScenarioType.ECOMMERCE_PURCHASE,
                steps=[
                    ScenarioStep(
                        id="step_1",
                        name="Browse Product Catalog",
                        description="Browse and search products",
                        service="neo-parser",
                        endpoint="/parse-web",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org/json",
                            "parse_type": "json",
                            "extract_elements": True,
                        },
                    ),
                    ScenarioStep(
                        id="step_2",
                        name="Add Product to Cart",
                        description="Add selected product to shopping cart",
                        service="neo-generator",
                        endpoint="/generate-tests",
                        method="POST",
                        payload={
                            "stack": "python",
                            "test_type": "e2e",
                            "data": {
                                "name": "add_to_cart_test",
                                "type": "web_application",
                                "pages": [
                                    {
                                        "name": "product_page",
                                        "url": "/product",
                                        "elements": ["add_to_cart", "quantity"],
                                    },
                                    {
                                        "name": "cart_page",
                                        "url": "/cart",
                                        "elements": ["cart_items", "checkout"],
                                    },
                                ],
                            },
                        },
                        dependencies=["step_1"],
                    ),
                    ScenarioStep(
                        id="step_3",
                        name="Proceed to Checkout",
                        description="Navigate to checkout process",
                        service="neo-generator",
                        endpoint="/generate-enterprise-framework",
                        method="POST",
                        payload={
                            "test_type": "e2e",
                            "test_files": ["add_to_cart_test"],
                            "browser": "chrome",
                            "headless": True,
                        },
                        dependencies=["step_2"],
                    ),
                    ScenarioStep(
                        id="step_4",
                        name="Process Payment",
                        description="Process payment information",
                        service="neo-core",
                        endpoint="/comprehensive-analysis",
                        method="POST",
                        payload={
                            "name": "payment_processing",
                            "stages": [
                                "validate_payment",
                                "process_payment",
                                "confirm_order",
                            ],
                            "triggers": ["manual"],
                        },
                        dependencies=["step_3"],
                    ),
                    ScenarioStep(
                        id="step_5",
                        name="Confirm Order",
                        description="Confirm order completion",
                        service="neo-core",
                        endpoint="/analyze-project",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org",
                            "name": "order_confirmation",
                            "settings": {"parsing_level": "comprehensive"},
                        },
                        dependencies=["step_4"],
                    ),
                ],
                expected_duration=300,
            )
        )

        # Multi-Service Data Analysis Flow
        self.add_scenario(
            BusinessScenario(
                id="data_analysis_flow",
                name="Multi-Service Data Analysis Flow",
                description="Complex data analysis across multiple services",
                scenario_type=ScenarioType.DATA_ANALYSIS,
                steps=[
                    ScenarioStep(
                        id="step_1",
                        name="Collect Data Sources",
                        description="Collect data from multiple sources",
                        service="neo-parser",
                        endpoint="/parse-web",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org/json",
                            "parse_type": "json",
                            "extract_elements": True,
                        },
                    ),
                    ScenarioStep(
                        id="step_2",
                        name="Generate Analysis Tests",
                        description="Generate data analysis test suite",
                        service="neo-generator",
                        endpoint="/generate-tests",
                        method="POST",
                        payload={
                            "stack": "python",
                            "test_type": "api",
                            "data": {
                                "name": "data_analysis_suite",
                                "type": "data_processing",
                                "test_plan": {
                                    "scenarios": [
                                        "data_validation",
                                        "statistical_analysis",
                                        "report_generation",
                                    ],
                                    "coverage_level": "comprehensive",
                                },
                            },
                        },
                        dependencies=["step_1"],
                    ),
                    ScenarioStep(
                        id="step_3",
                        name="Execute Analysis",
                        description="Execute data analysis tests",
                        service="neo-generator",
                        endpoint="/generate-enterprise-framework",
                        method="POST",
                        payload={
                            "test_type": "api",
                            "test_files": ["data_analysis_suite"],
                            "parallel": True,
                        },
                        dependencies=["step_2"],
                    ),
                    ScenarioStep(
                        id="step_4",
                        name="Generate Report",
                        description="Generate analysis report",
                        service="neo-core",
                        endpoint="/comprehensive-analysis",
                        method="POST",
                        payload={
                            "name": "analysis_report_generation",
                            "stages": [
                                "compile_results",
                                "generate_report",
                                "distribute_report",
                            ],
                            "triggers": ["success"],
                        },
                        dependencies=["step_3"],
                    ),
                    ScenarioStep(
                        id="step_5",
                        name="Validate Results",
                        description="Validate analysis results",
                        service="neo-core",
                        endpoint="/analyze-project",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org",
                            "name": "analysis_validation",
                            "settings": {
                                "parsing_level": "comprehensive",
                                "test_types": ["api", "e2e"],
                            },
                        },
                        dependencies=["step_4"],
                    ),
                ],
                expected_duration=600,
                parallel_execution=True,
            )
        )

        # Error Recovery Scenario
        self.add_scenario(
            BusinessScenario(
                id="error_recovery_flow",
                name="Error Recovery and Resilience Flow",
                description="Test system recovery from various error conditions",
                scenario_type=ScenarioType.ERROR_RECOVERY,
                steps=[
                    ScenarioStep(
                        id="step_1",
                        name="Simulate Service Failure",
                        description="Simulate a service failure condition",
                        service="neo-parser",
                        endpoint="/parse-web",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org/status/500",
                            "parse_type": "error",
                            "extract_elements": True,
                        },
                        expected_status=500,
                    ),
                    ScenarioStep(
                        id="step_2",
                        name="Detect Error Condition",
                        description="Detect and log error condition",
                        service="neo-core",
                        endpoint="/analyze-project",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org",
                            "name": "error_detection",
                            "settings": {"parsing_level": "basic"},
                        },
                        dependencies=["step_1"],
                    ),
                    ScenarioStep(
                        id="step_3",
                        name="Initiate Recovery",
                        description="Initiate recovery procedures",
                        service="neo-core",
                        endpoint="/comprehensive-analysis",
                        method="POST",
                        payload={
                            "name": "error_recovery",
                            "stages": [
                                "detect_error",
                                "initiate_recovery",
                                "validate_recovery",
                            ],
                            "triggers": ["error_detected"],
                        },
                        dependencies=["step_2"],
                    ),
                    ScenarioStep(
                        id="step_4",
                        name="Validate Recovery",
                        description="Validate system recovery",
                        service="neo-generator",
                        endpoint="/generate-enterprise-framework",
                        method="POST",
                        payload={
                            "test_type": "e2e",
                            "test_files": ["recovery_validation"],
                            "browser": "chrome",
                            "headless": True,
                        },
                        dependencies=["step_3"],
                    ),
                    ScenarioStep(
                        id="step_5",
                        name="Generate Recovery Report",
                        description="Generate recovery analysis report",
                        service="neo-generator",
                        endpoint="/generate-tests",
                        method="POST",
                        payload={
                            "stack": "python",
                            "test_type": "report",
                            "data": {
                                "name": "recovery_report",
                                "type": "analysis",
                                "test_plan": {
                                    "scenarios": ["recovery_analysis"],
                                    "coverage_level": "comprehensive",
                                },
                            },
                        },
                        dependencies=["step_4"],
                    ),
                ],
                expected_duration=240,
            )
        )

        # Performance Under Load Scenario
        self.add_scenario(
            BusinessScenario(
                id="performance_under_load_flow",
                name="Performance Under Load Flow",
                description="Test system performance under various load conditions",
                scenario_type=ScenarioType.PERFORMANCE_UNDER_LOAD,
                steps=[
                    ScenarioStep(
                        id="step_1",
                        name="Baseline Performance Test",
                        description="Establish baseline performance metrics",
                        service="neo-core",
                        endpoint="/health",
                        method="GET",
                        expected_status=200,
                    ),
                    ScenarioStep(
                        id="step_2",
                        name="Generate Load Tests",
                        description="Generate performance load tests",
                        service="neo-generator",
                        endpoint="/generate-tests",
                        method="POST",
                        payload={
                            "stack": "python",
                            "test_type": "performance",
                            "data": {
                                "name": "load_test_suite",
                                "type": "performance_testing",
                                "test_plan": {
                                    "scenarios": [
                                        "load_test",
                                        "stress_test",
                                        "spike_test",
                                    ],
                                    "coverage_level": "comprehensive",
                                },
                            },
                        },
                        dependencies=["step_1"],
                    ),
                    ScenarioStep(
                        id="step_3",
                        name="Execute Load Tests",
                        description="Execute performance load tests",
                        service="neo-generator",
                        endpoint="/generate-enterprise-framework",
                        method="POST",
                        payload={
                            "test_type": "performance",
                            "test_files": ["load_test_suite"],
                            "parallel": True,
                            "concurrent_users": 50,
                        },
                        dependencies=["step_2"],
                    ),
                    ScenarioStep(
                        id="step_4",
                        name="Monitor Performance",
                        description="Monitor system performance during load",
                        service="neo-parser",
                        endpoint="/parse-web",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org/json",
                            "parse_type": "json",
                            "extract_elements": True,
                        },
                        dependencies=["step_3"],
                    ),
                    ScenarioStep(
                        id="step_5",
                        name="Analyze Performance Results",
                        description="Analyze performance test results",
                        service="neo-core",
                        endpoint="/analyze-project",
                        method="POST",
                        payload={
                            "url": "https://httpbin.org",
                            "name": "performance_analysis",
                            "settings": {
                                "parsing_level": "comprehensive",
                                "test_types": ["performance"],
                            },
                        },
                        dependencies=["step_4"],
                    ),
                ],
                expected_duration=900,
                parallel_execution=True,
            )
        )

    def add_scenario(self, scenario: BusinessScenario):
        """Add a new business scenario"""
        self.scenarios[scenario.id] = scenario
        logger.info(f"Added scenario: {scenario.name}")

    def list_scenarios(self) -> List[Dict[str, Any]]:
        """List all available scenarios"""
        return [asdict(scenario) for scenario in self.scenarios.values()]

    def run_scenario(self, scenario_id: str, dry_run: bool = False) -> ScenarioResult:
        """Run a business scenario"""
        if scenario_id not in self.scenarios:
            raise ValueError(f"Scenario {scenario_id} not found")

        scenario = self.scenarios[scenario_id]

        logger.info(f"Starting scenario: {scenario.name}")

        if dry_run:
            return self._simulate_scenario(scenario)

        # Run scenario
        start_time = datetime.now()
        scenario.status = ScenarioStatus.RUNNING

        try:
            # Execute steps
            step_results = self._execute_scenario_steps(scenario)

            # Calculate metrics
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()

            # Determine success
            success = all(
                step["status"] == StepStatus.COMPLETED.value for step in step_results
            )

            # Calculate business value score
            business_value_score = self._calculate_business_value_score(
                step_results, scenario
            )

            # Generate recommendations
            recommendations = self._generate_recommendations(
                step_results, scenario, success
            )

            # Extract shared data
            extracted_data = self._extract_scenario_data(step_results)

            # Collect errors
            errors = [
                step["error_message"] for step in step_results if step["error_message"]
            ]

            # Calculate performance metrics
            performance_metrics = self._calculate_performance_metrics(step_results)

            result = ScenarioResult(
                scenario_id=scenario.id,
                scenario_name=scenario.name,
                start_time=start_time.isoformat(),
                end_time=end_time.isoformat(),
                duration=duration,
                status=ScenarioStatus.COMPLETED if success else ScenarioStatus.FAILED,
                success=success,
                steps_completed=len(
                    [
                        s
                        for s in step_results
                        if s["status"] == StepStatus.COMPLETED.value
                    ]
                ),
                steps_failed=len(
                    [s for s in step_results if s["status"] == StepStatus.FAILED.value]
                ),
                steps_skipped=len(
                    [s for s in step_results if s["status"] == StepStatus.SKIPPED.value]
                ),
                total_steps=len(step_results),
                step_results=step_results,
                extracted_data=extracted_data,
                errors=errors,
                performance_metrics=performance_metrics,
                business_value_score=business_value_score,
                recommendations=recommendations,
            )

            self.results.append(result)
            scenario.status = (
                ScenarioStatus.COMPLETED if success else ScenarioStatus.FAILED
            )

            return result

        except Exception as e:
            logger.error(f"Scenario {scenario_id} failed: {e}")
            scenario.status = ScenarioStatus.FAILED

            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()

            result = ScenarioResult(
                scenario_id=scenario.id,
                scenario_name=scenario.name,
                start_time=start_time.isoformat(),
                end_time=end_time.isoformat(),
                duration=duration,
                status=ScenarioStatus.FAILED,
                success=False,
                steps_completed=0,
                steps_failed=0,
                steps_skipped=0,
                total_steps=len(scenario.steps),
                step_results=[],
                extracted_data={},
                errors=[str(e)],
                performance_metrics={},
                business_value_score=0.0,
                recommendations=["Fix scenario execution errors"],
            )

            self.results.append(result)
            return result

    def _simulate_scenario(self, scenario: BusinessScenario) -> ScenarioResult:
        """Simulate scenario execution (dry run)"""
        start_time = datetime.now()

        # Simulate scenario duration
        time.sleep(min(scenario.expected_duration, 10))  # Max 10 seconds for simulation

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Generate simulated step results
        step_results = []
        for i, step in enumerate(scenario.steps):
            step_result = {
                "step_id": step.id,
                "step_name": step.name,
                "status": StepStatus.COMPLETED.value,
                "execution_time": random.uniform(0.5, 2.0),
                "response_data": {"simulated": True, "step": i + 1},
                "error_message": None,
            }
            step_results.append(step_result)

        result = ScenarioResult(
            scenario_id=scenario.id,
            scenario_name=scenario.name,
            start_time=start_time.isoformat(),
            end_time=end_time.isoformat(),
            duration=duration,
            status=ScenarioStatus.COMPLETED,
            success=True,
            steps_completed=len(scenario.steps),
            steps_failed=0,
            steps_skipped=0,
            total_steps=len(scenario.steps),
            step_results=step_results,
            extracted_data={"simulation": True},
            errors=[],
            performance_metrics={"simulated": True},
            business_value_score=85.0,
            recommendations=["Simulation completed successfully"],
        )

        return result

    def _execute_scenario_steps(
        self, scenario: BusinessScenario
    ) -> List[Dict[str, Any]]:
        """Execute all steps in a scenario"""
        step_results = []
        completed_steps = set()

        # Sort steps by dependencies
        sorted_steps = self._sort_steps_by_dependencies(scenario.steps)

        for step in sorted_steps:
            # Check if dependencies are met
            if not all(dep in completed_steps for dep in step.dependencies):
                step_result = {
                    "step_id": step.id,
                    "step_name": step.name,
                    "status": StepStatus.SKIPPED.value,
                    "execution_time": 0.0,
                    "response_data": None,
                    "error_message": "Dependencies not met",
                }
                step_results.append(step_result)
                continue

            # Execute step
            step_result = self._execute_step(step)
            step_results.append(step_result)

            if step_result["status"] == StepStatus.COMPLETED.value:
                completed_steps.add(step.id)

        return step_results

    def _sort_steps_by_dependencies(
        self, steps: List[ScenarioStep]
    ) -> List[ScenarioStep]:
        """Sort steps by their dependencies"""
        sorted_steps = []
        remaining_steps = steps.copy()

        while remaining_steps:
            # Find steps with no unmet dependencies
            ready_steps = []
            for step in remaining_steps:
                if not step.dependencies or all(
                    any(s.id == dep for s in sorted_steps) for dep in step.dependencies
                ):
                    ready_steps.append(step)

            if not ready_steps:
                # Circular dependency or error
                break

            # Add ready steps to sorted list
            for step in ready_steps:
                sorted_steps.append(step)
                remaining_steps.remove(step)

        return sorted_steps

    def _execute_step(self, step: ScenarioStep) -> Dict[str, Any]:
        """Execute a single scenario step"""
        start_time = time.time()

        try:
            # Get service URL
            service_url = self.service_urls.get(step.service, "http://localhost:8000")
            url = f"{service_url}{step.endpoint}"

            # Prepare request
            headers = {"Content-Type": "application/json"}

            # Execute request
            if step.method.upper() == "GET":
                response = requests.get(url, timeout=step.timeout, headers=headers)
            elif step.method.upper() == "POST":
                response = requests.post(
                    url, json=step.payload, timeout=step.timeout, headers=headers
                )
            elif step.method.upper() == "PUT":
                response = requests.put(
                    url, json=step.payload, timeout=step.timeout, headers=headers
                )
            elif step.method.upper() == "DELETE":
                response = requests.delete(url, timeout=step.timeout, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {step.method}")

            execution_time = time.time() - start_time

            # Check status code
            if response.status_code != step.expected_status:
                return {
                    "step_id": step.id,
                    "step_name": step.name,
                    "status": StepStatus.FAILED.value,
                    "execution_time": execution_time,
                    "response_data": {
                        "status_code": response.status_code,
                        "response": response.text,
                    },
                    "error_message": f"Expected status {step.expected_status}, got {response.status_code}",
                }

            # Parse response
            try:
                response_data = response.json()
            except:
                response_data = {"text": response.text}

            # Extract data if specified
            extracted_data = {}
            if step.data_extraction:
                for key, path in step.data_extraction.items():
                    try:
                        extracted_data[key] = self._extract_data_by_path(
                            response_data, path
                        )
                    except Exception as e:
                        logger.warning(f"Failed to extract data for {key}: {e}")

            # Update data context
            self.data_context.update(extracted_data)

            return {
                "step_id": step.id,
                "step_name": step.name,
                "status": StepStatus.COMPLETED.value,
                "execution_time": execution_time,
                "response_data": response_data,
                "error_message": None,
                "extracted_data": extracted_data,
            }

        except Exception as e:
            execution_time = time.time() - start_time
            return {
                "step_id": step.id,
                "step_name": step.name,
                "status": StepStatus.FAILED.value,
                "execution_time": execution_time,
                "response_data": None,
                "error_message": str(e),
            }

    def _extract_data_by_path(self, data: Dict[str, Any], path: str) -> Any:
        """Extract data from response using dot notation path"""
        keys = path.split(".")
        current = data

        for key in keys:
            if isinstance(current, dict) and key in current:
                current = current[key]
            else:
                raise KeyError(f"Path {path} not found in data")

        return current

    def _calculate_business_value_score(
        self, step_results: List[Dict[str, Any]], scenario: BusinessScenario
    ) -> float:
        """Calculate business value score (0-100)"""
        if not step_results:
            return 0.0

        # Base score from completion rate
        completed_steps = len(
            [s for s in step_results if s["status"] == StepStatus.COMPLETED.value]
        )
        completion_rate = completed_steps / len(step_results)
        base_score = completion_rate * 100

        # Bonus for scenario type
        type_bonus = {
            ScenarioType.USER_REGISTRATION: 10,
            ScenarioType.ECOMMERCE_PURCHASE: 15,
            ScenarioType.DATA_ANALYSIS: 20,
            ScenarioType.ERROR_RECOVERY: 25,
            ScenarioType.PERFORMANCE_UNDER_LOAD: 30,
        }.get(scenario.scenario_type, 0)

        # Penalty for errors
        error_penalty = (
            len([s for s in step_results if s["status"] == StepStatus.FAILED.value]) * 5
        )

        # Calculate final score
        final_score = base_score + type_bonus - error_penalty
        return max(0, min(100, final_score))

    def _generate_recommendations(
        self,
        step_results: List[Dict[str, Any]],
        scenario: BusinessScenario,
        success: bool,
    ) -> List[str]:
        """Generate recommendations based on scenario results"""
        recommendations = []

        if not success:
            recommendations.append("Fix failed steps to improve scenario success rate")

        # Analyze step performance
        execution_times = [
            s["execution_time"] for s in step_results if s["execution_time"] > 0
        ]
        if execution_times:
            avg_time = sum(execution_times) / len(execution_times)
            if avg_time > 5.0:
                recommendations.append(
                    "Optimize step execution times - consider parallel execution"
                )
            elif avg_time < 1.0:
                recommendations.append(
                    "Excellent performance - consider increasing scenario complexity"
                )

        # Analyze error patterns
        failed_steps = [
            s for s in step_results if s["status"] == StepStatus.FAILED.value
        ]
        if failed_steps:
            error_types = defaultdict(int)
            for step in failed_steps:
                if step["error_message"]:
                    if "timeout" in step["error_message"].lower():
                        error_types["timeout"] += 1
                    elif "connection" in step["error_message"].lower():
                        error_types["connection"] += 1
                    else:
                        error_types["other"] += 1

            for error_type, count in error_types.items():
                if error_type == "timeout":
                    recommendations.append(
                        "Increase timeout values for slow operations"
                    )
                elif error_type == "connection":
                    recommendations.append(
                        "Check service availability and network connectivity"
                    )
                else:
                    recommendations.append("Investigate and fix step execution errors")

        # Scenario-specific recommendations
        if scenario.scenario_type == ScenarioType.PERFORMANCE_UNDER_LOAD:
            recommendations.append(
                "Consider implementing load balancing for better performance"
            )
        elif scenario.scenario_type == ScenarioType.ERROR_RECOVERY:
            recommendations.append(
                "Implement more robust error handling and recovery mechanisms"
            )
        elif scenario.scenario_type == ScenarioType.DATA_ANALYSIS:
            recommendations.append(
                "Consider implementing data caching for better performance"
            )

        return recommendations

    def _extract_scenario_data(
        self, step_results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Extract shared data from scenario execution"""
        extracted_data = {}

        for step_result in step_results:
            if step_result.get("extracted_data"):
                extracted_data.update(step_result["extracted_data"])

        return extracted_data

    def _calculate_performance_metrics(
        self, step_results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Calculate performance metrics from step results"""
        if not step_results:
            return {}

        execution_times = [
            s["execution_time"] for s in step_results if s["execution_time"] > 0
        ]

        if not execution_times:
            return {}

        return {
            "total_execution_time": sum(execution_times),
            "average_step_time": sum(execution_times) / len(execution_times),
            "max_step_time": max(execution_times),
            "min_step_time": min(execution_times),
            "total_steps": len(step_results),
            "successful_steps": len(
                [s for s in step_results if s["status"] == StepStatus.COMPLETED.value]
            ),
            "failed_steps": len(
                [s for s in step_results if s["status"] == StepStatus.FAILED.value]
            ),
        }

    def get_scenario_results(
        self, scenario_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Get scenario results"""
        if scenario_id:
            return [asdict(r) for r in self.results if r.scenario_id == scenario_id]
        return [asdict(r) for r in self.results]

    def generate_scenario_report(self) -> Dict[str, Any]:
        """Generate comprehensive scenario report"""
        if not self.results:
            return {"error": "No scenario results available"}

        # Calculate overall statistics
        total_scenarios = len(self.results)
        successful_scenarios = len([r for r in self.results if r.success])
        success_rate = (
            successful_scenarios / total_scenarios if total_scenarios > 0 else 0
        )

        # Calculate average business value score
        avg_business_value = (
            sum(r.business_value_score for r in self.results) / total_scenarios
            if total_scenarios > 0
            else 0
        )

        # Group by scenario type
        by_type = defaultdict(list)
        for result in self.results:
            scenario = self.scenarios.get(result.scenario_id)
            if scenario:
                by_type[scenario.scenario_type.value].append(result)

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
            "total_scenarios": total_scenarios,
            "successful_scenarios": successful_scenarios,
            "success_rate": success_rate,
            "average_business_value_score": avg_business_value,
            "scenarios_by_type": {k: len(v) for k, v in by_type.items()},
            "top_recommendations": top_recommendations,
            "recent_results": [asdict(r) for r in self.results[-5:]],
            "performance_trends": self._calculate_scenario_trends(),
        }

    def _calculate_scenario_trends(self) -> Dict[str, Any]:
        """Calculate scenario trends over time"""
        if len(self.results) < 2:
            return {"trend": "insufficient_data"}

        # Sort results by start time
        sorted_results = sorted(self.results, key=lambda r: r.start_time)

        # Calculate trend in business value scores
        scores = [r.business_value_score for r in sorted_results]

        if len(scores) >= 2:
            # Simple linear trend calculation
            x = list(range(len(scores)))
            slope = (scores[-1] - scores[0]) / len(scores) if len(scores) > 1 else 0

            if slope > 5:
                trend = "improving"
            elif slope < -5:
                trend = "declining"
            else:
                trend = "stable"
        else:
            trend = "insufficient_data"

        return {
            "trend": trend,
            "latest_score": scores[-1] if scores else 0,
            "score_variance": max(scores) - min(scores) if scores else 0,
        }


if __name__ == "__main__":
    # Example usage
    scenario_manager = ScenarioManager()

    print("Available Business Scenarios:")
    for scenario in scenario_manager.list_scenarios():
        print(f"- {scenario['name']}: {scenario['scenario_type']}")

    # Run a simple scenario
    print("\nRunning User Registration Flow (dry run)...")
    result = scenario_manager.run_scenario("user_registration_login_flow", dry_run=True)
    print(f"Result: {result.success}")
    print(f"Business Value Score: {result.business_value_score:.1f}")
    print(f"Steps Completed: {result.steps_completed}/{result.total_steps}")
    print(f"Recommendations: {result.recommendations}")
