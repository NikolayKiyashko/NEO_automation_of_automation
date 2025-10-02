"""
Stealth parser test with detailed results saving
"""

import sys
import os
import json
import time
from datetime import datetime

sys.path.append(os.path.dirname(__file__))

from stealth_web_parser import StealthWebParser
from data_manager import data_manager
from console_utils import safe_print, print_header, print_status, print_test_result


class ParsingResultsCollector:
    """Class for collecting and analyzing parsing results"""

    def __init__(self):
        self.results = {
            "session_info": {
                "timestamp": datetime.now().isoformat(),
                "session_id": f"session_{int(time.time())}",
                "total_tests": 0,
                "successful_tests": 0,
                "failed_tests": 0,
            },
            "tests": {},
            "analysis": {"methods_usage": {}, "performance": {}, "elements_found": {}},
        }

    def add_test_result(self, test_name: str, url: str, result: dict, duration: float):
        """Add test result"""
        self.results["session_info"]["total_tests"] += 1

        # Determine success
        is_successful = result.get("data") and result["data"].get("status") == "success"

        if is_successful:
            self.results["session_info"]["successful_tests"] += 1
        else:
            self.results["session_info"]["failed_tests"] += 1

        # Save detailed result
        test_result = {
            "url": url,
            "duration": duration,
            "success": is_successful,
            "method_used": result.get("successful_method"),
            "methods_tried": result.get("methods_tried", []),
            "timestamp": datetime.now().isoformat(),
            "raw_result": result,
        }

        # Analyze data if parsing successful
        if is_successful:
            data = result["data"]
            test_result["analysis"] = {
                "page_size": data.get("page_size", 0),
                "title": data.get("basic_info", {}).get("title"),
                "domain": data.get("basic_info", {}).get("domain"),
                "elements_count": {
                    "forms": len(data.get("elements", {}).get("forms", [])),
                    "buttons": len(data.get("elements", {}).get("buttons", [])),
                    "links": len(data.get("elements", {}).get("links", [])),
                    "inputs": len(data.get("elements", {}).get("inputs", [])),
                    "navigation": len(data.get("elements", {}).get("navigation", [])),
                },
                "api_endpoints": len(data.get("api_endpoints", [])),
            }

            # Update general statistics
            method = result.get("successful_method")
            if method:
                self.results["analysis"]["methods_usage"][method] = (
                    self.results["analysis"]["methods_usage"].get(method, 0) + 1
                )

        self.results["tests"][test_name] = test_result

    def save_results(self, filename: str = None):
        """Save results to JSON file via DataManager"""
        try:
            # Use DataManager for saving
            saved_path = data_manager.save_parsing_results(self.results, filename)
            print_status("save", f"Results saved to {saved_path}")

            # Also create CSV export
            csv_path = data_manager.export_to_csv(self.results)
            print_status("save", f"CSV export created: {csv_path}")

            return str(saved_path)
        except Exception as e:
            print(f"[ERROR] Save error: {e}")
            return None

    def print_summary(self):
        """Print brief summary"""
        session = self.results["session_info"]
        print(f"\n[SUMMARY] Session: {session['session_id']}")
        print(f"[SUMMARY] Total tests: {session['total_tests']}")
        print(f"[SUMMARY] Successful: {session['successful_tests']}")
        print(f"[SUMMARY] Failed: {session['failed_tests']}")

        if session["total_tests"] > 0:
            success_rate = (session["successful_tests"] / session["total_tests"]) * 100
            print(f"[SUMMARY] Success rate: {success_rate:.1f}%")

        # Methods statistics
        methods = self.results["analysis"]["methods_usage"]
        if methods:
            print(f"[METHODS] Used methods:")
            for method, count in methods.items():
                print(f"  - {method}: {count} times")


def test_site(
    collector: ParsingResultsCollector, name: str, url: str, parse_level: str = "medium"
):
    """Test single site with results saving"""
    print(f"\n[TEST] {name} ({url})...")

    start_time = time.time()

    try:
        parser = StealthWebParser(headless=True)
        result = parser.parse_with_multiple_methods(url, parse_level)

        duration = time.time() - start_time
        collector.add_test_result(name, url, result, duration)

        if result.get("data") and result["data"].get("status") == "success":
            print(
                f"[OK] {name} - Method: {result.get('successful_method')} ({duration:.2f}s)"
            )

            # Show basic information
            basic_info = result["data"].get("basic_info", {})
            title = basic_info.get("title", "No title")
            print(f"[INFO] Title: {title}")

            # Elements statistics
            elements = result["data"].get("elements", {})
            forms = len(elements.get("forms", []))
            buttons = len(elements.get("buttons", []))
            links = len(elements.get("links", []))

            print(f"[ELEMENTS] Forms: {forms}, Buttons: {buttons}, Links: {links}")

            return True
        else:
            error = result.get("error", "Unknown error")
            print(f"[FAIL] {name} - {error}")
            return False

    except Exception as e:
        duration = time.time() - start_time
        error_result = {"error": str(e), "status": "failed"}
        collector.add_test_result(name, url, error_result, duration)
        print(f"[ERROR] {name} - {e}")
        return False


def main():
    print_header("STEALTH PARSER TEST WITH RESULTS SAVING", 60)

    collector = ParsingResultsCollector()

    # List of sites for testing
    test_sites = [
        ("httpbin_headers", "https://httpbin.org/headers", "basic"),
        ("httpbin_ip", "https://httpbin.org/ip", "basic"),
        ("example_com", "https://example.com/", "medium"),
        ("github_login", "https://github.com/login", "medium"),
        ("jsonplaceholder", "https://jsonplaceholder.typicode.com/", "medium"),
    ]

    print(f"[START] Running {len(test_sites)} tests...")

    # Execute tests
    for name, url, level in test_sites:
        test_site(collector, name, url, level)

    # Print summary
    collector.print_summary()

    # Save results
    filename = collector.save_results()

    print("\n" + "=" * 60)
    print("[DONE] Testing completed!")

    if filename:
        print(f"[INFO] Detailed results in file: {filename}")
        print("[INFO] File contains:")
        print("  - Detailed information about each test")
        print("  - Performance statistics")
        print("  - Analysis of found elements")
        print("  - Information about used methods")


if __name__ == "__main__":
    main()
