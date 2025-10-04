"""
Advanced logging system for the testing framework
Provides structured logging with multiple outputs and formatting options
"""

import os
import sys
import logging
import json
from datetime import datetime
from typing import Any, Dict, Optional, Union
from pathlib import Path
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
from colorama import Fore, Back, Style, init

# Initialize colorama for cross-platform colored output
init(autoreset=True)


class ColoredFormatter(logging.Formatter):
    """Custom formatter with colored output for console logging"""

    # Color mapping for different log levels
    COLORS = {
        "DEBUG": Fore.CYAN,
        "INFO": Fore.GREEN,
        "WARNING": Fore.YELLOW,
        "ERROR": Fore.RED,
        "CRITICAL": Fore.RED + Back.WHITE + Style.BRIGHT,
    }

    def format(self, record):
        """Format log record with colors"""
        # Get the original formatted message
        message = super().format(record)

        # Add color based on log level
        color = self.COLORS.get(record.levelname, "")
        if color:
            message = f"{color}{message}{Style.RESET_ALL}"

        return message


class JSONFormatter(logging.Formatter):
    """JSON formatter for structured logging"""

    def format(self, record):
        """Format log record as JSON"""
        log_entry = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
            "thread": record.thread,
            "process": record.process,
        }

        # Add exception info if present
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)

        # Add extra fields if present
        if hasattr(record, "extra_fields"):
            log_entry.update(record.extra_fields)

        return json.dumps(log_entry, ensure_ascii=False)


