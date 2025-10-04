"""
Screenshot management utility for Selenium WebDriver
Handles screenshot capture, storage, and organization
"""

import os
import time
from datetime import datetime
from pathlib import Path
from typing import Optional, Union
from selenium.webdriver.remote.webdriver import WebDriver
from .config import Config
from .logger import Logger


class ScreenshotManager:
    """
    Manages screenshot capture and storage for test automation
    Provides organized screenshot storage with metadata
    """

    def __init__(self, driver: WebDriver, base_path: str = None):
        """
        Initialize screenshot manager

        Args:
            driver: WebDriver instance
            base_path: Base path for screenshots (optional)
        """
        self.driver = driver
        self.config = Config()
        self.logger = Logger("ScreenshotManager")

        # Set up screenshot directory
        self.base_path = Path(
            base_path or self.config.get("SCREENSHOTS_PATH", "reports/screenshots")
        )
        self.base_path.mkdir(parents=True, exist_ok=True)

        # Create subdirectories
        self.today_dir = self.base_path / datetime.now().strftime("%Y-%m-%d")
        self.today_dir.mkdir(exist_ok=True)

        # Screenshot counter for unique naming
        self.counter = 0

    def capture(
        self,
        filename: str = None,
        full_page: bool = True,
        quality: int = None,
        test_name: str = None,
    ) -> str:
        """
        Capture screenshot

        Args:
            filename: Custom filename (optional)
            full_page: Whether to capture full page
            quality: Screenshot quality (1-100)
            test_name: Test name for organization

        Returns:
            str: Path to saved screenshot
        """
        try:
            # Generate filename if not provided
            if not filename:
                timestamp = datetime.now().strftime("%H%M%S")
                self.counter += 1
                filename = f"screenshot_{timestamp}_{self.counter:03d}.png"

            # Ensure filename has .png extension
            if not filename.endswith(".png"):
                filename += ".png"

            # Create test-specific directory if test_name provided
            if test_name:
                test_dir = self.today_dir / test_name.replace(" ", "_").replace(
                    "::", "_"
                )
                test_dir.mkdir(exist_ok=True)
                screenshot_path = test_dir / filename
            else:
                screenshot_path = self.today_dir / filename

            # Capture screenshot
            if full_page:
                # Try to capture full page (may not work with all drivers)
                try:
                    self.driver.save_screenshot(str(screenshot_path))
                except Exception:
                    # Fallback to viewport screenshot
                    self.driver.get_screenshot_as_file(str(screenshot_path))
            else:
                self.driver.get_screenshot_as_file(str(screenshot_path))

            # Log screenshot capture
            self.logger.info(f"Screenshot captured: {screenshot_path}")

            return str(screenshot_path)

        except Exception as e:
            self.logger.error(f"Failed to capture screenshot: {e}")
            raise

    def capture_element(
        self, element, filename: str = None, test_name: str = None
    ) -> str:
        """
        Capture screenshot of specific element

        Args:
            element: WebElement to capture
            filename: Custom filename (optional)
            test_name: Test name for organization

        Returns:
            str: Path to saved screenshot
        """
        try:
            # Generate filename if not provided
            if not filename:
                timestamp = datetime.now().strftime("%H%M%S")
                self.counter += 1
                filename = f"element_{timestamp}_{self.counter:03d}.png"

            # Ensure filename has .png extension
            if not filename.endswith(".png"):
                filename += ".png"

            # Create test-specific directory if test_name provided
            if test_name:
                test_dir = self.today_dir / test_name.replace(" ", "_").replace(
                    "::", "_"
                )
                test_dir.mkdir(exist_ok=True)
                screenshot_path = test_dir / filename
            else:
                screenshot_path = self.today_dir / filename

            # Capture element screenshot
            element.screenshot(str(screenshot_path))

            # Log screenshot capture
            self.logger.info(f"Element screenshot captured: {screenshot_path}")

            return str(screenshot_path)

        except Exception as e:
            self.logger.error(f"Failed to capture element screenshot: {e}")
            raise

    def capture_on_failure(self, test_name: str, error_message: str = None) -> str:
        """
        Capture screenshot on test failure

        Args:
            test_name: Name of the failed test
            error_message: Error message (optional)

        Returns:
            str: Path to saved screenshot
        """
        try:
            timestamp = datetime.now().strftime("%H%M%S")
            filename = f"failure_{timestamp}.png"

            # Create failure directory
            failure_dir = self.today_dir / "failures"
            failure_dir.mkdir(exist_ok=True)

            # Create test-specific failure directory
            test_failure_dir = failure_dir / test_name.replace(" ", "_").replace(
                "::", "_"
            )
            test_failure_dir.mkdir(exist_ok=True)

            screenshot_path = test_failure_dir / filename

            # Capture screenshot
            self.driver.save_screenshot(str(screenshot_path))

            # Save error message if provided
            if error_message:
                error_file = test_failure_dir / f"error_{timestamp}.txt"
                with open(error_file, "w", encoding="utf-8") as f:
                    f.write(f"Test: {test_name}\n")
                    f.write(f"Time: {datetime.now().isoformat()}\n")
                    f.write(f"Error: {error_message}\n")

            # Log screenshot capture
            self.logger.info(f"Failure screenshot captured: {screenshot_path}")

            return str(screenshot_path)

        except Exception as e:
            self.logger.error(f"Failed to capture failure screenshot: {e}")
            raise

    def capture_before_action(self, action: str, test_name: str = None) -> str:
        """
        Capture screenshot before performing action

        Args:
            action: Description of action to be performed
            test_name: Test name for organization

        Returns:
            str: Path to saved screenshot
        """
        try:
            timestamp = datetime.now().strftime("%H%M%S")
            action_name = action.replace(" ", "_").replace(":", "_")
            filename = f"before_{action_name}_{timestamp}.png"

            screenshot_path = self.capture(filename, test_name=test_name)

            # Log action
            self.logger.info(f"Screenshot before action '{action}': {screenshot_path}")

            return screenshot_path

        except Exception as e:
            self.logger.error(f"Failed to capture before action screenshot: {e}")
            raise

    def capture_after_action(self, action: str, test_name: str = None) -> str:
        """
        Capture screenshot after performing action

        Args:
            action: Description of action performed
            test_name: Test name for organization

        Returns:
            str: Path to saved screenshot
        """
        try:
            timestamp = datetime.now().strftime("%H%M%S")
            action_name = action.replace(" ", "_").replace(":", "_")
            filename = f"after_{action_name}_{timestamp}.png"

            screenshot_path = self.capture(filename, test_name=test_name)

            # Log action
            self.logger.info(f"Screenshot after action '{action}': {screenshot_path}")

            return screenshot_path

        except Exception as e:
            self.logger.error(f"Failed to capture after action screenshot: {e}")
            raise

    def capture_step(
        self, step_number: int, step_description: str, test_name: str = None
    ) -> str:
        """
        Capture screenshot for test step

        Args:
            step_number: Step number
            step_description: Description of step
            test_name: Test name for organization

        Returns:
            str: Path to saved screenshot
        """
        try:
            timestamp = datetime.now().strftime("%H%M%S")
            step_name = step_description.replace(" ", "_").replace(":", "_")
            filename = f"step_{step_number:02d}_{step_name}_{timestamp}.png"

            screenshot_path = self.capture(filename, test_name=test_name)

            # Log step
            self.logger.info(f"Screenshot for step {step_number}: {screenshot_path}")

            return screenshot_path

        except Exception as e:
            self.logger.error(f"Failed to capture step screenshot: {e}")
            raise

    def get_screenshot_list(self, test_name: str = None, date: str = None) -> list:
        """
        Get list of screenshots

        Args:
            test_name: Filter by test name (optional)
            date: Filter by date in YYYY-MM-DD format (optional)

        Returns:
            list: List of screenshot paths
        """
        try:
            screenshots = []

            # Determine directory to search
            if date:
                search_dir = self.base_path / date
            else:
                search_dir = self.today_dir

            if not search_dir.exists():
                return screenshots

            # Search for screenshots
            if test_name:
                test_dir = search_dir / test_name.replace(" ", "_").replace("::", "_")
                if test_dir.exists():
                    for file in test_dir.glob("*.png"):
                        screenshots.append(str(file))
            else:
                for file in search_dir.rglob("*.png"):
                    screenshots.append(str(file))

            # Sort by modification time
            screenshots.sort(key=lambda x: os.path.getmtime(x), reverse=True)

            return screenshots

        except Exception as e:
            self.logger.error(f"Failed to get screenshot list: {e}")
            return []

    def cleanup_old_screenshots(self, days_to_keep: int = 30) -> int:
        """
        Clean up old screenshots

        Args:
            days_to_keep: Number of days to keep screenshots

        Returns:
            int: Number of files deleted
        """
        try:
            deleted_count = 0
            cutoff_time = time.time() - (days_to_keep * 24 * 60 * 60)

            for file_path in self.base_path.rglob("*.png"):
                if os.path.getmtime(file_path) < cutoff_time:
                    file_path.unlink()
                    deleted_count += 1

            self.logger.info(f"Cleaned up {deleted_count} old screenshots")
            return deleted_count

        except Exception as e:
            self.logger.error(f"Failed to cleanup old screenshots: {e}")
            return 0

    def get_screenshot_stats(self) -> dict:
        """
        Get screenshot statistics

        Returns:
            dict: Screenshot statistics
        """
        try:
            stats = {
                "total_screenshots": 0,
                "today_screenshots": 0,
                "by_test": {},
                "by_date": {},
                "total_size_mb": 0,
            }

            # Count all screenshots
            for file_path in self.base_path.rglob("*.png"):
                stats["total_screenshots"] += 1

                # Get file size
                file_size = file_path.stat().st_size
                stats["total_size_mb"] += file_size / (1024 * 1024)

                # Count by date
                date_str = file_path.parent.name
                if date_str in stats["by_date"]:
                    stats["by_date"][date_str] += 1
                else:
                    stats["by_date"][date_str] = 1

                # Count by test (if in test directory)
                if file_path.parent.parent.name == "screenshots":
                    test_name = file_path.parent.name
                    if test_name in stats["by_test"]:
                        stats["by_test"][test_name] += 1
                    else:
                        stats["by_test"][test_name] = 1

                # Count today's screenshots
                if date_str == datetime.now().strftime("%Y-%m-%d"):
                    stats["today_screenshots"] += 1

            # Round total size
            stats["total_size_mb"] = round(stats["total_size_mb"], 2)

            return stats

        except Exception as e:
            self.logger.error(f"Failed to get screenshot stats: {e}")
            return {}

    def create_screenshot_report(self, output_path: str = None) -> str:
        """
        Create HTML screenshot report

        Args:
            output_path: Output path for report (optional)

        Returns:
            str: Path to created report
        """
        try:
            if not output_path:
                output_path = self.today_dir / "screenshot_report.html"

            stats = self.get_screenshot_stats()
            screenshots = self.get_screenshot_list()

            # Create HTML report
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Screenshot Report</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 20px; }}
                    .stats {{ background: #f5f5f5; padding: 15px; border-radius: 5px; margin-bottom: 20px; }}
                    .screenshot {{ margin: 10px; display: inline-block; text-align: center; }}
                    .screenshot img {{ max-width: 300px; max-height: 200px; border: 1px solid #ddd; }}
                    .screenshot p {{ margin: 5px 0; font-size: 12px; color: #666; }}
                </style>
            </head>
            <body>
                <h1>Screenshot Report</h1>
                <div class="stats">
                    <h2>Statistics</h2>
                    <p>Total Screenshots: {stats['total_screenshots']}</p>
                    <p>Today's Screenshots: {stats['today_screenshots']}</p>
                    <p>Total Size: {stats['total_size_mb']} MB</p>
                </div>
                <h2>Screenshots</h2>
            """

            for screenshot_path in screenshots[:50]:  # Limit to 50 screenshots
                relative_path = os.path.relpath(screenshot_path, self.base_path)
                filename = os.path.basename(screenshot_path)
                html_content += f"""
                <div class="screenshot">
                    <img src="{relative_path}" alt="{filename}">
                    <p>{filename}</p>
                </div>
                """

            html_content += """
            </body>
            </html>
            """

            # Write report
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(html_content)

            self.logger.info(f"Screenshot report created: {output_path}")
            return str(output_path)

        except Exception as e:
            self.logger.error(f"Failed to create screenshot report: {e}")
            raise




