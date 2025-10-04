"""
Test Enhanced Generator Complete Integration
Tests the complete enhanced generator functionality with all new components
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


async def test_complete_enhanced_generator_integration():
    """
    Tests the complete enhanced generator integration with all new components
    """
    logger.info("Starting Complete Enhanced Generator Integration Test")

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

        # Step 3: Generate project with enhanced components
        logger.info("[STEP 3] Generating project with enhanced components...")
        generation_result = await _generate_project_with_enhanced_components(core_data)
        if not generation_result:
            return False

        # Step 4: Verify enhanced project structure
        logger.info("[STEP 4] Verifying enhanced project structure...")
        if not await _verify_enhanced_project_structure(generation_result):
            return False

        # Step 5: Test enhanced components
        logger.info("[STEP 5] Testing enhanced components...")
        if not await _test_enhanced_components(generation_result):
            return False

        # Step 6: Test Docker integration
        logger.info("[STEP 6] Testing Docker integration...")
        if not await _test_docker_integration(generation_result):
            return False

        logger.info("✅ Complete Enhanced Generator Integration Test PASSED")
        return True

    except Exception as e:
        logger.error(f"❌ Complete Enhanced Generator Integration Test FAILED: {e}")
        return False


async def _get_comprehensive_analysis_from_core() -> Optional[Dict[str, Any]]:
    """Get comprehensive analysis from core service"""
    try:
        # Create comprehensive parser data for testing
        parser_data = _create_comprehensive_parser_data()

        user_documentation = {
            "requirements": [
                "User must be able to login successfully",
                "User must be able to navigate to About page",
                "All forms must have client-side validation",
                "Page load times must be under 3 seconds",
                "All API endpoints must return proper error codes",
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
                        {
                            "step": 3,
                            "action": "Click on About link",
                            "validation": "About page loads",
                        },
                    ],
                    "priority": "high",
                },
                {
                    "name": "Verify user authentication",
                    "description": "User can login and logout successfully",
                    "steps": [
                        {
                            "step": 1,
                            "action": "Navigate to login page",
                            "validation": "Login form is visible",
                        },
                        {
                            "step": 2,
                            "action": "Enter valid credentials",
                            "validation": "Credentials are accepted",
                        },
                        {
                            "step": 3,
                            "action": "Click login button",
                            "validation": "User is logged in",
                        },
                    ],
                    "priority": "critical",
                },
            ],
        }

        test_data = {
            "credentials": {
                "valid_user": {"username": "testuser", "password": "password123"},
                "invalid_user": {"username": "wronguser", "password": "wrongpassword"},
                "admin_user": {"username": "admin", "password": "admin123"},
            },
            "form_inputs": {
                "search_query": "test search",
                "contact_message": "This is a test message",
                "newsletter_email": "test@example.com",
            },
            "performance_thresholds": {
                "page_load_time": 3.0,
                "api_response_time": 1.0,
                "image_load_time": 2.0,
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


async def _generate_project_with_enhanced_components(
    core_data: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Generate project with enhanced components"""
    try:
        project_name = "test_enhanced_complete_project"

        # Prepare generator request with enhanced features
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
            logger.info("✅ Project generation with enhanced components successful")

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
        logger.error(f"❌ Failed to generate project with enhanced components: {e}")
        return None


async def _verify_enhanced_project_structure(
    generation_result: Dict[str, Any],
) -> bool:
    """Verify the enhanced project structure"""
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
            "utils",  # ← New enhanced components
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

        # Check enhanced components
        enhanced_components = [
            "utils/test_orchestrator.py",
            "utils/browser_logger.py",
            "utils/screenshot_manager.py",
            "utils/allure_integration.py",
            "utils/base_page_with_logging.py",
        ]

        missing_components = []
        for component in enhanced_components:
            full_path = project_path / component
            if not full_path.exists():
                missing_components.append(component)

        if missing_components:
            logger.error(f"❌ Missing enhanced components: {missing_components}")
            return False

        logger.info("✅ Enhanced project structure verification successful")
        return True

    except Exception as e:
        logger.error(f"❌ Failed to verify enhanced project structure: {e}")
        return False


