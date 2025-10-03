#!/usr/bin/env python3
"""
NEO Framework - Crawler Test Script
Test the NEO-Crawler functionality
"""

import asyncio
import requests
import time
import json
from typing import Dict, Any

# Test configuration
CRAWLER_URL = "http://localhost:8005"
TEST_URLS = [
    "https://httpbin.org",
    "https://example.com",
    "https://httpbin.org/forms/post",
]


class CrawlerTester:
    """Test NEO-Crawler functionality"""

    def __init__(self, base_url: str = CRAWLER_URL):
        self.base_url = base_url
        self.test_results = []

    def test_health_check(self) -> bool:
        """Test health check endpoint"""
        print("[TEST] Testing health check...")
        try:
            response = requests.get(f"{self.base_url}/health", timeout=10)
            if response.status_code == 200:
                data = response.json()
                print(f"[PASS] Health check successful: {data['status']}")
                return True
            else:
                print(f"[FAIL] Health check failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"[ERROR] Health check error: {e}")
            return False

    def test_crawl_website(self, url: str) -> str:
        """Test website crawling"""
        print(f"[TEST] Testing website crawl: {url}")
        try:
            payload = {
                "start_url": url,
                "max_pages": 5,
                "delay_range": [1, 2],
                "follow_external": False,
                "stealth_mode": True,
                "extract_forms": True,
                "extract_links": True,
                "extract_elements": True,
            }

            response = requests.post(
                f"{self.base_url}/crawl-website", json=payload, timeout=30
            )

            if response.status_code == 200:
                data = response.json()
                crawl_id = data["crawl_id"]
                print(f"[PASS] Crawl started successfully: {crawl_id}")
                return crawl_id
            else:
                print(f"[FAIL] Crawl start failed: {response.status_code}")
                print(f"Response: {response.text}")
                return None

        except Exception as e:
            print(f"[ERROR] Crawl start error: {e}")
            return None

    def test_crawl_pages(self, urls: list) -> str:
        """Test specific pages crawling"""
        print(f"[TEST] Testing pages crawl: {len(urls)} pages")
        try:
            payload = {
                "pages": urls,
                "max_pages": len(urls),
                "delay_range": [1, 2],
                "follow_external": False,
                "stealth_mode": True,
                "extract_forms": True,
                "extract_links": True,
                "extract_elements": True,
            }

            response = requests.post(
                f"{self.base_url}/crawl-pages", json=payload, timeout=30
            )

            if response.status_code == 200:
                data = response.json()
                crawl_id = data["crawl_id"]
                print(f"[PASS] Pages crawl started successfully: {crawl_id}")
                return crawl_id
            else:
                print(f"[FAIL] Pages crawl start failed: {response.status_code}")
                print(f"Response: {response.text}")
                return None

        except Exception as e:
            print(f"[ERROR] Pages crawl start error: {e}")
            return None

    def wait_for_completion(self, crawl_id: str, timeout: int = 300) -> bool:
        """Wait for crawl completion"""
        print(f"[TEST] Waiting for crawl completion: {crawl_id}")
        start_time = time.time()

        while time.time() - start_time < timeout:
            try:
                response = requests.get(f"{self.base_url}/crawl-status/{crawl_id}")
                if response.status_code == 200:
                    data = response.json()
                    status = data["status"]
                    progress = data.get("progress", 0)

                    print(f"[STATUS] {status} - Progress: {progress}%")

                    if status == "completed":
                        print("[PASS] Crawl completed successfully")
                        return True
                    elif status == "failed":
                        error = data.get("error", "Unknown error")
                        print(f"[FAIL] Crawl failed: {error}")
                        return False

                    time.sleep(5)  # Wait 5 seconds before next check
                else:
                    print(f"[ERROR] Status check failed: {response.status_code}")
                    return False

            except Exception as e:
                print(f"[ERROR] Status check error: {e}")
                return False

        print("[TIMEOUT] Crawl did not complete within timeout")
        return False

    def test_get_results(self, crawl_id: str) -> Dict[str, Any]:
        """Test getting crawl results"""
        print(f"[TEST] Getting crawl results: {crawl_id}")
        try:
            response = requests.get(f"{self.base_url}/crawl-results/{crawl_id}")

            if response.status_code == 200:
                data = response.json()
                print(f"[PASS] Results retrieved successfully")
                print(f"  - Total pages: {data.get('total_pages', 0)}")
                print(f"  - Total forms: {data.get('total_forms', 0)}")
                print(f"  - Total links: {data.get('total_links', 0)}")
                return data
            else:
                print(f"[FAIL] Results retrieval failed: {response.status_code}")
                return None

        except Exception as e:
            print(f"[ERROR] Results retrieval error: {e}")
            return None

    def test_list_jobs(self) -> bool:
        """Test listing crawl jobs"""
        print("[TEST] Testing job listing...")
        try:
            response = requests.get(f"{self.base_url}/crawl-jobs")

            if response.status_code == 200:
                data = response.json()
                print(
                    f"[PASS] Jobs listed successfully: {data.get('total_jobs', 0)} jobs"
                )
                return True
            else:
                print(f"[FAIL] Job listing failed: {response.status_code}")
                return False

        except Exception as e:
            print(f"[ERROR] Job listing error: {e}")
            return False

    def run_comprehensive_test(self) -> Dict[str, Any]:
        """Run comprehensive crawler test"""
        print("=" * 60)
        print("NEO-CRAWLER COMPREHENSIVE TEST")
        print("=" * 60)

        results = {
            "health_check": False,
            "website_crawl": False,
            "pages_crawl": False,
            "results_retrieval": False,
            "job_listing": False,
            "total_tests": 5,
            "passed_tests": 0,
            "failed_tests": 0,
        }

        # Test 1: Health Check
        results["health_check"] = self.test_health_check()
        if results["health_check"]:
            results["passed_tests"] += 1
        else:
            results["failed_tests"] += 1

        print()

        # Test 2: Website Crawling
        crawl_id = self.test_crawl_website(TEST_URLS[0])
        if crawl_id:
            if self.wait_for_completion(crawl_id, timeout=120):
                results_data = self.test_get_results(crawl_id)
                if results_data:
                    results["website_crawl"] = True
                    results["passed_tests"] += 1
                else:
                    results["failed_tests"] += 1
            else:
                results["failed_tests"] += 1
        else:
            results["failed_tests"] += 1

        print()

        # Test 3: Pages Crawling
        pages_crawl_id = self.test_crawl_pages(TEST_URLS[:2])
        if pages_crawl_id:
            if self.wait_for_completion(pages_crawl_id, timeout=120):
                results_data = self.test_get_results(pages_crawl_id)
                if results_data:
                    results["pages_crawl"] = True
                    results["passed_tests"] += 1
                else:
                    results["failed_tests"] += 1
            else:
                results["failed_tests"] += 1
        else:
            results["failed_tests"] += 1

        print()

        # Test 4: Job Listing
        results["job_listing"] = self.test_list_jobs()
        if results["job_listing"]:
            results["passed_tests"] += 1
        else:
            results["failed_tests"] += 1

        print()

        # Calculate success rate
        success_rate = (results["passed_tests"] / results["total_tests"]) * 100

        # Print summary
        print("=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {results['total_tests']}")
        print(f"Passed: {results['passed_tests']}")
        print(f"Failed: {results['failed_tests']}")
        print(f"Success Rate: {success_rate:.1f}%")

        if success_rate >= 80:
            print("[RESULT] CRAWLER TEST PASSED - Ready for production!")
        elif success_rate >= 60:
            print("[RESULT] CRAWLER TEST PARTIAL - Some issues detected")
        else:
            print("[RESULT] CRAWLER TEST FAILED - Significant issues require attention")

        return results


def main():
    """Main test function"""
    print("Starting NEO-Crawler Test Suite...")
    print("Make sure NEO-Crawler is running on port 8005")
    print()

    tester = CrawlerTester()
    results = tester.run_comprehensive_test()

    # Save results
    with open("crawler_test_results.json", "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nTest results saved to: crawler_test_results.json")

    return 0 if results["passed_tests"] >= 4 else 1


if __name__ == "__main__":
    exit(main())
