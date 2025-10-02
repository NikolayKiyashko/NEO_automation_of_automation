#!/usr/bin/env python3
"""
NEO Framework - Chaos Engineering Manager
Advanced fault tolerance and resilience testing system
"""

import asyncio
import time
import random
import psutil
import docker
import requests
import subprocess
import threading
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from pathlib import Path
import json
import logging
from enum import Enum
import signal
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChaosType(Enum):
    """Types of chaos experiments"""
    SERVICE_RESTART = "service_restart"
    MEMORY_PRESSURE = "memory_pressure"
    CPU_PRESSURE = "cpu_pressure"
    NETWORK_LATENCY = "network_latency"
    NETWORK_PACKET_LOSS = "network_packet_loss"
    DISK_SPACE_PRESSURE = "disk_space_pressure"
    CONTAINER_KILL = "container_kill"
    DEPENDENCY_FAILURE = "dependency_failure"
    RANDOM_FAILURE = "random_failure"
    CASCADE_FAILURE = "cascade_failure"


class ExperimentStatus(Enum):
    """Experiment execution status"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class ChaosExperiment:
    """Chaos experiment configuration"""
    id: str
    name: str
    description: str
    chaos_type: ChaosType
    target_services: List[str]
    duration: int  # seconds
    intensity: float  # 0.0 to 1.0
    recovery_time: int  # seconds
    auto_recovery: bool = True
    prerequisites: List[str] = None
    success_criteria: Dict[str, Any] = None
    created_at: str = None
    status: ExperimentStatus = ExperimentStatus.PENDING

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
        if self.prerequisites is None:
            self.prerequisites = []
        if self.success_criteria is None:
            self.success_criteria = {}


@dataclass
class ExperimentResult:
    """Chaos experiment result"""
    experiment_id: str
    start_time: str
    end_time: str
    duration: float
    status: ExperimentStatus
    success: bool
    metrics: Dict[str, Any]
    errors: List[str]
    recovery_time: float
    impact_assessment: Dict[str, Any]
    recommendations: List[str]


class ChaosManager:
    """Advanced Chaos Engineering Manager for NEO Framework"""

    def __init__(self):
        self.docker_client = None
        self.experiments: Dict[str, ChaosExperiment] = {}
        self.results: List[ExperimentResult] = []
        self.running_experiments: Dict[str, threading.Thread] = {}
        self.system_monitor = SystemMonitor()
        self.recovery_manager = RecoveryManager()
        
        try:
            self.docker_client = docker.from_env()
        except Exception as e:
            logger.warning(f"Docker not available: {e}")

        # Initialize predefined experiments
        self._initialize_predefined_experiments()

    def _initialize_predefined_experiments(self):
        """Initialize predefined chaos experiments"""
        
        # Service Restart Experiments
        self.add_experiment(ChaosExperiment(
            id="service_restart_neo_core",
            name="NEO Core Service Restart",
            description="Restart NEO Core service and test recovery",
            chaos_type=ChaosType.SERVICE_RESTART,
            target_services=["neo-core"],
            duration=30,
            intensity=0.5,
            recovery_time=10,
            success_criteria={
                "max_downtime": 15,
                "recovery_success_rate": 0.95,
                "data_consistency": True
            }
        ))

        self.add_experiment(ChaosExperiment(
            id="service_restart_all",
            name="All Services Restart",
            description="Restart all NEO services simultaneously",
            chaos_type=ChaosType.SERVICE_RESTART,
            target_services=["neo-core", "neo-parser", "neo-generator", "neo-runner", "neo-ci"],
            duration=60,
            intensity=0.8,
            recovery_time=30,
            success_criteria={
                "max_downtime": 45,
                "recovery_success_rate": 0.9,
                "service_health_after_recovery": 0.95
            }
        ))

        # Memory Pressure Experiments
        self.add_experiment(ChaosExperiment(
            id="memory_pressure_high",
            name="High Memory Pressure",
            description="Simulate high memory usage to test memory management",
            chaos_type=ChaosType.MEMORY_PRESSURE,
            target_services=["neo-core", "neo-parser"],
            duration=120,
            intensity=0.8,
            recovery_time=30,
            success_criteria={
                "memory_usage_threshold": 0.9,
                "service_stability": True,
                "no_memory_leaks": True
            }
        ))

        # CPU Pressure Experiments
        self.add_experiment(ChaosExperiment(
            id="cpu_pressure_spike",
            name="CPU Pressure Spike",
            description="Simulate high CPU usage to test performance under load",
            chaos_type=ChaosType.CPU_PRESSURE,
            target_services=["neo-generator", "neo-runner"],
            duration=90,
            intensity=0.7,
            recovery_time=20,
            success_criteria={
                "cpu_usage_threshold": 0.8,
                "response_time_degradation": 0.5,
                "service_availability": 0.95
            }
        ))

        # Network Latency Experiments
        self.add_experiment(ChaosExperiment(
            id="network_latency_high",
            name="High Network Latency",
            description="Simulate high network latency between services",
            chaos_type=ChaosType.NETWORK_LATENCY,
            target_services=["neo-core", "neo-parser", "neo-generator"],
            duration=180,
            intensity=0.6,
            recovery_time=15,
            success_criteria={
                "latency_threshold": 2000,  # ms
                "timeout_handling": True,
                "service_communication": True
            }
        ))

        # Container Kill Experiments
        self.add_experiment(ChaosExperiment(
            id="container_kill_random",
            name="Random Container Kill",
            description="Randomly kill containers to test auto-recovery",
            chaos_type=ChaosType.CONTAINER_KILL,
            target_services=["neo-parser", "neo-generator"],
            duration=300,
            intensity=0.3,
            recovery_time=45,
            success_criteria={
                "auto_recovery_time": 60,
                "service_restart_success": 0.9,
                "data_persistence": True
            }
        ))

        # Cascade Failure Experiments
        self.add_experiment(ChaosExperiment(
            id="cascade_failure_core_down",
            name="Cascade Failure - Core Down",
            description="Simulate core service failure and test cascade effects",
            chaos_type=ChaosType.CASCADE_FAILURE,
            target_services=["neo-core"],
            duration=240,
            intensity=0.9,
            recovery_time=60,
            success_criteria={
                "cascade_containment": True,
                "graceful_degradation": True,
                "recovery_after_restore": 0.95
            }
        ))

    def add_experiment(self, experiment: ChaosExperiment):
        """Add a new chaos experiment"""
        self.experiments[experiment.id] = experiment
        logger.info(f"Added experiment: {experiment.name}")

    def list_experiments(self) -> List[Dict[str, Any]]:
        """List all available experiments"""
        return [asdict(exp) for exp in self.experiments.values()]

    def run_experiment(self, experiment_id: str, dry_run: bool = False) -> ExperimentResult:
        """Run a chaos experiment"""
        if experiment_id not in self.experiments:
            raise ValueError(f"Experiment {experiment_id} not found")

        experiment = self.experiments[experiment_id]
        
        if experiment.status == ExperimentStatus.RUNNING:
            raise ValueError(f"Experiment {experiment_id} is already running")

        logger.info(f"Starting experiment: {experiment.name}")
        
        if dry_run:
            return self._simulate_experiment(experiment)

        # Run experiment in separate thread
        experiment.status = ExperimentStatus.RUNNING
        thread = threading.Thread(
            target=self._execute_experiment,
            args=(experiment,)
        )
        thread.start()
        self.running_experiments[experiment_id] = thread

        # Wait for completion
        thread.join()
        
        # Get result
        result = next((r for r in self.results if r.experiment_id == experiment_id), None)
        return result

    def _simulate_experiment(self, experiment: ChaosExperiment) -> ExperimentResult:
        """Simulate experiment execution (dry run)"""
        start_time = datetime.now()
        
        # Simulate experiment duration
        time.sleep(min(experiment.duration, 5))  # Max 5 seconds for simulation
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        result = ExperimentResult(
            experiment_id=experiment.id,
            start_time=start_time.isoformat(),
            end_time=end_time.isoformat(),
            duration=duration,
            status=ExperimentStatus.COMPLETED,
            success=True,
            metrics={
                "simulated": True,
                "target_services": experiment.target_services,
                "intensity": experiment.intensity
            },
            errors=[],
            recovery_time=0,
            impact_assessment={
                "services_affected": len(experiment.target_services),
                "estimated_downtime": experiment.duration * 0.1,
                "recovery_success": True
            },
            recommendations=[
                "Experiment simulation completed successfully",
                "Ready for actual execution"
            ]
        )
        
        self.results.append(result)
        return result

    def _execute_experiment(self, experiment: ChaosExperiment):
        """Execute chaos experiment"""
        start_time = datetime.now()
        errors = []
        
        try:
            logger.info(f"Executing experiment: {experiment.name}")
            
            # Pre-experiment health check
            pre_health = self.system_monitor.get_system_health()
            
            # Execute chaos based on type
            if experiment.chaos_type == ChaosType.SERVICE_RESTART:
                self._execute_service_restart(experiment)
            elif experiment.chaos_type == ChaosType.MEMORY_PRESSURE:
                self._execute_memory_pressure(experiment)
            elif experiment.chaos_type == ChaosType.CPU_PRESSURE:
                self._execute_cpu_pressure(experiment)
            elif experiment.chaos_type == ChaosType.NETWORK_LATENCY:
                self._execute_network_latency(experiment)
            elif experiment.chaos_type == ChaosType.CONTAINER_KILL:
                self._execute_container_kill(experiment)
            elif experiment.chaos_type == ChaosType.CASCADE_FAILURE:
                self._execute_cascade_failure(experiment)
            else:
                raise ValueError(f"Unsupported chaos type: {experiment.chaos_type}")

            # Wait for experiment duration
            time.sleep(experiment.duration)
            
            # Recovery phase
            recovery_start = time.time()
            if experiment.auto_recovery:
                self.recovery_manager.recover_services(experiment.target_services)
            
            # Wait for recovery
            time.sleep(experiment.recovery_time)
            recovery_time = time.time() - recovery_start
            
            # Post-experiment health check
            post_health = self.system_monitor.get_system_health()
            
            # Assess impact
            impact = self._assess_impact(pre_health, post_health, experiment)
            
            # Check success criteria
            success = self._check_success_criteria(experiment, impact)
            
            # Generate recommendations
            recommendations = self._generate_recommendations(experiment, impact, success)
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            result = ExperimentResult(
                experiment_id=experiment.id,
                start_time=start_time.isoformat(),
                end_time=end_time.isoformat(),
                duration=duration,
                status=ExperimentStatus.COMPLETED,
                success=success,
                metrics={
                    "pre_health": pre_health,
                    "post_health": post_health,
                    "recovery_time": recovery_time,
                    "intensity": experiment.intensity
                },
                errors=errors,
                recovery_time=recovery_time,
                impact_assessment=impact,
                recommendations=recommendations
            )
            
            self.results.append(result)
            experiment.status = ExperimentStatus.COMPLETED
            
        except Exception as e:
            logger.error(f"Experiment {experiment.id} failed: {e}")
            errors.append(str(e))
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            result = ExperimentResult(
                experiment_id=experiment.id,
                start_time=start_time.isoformat(),
                end_time=end_time.isoformat(),
                duration=duration,
                status=ExperimentStatus.FAILED,
                success=False,
                metrics={},
                errors=errors,
                recovery_time=0,
                impact_assessment={},
                recommendations=["Fix experiment execution errors"]
            )
            
            self.results.append(result)
            experiment.status = ExperimentStatus.FAILED

    def _execute_service_restart(self, experiment: ChaosExperiment):
        """Execute service restart chaos"""
        for service in experiment.target_services:
            try:
                logger.info(f"Restarting service: {service}")
                if self.docker_client:
                    container = self.docker_client.containers.get(f"neo-{service}-1")
                    container.restart(timeout=10)
                else:
                    # Fallback to docker-compose
                    subprocess.run([
                        "docker-compose", "restart", service
                    ], check=True, timeout=30)
            except Exception as e:
                logger.error(f"Failed to restart {service}: {e}")

    def _execute_memory_pressure(self, experiment: ChaosExperiment):
        """Execute memory pressure chaos"""
        logger.info("Applying memory pressure...")
        # This would typically use tools like stress-ng or custom memory allocation
        # For now, we'll simulate with system monitoring
        self.system_monitor.simulate_memory_pressure(experiment.intensity)

    def _execute_cpu_pressure(self, experiment: ChaosExperiment):
        """Execute CPU pressure chaos"""
        logger.info("Applying CPU pressure...")
        self.system_monitor.simulate_cpu_pressure(experiment.intensity)

    def _execute_network_latency(self, experiment: ChaosExperiment):
        """Execute network latency chaos"""
        logger.info("Applying network latency...")
        # This would use tools like tc (traffic control) on Linux
        # For Windows, we'll simulate with delays
        self.system_monitor.simulate_network_latency(experiment.intensity)

    def _execute_container_kill(self, experiment: ChaosExperiment):
        """Execute container kill chaos"""
        for service in experiment.target_services:
            try:
                logger.info(f"Killing container: {service}")
                if self.docker_client:
                    container = self.docker_client.containers.get(f"neo-{service}-1")
                    container.kill()
                else:
                    subprocess.run([
                        "docker-compose", "kill", service
                    ], check=True, timeout=10)
            except Exception as e:
                logger.error(f"Failed to kill {service}: {e}")

    def _execute_cascade_failure(self, experiment: ChaosExperiment):
        """Execute cascade failure chaos"""
        logger.info("Simulating cascade failure...")
        # First, stop the primary service
        self._execute_service_restart(experiment)
        
        # Then monitor how other services handle the failure
        time.sleep(10)
        
        # Check for cascade effects
        health = self.system_monitor.get_system_health()
        logger.info(f"System health during cascade: {health}")

    def _assess_impact(self, pre_health: Dict, post_health: Dict, experiment: ChaosExperiment) -> Dict[str, Any]:
        """Assess the impact of the chaos experiment"""
        impact = {
            "services_affected": len(experiment.target_services),
            "downtime_detected": False,
            "performance_degradation": 0.0,
            "recovery_success": True,
            "data_consistency": True
        }
        
        # Compare pre and post health metrics
        if pre_health and post_health:
            pre_healthy = pre_health.get("healthy_services", 0)
            post_healthy = post_health.get("healthy_services", 0)
            
            if post_healthy < pre_healthy:
                impact["downtime_detected"] = True
                impact["recovery_success"] = post_healthy >= pre_healthy * 0.9
        
        return impact

    def _check_success_criteria(self, experiment: ChaosExperiment, impact: Dict[str, Any]) -> bool:
        """Check if experiment met success criteria"""
        criteria = experiment.success_criteria
        
        if not criteria:
            return True
        
        # Check each criterion
        for criterion, expected_value in criteria.items():
            if criterion == "max_downtime":
                if impact.get("downtime_detected", False):
                    return False
            elif criterion == "recovery_success_rate":
                if impact.get("recovery_success", True) != expected_value:
                    return False
            # Add more criteria checks as needed
        
        return True

    def _generate_recommendations(self, experiment: ChaosExperiment, impact: Dict[str, Any], success: bool) -> List[str]:
        """Generate recommendations based on experiment results"""
        recommendations = []
        
        if not success:
            recommendations.append("Experiment failed - investigate and fix issues")
        
        if impact.get("downtime_detected", False):
            recommendations.append("Implement better fault tolerance mechanisms")
        
        if not impact.get("recovery_success", True):
            recommendations.append("Improve auto-recovery mechanisms")
        
        if impact.get("performance_degradation", 0) > 0.5:
            recommendations.append("Optimize performance under stress conditions")
        
        if not recommendations:
            recommendations.append("System handled chaos experiment well")
        
        return recommendations

    def get_experiment_results(self, experiment_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get experiment results"""
        if experiment_id:
            return [asdict(r) for r in self.results if r.experiment_id == experiment_id]
        return [asdict(r) for r in self.results]

    def stop_experiment(self, experiment_id: str):
        """Stop a running experiment"""
        if experiment_id in self.running_experiments:
            # Note: Thread stopping is not straightforward in Python
            # This is a simplified implementation
            logger.warning(f"Stopping experiment {experiment_id} - may not be immediate")
            self.experiments[experiment_id].status = ExperimentStatus.CANCELLED

    def generate_chaos_report(self) -> Dict[str, Any]:
        """Generate comprehensive chaos engineering report"""
        total_experiments = len(self.results)
        successful_experiments = len([r for r in self.results if r.success])
        success_rate = successful_experiments / total_experiments if total_experiments > 0 else 0
        
        # Group by experiment type
        by_type = {}
        for result in self.results:
            exp = self.experiments.get(result.experiment_id)
            if exp:
                exp_type = exp.chaos_type.value
                if exp_type not in by_type:
                    by_type[exp_type] = {"total": 0, "successful": 0}
                by_type[exp_type]["total"] += 1
                if result.success:
                    by_type[exp_type]["successful"] += 1
        
        return {
            "timestamp": datetime.now().isoformat(),
            "total_experiments": total_experiments,
            "successful_experiments": successful_experiments,
            "success_rate": success_rate,
            "experiments_by_type": by_type,
            "recent_results": [asdict(r) for r in self.results[-5:]],
            "recommendations": self._generate_overall_recommendations()
        }

    def _generate_overall_recommendations(self) -> List[str]:
        """Generate overall recommendations based on all experiments"""
        recommendations = []
        
        # Analyze all results
        failed_experiments = [r for r in self.results if not r.success]
        if failed_experiments:
            recommendations.append(f"Address {len(failed_experiments)} failed experiments")
        
        # Check for common issues
        downtime_issues = [r for r in self.results if r.impact_assessment.get("downtime_detected", False)]
        if downtime_issues:
            recommendations.append("Implement better fault tolerance for downtime scenarios")
        
        recovery_issues = [r for r in self.results if not r.impact_assessment.get("recovery_success", True)]
        if recovery_issues:
            recommendations.append("Improve auto-recovery mechanisms")
        
        if not recommendations:
            recommendations.append("System demonstrates good resilience - continue monitoring")
        
        return recommendations


