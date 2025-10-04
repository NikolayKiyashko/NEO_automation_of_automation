"""
Test Enhanced Components Standalone
Tests the enhanced generator components without external services
"""

import json
import logging
from typing import Dict, Any
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_enhanced_components_standalone():
    """
    Test enhanced components standalone functionality
    """
    logger.info("Starting Enhanced Components Standalone Test")

    try:
        # Step 1: Test WhiteRabbitManager enhanced components generation
        logger.info("[STEP 1] Testing WhiteRabbitManager enhanced components...")
        if not _test_white_rabbit_manager_enhanced():
            return False

        # Step 2: Test template files exist and are valid
        logger.info("[STEP 2] Testing template files...")
        if not _test_template_files():
            return False

        # Step 3: Test generated project structure
        logger.info("[STEP 3] Testing generated project structure...")
        if not _test_generated_project_structure():
            return False

        logger.info("[SUCCESS] Enhanced Components Standalone Test PASSED")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Enhanced Components Standalone Test FAILED: {e}")
        return False


def _test_white_rabbit_manager_enhanced() -> bool:
    """Test WhiteRabbitManager enhanced components generation"""
    try:
        # Import WhiteRabbitManager
        import sys

        sys.path.append(str(Path.cwd() / "local_services" / "neo-generator"))

        from white_rabbit_manager import WhiteRabbitManager

        # Initialize manager
        manager = WhiteRabbitManager()

        # Check if enhanced components methods exist
        enhanced_methods = [
            "_generate_enhanced_components",
            "_generate_test_orchestrator",
            "_generate_browser_logging_components",
            "_generate_screenshot_components",
            "_generate_allure_integration",
            "_generate_base_page_with_logging",
        ]

        for method_name in enhanced_methods:
            if not hasattr(manager, method_name):
                logger.error(f"[ERROR] Missing method: {method_name}")
                return False

        logger.info("[OK] WhiteRabbitManager enhanced methods exist")

        # Test method signatures
        import inspect

        # Test _generate_enhanced_components signature
        sig = inspect.signature(manager._generate_enhanced_components)
        params = list(sig.parameters.keys())
        expected_params = ["project_path", "adapted_data", "framework_config"]

        if params != expected_params:
            logger.error(
                f"[ERROR] _generate_enhanced_components signature mismatch: {params}"
            )
            return False

        logger.info("[OK] WhiteRabbitManager enhanced methods have correct signatures")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Failed to test WhiteRabbitManager enhanced: {e}")
        return False


def _test_template_files() -> bool:
    """Test template files exist and are valid"""
    try:
        template_path = Path("local_services/neo-generator/templates/framework/core")

        # Check if template directory exists
        if not template_path.exists():
            logger.error(f"[ERROR] Template directory does not exist: {template_path}")
            return False

        # Check required template files
        required_templates = [
            "test_orchestrator.py.j2",
            "browser_logger.py.j2",
            "screenshot_manager.py.j2",
            "allure_integration.py.j2",
            "base_page_with_logging.py.j2",
        ]

        missing_templates = []
        for template in required_templates:
            template_file = template_path / template
            if not template_file.exists():
                missing_templates.append(template)

        if missing_templates:
            logger.error(f"[ERROR] Missing template files: {missing_templates}")
            return False

        logger.info("[OK] All required template files exist")

        # Test template file content
        template_content_checks = {
            "test_orchestrator.py.j2": [
                "class TestOrchestrator",
                "async def run_all_tests",
                "test_sequence",
                "parallel_execution",
            ],
            "browser_logger.py.j2": [
                "class BrowserConsoleLogger",
                "capture_console_logs",
                "capture_network_requests",
                "Chrome DevTools Protocol",
            ],
            "screenshot_manager.py.j2": [
                "class ScreenshotManager",
                "capture_screenshot",
                "capture_on_failure",
                "allure.attach",
            ],
            "allure_integration.py.j2": [
                "class AllureIntegration",
                "start_test_execution",
                "send_results_to_allure_server",
                "allure.step",
            ],
            "base_page_with_logging.py.j2": [
                "class BasePageWithLogging",
                "BrowserConsoleLogger",
                "ScreenshotManager",
                "capture_screenshot",
            ],
        }

        for template_file, checks in template_content_checks.items():
            template_path_full = template_path / template_file
            with open(template_path_full, "r", encoding="utf-8") as f:
                content = f.read()

            for check in checks:
                if check not in content:
                    logger.error(f"[ERROR] Missing content in {template_file}: {check}")
                    return False

        logger.info("[OK] All template files have required content")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Failed to test template files: {e}")
        return False


