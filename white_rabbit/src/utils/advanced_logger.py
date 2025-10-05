"""
Advanced Logging System - Ultimate Test Framework
Comprehensive logging with Allure integration and performance monitoring
"""

import logging
import logging.handlers
import os
import sys
from datetime import datetime
from typing import Dict, Any, Optional, List
import json
import threading
from pathlib import Path
import allure
from contextlib import contextmanager
import traceback


class AdvancedLogger:
    """
    Advanced logging system with Allure integration
    Provides structured logging, performance monitoring, and rich console output
    """

    def __init__(self, name: str, level: str = "INFO"):
        """
        Initialize advanced logger

        Args:
            name: Logger name
            level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        self.name = name
        self.level = getattr(logging, level.upper())
        self.logger = logging.getLogger(name)
        self.logger.setLevel(self.level)

        # Prevent duplicate handlers
        if not self.logger.handlers:
            self._setup_handlers()

        # Performance tracking
        self.performance_data = {}
        self.performance_lock = threading.Lock()

        # Test context tracking
        self.test_context = {}
        self.context_lock = threading.Lock()

    def _setup_handlers(self):
        """Setup logging handlers"""

        # Create logs directory
        log_dir = Path("reports/logs")
        log_dir.mkdir(parents=True, exist_ok=True)

        # Formatter
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # Console handler with colors
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(self.level)
        console_handler.setFormatter(self._get_colored_formatter())

        # File handler with rotation
        file_handler = logging.handlers.RotatingFileHandler(
            log_dir / f"{self.name}_{datetime.now().strftime('%Y%m%d')}.log",
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)

        # JSON handler for structured logging
        json_handler = logging.handlers.RotatingFileHandler(
            log_dir
            / f"{self.name}_structured_{datetime.now().strftime('%Y%m%d')}.json",
            maxBytes=10 * 1024 * 1024,
            backupCount=5,
        )
        json_handler.setLevel(logging.DEBUG)
        json_handler.setFormatter(self._get_json_formatter())

        # Add handlers
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
        self.logger.addHandler(json_handler)

    def _get_colored_formatter(self):
        """Get colored formatter for console output"""

        class ColoredFormatter(logging.Formatter):
            """Colored formatter for console output"""

            COLORS = {
                "DEBUG": "\033[36m",  # Cyan
                "INFO": "\033[32m",  # Green
                "WARNING": "\033[33m",  # Yellow
                "ERROR": "\033[31m",  # Red
                "CRITICAL": "\033[35m",  # Magenta
                "RESET": "\033[0m",  # Reset
            }

            def format(self, record):
                log_color = self.COLORS.get(record.levelname, self.COLORS["RESET"])
                reset_color = self.COLORS["RESET"]

                record.levelname = f"{log_color}{record.levelname}{reset_color}"
                record.name = f"\033[94m{record.name}\033[0m"  # Blue

                return super().format(record)

        return ColoredFormatter(
            "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

    def _get_json_formatter(self):
        """Get JSON formatter for structured logging"""

        class JSONFormatter(logging.Formatter):
            """JSON formatter for structured logging"""

            def format(self, record):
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

                # Add extra fields
                for key, value in record.__dict__.items():
                    if key not in [
                        "name",
                        "msg",
                        "args",
                        "levelname",
                        "levelno",
                        "pathname",
                        "filename",
                        "module",
                        "exc_info",
                        "exc_text",
                        "stack_info",
                        "lineno",
                        "funcName",
                        "created",
                        "msecs",
                        "relativeCreated",
                        "thread",
                        "threadName",
                        "processName",
                        "process",
                        "getMessage",
                    ]:
                        log_entry[key] = value

                return json.dumps(log_entry, ensure_ascii=False)

        return JSONFormatter()

    def debug(self, message: str, **kwargs):
        """Log debug message"""
        self._log_with_allure(logging.DEBUG, message, **kwargs)

    def info(self, message: str, **kwargs):
        """Log info message"""
        self._log_with_allure(logging.INFO, message, **kwargs)

    def warning(self, message: str, **kwargs):
        """Log warning message"""
        self._log_with_allure(logging.WARNING, message, **kwargs)

    def error(self, message: str, exception: Optional[Exception] = None, **kwargs):
        """Log error message"""
        if exception:
            kwargs["exception"] = exception
            kwargs["traceback"] = traceback.format_exc()
        self._log_with_allure(logging.ERROR, message, **kwargs)

    def critical(self, message: str, exception: Optional[Exception] = None, **kwargs):
        """Log critical message"""
        if exception:
            kwargs["exception"] = exception
            kwargs["traceback"] = traceback.format_exc()
        self._log_with_allure(logging.CRITICAL, message, **kwargs)

    def _log_with_allure(self, level: int, message: str, **kwargs):
        """Log message and attach to Allure report"""

        # Log to standard logger
        self.logger.log(level, message, extra=kwargs)

        # Attach to Allure based on level
        if level >= logging.ERROR:
            # Attach errors and critical messages to Allure
            allure_text = f"[{logging.getLevelName(level)}] {message}"

            if kwargs:
                allure_text += f"\n\nAdditional Data:\n"
                for key, value in kwargs.items():
                    allure_text += f"{key}: {value}\n"

            allure.attach(
                allure_text,
                name=f"{logging.getLevelName(level)} Log",
                attachment_type=allure.attachment_type.TEXT,
            )

        elif level == logging.WARNING:
            # Attach warnings to Allure
            allure.attach(
                f"[WARNING] {message}",
                name="Warning Log",
                attachment_type=allure.attachment_type.TEXT,
            )

    @contextmanager
    def performance_timer(self, operation_name: str):
        """Context manager for performance timing"""
        start_time = datetime.now()

        try:
            yield
        finally:
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()

            with self.performance_lock:
                if operation_name not in self.performance_data:
                    self.performance_data[operation_name] = []
                self.performance_data[operation_name].append(
                    {
                        "start_time": start_time.isoformat(),
                        "end_time": end_time.isoformat(),
                        "duration": duration,
                    }
                )

            self.info(f"Performance: {operation_name} took {duration:.3f} seconds")

            # Attach performance data to Allure
            allure.attach(
                f"Operation: {operation_name}\nDuration: {duration:.3f} seconds\nTimestamp: {start_time.isoformat()}",
                name=f"Performance - {operation_name}",
                attachment_type=allure.attachment_type.TEXT,
            )

    def set_test_context(self, test_name: str, test_id: str = None, **context_data):
        """Set test context for logging"""
        with self.context_lock:
            self.test_context = {
                "test_name": test_name,
                "test_id": test_id,
                "timestamp": datetime.now().isoformat(),
                **context_data,
            }

        self.info(f"Test context set: {test_name}", **self.test_context)

    def clear_test_context(self):
        """Clear test context"""
        with self.context_lock:
            self.test_context = {}

        self.info("Test context cleared")

    def log_test_step(self, step_name: str, step_data: Dict[str, Any] = None):
        """Log test step with Allure integration"""
        step_info = {"step_name": step_name, "timestamp": datetime.now().isoformat()}

        if step_data:
            step_info.update(step_data)

        self.info(f"Test step: {step_name}", **step_info)

        # Create Allure step
        with allure.step(step_name):
            if step_data:
                for key, value in step_data.items():
                    allure.attach(
                        str(value),
                        name=key,
                        attachment_type=allure.attachment_type.TEXT,
                    )

    def log_api_call(
        self,
        method: str,
        url: str,
        status_code: int,
        response_time: float,
        request_data: Dict = None,
        response_data: Dict = None,
    ):
        """Log API call with detailed information"""

        api_info = {
            "method": method,
            "url": url,
            "status_code": status_code,
            "response_time": response_time,
            "timestamp": datetime.now().isoformat(),
        }

        self.info(
            f"API Call: {method} {url} - {status_code} ({response_time:.3f}s)",
            **api_info,
        )

        # Attach detailed API info to Allure
        allure_text = f"""
