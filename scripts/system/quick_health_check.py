#!/usr/bin/env python3
"""
NEO Framework - Quick Health Check
Fast health check for all NEO Framework services
"""

import requests
import time
import json
from typing import Dict, List, Tuple
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint

# Service URLs - New Architecture
SERVICES = {
    "neo-core": "http://localhost:8000",  # Local
    "neo-parser": "http://localhost:8001",  # Docker
    "neo-generator": "http://localhost:8002",  # Local
    "allure": "http://localhost:5050",  # Docker
    "selenium-hub": "http://localhost:4444",  # Docker
}


class HealthChecker:
    """Health checker for NEO Framework services"""

    def __init__(self):
        self.console = Console()
        self.results = {}

    def check_service(
        self, service_name: str, service_url: str
    ) -> Tuple[bool, str, float]:
        """Check individual service health"""
        try:
            start_time = time.time()

            # Special handling for different services
            if service_name == "allure":
                response = requests.get(f"{service_url}/", timeout=5)
            elif service_name == "selenium-hub":
                response = requests.get(f"{service_url}/wd/hub/status", timeout=5)
            else:
                response = requests.get(f"{service_url}/health", timeout=5)

            response_time = (time.time() - start_time) * 1000

            if response.status_code == 200:
                return True, "Healthy", response_time
            else:
                return (
                    False,
                    f"Unhealthy (Status: {response.status_code})",
                    response_time,
                )

        except requests.exceptions.ConnectionError:
            return False, "Connection Error", 0.0
        except requests.exceptions.Timeout:
            return False, "Timeout", 0.0
        except Exception as e:
            return False, f"Error: {str(e)}", 0.0

    def check_all_services(self) -> Dict[str, Dict[str, any]]:
        """Check all services health"""
        self.console.print("[CHECK] Checking NEO Framework services health...")

        results = {}

        for service_name, service_url in SERVICES.items():
            is_healthy, status, response_time = self.check_service(
                service_name, service_url
            )

            results[service_name] = {
                "healthy": is_healthy,
                "status": status,
                "response_time": response_time,
                "url": service_url,
            }

            # Print individual result
            status_icon = "[OK]" if is_healthy else "[FAIL]"
            self.console.print(
                f"{status_icon} {service_name}: {status} ({response_time:.1f}ms)"
            )

        return results

    def display_summary(self, results: Dict[str, Dict[str, any]]):
        """Display health check summary"""
        healthy_count = sum(1 for r in results.values() if r["healthy"])
        total_count = len(results)

        # Create summary table
        table = Table(title="NEO Framework Health Summary")
        table.add_column("Service", style="cyan")
        table.add_column("Status", style="white")
        table.add_column("Response Time", style="green")
        table.add_column("URL", style="blue")

        for service_name, result in results.items():
            status_icon = "[OK]" if result["healthy"] else "[FAIL]"
            status_text = f"{status_icon} {result['status']}"
            response_time = (
                f"{result['response_time']:.1f}ms"
                if result["response_time"] > 0
                else "N/A"
            )

            table.add_row(service_name, status_text, response_time, result["url"])

        self.console.print(table)

        # Overall status
        if healthy_count == total_count:
            self.console.print(f"\n[SUCCESS] All {total_count} services are healthy!")
            return True
        else:
            self.console.print(
                f"\n[WARN]  {healthy_count}/{total_count} services are healthy"
            )

            # Show unhealthy services
            unhealthy_services = [
                name for name, result in results.items() if not result["healthy"]
            ]
            if unhealthy_services:
                self.console.print(
                    f"[FAIL] Unhealthy services: {', '.join(unhealthy_services)}"
                )

            return False

    def check_dependencies(self):
        """Check external dependencies"""
        self.console.print("\n[CHECK] Checking external dependencies...")

        dependencies = {
            "Docker": self._check_docker(),
            "Docker Compose": self._check_docker_compose(),
            "Python": self._check_python(),
            "Node.js": self._check_nodejs(),
        }

        for dep_name, is_available in dependencies.items():
            status_icon = "[OK]" if is_available else "[FAIL]"
            self.console.print(
                f"{status_icon} {dep_name}: {'Available' if is_available else 'Not Available'}"
            )

        return all(dependencies.values())

    def _check_docker(self) -> bool:
        """Check if Docker is available"""
        try:
            import subprocess

            result = subprocess.run(
                ["docker", "--version"], capture_output=True, text=True
            )
            return result.returncode == 0
        except:
            return False

    def _check_docker_compose(self) -> bool:
        """Check if Docker Compose is available"""
        try:
            import subprocess

            result = subprocess.run(
                ["docker-compose", "--version"], capture_output=True, text=True
            )
            return result.returncode == 0
        except:
            return False

    def _check_python(self) -> bool:
        """Check if Python is available"""
        try:
            import sys

            return sys.version_info >= (3, 11)
        except:
            return False

    def _check_nodejs(self) -> bool:
        """Check if Node.js is available"""
        try:
            import subprocess

            result = subprocess.run(
                ["node", "--version"], capture_output=True, text=True
            )
            return result.returncode == 0
        except:
            return False

    def get_service_info(self, service_name: str) -> Dict[str, any]:
        """Get detailed service information"""
        if service_name not in SERVICES:
            return {"error": "Service not found"}

        service_url = SERVICES[service_name]

        try:
            # Try to get service info
            response = requests.get(f"{service_url}/", timeout=5)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Status {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}

    def run_comprehensive_check(self):
        """Run comprehensive health check"""
        self.console.print(
            Panel("NEO Framework - Comprehensive Health Check", style="blue bold")
        )

        # Check dependencies
        deps_ok = self.check_dependencies()

        # Check services
        results = self.check_all_services()

        # Display summary
        services_ok = self.display_summary(results)

        # Overall status
        if deps_ok and services_ok:
            self.console.print("\n[SUCCESS] NEO Framework is ready to use!")
            return True
        else:
            self.console.print(
                "\n[FAIL] NEO Framework has issues that need to be resolved"
            )

            if not deps_ok:
                self.console.print("💡 Please install missing dependencies")

            if not services_ok:
                self.console.print(
                    "💡 Please check Docker Compose: docker-compose up -d"
                )

            return False


def main():
    """Main entry point"""
    checker = HealthChecker()

    try:
        success = checker.run_comprehensive_check()
        exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n🛑 Health check interrupted by user")
        exit(1)
    except Exception as e:
        print(f"\n[FAIL] Health check failed: {str(e)}")
        exit(1)


if __name__ == "__main__":
    main()
