"""
Test Enhanced Generator Integration
Tests the new enhanced generator functionality with core service data
"""

import asyncio
import requests
import json
import logging
from typing import Dict, Any, Optional
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

CORE_SERVICE_URL = "http://localhost:8000"
GENERATOR_SERVICE_URL = "http://localhost:8002"


async def test_enhanced_generator_integration():
    """
    Tests the complete integration between enhanced core service and generator
    """
    logger.info("Starting Enhanced Generator Integration Test")

    try:
        # Step 1: Test core service comprehensive analysis
        logger.info("[STEP 1] Testing core service comprehensive analysis...")
        core_data = await _get_comprehensive_analysis_from_core()
        if not core_data:
            logger.error("Failed to get data from core service")
            return False

        # Step 2: Test generator service health
        logger.info("[STEP 2] Testing generator service health...")
        if not await _test_generator_health():
            return False

        # Step 3: Generate project from enhanced core data
        logger.info("[STEP 3] Generating project from enhanced core data...")
        generation_result = await _generate_project_from_core_data(core_data)
        if not generation_result:
            return False

        # Step 4: Verify project structure
        logger.info("[STEP 4] Verifying generated project structure...")
        if not await _verify_project_structure(generation_result):
            return False

        # Step 5: Test project execution capability
        logger.info("[STEP 5] Testing project execution capability...")
        execution_result = await _test_project_execution(
            generation_result["project_name"]
        )
        if not execution_result:
            return False

        logger.info("✅ Enhanced Generator Integration Test PASSED")
        return True

    except Exception as e:
        logger.error(f"❌ Enhanced Generator Integration Test FAILED: {e}")
        return False


async def _get_comprehensive_analysis_from_core() -> Optional[Dict[str, Any]]:
    """Get comprehensive analysis from core service"""
    try:
        # Create dummy parser data for testing
        parser_data = _create_dummy_parser_data()

        user_documentation = {
            "requirements": [
                "User must be able to login successfully",
                "User must be able to navigate to About page",
                "All forms must have client-side validation",
            ],
            "custom_scenarios": [
                {
                    "name": "Verify homepage navigation",
                    "description": "User navigates to homepage and verifies key elements",
                    "steps": [
                        {
                            "step": 1,
                            "action": "Navigate to homepage",
                            "validation": "Homepage loads",
                        },
                        {
                            "step": 2,
                            "action": "Verify navigation menu",
                            "validation": "Menu is visible",
                        },
                    ],
                    "priority": "high",
                }
            ],
        }

        test_data = {
            "credentials": {
                "valid_user": {"username": "testuser", "password": "password123"},
                "invalid_user": {"username": "wronguser", "password": "wrongpassword"},
            },
            "form_inputs": {
                "search_query": "test search",
                "contact_message": "This is a test message",
            },
        }

        # Send to comprehensive analysis endpoint
        response = requests.post(
            f"{CORE_SERVICE_URL}/comprehensive-analysis",
            json={
                "parser_data": {"core_service_data": parser_data},
                "user_documentation": user_documentation,
                "test_data": test_data,
            },
            timeout=120,
        )

        if response.status_code == 200:
            result = response.json()
            logger.info("✅ Core service comprehensive analysis successful")
            return result.get("generator_ready_data")
        else:
            logger.error(
                f"❌ Core service analysis failed: {response.status_code} - {response.text}"
            )
            return None

    except Exception as e:
        logger.error(f"❌ Failed to get comprehensive analysis from core: {e}")
        return None


async def _test_generator_health() -> bool:
    """Test generator service health"""
    try:
        response = requests.get(f"{GENERATOR_SERVICE_URL}/health", timeout=10)
        if response.status_code == 200:
            logger.info("✅ Generator service is healthy")
            return True
        else:
            logger.error(
                f"❌ Generator service health check failed: {response.status_code}"
            )
            return False
    except Exception as e:
        logger.error(f"❌ Generator service health check failed: {e}")
        return False


