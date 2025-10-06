"""
NEO Python Framework - Settings
Configuration settings for the test framework
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Test framework settings"""
    
    # Base URL
    BASE_URL = "https://nkiyashko.ru"
    
    # Browser settings
    DEFAULT_BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
    WINDOW_WIDTH = int(os.getenv("WINDOW_WIDTH", "1920"))
    WINDOW_HEIGHT = int(os.getenv("WINDOW_HEIGHT", "1080"))
    
    # Timeouts
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "20"))
    PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))
    
    # Test data
    TEST_DATA_DIR = "test_data"
    
    # Reports
    REPORTS_DIR = "reports"
    SCREENSHOTS_DIR = "reports/screenshots"
    ALLURE_RESULTS_DIR = "reports/allure-results"
    
    # Test settings
    PARALLEL_WORKERS = int(os.getenv("PARALLEL_WORKERS", "1"))
    RETRY_COUNT = int(os.getenv("RETRY_COUNT", "1"))
    
    # Environment
    ENVIRONMENT = os.getenv("ENVIRONMENT", "test")