class Logger:
    """
    Advanced logger for the testing framework
    Supports multiple outputs, structured logging, and colored console output
    """

    def __init__(self, name: str, log_level: str = None, log_dir: str = None):
        """
        Initialize logger

        Args:
            name: Logger name
            log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
            log_dir: Directory for log files
        """
        self.name = name
        self.logger = logging.getLogger(name)

        # Set log level
        level = log_level or os.getenv("LOG_LEVEL", "INFO").upper()
        self.logger.setLevel(getattr(logging, level, logging.INFO))

        # Prevent duplicate handlers
        if self.logger.handlers:
            return

        # Set up log directory
        self.log_dir = Path(log_dir or os.getenv("LOGS_PATH", "reports/logs"))
        self.log_dir.mkdir(parents=True, exist_ok=True)

        # Configure handlers
        self._setup_console_handler()
        self._setup_file_handler()
        self._setup_json_handler()
        self._setup_error_handler()

        # Add custom methods
        self._add_custom_methods()

    def _setup_console_handler(self):
        """Setup console handler with colored output"""
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)

        # Create colored formatter
        console_formatter = ColoredFormatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)-20s | %(message)s",
            datefmt="%H:%M:%S",
        )

        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)

    def _setup_file_handler(self):
        """Setup file handler with rotation"""
        log_file = self.log_dir / f"{self.name}.log"

        file_handler = RotatingFileHandler(
            log_file, maxBytes=10 * 1024 * 1024, backupCount=5, encoding="utf-8"  # 10MB
        )
        file_handler.setLevel(logging.DEBUG)

        # Create detailed formatter for file
        file_formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)-20s | %(module)-15s | %(funcName)-20s | %(lineno)-4d | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler.setFormatter(file_formatter)
        self.logger.addHandler(file_handler)

    def _setup_json_handler(self):
        """Setup JSON handler for structured logging"""
        json_file = self.log_dir / f"{self.name}_structured.json"

        json_handler = TimedRotatingFileHandler(
            json_file, when="midnight", interval=1, backupCount=30, encoding="utf-8"
        )
        json_handler.setLevel(logging.INFO)

        # Create JSON formatter
        json_formatter = JSONFormatter()
        json_handler.setFormatter(json_formatter)
        self.logger.addHandler(json_handler)

    def _setup_error_handler(self):
        """Setup error handler for critical errors"""
        error_file = self.log_dir / f"{self.name}_errors.log"

        error_handler = RotatingFileHandler(
            error_file,
            maxBytes=5 * 1024 * 1024,  # 5MB
            backupCount=10,
            encoding="utf-8",
        )
        error_handler.setLevel(logging.ERROR)

        # Create error formatter
        error_formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)-20s | %(module)-15s | %(funcName)-20s | %(lineno)-4d | %(message)s\n%(pathname)s:%(lineno)d\n%(exc_info)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        error_handler.setFormatter(error_formatter)
        self.logger.addHandler(error_handler)

    def _add_custom_methods(self):
        """Add custom logging methods"""
        # Add step logging
        self.logger.step = self._log_step
        self.logger.action = self._log_action
        self.logger.verification = self._log_verification
        self.logger.assertion = self._log_assertion
        self.logger.data = self._log_data
        self.logger.performance = self._log_performance
        self.logger.security = self._log_security
        self.logger.api = self._log_api
        self.logger.ui = self._log_ui
        self.logger.database = self._log_database
        self.logger.network = self._log_network

    def _log_step(self, message: str, **kwargs):
        """Log test step"""
        self.logger.info(f"STEP: {message}", extra={"extra_fields": kwargs})

    def _log_action(self, message: str, **kwargs):
        """Log user action"""
        self.logger.info(f"ACTION: {message}", extra={"extra_fields": kwargs})

    def _log_verification(self, message: str, **kwargs):
        """Log verification step"""
        self.logger.info(f"VERIFY: {message}", extra={"extra_fields": kwargs})

    def _log_assertion(self, message: str, **kwargs):
        """Log assertion"""
        self.logger.info(f"ASSERT: {message}", extra={"extra_fields": kwargs})

    def _log_data(self, message: str, data: Any = None, **kwargs):
        """Log test data"""
        extra_fields = kwargs.copy()
        if data is not None:
            extra_fields["data"] = data
        self.logger.info(f"DATA: {message}", extra={"extra_fields": extra_fields})

    def _log_performance(self, message: str, metrics: Dict = None, **kwargs):
        """Log performance metrics"""
        extra_fields = kwargs.copy()
        if metrics:
            extra_fields["metrics"] = metrics
        self.logger.info(f"PERF: {message}", extra={"extra_fields": extra_fields})

    def _log_security(self, message: str, **kwargs):
        """Log security-related events"""
        self.logger.warning(f"SECURITY: {message}", extra={"extra_fields": kwargs})

    def _log_api(
        self, message: str, request: Dict = None, response: Dict = None, **kwargs
    ):
        """Log API calls"""
        extra_fields = kwargs.copy()
        if request:
            extra_fields["request"] = request
        if response:
            extra_fields["response"] = response
        self.logger.info(f"API: {message}", extra={"extra_fields": extra_fields})

    def _log_ui(self, message: str, element: str = None, **kwargs):
        """Log UI interactions"""
        extra_fields = kwargs.copy()
        if element:
            extra_fields["element"] = element
        self.logger.info(f"UI: {message}", extra={"extra_fields": extra_fields})

    def _log_database(self, message: str, query: str = None, **kwargs):
        """Log database operations"""
        extra_fields = kwargs.copy()
        if query:
            extra_fields["query"] = query
        self.logger.info(f"DB: {message}", extra={"extra_fields": extra_fields})

    def _log_network(self, message: str, url: str = None, **kwargs):
        """Log network operations"""
        extra_fields = kwargs.copy()
        if url:
            extra_fields["url"] = url
        self.logger.info(f"NET: {message}", extra={"extra_fields": extra_fields})

    # Standard logging methods
    def debug(self, message: str, **kwargs):
        """Log debug message"""
        self.logger.debug(message, extra={"extra_fields": kwargs})

    def info(self, message: str, **kwargs):
        """Log info message"""
        self.logger.info(message, extra={"extra_fields": kwargs})

    def warning(self, message: str, **kwargs):
        """Log warning message"""
        self.logger.warning(message, extra={"extra_fields": kwargs})

    def error(self, message: str, **kwargs):
        """Log error message"""
        self.logger.error(message, extra={"extra_fields": kwargs})

    def critical(self, message: str, **kwargs):
        """Log critical message"""
        self.logger.critical(message, extra={"extra_fields": kwargs})

    def exception(self, message: str, **kwargs):
        """Log exception with traceback"""
        self.logger.exception(message, extra={"extra_fields": kwargs})

    def log_test_start(self, test_name: str, **kwargs):
        """Log test start"""
        self.logger.info(f"TEST START: {test_name}", extra={"extra_fields": kwargs})

    def log_test_end(
        self, test_name: str, status: str, duration: float = None, **kwargs
    ):
        """Log test end"""
        extra_fields = kwargs.copy()
        extra_fields["status"] = status
        if duration is not None:
            extra_fields["duration"] = duration
        self.logger.info(
            f"TEST END: {test_name} - {status}", extra={"extra_fields": extra_fields}
        )

    def log_suite_start(self, suite_name: str, **kwargs):
        """Log test suite start"""
        self.logger.info(f"SUITE START: {suite_name}", extra={"extra_fields": kwargs})

    def log_suite_end(self, suite_name: str, **kwargs):
        """Log test suite end"""
        self.logger.info(f"SUITE END: {suite_name}", extra={"extra_fields": kwargs})

    def log_browser_action(self, action: str, element: str = None, **kwargs):
        """Log browser action"""
        extra_fields = kwargs.copy()
        if element:
            extra_fields["element"] = element
        self.logger.info(f"BROWSER: {action}", extra={"extra_fields": extra_fields})

    def log_assertion_result(
        self,
        assertion: str,
        result: bool,
        expected: Any = None,
        actual: Any = None,
        **kwargs,
    ):
        """Log assertion result"""
        extra_fields = kwargs.copy()
        extra_fields["result"] = result
        extra_fields["expected"] = expected
        extra_fields["actual"] = actual
        status = "PASS" if result else "FAIL"
        self.logger.info(
            f"ASSERTION {status}: {assertion}", extra={"extra_fields": extra_fields}
        )

    def log_screenshot(self, filename: str, **kwargs):
        """Log screenshot capture"""
        self.logger.info(f"SCREENSHOT: {filename}", extra={"extra_fields": kwargs})

    def log_video(self, filename: str, **kwargs):
        """Log video capture"""
        self.logger.info(f"VIDEO: {filename}", extra={"extra_fields": kwargs})

    def log_trace(self, filename: str, **kwargs):
        """Log trace capture"""
        self.logger.info(f"TRACE: {filename}", extra={"extra_fields": kwargs})

    def get_log_files(self) -> Dict[str, Path]:
        """Get all log files for this logger"""
        return {
            "main": self.log_dir / f"{self.name}.log",
            "structured": self.log_dir / f"{self.name}_structured.json",
            "errors": self.log_dir / f"{self.name}_errors.log",
        }

    def clear_logs(self):
        """Clear all log files for this logger"""
        for log_file in self.get_log_files().values():
            if log_file.exists():
                log_file.unlink()

    def get_log_stats(self) -> Dict[str, Any]:
        """Get log statistics"""
        stats = {
            "logger_name": self.name,
            "log_level": self.logger.level,
            "handlers_count": len(self.logger.handlers),
            "log_files": {},
        }

        for name, log_file in self.get_log_files().items():
            if log_file.exists():
                stats["log_files"][name] = {
                    "path": str(log_file),
                    "size": log_file.stat().st_size,
                    "modified": datetime.fromtimestamp(
                        log_file.stat().st_mtime
                    ).isoformat(),
                }
            else:
                stats["log_files"][name] = {
                    "path": str(log_file),
                    "size": 0,
                    "modified": None,
                }

        return stats