API Call Details:
Method: {method}
URL: {url}
Status Code: {status_code}
Response Time: {response_time:.3f} seconds
Timestamp: {datetime.now().isoformat()}
"""

        if request_data:
            allure_text += f"\nRequest Data:\n{json.dumps(request_data, indent=2)}"

        if response_data:
            allure_text += f"\nResponse Data:\n{json.dumps(response_data, indent=2)}"

        allure.attach(
            allure_text,
            name=f"API Call - {method} {url}",
            attachment_type=allure.attachment_type.TEXT,
        )

    def log_database_operation(
        self,
        operation: str,
        table: str,
        execution_time: float,
        affected_rows: int = None,
        query: str = None,
    ):
        """Log database operation"""

        db_info = {
            "operation": operation,
            "table": table,
            "execution_time": execution_time,
            "affected_rows": affected_rows,
            "timestamp": datetime.now().isoformat(),
        }

        self.info(
            f"Database: {operation} on {table} ({execution_time:.3f}s)", **db_info
        )

        # Attach to Allure
        allure_text = f"""
Database Operation:
Operation: {operation}
Table: {table}
Execution Time: {execution_time:.3f} seconds
Affected Rows: {affected_rows}
Timestamp: {datetime.now().isoformat()}
"""

        if query:
            allure_text += f"\nQuery:\n{query}"

        allure.attach(
            allure_text,
            name=f"Database - {operation} {table}",
            attachment_type=allure.attachment_type.TEXT,
        )

    def log_security_event(
        self,
        event_type: str,
        severity: str,
        description: str,
        details: Dict[str, Any] = None,
    ):
        """Log security event"""

        security_info = {
            "event_type": event_type,
            "severity": severity,
            "description": description,
            "timestamp": datetime.now().isoformat(),
        }

        if details:
            security_info.update(details)

        # Log based on severity
        if severity.upper() == "CRITICAL":
            self.critical(
                f"Security Event: {event_type} - {description}", **security_info
            )
        elif severity.upper() == "HIGH":
            self.error(f"Security Event: {event_type} - {description}", **security_info)
        else:
            self.warning(
                f"Security Event: {event_type} - {description}", **security_info
            )

        # Attach to Allure
        allure_text = f"""