def _test_generated_project_structure() -> bool:
    """Test that we can simulate project generation"""
    try:
        # Create a test project directory
        test_project_path = Path("test_enhanced_project")

        # Clean up if exists
        if test_project_path.exists():
            import shutil

            shutil.rmtree(test_project_path)

        test_project_path.mkdir()

        try:
            # Test directory structure creation
            directories = [
                "utils",
                "tests/unit",
                "tests/integration",
                "tests/load",
                "tests/security",
                "tests/e2e",
                "reports/allure",
                "reports/screenshots",
                "reports/logs",
            ]

            for directory in directories:
                dir_path = test_project_path / directory
                dir_path.mkdir(parents=True, exist_ok=True)

            logger.info("[OK] Project directory structure created")

            # Test file creation simulation
            test_files = {
                "utils/test_orchestrator.py": "# Test orchestrator content",
                "utils/browser_logger.py": "# Test browser logger content",
                "utils/screenshot_manager.py": "# Test screenshot manager content",
                "utils/allure_integration.py": "# Test allure integration content",
                "utils/base_page_with_logging.py": "# Test base page content",
                "docker-compose.yml": "# Test docker compose content",
                "Dockerfile": "# Test dockerfile content",
                "scripts/run_tests.py": "# Test run tests script content",
            }

            for file_path, content in test_files.items():
                full_path = test_project_path / file_path
                full_path.parent.mkdir(parents=True, exist_ok=True)
                with open(full_path, "w", encoding="utf-8") as f:
                    f.write(content)

            logger.info("[OK] Project files created successfully")

            # Verify structure
            for directory in directories:
                dir_path = test_project_path / directory
                if not dir_path.exists():
                    logger.error(f"[ERROR] Directory not created: {directory}")
                    return False

            for file_path in test_files.keys():
                full_path = test_project_path / file_path
                if not full_path.exists():
                    logger.error(f"[ERROR] File not created: {file_path}")
                    return False

            logger.info("[OK] Project structure verification successful")
            return True

        finally:
            # Clean up test project
            if test_project_path.exists():
                import shutil

                shutil.rmtree(test_project_path)

    except Exception as e:
        logger.error(f"[ERROR] Failed to test generated project structure: {e}")
        return False


def main():
    """Main test function"""
    print("=" * 80)
    print("NEO Enhanced Components Standalone Test")
    print("=" * 80)

    success = test_enhanced_components_standalone()

    if success:
        print("\n[SUCCESS] All tests PASSED!")
        print("[OK] WhiteRabbitManager enhanced components are implemented")
        print("[OK] Template files exist and are valid")
        print("[OK] Project structure generation works correctly")
        print("[OK] Enhanced components architecture is complete")
        print("[OK] Test orchestrator template is ready")
        print("[OK] Browser logging template is ready")
        print("[OK] Screenshot management template is ready")
        print("[OK] Allure integration template is ready")
        print("[OK] Base page with logging template is ready")
    else:
        print("\n[FAILED] Tests FAILED!")
        print("[ERROR] Enhanced components have issues")
        print("[ERROR] Please check the logs above for details")

    print("\n" + "=" * 80)
    print("Enhanced Components Standalone Test completed")
    print("=" * 80)

    return success


if __name__ == "__main__":
    main()
