"""
Test Enhanced Core Service Analysis
Tests the new comprehensive analysis functionality of the core service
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


class EnhancedCoreAnalysisTester:
    """Test the enhanced core service analysis functionality"""

    def __init__(self):
        self.parser_url = "http://localhost:8001"
        self.core_url = "http://localhost:8000"
        self.test_url = "https://example.com"
        self.results = {}

    async def test_enhanced_analysis_workflow(self) -> bool:
        """Test the complete enhanced analysis workflow"""
        logger.info("Starting enhanced analysis workflow test...")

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

            # Step 6: Test basic analysis endpoint
            basic_analysis = await self._test_basic_analysis(core_data)
            if not basic_analysis:
                return False

            # Step 7: Test comprehensive analysis endpoint
            comprehensive_analysis = await self._test_comprehensive_analysis(core_data)
            if not comprehensive_analysis:
                return False

            # Step 8: Validate analysis results
            if not await self._validate_analysis_results(comprehensive_analysis):
                return False

            logger.info("Enhanced analysis workflow test completed successfully!")
            return True

        except Exception as e:
            logger.error(f"Enhanced analysis workflow test failed: {e}")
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

    async def _test_basic_analysis(
        self, core_data: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Test basic analysis endpoint"""
        try:
            logger.info("Testing basic analysis endpoint...")

            response = requests.post(
                f"{self.core_url}/analyze-from-parser", json=core_data, timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                logger.info("Basic analysis completed successfully")

                # Log analysis summary
                test_plan = result.get("test_plan", {})
                logger.info(
                    f"Basic analysis: {test_plan.get('total_elements', 0)} elements, "
                    f"complexity: {test_plan.get('complexity', 'unknown')}"
                )

                return result
            else:
                logger.error(
                    f"Basic analysis failed: {response.status_code} - {response.text}"
                )
                return None

        except Exception as e:
            logger.error(f"Failed to test basic analysis: {e}")
            return None

    async def _test_comprehensive_analysis(
        self, core_data: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Test comprehensive analysis endpoint"""
        try:
            logger.info("Testing comprehensive analysis endpoint...")

            # Prepare user documentation and test data
            user_documentation = {
                "requirements": [
                    "User must be able to login",
                    "User must be able to register",
                    "Navigation must be accessible",
                ],
                "test_scenarios": [
                    {
                        "name": "Custom Login Test",
                        "description": "Custom login scenario from documentation",
                        "type": "e2e",
                        "steps": [
                            {
                                "step": 1,
                                "action": "Navigate to login",
                                "validation": "Login page loads",
                            },
                            {
                                "step": 2,
                                "action": "Enter credentials",
                                "validation": "Form accepts input",
                            },
                        ],
                        "priority": "high",
                    }
                ],
            }

            test_data = {
                "credentials": {
                    "username": "test_user",
                    "password": "test_password",
                    "email": "test@example.com",
                },
                "scenario_data": {
                    "test_user_role": "standard_user",
                    "test_environment": "staging",
                },
            }

            request_payload = {
                "parser_data": core_data,
                "user_documentation": user_documentation,
                "test_data": test_data,
            }

            response = requests.post(
                f"{self.core_url}/comprehensive-analysis",
                json=request_payload,
                timeout=120,
            )

            if response.status_code == 200:
                result = response.json()
                logger.info("Comprehensive analysis completed successfully")

                # Log comprehensive analysis summary
                analysis_result = result.get("analysis_result", {})
                analysis_metadata = analysis_result.get("analysis_metadata", {})
                logger.info(
                    f"Comprehensive analysis: "
                    f"{analysis_metadata.get('total_pages', 0)} pages, "
                    f"{analysis_metadata.get('total_elements', 0)} elements, "
                    f"{analysis_metadata.get('total_locators', 0)} locators, "
                    f"{analysis_metadata.get('total_scenarios', 0)} scenarios"
                )

                return result
            else:
                logger.error(
                    f"Comprehensive analysis failed: {response.status_code} - {response.text}"
                )
                return None

        except Exception as e:
            logger.error(f"Failed to test comprehensive analysis: {e}")
            return None

    async def _validate_analysis_results(self, analysis_result: Dict[str, Any]) -> bool:
        """Validate the comprehensive analysis results"""
        try:
            logger.info("Validating comprehensive analysis results...")

            analysis_data = analysis_result.get("analysis_result", {})
            generator_data = analysis_result.get("generator_ready_data", {})

            # Validate site structure
            site_structure = generator_data.get("site_structure", {})
            if not site_structure:
                logger.error("Site structure not found in results")
                return False

            # Validate unique locators
            unique_locators = generator_data.get("unique_locators", [])
            if not unique_locators:
                logger.error("Unique locators not found in results")
                return False

            # Validate test scenarios
            test_scenarios = generator_data.get("test_scenarios", [])
            if not test_scenarios:
                logger.error("Test scenarios not found in results")
                return False

            # Validate scenario types
            scenario_types = set(scenario.get("type") for scenario in test_scenarios)
            expected_types = {"e2e", "unit", "integration", "load", "security"}
            if not expected_types.issubset(scenario_types):
                logger.warning(
                    f"Missing scenario types. Found: {scenario_types}, Expected: {expected_types}"
                )

            # Validate locator uniqueness
            locator_names = [locator.get("name") for locator in unique_locators]
            if len(locator_names) != len(set(locator_names)):
                logger.error("Duplicate locator names found")
                return False

            # Log validation summary
            logger.info(f"Validation successful:")
            logger.info(
                f"  - Site structure: {len(site_structure.get('pages', []))} pages"
            )
            logger.info(f"  - Unique locators: {len(unique_locators)}")
            logger.info(f"  - Test scenarios: {len(test_scenarios)}")
            logger.info(f"  - Scenario types: {list(scenario_types)}")

            return True

        except Exception as e:
            logger.error(f"Failed to validate analysis results: {e}")
            return False

    def save_test_results(
        self, output_file: str = "enhanced_analysis_test_results.json"
    ):
        """Save test results to file"""
        try:
            results_file = Path(output_file)
            with open(results_file, "w", encoding="utf-8") as f:
                json.dump(self.results, f, indent=2, ensure_ascii=False, default=str)
            logger.info(f"Test results saved to {results_file}")
        except Exception as e:
            logger.error(f"Failed to save test results: {e}")


async def main():
    """Main test function"""
    print("=" * 70)
    print("NEO Enhanced Core Analysis Test")
    print("=" * 70)

    tester = EnhancedCoreAnalysisTester()

    # Run enhanced analysis test
    print("\n1. Running enhanced analysis workflow test...")
    success = await tester.test_enhanced_analysis_workflow()

    if success:
        print("✅ Enhanced analysis workflow test PASSED")
        tester.results = {"enhanced_analysis_test": {"success": True}}
    else:
        print("❌ Enhanced analysis workflow test FAILED")
        tester.results = {"enhanced_analysis_test": {"success": False}}

    # Save results
    tester.save_test_results()

    print("\n" + "=" * 70)
    print("Enhanced analysis test completed")
    print("=" * 70)


if __name__ == "__main__":
    asyncio.run(main())