async def _test_enhanced_components(generation_result: Dict[str, Any]) -> bool:
    """Test enhanced components functionality"""
    try:
        project_path = Path(generation_result.get("project_path", ""))

        # Test 1: Verify orchestrator file content
        orchestrator_file = project_path / "utils" / "test_orchestrator.py"
        if orchestrator_file.exists():
            with open(orchestrator_file, "r", encoding="utf-8") as f:
                orchestrator_content = f.read()

            # Check for key orchestrator functionality
            orchestrator_checks = [
                "class TestOrchestrator",
                "async def run_all_tests",
                "test_sequence",
                "parallel_execution",
                "allure",
            ]

            for check in orchestrator_checks:
                if check not in orchestrator_content:
                    logger.error(f"❌ Missing orchestrator functionality: {check}")
                    return False

            logger.info("✅ Test orchestrator component verified")

        # Test 2: Verify browser logger file content
        logger_file = project_path / "utils" / "browser_logger.py"
        if logger_file.exists():
            with open(logger_file, "r", encoding="utf-8") as f:
                logger_content = f.read()

            # Check for key browser logger functionality
            logger_checks = [
                "class BrowserConsoleLogger",
                "capture_console_logs",
                "capture_network_requests",
                "Chrome DevTools Protocol",
            ]

            for check in logger_checks:
                if check not in logger_content:
                    logger.error(f"❌ Missing browser logger functionality: {check}")
                    return False

            logger.info("✅ Browser logger component verified")

        # Test 3: Verify screenshot manager file content
        screenshot_file = project_path / "utils" / "screenshot_manager.py"
        if screenshot_file.exists():
            with open(screenshot_file, "r", encoding="utf-8") as f:
                screenshot_content = f.read()

            # Check for key screenshot functionality
            screenshot_checks = [
                "class ScreenshotManager",
                "capture_screenshot",
                "capture_on_failure",
                "allure.attach",
            ]

            for check in screenshot_checks:
                if check not in screenshot_content:
                    logger.error(f"❌ Missing screenshot functionality: {check}")
                    return False

            logger.info("✅ Screenshot manager component verified")

        # Test 4: Verify Allure integration file content
        allure_file = project_path / "utils" / "allure_integration.py"
        if allure_file.exists():
            with open(allure_file, "r", encoding="utf-8") as f:
                allure_content = f.read()

            # Check for key Allure functionality
            allure_checks = [
                "class AllureIntegration",
                "start_test_execution",
                "send_results_to_allure_server",
                "allure.step",
            ]

            for check in allure_checks:
                if check not in allure_content:
                    logger.error(f"❌ Missing Allure functionality: {check}")
                    return False

            logger.info("✅ Allure integration component verified")

        # Test 5: Verify base page with logging file content
        base_page_file = project_path / "utils" / "base_page_with_logging.py"
        if base_page_file.exists():
            with open(base_page_file, "r", encoding="utf-8") as f:
                base_page_content = f.read()

            # Check for key base page functionality
            base_page_checks = [
                "class BasePageWithLogging",
                "BrowserConsoleLogger",
                "ScreenshotManager",
                "capture_screenshot",
            ]

            for check in base_page_checks:
                if check not in base_page_content:
                    logger.error(f"❌ Missing base page functionality: {check}")
                    return False

            logger.info("✅ Base page with logging component verified")

        logger.info("✅ All enhanced components verified successfully")
        return True

    except Exception as e:
        logger.error(f"❌ Failed to test enhanced components: {e}")
        return False


async def _test_docker_integration(generation_result: Dict[str, Any]) -> bool:
    """Test Docker integration"""
    try:
        project_path = Path(generation_result.get("project_path", ""))

        # Test 1: Verify Dockerfile content
        dockerfile = project_path / "Dockerfile"
        if dockerfile.exists():
            with open(dockerfile, "r", encoding="utf-8") as f:
                dockerfile_content = f.read()

            # Check for orchestrator command
            if 'CMD ["python", "utils/test_orchestrator.py"]' not in dockerfile_content:
                logger.error("❌ Dockerfile doesn't use test orchestrator")
                return False

            logger.info("✅ Dockerfile uses test orchestrator")

        # Test 2: Verify docker-compose.yml content
        docker_compose = project_path / "docker-compose.yml"
        if docker_compose.exists():
            with open(docker_compose, "r", encoding="utf-8") as f:
                compose_content = f.read()

            # Check for enhanced environment variables
            compose_checks = [
                "TEST_EXECUTION_ORDER",
                "PARALLEL_EXECUTION",
                "BROWSER_LOGGING",
                "BACKEND_LOGGING",
                "SCREENSHOT_ON_FAILURE",
            ]

            for check in compose_checks:
                if check not in compose_content:
                    logger.error(
                        f"❌ Missing Docker compose environment variable: {check}"
                    )
                    return False

            logger.info("✅ Docker compose configuration verified")

        # Test 3: Verify run_tests.py script content
        run_tests_script = project_path / "scripts" / "run_tests.py"
        if run_tests_script.exists():
            with open(run_tests_script, "r", encoding="utf-8") as f:
                script_content = f.read()

            # Check for orchestrator usage
            if "from test_orchestrator import TestOrchestrator" not in script_content:
                logger.error("❌ Run tests script doesn't use orchestrator")
                return False

            logger.info("✅ Run tests script uses orchestrator")

        logger.info("✅ Docker integration verified successfully")
        return True

    except Exception as e:
        logger.error(f"❌ Failed to test Docker integration: {e}")
        return False