Security Event:
Type: {event_type}
Severity: {severity}
Description: {description}
Timestamp: {datetime.now().isoformat()}
"""

        if details:
            allure_text += f"\nDetails:\n{json.dumps(details, indent=2)}"

        allure.attach(
            allure_text,
            name=f"Security Event - {event_type}",
            attachment_type=allure.attachment_type.TEXT,
        )

    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        with self.performance_lock:
            summary = {}

            for operation, times in self.performance_data.items():
                durations = [t["duration"] for t in times]
                summary[operation] = {
                    "count": len(times),
                    "total_time": sum(durations),
                    "average_time": sum(durations) / len(durations),
                    "min_time": min(durations),
                    "max_time": max(durations),
                }

            return summary

    def export_performance_report(self, file_path: str):
        """Export performance report to file"""
        summary = self.get_performance_summary()

        with open(file_path, "w") as f:
            json.dump(summary, f, indent=2)

        self.info(f"Performance report exported to {file_path}")

    def attach_performance_to_allure(self):
        """Attach performance summary to Allure"""
        summary = self.get_performance_summary()

        if summary:
            allure_text = "Performance Summary:\n\n"

            for operation, stats in summary.items():
                allure_text += f"""
{operation}:
  Count: {stats['count']}
  Total Time: {stats['total_time']:.3f}s
  Average Time: {stats['average_time']:.3f}s
  Min Time: {stats['min_time']:.3f}s
  Max Time: {stats['max_time']:.3f}s
"""

            allure.attach(
                allure_text,
                name="Performance Summary",
                attachment_type=allure.attachment_type.TEXT,
            )

    def log_system_metrics(self, metrics: Dict[str, Any]):
        """Log system metrics"""
        self.info("System metrics collected", **metrics)

        # Attach to Allure
        allure_text = "System Metrics:\n\n"
        for key, value in metrics.items():
            allure_text += f"{key}: {value}\n"

        allure.attach(
            allure_text,
            name="System Metrics",
            attachment_type=allure.attachment_type.TEXT,
        )


# Global logger instance
_global_logger = None


def get_logger(name: str = "test", level: str = "INFO") -> AdvancedLogger:
    """
    Get global logger instance

    Args:
        name: Logger name
        level: Logging level

    Returns:
        AdvancedLogger: Logger instance
    """
    global _global_logger

    if _global_logger is None:
        _global_logger = AdvancedLogger(name, level)

    return _global_logger


def setup_test_logging(test_name: str, test_id: str = None, **context_data):
    """
    Setup logging for test

    Args:
        test_name: Test name
        test_id: Test ID
        **context_data: Additional context data
    """
    logger = get_logger()
    logger.set_test_context(test_name, test_id, **context_data)


def cleanup_test_logging():
    """Cleanup test logging"""
    logger = get_logger()
    logger.clear_test_context()
    logger.attach_performance_to_allure()