class SystemMonitor:
    """System monitoring for chaos experiments"""
    
    def __init__(self):
        self.baseline_metrics = self._get_baseline_metrics()
    
    def _get_baseline_metrics(self) -> Dict[str, Any]:
        """Get baseline system metrics"""
        return {
            "cpu_percent": psutil.cpu_percent(),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_percent": psutil.disk_usage('/').percent,
            "timestamp": datetime.now().isoformat()
        }
    
    def get_system_health(self) -> Dict[str, Any]:
        """Get current system health metrics"""
        try:
            # Check NEO services health
            services = {
                "neo-core": "http://localhost:8000/health",
                "neo-parser": "http://localhost:8001/health",
                "neo-generator": "http://localhost:8002/health",
                "neo-runner": "http://localhost:8003/health",
                "neo-ci": "http://localhost:8004/health"
            }
            
            healthy_services = 0
            service_metrics = {}
            
            for service, url in services.items():
                try:
                    response = requests.get(url, timeout=5)
                    if response.status_code == 200:
                        healthy_services += 1
                        service_metrics[service] = "healthy"
                    else:
                        service_metrics[service] = f"unhealthy_{response.status_code}"
                except:
                    service_metrics[service] = "unreachable"
            
            return {
                "healthy_services": healthy_services,
                "total_services": len(services),
                "service_metrics": service_metrics,
                "system_metrics": {
                    "cpu_percent": psutil.cpu_percent(),
                    "memory_percent": psutil.virtual_memory().percent,
                    "disk_percent": psutil.disk_usage('/').percent
                },
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Failed to get system health: {e}")
            return {"error": str(e)}
    
    def simulate_memory_pressure(self, intensity: float):
        """Simulate memory pressure"""
        # This is a simplified simulation
        # In production, you'd use tools like stress-ng
        logger.info(f"Simulating memory pressure with intensity: {intensity}")
        # Implementation would go here
    
    def simulate_cpu_pressure(self, intensity: float):
        """Simulate CPU pressure"""
        logger.info(f"Simulating CPU pressure with intensity: {intensity}")
        # Implementation would go here
    
    def simulate_network_latency(self, intensity: float):
        """Simulate network latency"""
        logger.info(f"Simulating network latency with intensity: {intensity}")
        # Implementation would go here


class RecoveryManager:
    """Service recovery management"""
    
    def __init__(self):
        self.docker_client = None
        try:
            self.docker_client = docker.from_env()
        except Exception as e:
            logger.warning(f"Docker not available: {e}")
    
    def recover_services(self, services: List[str]):
        """Recover specified services"""
        for service in services:
            try:
                logger.info(f"Recovering service: {service}")
                if self.docker_client:
                    container = self.docker_client.containers.get(f"neo-{service}-1")
                    if container.status != "running":
                        container.start()
                else:
                    subprocess.run([
                        "docker-compose", "up", "-d", service
                    ], check=True, timeout=30)
            except Exception as e:
                logger.error(f"Failed to recover {service}: {e}")


if __name__ == "__main__":
    # Example usage
    chaos_manager = ChaosManager()
    
    print("Available Chaos Experiments:")
    for exp in chaos_manager.list_experiments():
        print(f"- {exp['name']}: {exp['description']}")
    
    # Run a simple experiment
    print("\nRunning service restart experiment (dry run)...")
    result = chaos_manager.run_experiment("service_restart_neo_core", dry_run=True)
    print(f"Result: {result.success}")
    print(f"Recommendations: {result.recommendations}")
