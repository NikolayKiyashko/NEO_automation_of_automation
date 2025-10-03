#!/usr/bin/env python3
"""
NEO Framework - Crawler Integration Manager
Integrate NEO-Crawler with other NEO services
"""

import requests
import asyncio
import json
from typing import Dict, List, Any, Optional
from datetime import datetime


class CrawlerIntegrationManager:
    """Manage integration between NEO-Crawler and other NEO services"""

    def __init__(
        self,
        crawler_url: str = "http://localhost:8005",
        parser_url: str = "http://localhost:8001",
        generator_url: str = "http://localhost:8002",
        ci_url: str = "http://localhost:8004",
    ):
        self.crawler_url = crawler_url
        self.parser_url = parser_url
        self.generator_url = generator_url
        self.ci_url = ci_url

    async def crawl_and_parse_website(
        self, start_url: str, max_pages: int = 10, stealth_mode: bool = True
    ) -> Dict[str, Any]:
        """Crawl website and parse each page with NEO-Parser"""
        print(f"[INTEGRATION] Starting crawl and parse: {start_url}")

        # Step 1: Start crawling
        crawl_id = await self._start_crawl(start_url, max_pages, stealth_mode)
        if not crawl_id:
            return {"error": "Failed to start crawl"}

        # Step 2: Wait for crawl completion
        crawl_results = await self._wait_for_crawl_completion(crawl_id)
        if not crawl_results:
            return {"error": "Crawl failed or timed out"}

        # Step 3: Parse each page with NEO-Parser
        parsed_pages = []
        for page in crawl_results.get("pages", []):
            if page.get("status_code") == 200:
                parsed_page = await self._parse_page_with_parser(page)
                if parsed_page:
                    parsed_pages.append(parsed_page)

        return {
            "crawl_results": crawl_results,
            "parsed_pages": parsed_pages,
            "total_pages_crawled": len(crawl_results.get("pages", [])),
            "total_pages_parsed": len(parsed_pages),
            "integration_status": "completed",
        }

    async def crawl_and_generate_tests(
        self,
        start_url: str,
        test_framework: str = "python_selenium",
        max_pages: int = 10,
    ) -> Dict[str, Any]:
        """Crawl website and generate tests with NEO-Generator"""
        print(f"[INTEGRATION] Starting crawl and test generation: {start_url}")

        # Step 1: Crawl website
        crawl_results = await self.crawl_and_parse_website(start_url, max_pages)
        if "error" in crawl_results:
            return crawl_results

        # Step 2: Generate tests for all forms and elements found
        test_generation_results = []
        for page in crawl_results["parsed_pages"]:
            if page.get("forms") or page.get("elements"):
                test_result = await self._generate_tests_for_page(page, test_framework)
                if test_result:
                    test_generation_results.append(test_result)

        return {
            "crawl_results": crawl_results["crawl_results"],
            "test_generation_results": test_generation_results,
            "total_tests_generated": len(test_generation_results),
            "integration_status": "completed",
        }

    async def crawl_and_ci_analysis(
        self, start_url: str, max_pages: int = 10
    ) -> Dict[str, Any]:
        """Crawl website and run CI analysis"""
        print(f"[INTEGRATION] Starting crawl and CI analysis: {start_url}")

        # Step 1: Crawl website
        crawl_results = await self.crawl_and_parse_website(start_url, max_pages)
        if "error" in crawl_results:
            return crawl_results

        # Step 2: Run CI analysis
        ci_analysis = await self._run_ci_analysis(crawl_results)

        return {
            "crawl_results": crawl_results["crawl_results"],
            "ci_analysis": ci_analysis,
            "integration_status": "completed",
        }

    async def _start_crawl(
        self, start_url: str, max_pages: int, stealth_mode: bool
    ) -> Optional[str]:
        """Start crawling process"""
        try:
            payload = {
                "start_url": start_url,
                "max_pages": max_pages,
                "stealth_mode": stealth_mode,
                "extract_forms": True,
                "extract_links": True,
                "extract_elements": True,
            }

            response = requests.post(f"{self.crawler_url}/crawl-website", json=payload)
            if response.status_code == 200:
                data = response.json()
                return data["crawl_id"]
            else:
                print(f"[ERROR] Failed to start crawl: {response.status_code}")
                return None
        except Exception as e:
            print(f"[ERROR] Crawl start error: {e}")
            return None

    async def _wait_for_crawl_completion(
        self, crawl_id: str, timeout: int = 300
    ) -> Optional[Dict[str, Any]]:
        """Wait for crawl completion and return results"""
        start_time = datetime.now()

        while (datetime.now() - start_time).total_seconds() < timeout:
            try:
                # Check status
                status_response = requests.get(
                    f"{self.crawler_url}/crawl-status/{crawl_id}"
                )
                if status_response.status_code == 200:
                    status_data = status_response.json()
                    status = status_data["status"]

                    if status == "completed":
                        # Get results
                        results_response = requests.get(
                            f"{self.crawler_url}/crawl-results/{crawl_id}"
                        )
                        if results_response.status_code == 200:
                            return results_response.json()
                    elif status == "failed":
                        print(
                            f"[ERROR] Crawl failed: {status_data.get('error', 'Unknown error')}"
                        )
                        return None

                    await asyncio.sleep(5)  # Wait 5 seconds before next check
                else:
                    print(f"[ERROR] Status check failed: {status_response.status_code}")
                    return None

            except Exception as e:
                print(f"[ERROR] Status check error: {e}")
                return None

        print("[ERROR] Crawl timeout")
        return None

    async def _parse_page_with_parser(
        self, page: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Parse page with NEO-Parser"""
        try:
            # Check if NEO-Parser is available
            health_response = requests.get(f"{self.parser_url}/health", timeout=5)
            if health_response.status_code != 200:
                print(
                    f"[WARNING] NEO-Parser not available, skipping parsing for {page['url']}"
                )
                return page

            # Parse the page
            payload = {
                "url": page["url"],
                "html_content": page.get("html_content", ""),
                "extract_forms": True,
                "extract_elements": True,
                "extract_links": True,
            }

            response = requests.post(f"{self.parser_url}/parse", json=payload)
            if response.status_code == 200:
                parsed_data = response.json()
                # Merge parsed data with original page data
                page.update(parsed_data)
                return page
            else:
                print(
                    f"[WARNING] Parser failed for {page['url']}: {response.status_code}"
                )
                return page

        except Exception as e:
            print(f"[WARNING] Parser error for {page['url']}: {e}")
            return page

    async def _generate_tests_for_page(
        self, page: Dict[str, Any], test_framework: str
    ) -> Optional[Dict[str, Any]]:
        """Generate tests for a page using NEO-Generator"""
        try:
            # Check if NEO-Generator is available
            health_response = requests.get(f"{self.generator_url}/health", timeout=5)
            if health_response.status_code != 200:
                print(
                    f"[WARNING] NEO-Generator not available, skipping test generation for {page['url']}"
                )
                return None

            # Generate tests
            payload = {
                "url": page["url"],
                "forms": page.get("forms", []),
                "elements": page.get("elements", []),
                "test_framework": test_framework,
                "test_type": "e2e",
            }

            response = requests.post(
                f"{self.generator_url}/generate-tests", json=payload
            )
            if response.status_code == 200:
                return response.json()
            else:
                print(
                    f"[WARNING] Test generation failed for {page['url']}: {response.status_code}"
                )
                return None

        except Exception as e:
            print(f"[WARNING] Test generation error for {page['url']}: {e}")
            return None

    async def _run_ci_analysis(self, crawl_results: Dict[str, Any]) -> Dict[str, Any]:
        """Run CI analysis on crawl results"""
        try:
            # Check if NEO-CI is available
            health_response = requests.get(f"{self.ci_url}/health", timeout=5)
            if health_response.status_code != 200:
                return {"error": "NEO-CI not available"}

            # Run analysis
            payload = {"crawl_results": crawl_results, "analysis_type": "comprehensive"}

            response = requests.post(f"{self.ci_url}/analyze", json=payload)
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"CI analysis failed: {response.status_code}"}

        except Exception as e:
            return {"error": f"CI analysis error: {e}"}

    def get_integration_status(self) -> Dict[str, Any]:
        """Get status of all integrated services"""
        status = {
            "crawler": self._check_service_health(self.crawler_url),
            "parser": self._check_service_health(self.parser_url),
            "generator": self._check_service_health(self.generator_url),
            "ci": self._check_service_health(self.ci_url),
        }

        available_services = [name for name, health in status.items() if health]
        status["available_services"] = available_services
        status["total_services"] = (
            len(status) - 2
        )  # Exclude available_services and total_services
        status["available_count"] = len(available_services)

        return status

    def _check_service_health(self, service_url: str) -> bool:
        """Check if a service is healthy"""
        try:
            response = requests.get(f"{service_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
