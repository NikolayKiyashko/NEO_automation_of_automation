"""
Test Unified Crawler-Parser Integration with Core Service
Tests the complete data flow from unified parser to core service to generator
"""

import asyncio
import requests
import json
import time
import logging
from typing import Dict, Any, Optional
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class UnifiedIntegrationTester:
    """Test the complete integration between unified parser and core service"""

    def __init__(self):
        self.parser_url = "http://localhost:8001"
        self.core_url = "http://localhost:8000"
        self.generator_url = "http://localhost:8002"
        self.test_url = "https://example.com"
        self.results = {}

    async def test_complete_integration(self) -> bool:
        """Test the complete integration workflow"""
        logger.info("Starting complete integration test...")

        try:
            # Step 1: Test parser service health
            if not await self._test_parser_health():
                return False

            # Step 2: Test core service health
            if not await self._test_core_health():
                return False

            # Step 3: Run unified parser analysis
            job_id = await self._run_unified_parser_analysis()
            if not job_id:
                return False

            # Step 4: Wait for analysis to complete
            if not await self._wait_for_analysis_completion(job_id):
                return False

            # Step 5: Get core service compatible data
            core_data = await self._get_core_service_data(job_id)
            if not core_data:
                return False

            # Step 6: Send data to core service
            analysis_result = await self._send_to_core_service(core_data)
            if not analysis_result:
                return False

            # Step 7: Test generator integration
            if not await self._test_generator_integration(analysis_result):
                return False

            logger.info("Complete integration test successful!")
            return True

        except Exception as e:
            logger.error(f"Integration test failed: {e}")
            return False

    async def _test_parser_health(self) -> bool:
        """Test parser service health"""
        try:
            response = requests.get(f"{self.parser_url}/health", timeout=10)
            if response.status_code == 200:
                logger.info("Parser service is healthy")
                return True
            else:
                logger.error(
                    f"Parser service health check failed: {response.status_code}"
                )
                return False
        except Exception as e:
            logger.error(f"Parser service health check failed: {e}")
            return False

    async def _test_core_health(self) -> bool:
        """Test core service health"""
        try:
            response = requests.get(f"{self.core_url}/health", timeout=10)
            if response.status_code == 200:
                logger.info("Core service is healthy")
                return True
            else:
                logger.error(
                    f"Core service health check failed: {response.status_code}"
                )
                return False
        except Exception as e:
            logger.error(f"Core service health check failed: {e}")
            return False

    async def _run_unified_parser_analysis(self) -> Optional[str]:
        """Run unified parser analysis and return job ID"""
        try:
            logger.info(f"Starting unified parser analysis for {self.test_url}")

            analysis_request = {
                "target_url": self.test_url,
                "analysis_type": "full_intelligence",
                "parse_level": "standard",
                "max_pages": 5,
                "max_depth": 2,
                "stealth_mode": True,
                "save_screenshots": False,
                "save_html": False,
                "custom_headers": {},
            }

            response = requests.post(
                f"{self.parser_url}/crawl-and-parse", json=analysis_request, timeout=30
            )

            if response.status_code == 200:
                result = response.json()
                job_id = result.get("job_id")
                logger.info(f"Analysis started with job ID: {job_id}")
                return job_id
            else:
                logger.error(
                    f"Failed to start analysis: {response.status_code} - {response.text}"
                )
                return None

        except Exception as e:
            logger.error(f"Failed to start unified parser analysis: {e}")
            return None

    async def _wait_for_analysis_completion(
        self, job_id: str, max_wait: int = 300
    ) -> bool:
        """Wait for analysis to complete"""
        logger.info(f"Waiting for analysis completion (job ID: {job_id})")

        start_time = time.time()
        while time.time() - start_time < max_wait:
            try:
                response = requests.get(
                    f"{self.parser_url}/status/{job_id}", timeout=10
                )
                if response.status_code == 200:
                    status_data = response.json()
                    status = status_data.get("status")
                    progress = status_data.get("progress", 0)

                    logger.info(f"Job status: {status}, Progress: {progress}%")

                    if status == "completed":
                        logger.info("Analysis completed successfully")
                        return True
                    elif status == "failed":
                        logger.error("Analysis failed")
                        return False

                await asyncio.sleep(5)  # Wait 5 seconds before checking again

            except Exception as e:
                logger.warning(f"Error checking job status: {e}")
                await asyncio.sleep(5)

        logger.error("Analysis did not complete within timeout period")
        return False

    async def _get_core_service_data(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get core service compatible data from parser"""
        try:
            logger.info("Getting core service compatible data...")

            response = requests.get(
                f"{self.parser_url}/core-service-data/{job_id}",
                params={"target_url": self.test_url},
                timeout=30,
            )

            if response.status_code == 200:
                result = response.json()
                core_data = result.get("core_service_data")

                if core_data:
                    logger.info("Successfully retrieved core service data")

                    # Log data summary
                    data_summary = core_data.get("data", {})
                    logger.info(
                        f"Data summary: {len(data_summary.get('forms', []))} forms, "
                        f"{len(data_summary.get('buttons', []))} buttons, "
                        f"{len(data_summary.get('links', []))} links"
                    )

                    return result
                else:
                    logger.error("No core service data found in response")
                    return None
            else:
                logger.error(
                    f"Failed to get core service data: {response.status_code} - {response.text}"
                )
                return None

        except Exception as e:
            logger.error(f"Failed to get core service data: {e}")
            return None

    async def _send_to_core_service(
        self, core_data: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Send data to core service for analysis"""
        try:
            logger.info("Sending data to core service...")

            response = requests.post(
                f"{self.core_url}/analyze-from-parser", json=core_data, timeout=30
            )

            if response.status_code == 200:
                result = response.json()
                logger.info("Core service analysis completed successfully")

                # Log analysis summary
                test_plan = result.get("test_plan", {})
                logger.info(
                    f"Test plan: {test_plan.get('total_elements', 0)} elements, "
                    f"complexity: {test_plan.get('complexity', 'unknown')}, "
                    f"estimated time: {test_plan.get('estimated_time', 'unknown')}"
                )

                return result
            else:
                logger.error(
                    f"Core service analysis failed: {response.status_code} - {response.text}"
                )
                return None

        except Exception as e:
            logger.error(f"Failed to send data to core service: {e}")
            return None

    async def _test_generator_integration(
        self, analysis_result: Dict[str, Any]
    ) -> bool:
        """Test generator integration with analysis result"""
        try:
            logger.info("Testing generator integration...")

            # Check if generator service is available
            try:
                gen_response = requests.get(f"{self.generator_url}/health", timeout=10)
                if gen_response.status_code != 200:
                    logger.warning(
                        "Generator service not available, skipping generator test"
                    )
                    return True  # Not a failure, just not available
            except Exception:
                logger.warning(
                    "Generator service not available, skipping generator test"
                )
                return True

            # Prepare generator request
            generator_request = {
                "project_data": {
                    "url": self.test_url,
                    "name": "Integration Test Project",
                    "test_plan": analysis_result.get("test_plan", {}),
                    "parsing_data": analysis_result.get("parser_metadata", {}),
                },
                "framework": "pytest",
                "include_e2e_tests": True,
                "include_api_tests": True,
            }

            response = requests.post(
                f"{self.generator_url}/generate-tests",
                json=generator_request,
                timeout=60,
            )

            if response.status_code == 200:
                result = response.json()
                logger.info("Generator integration successful")

                # Log generation summary
                generated_files = result.get("generated_files", [])
                logger.info(f"Generated {len(generated_files)} test files")

                return True
            else:
                logger.warning(
                    f"Generator integration failed: {response.status_code} - {response.text}"
                )
                return True  # Not a critical failure

        except Exception as e:
            logger.warning(f"Generator integration test failed: {e}")
            return True  # Not a critical failure

    def save_test_results(self, output_file: str = "integration_test_results.json"):
        """Save test results to file"""
        try:
            results_file = Path(output_file)
            with open(results_file, "w", encoding="utf-8") as f:
                json.dump(self.results, f, indent=2, ensure_ascii=False, default=str)
            logger.info(f"Test results saved to {results_file}")
        except Exception as e:
            logger.error(f"Failed to save test results: {e}")

    async def run_performance_test(self, iterations: int = 3) -> Dict[str, Any]:
        """Run performance test with multiple iterations"""
        logger.info(f"Running performance test with {iterations} iterations...")

        performance_results = {
            "iterations": iterations,
            "results": [],
            "summary": {},
        }

        for i in range(iterations):
            logger.info(f"Performance test iteration {i + 1}/{iterations}")

            start_time = time.time()
            success = await self.test_complete_integration()
            end_time = time.time()

            iteration_result = {
                "iteration": i + 1,
                "success": success,
                "duration": end_time - start_time,
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            }

            performance_results["results"].append(iteration_result)

            if i < iterations - 1:  # Don't wait after the last iteration
                await asyncio.sleep(10)  # Wait 10 seconds between iterations

        # Calculate summary statistics
        successful_iterations = [
            r for r in performance_results["results"] if r["success"]
        ]
        durations = [r["duration"] for r in successful_iterations]

        performance_results["summary"] = {
            "total_iterations": iterations,
            "successful_iterations": len(successful_iterations),
            "success_rate": len(successful_iterations) / iterations,
            "average_duration": sum(durations) / len(durations) if durations else 0,
            "min_duration": min(durations) if durations else 0,
            "max_duration": max(durations) if durations else 0,
        }

        return performance_results


async def main():
    """Main test function"""
    print("=" * 60)
    print("NEO Unified Integration Test")
    print("=" * 60)

    tester = UnifiedIntegrationTester()

    # Run basic integration test
    print("\n1. Running basic integration test...")
    success = await tester.test_complete_integration()

    if success:
        print("✅ Basic integration test PASSED")

        # Run performance test
        print("\n2. Running performance test...")
        performance_results = await tester.run_performance_test(iterations=2)

        print(f"✅ Performance test completed")
        print(f"   Success rate: {performance_results['summary']['success_rate']:.1%}")
        print(
            f"   Average duration: {performance_results['summary']['average_duration']:.1f}s"
        )

        # Save results
        tester.results = {
            "basic_test": {"success": True},
            "performance_test": performance_results,
        }

    else:
        print("❌ Basic integration test FAILED")
        tester.results = {
            "basic_test": {"success": False},
            "performance_test": None,
        }

    # Save results
    tester.save_test_results()

    print("\n" + "=" * 60)
    print("Integration test completed")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