async def _generate_project_from_core_data(
    core_data: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Generate project from enhanced core service data"""
    try:
        project_name = "test_enhanced_project"

        # Prepare generator request
        generator_request = {
            "project_name": project_name,
            "generator_ready_data": core_data,
            "framework_config": {
                "framework_type": "enterprise",
                "testing_frameworks": ["pytest", "selenium"],
                "include_docker": True,
                "include_allure": True,
                "include_ci_cd": True,
            },
            "test_execution_order": ["unit", "integration", "load", "security", "e2e"],
            "parallel_execution": True,
            "browser_logging": True,
            "backend_logging": True,
            "screenshot_on_failure": True,
        }

        # Send to generator
        response = requests.post(
            f"{GENERATOR_SERVICE_URL}/generate-from-enhanced-core",
            json=generator_request,
            timeout=300,
        )

        if response.status_code == 200:
            result = response.json()
            logger.info("✅ Project generation from enhanced core data successful")

            # Log project metadata
            metadata = result.get("project_metadata", {})
            logger.info(f"   - Pages: {metadata.get('total_pages', 0)}")
            logger.info(f"   - Locators: {metadata.get('total_locators', 0)}")
            logger.info(f"   - Scenarios: {metadata.get('total_scenarios', 0)}")
            logger.info(f"   - Test Types: {metadata.get('test_types', [])}")
            logger.info(f"   - Generated Files: {metadata.get('generated_files', 0)}")

            return result
        else:
            logger.error(
                f"❌ Project generation failed: {response.status_code} - {response.text}"
            )
            return None

    except Exception as e:
        logger.error(f"❌ Failed to generate project from core data: {e}")
        return None


async def _verify_project_structure(generation_result: Dict[str, Any]) -> bool:
    """Verify the generated project structure"""
    try:
        project_path = Path(generation_result.get("project_path", ""))

        if not project_path.exists():
            logger.error(f"❌ Project path does not exist: {project_path}")
            return False

        # Check essential directories
        essential_dirs = [
            "tests/unit",
            "tests/integration",
            "tests/load",
            "tests/security",
            "tests/e2e",
            "pages",
            "locators",
            "utils",
            "config",
            "reports/allure",
            "reports/screenshots",
            "reports/logs",
            "scripts",
            "docker",
        ]

        missing_dirs = []
        for dir_path in essential_dirs:
            full_path = project_path / dir_path
            if not full_path.exists():
                missing_dirs.append(dir_path)

        if missing_dirs:
            logger.error(f"❌ Missing essential directories: {missing_dirs}")
            return False

        # Check essential files
        essential_files = [
            "README.md",
            "requirements.txt",
            ".env",
            "pytest.ini",
            "docker-compose.yml",
            "Dockerfile",
            "scripts/run_tests.sh",
            "scripts/run_tests.py",
        ]

        missing_files = []
        for file_path in essential_files:
            full_path = project_path / file_path
            if not full_path.exists():
                missing_files.append(file_path)

        if missing_files:
            logger.error(f"❌ Missing essential files: {missing_files}")
            return False

        logger.info("✅ Project structure verification successful")
        return True

    except Exception as e:
        logger.error(f"❌ Failed to verify project structure: {e}")
        return False


async def _test_project_execution(project_name: str) -> bool:
    """Test project execution capability"""
    try:
        # Test execution endpoint
        response = requests.post(
            f"{GENERATOR_SERVICE_URL}/execute-tests/{project_name}",
            json={"test_types": ["unit", "e2e"]},  # Test with subset
            timeout=60,
        )

        if response.status_code == 200:
            result = response.json()
            logger.info("✅ Project execution test successful")
            logger.info(f"   - Execution ID: {result.get('execution_id', 'N/A')}")
            logger.info(f"   - Test Types: {result.get('test_types', [])}")
            return True
        else:
            logger.error(
                f"❌ Project execution test failed: {response.status_code} - {response.text}"
            )
            return False

    except Exception as e:
        logger.error(f"❌ Failed to test project execution: {e}")
        return False


def _create_dummy_parser_data() -> Dict[str, Any]:
    """Create dummy parser data for testing"""
    return {
        "url": "https://example.com",
        "data": {
            "forms": [
                {
                    "id": "login-form",
                    "selector": "#login-form",
                    "xpath": "//form[@id='login-form']",
                    "attributes": {
                        "id": "login-form",
                        "action": "/login",
                        "method": "POST",
                    },
                    "text_content": "Login Form",
                    "url": "https://example.com/login",
                    "page_title": "Login - Example",
                    "validation_rules": ["required", "email"],
                    "interactable": True,
                    "visibility": True,
                }
            ],
            "buttons": [
                {
                    "id": "login-btn",
                    "selector": "#login-btn",
                    "xpath": "//button[@id='login-btn']",
                    "attributes": {"id": "login-btn", "type": "submit"},
                    "text_content": "Login",
                    "url": "https://example.com/login",
                    "page_title": "Login - Example",
                    "interactable": True,
                    "visibility": True,
                },
                {
                    "id": "search-btn",
                    "selector": "#search-btn",
                    "xpath": "//button[@id='search-btn']",
                    "attributes": {"id": "search-btn", "type": "submit"},
                    "text_content": "Search",
                    "url": "https://example.com",
                    "page_title": "Home - Example",
                    "interactable": True,
                    "visibility": True,
                },
            ],
            "links": [
                {
                    "id": "home-link",
                    "selector": "#home-link",
                    "xpath": "//a[@id='home-link']",
                    "attributes": {"id": "home-link", "href": "/"},
                    "text_content": "Home",
                    "url": "https://example.com",
                    "page_title": "Home - Example",
                    "interactable": True,
                    "visibility": True,
                }
            ],
            "inputs": [
                {
                    "id": "username",
                    "selector": "#username",
                    "xpath": "//input[@id='username']",
                    "attributes": {
                        "id": "username",
                        "type": "text",
                        "name": "username",
                    },
                    "text_content": "",
                    "url": "https://example.com/login",
                    "page_title": "Login - Example",
                    "input_type": "text",
                    "validation_rules": ["required"],
                    "interactable": True,
                    "visibility": True,
                }
            ],
            "navigation": [],
            "content_areas": [],
            "api_endpoints": [
                {
                    "id": "login-api",
                    "url": "/api/login",
                    "method": "POST",
                    "parameters": {"username": "string", "password": "string"},
                    "headers": {"Content-Type": "application/json"},
                    "response_format": "json",
                    "authentication_required": False,
                }
            ],
        },
        "intelligence": {
            "site_structure": {
                "technology_analysis": {
                    "framework": "React",
                    "cms": "None",
                    "javascript_libs": ["jQuery"],
                    "css_frameworks": ["Bootstrap"],
                    "analytics": ["Google Analytics"],
                }
            },
            "security_assessment": {
                "security_level": "medium",
                "authentication_forms": ["login-form"],
                "csrf_protection": True,
                "security_headers": {"X-Frame-Options": "DENY"},
                "vulnerabilities": [],
            },
            "performance_analysis": {
                "load_time": 1.5,
                "page_size": 1024,
                "resource_count": 15,
            },
            "business_logic_insights": {
                "key_features": ["User authentication", "Search functionality"],
                "user_flows": ["Login flow", "Search flow"],
            },
        },
        "recommendations": {
            "optimization": ["Optimize image sizes", "Minify CSS/JS"],
            "security": ["Implement strong password policies", "Add rate limiting"],
            "business": ["Improve user onboarding", "Add user feedback system"],
        },
        "metadata": {
            "total_pages_analyzed": 2,
            "success_rate": 0.95,
            "confidence_score": 0.85,
            "execution_time": 12.5,
        },
    }


async def main():
    """Main test function"""
    print("=" * 70)
    print("NEO Enhanced Generator Integration Test")
    print("=" * 70)

    success = await test_enhanced_generator_integration()

    if success:
        print("\n🎉 All tests PASSED!")
        print("✅ Enhanced generator integration is working correctly")
        print("✅ Core service data is properly processed")
        print("✅ Project generation in white_rabbit is successful")
        print("✅ Generated project structure is complete")
        print("✅ Project execution capability is verified")
    else:
        print("\n💥 Tests FAILED!")
        print("❌ Enhanced generator integration has issues")
        print("❌ Please check the logs above for details")

    print("\n" + "=" * 70)
    print("Enhanced Generator Integration Test completed")
    print("=" * 70)

    return success


if __name__ == "__main__":
    asyncio.run(main())