def _create_comprehensive_parser_data() -> Dict[str, Any]:
    """Create comprehensive parser data for testing"""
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
                },
                {
                    "id": "contact-form",
                    "selector": "#contact-form",
                    "xpath": "//form[@id='contact-form']",
                    "attributes": {
                        "id": "contact-form",
                        "action": "/contact",
                        "method": "POST",
                    },
                    "text_content": "Contact Form",
                    "url": "https://example.com/contact",
                    "page_title": "Contact - Example",
                    "validation_rules": ["required"],
                    "interactable": True,
                    "visibility": True,
                },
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
                {
                    "id": "submit-contact",
                    "selector": "#submit-contact",
                    "xpath": "//button[@id='submit-contact']",
                    "attributes": {"id": "submit-contact", "type": "submit"},
                    "text_content": "Send Message",
                    "url": "https://example.com/contact",
                    "page_title": "Contact - Example",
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
                },
                {
                    "id": "about-link",
                    "selector": "#about-link",
                    "xpath": "//a[@id='about-link']",
                    "attributes": {"id": "about-link", "href": "/about"},
                    "text_content": "About",
                    "url": "https://example.com/about",
                    "page_title": "About - Example",
                    "interactable": True,
                    "visibility": True,
                },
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
                },
                {
                    "id": "password",
                    "selector": "#password",
                    "xpath": "//input[@id='password']",
                    "attributes": {
                        "id": "password",
                        "type": "password",
                        "name": "password",
                    },
                    "text_content": "",
                    "url": "https://example.com/login",
                    "page_title": "Login - Example",
                    "input_type": "password",
                    "validation_rules": ["required"],
                    "interactable": True,
                    "visibility": True,
                },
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
                },
                {
                    "id": "search-api",
                    "url": "/api/search",
                    "method": "GET",
                    "parameters": {"query": "string"},
                    "headers": {"Content-Type": "application/json"},
                    "response_format": "json",
                    "authentication_required": True,
                },
            ],
        },
        "intelligence": {
            "site_structure": {
                "technology_analysis": {
                    "framework": "React",
                    "cms": "None",
                    "javascript_libs": ["jQuery", "Bootstrap"],
                    "css_frameworks": ["Bootstrap", "Font Awesome"],
                    "analytics": ["Google Analytics", "Google Tag Manager"],
                }
            },
            "security_assessment": {
                "security_level": "medium",
                "authentication_forms": ["login-form"],
                "csrf_protection": True,
                "security_headers": {
                    "X-Frame-Options": "DENY",
                    "X-XSS-Protection": "1",
                },
                "vulnerabilities": [],
            },
            "performance_analysis": {
                "load_time": 1.5,
                "page_size": 1024,
                "resource_count": 15,
                "image_count": 8,
                "script_count": 5,
            },
            "business_logic_insights": {
                "key_features": [
                    "User authentication",
                    "Search functionality",
                    "Contact form",
                    "Navigation system",
                ],
                "user_flows": ["Login flow", "Search flow", "Contact flow"],
            },
        },
        "recommendations": {
            "optimization": ["Optimize image sizes", "Minify CSS/JS", "Enable caching"],
            "security": [
                "Implement strong password policies",
                "Add rate limiting",
                "Enable HTTPS only",
            ],
            "business": [
                "Improve user onboarding",
                "Add user feedback system",
                "Implement search suggestions",
            ],
        },
        "metadata": {
            "total_pages_analyzed": 3,
            "success_rate": 0.95,
            "confidence_score": 0.85,
            "execution_time": 12.5,
        },
    }


async def main():
    """Main test function"""
    print("=" * 80)
    print("NEO Complete Enhanced Generator Integration Test")
    print("=" * 80)

    success = await test_complete_enhanced_generator_integration()

    if success:
        print("\n[SUCCESS] All tests PASSED!")
        print("[OK] Enhanced generator integration is working correctly")
        print("[OK] Core service data is properly processed")
        print("[OK] Project generation with enhanced components is successful")
        print("[OK] Enhanced project structure is complete")
        print("[OK] Enhanced components are properly generated")
        print("[OK] Docker integration is configured correctly")
        print("[OK] Test orchestrator is properly integrated")
        print("[OK] Browser logging components are generated")
        print("[OK] Screenshot management components are generated")
        print("[OK] Allure integration components are generated")
    else:
        print("\n[FAILED] Tests FAILED!")
        print("[ERROR] Enhanced generator integration has issues")
        print("[ERROR] Please check the logs above for details")

    print("\n" + "=" * 80)
    print("Complete Enhanced Generator Integration Test completed")
    print("=" * 80)

    return success


if __name__ == "__main__":
    asyncio.run(main())
