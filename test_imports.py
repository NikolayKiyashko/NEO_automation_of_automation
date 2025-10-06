import sys
import os
sys.path.append('local_services/neo-core')

print("Проверяем импорты...")

try:
    from web_analyzer import WebAnalyzer
    print("OK WebAnalyzer")
except Exception as e:
    print(f"ERROR WebAnalyzer: {e}")

try:
    from playwright_utils import PlaywrightManager
    print("OK PlaywrightManager")
except Exception as e:
    print(f"ERROR PlaywrightManager: {e}")

try:
    from selector_discovery import SelectorDiscovery
    print("OK SelectorDiscovery")
except Exception as e:
    print(f"ERROR SelectorDiscovery: {e}")

try:
    from auth_handler import AuthHandler
    print("OK AuthHandler")
except Exception as e:
    print(f"ERROR AuthHandler: {e}")

try:
    from api_interceptor import APIInterceptor
    print("OK APIInterceptor")
except Exception as e:
    print(f"ERROR APIInterceptor: {e}")

try:
    from data_collector import DataCollector
    print("OK DataCollector")
except Exception as e:
    print(f"ERROR DataCollector: {e}")

try:
    from test_generator import TestGenerator
    print("OK TestGenerator")
except Exception as e:
    print(f"ERROR TestGenerator: {e}")

print("\nПроверяем Playwright...")
try:
    from playwright.async_api import async_playwright
    print("OK Playwright async_playwright")
except Exception as e:
    print(f"ERROR Playwright async_playwright: {e}")

try:
    from playwright.async_api import Browser, Page
    print("OK Playwright Browser, Page")
except Exception as e:
    print(f"ERROR Playwright Browser, Page: {e}")