class TestLogger(Logger):
    """Specialized logger for test execution"""

    def __init__(self, test_name: str, **kwargs):
        super().__init__(f"test_{test_name}", **kwargs)
        self.test_name = test_name
        self.start_time = None
        self.end_time = None

    def start_test(self):
        """Start test logging"""
        self.start_time = datetime.now()
        self.log_test_start(self.test_name)

    def end_test(self, status: str):
        """End test logging"""
        self.end_time = datetime.now()
        duration = (
            (self.end_time - self.start_time).total_seconds()
            if self.start_time
            else None
        )
        self.log_test_end(self.test_name, status, duration)

    def log_step(self, step_number: int, description: str, **kwargs):
        """Log test step with number"""
        self.step(
            f"Step {step_number}: {description}", step_number=step_number, **kwargs
        )

    def log_verification(self, description: str, result: bool, **kwargs):
        """Log verification with result"""
        self.verification(
            f"{description} - {'PASS' if result else 'FAIL'}", result=result, **kwargs
        )

    def log_data_usage(self, data_type: str, data: Any, **kwargs):
        """Log test data usage"""
        self.data(f"Using {data_type}", data=data, data_type=data_type, **kwargs)


class SuiteLogger(Logger):
    """Specialized logger for test suite execution"""

    def __init__(self, suite_name: str, **kwargs):
        super().__init__(f"suite_{suite_name}", **kwargs)
        self.suite_name = suite_name
        self.test_count = 0
        self.passed_count = 0
        self.failed_count = 0
        self.skipped_count = 0

    def start_suite(self):
        """Start suite logging"""
        self.log_suite_start(self.suite_name)

    def end_suite(self):
        """End suite logging"""
        self.log_suite_end(
            self.suite_name,
            total=self.test_count,
            passed=self.passed_count,
            failed=self.failed_count,
            skipped=self.skipped_count,
        )

    def add_test_result(self, test_name: str, status: str):
        """Add test result to suite"""
        self.test_count += 1
        if status.upper() == "PASSED":
            self.passed_count += 1
        elif status.upper() == "FAILED":
            self.failed_count += 1
        else:
            self.skipped_count += 1

        self.info(f"Test result: {test_name} - {status}")


def get_logger(name: str, **kwargs) -> Logger:
    """Get logger instance"""
    return Logger(name, **kwargs)


def get_test_logger(test_name: str, **kwargs) -> TestLogger:
    """Get test logger instance"""
    return TestLogger(test_name, **kwargs)


def get_suite_logger(suite_name: str, **kwargs) -> SuiteLogger:
    """Get suite logger instance"""
    return SuiteLogger(suite_name, **kwargs)




