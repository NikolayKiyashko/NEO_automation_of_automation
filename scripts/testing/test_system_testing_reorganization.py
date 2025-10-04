"""
Test System Testing Reorganization
Tests that the reorganization from e2e_scenarios to system_testing is correct
"""

import os
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_system_testing_reorganization():
    """
    Test that the reorganization is correct
    """
    logger.info("Starting System Testing Reorganization Test")

    try:
        # Step 1: Verify old e2e_scenarios directory is gone
        logger.info("[STEP 1] Verifying old e2e_scenarios directory is removed...")
        if not _test_old_directory_removed():
            return False

        # Step 2: Verify new system_testing directory exists
        logger.info("[STEP 2] Verifying new system_testing directory exists...")
        if not _test_new_directory_exists():
            return False

        # Step 3: Verify all files are moved correctly
        logger.info("[STEP 3] Verifying all files are moved correctly...")
        if not _test_files_moved_correctly():
            return False

        # Step 4: Verify documentation is updated
        logger.info("[STEP 4] Verifying documentation is updated...")
        if not _test_documentation_updated():
            return False

        # Step 5: Verify file headers are updated
        logger.info("[STEP 5] Verifying file headers are updated...")
        if not _test_file_headers_updated():
            return False

        logger.info("[SUCCESS] System Testing Reorganization Test PASSED")
        return True

    except Exception as e:
        logger.error(f"[ERROR] System Testing Reorganization Test FAILED: {e}")
        return False


def _test_old_directory_removed() -> bool:
    """Test that old e2e_scenarios directory is removed"""
    try:
        old_dir = Path("e2e_scenarios")
        if old_dir.exists():
            logger.error(f"[ERROR] Old directory still exists: {old_dir}")
            return False

        logger.info("[OK] Old e2e_scenarios directory successfully removed")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Failed to check old directory: {e}")
        return False


def _test_new_directory_exists() -> bool:
    """Test that new system_testing directory exists"""
    try:
        new_dir = Path("system_testing")
        if not new_dir.exists():
            logger.error(f"[ERROR] New directory does not exist: {new_dir}")
            return False

        if not new_dir.is_dir():
            logger.error(f"[ERROR] system_testing is not a directory: {new_dir}")
            return False

        logger.info("[OK] New system_testing directory exists")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Failed to check new directory: {e}")
        return False


def _test_files_moved_correctly() -> bool:
    """Test that all files are moved correctly"""
    try:
        system_testing_dir = Path("system_testing")

        # Expected files
        expected_files = [
            "scenario_manager.py",
            "scenario_cli.py",
            "demo_scenarios.py",
            "README.md",
        ]

        missing_files = []
        for file_name in expected_files:
            file_path = system_testing_dir / file_name
            if not file_path.exists():
                missing_files.append(file_name)

        if missing_files:
            logger.error(f"[ERROR] Missing files in system_testing: {missing_files}")
            return False

        logger.info("[OK] All expected files are present in system_testing")

        # Check that files are not empty
        for file_name in expected_files:
            file_path = system_testing_dir / file_name
            if file_path.stat().st_size == 0:
                logger.error(f"[ERROR] File is empty: {file_name}")
                return False

        logger.info("[OK] All files have content")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Failed to check files: {e}")
        return False


def _test_documentation_updated() -> bool:
    """Test that documentation is updated"""
    try:
        readme_path = Path("system_testing/README.md")

        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Check for updated content
        required_content = [
            "System Testing & Infrastructure Validation",
            "This is **NOT** the same as Enhanced Generator",
            "System Testing vs Enhanced Generator",
            "Tests the NEO Framework infrastructure itself",
            "Generates tests for user websites",
        ]

        missing_content = []
        for required in required_content:
            if required not in content:
                missing_content.append(required)

        if missing_content:
            logger.error(
                f"[ERROR] Missing required content in README: {missing_content}"
            )
            return False

        logger.info("[OK] README.md documentation is properly updated")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Failed to check documentation: {e}")
        return False


def _test_file_headers_updated() -> bool:
    """Test that file headers are updated"""
    try:
        files_to_check = [
            ("scenario_manager.py", "System Testing & Infrastructure Validation"),
            ("scenario_cli.py", "System Testing CLI"),
            ("demo_scenarios.py", "System Testing Demo"),
        ]

        for file_name, expected_content in files_to_check:
            file_path = Path("system_testing") / file_name

            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            if expected_content not in content:
                logger.error(f"[ERROR] Header not updated in {file_name}")
                return False

        logger.info("[OK] All file headers are properly updated")
        return True

    except Exception as e:
        logger.error(f"[ERROR] Failed to check file headers: {e}")
        return False


def main():
    """Main test function"""
    print("=" * 80)
    print("NEO System Testing Reorganization Test")
    print("=" * 80)

    success = test_system_testing_reorganization()

    if success:
        print("\n[SUCCESS] All tests PASSED!")
        print("[OK] Old e2e_scenarios directory removed")
        print("[OK] New system_testing directory created")
        print("[OK] All files moved correctly")
        print("[OK] Documentation updated")
        print("[OK] File headers updated")
        print("[OK] System Testing reorganization is complete")
        print(
            "\n[INFO] System Testing is now clearly separated from Enhanced Generator"
        )
        print("[INFO] System Testing -> Tests NEO Framework infrastructure")
        print("[INFO] Enhanced Generator -> Generates tests for user websites")
    else:
        print("\n[FAILED] Tests FAILED!")
        print("[ERROR] System Testing reorganization has issues")
        print("[ERROR] Please check the logs above for details")

    print("\n" + "=" * 80)
    print("System Testing Reorganization Test completed")
    print("=" * 80)

    return success


if __name__ == "__main__":
    main()
