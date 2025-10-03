#!/usr/bin/env python3
"""
NEO Framework - Crawler Demo
Demonstrate NEO-Crawler capabilities
"""

import asyncio
import requests
import time
import json
from crawler import NEOWebCrawler


async def demo_direct_crawler():
    """Demo direct crawler usage"""
    print("=" * 60)
    print("NEO-CRAWLER DIRECT USAGE DEMO")
    print("=" * 60)

    # Initialize crawler
    crawler = NEOWebCrawler(
        max_pages=3, delay_range=(1, 2), follow_external=False, stealth_mode=True
    )

    print("Starting direct crawler...")
    print("Target: https://httpbin.org")
    print()

    try:
        # Crawl website
        results = await crawler.crawl_website("https://httpbin.org")

        print("CRAWL RESULTS:")
        print(f"  Status: {results['status']}")
        print(f"  Total Pages: {results['total_pages']}")
        print(f"  Total Forms: {results['total_forms']}")
        print(f"  Total Links: {results['total_links']}")
        print(f"  Duration: {results['statistics']['duration_seconds']:.2f} seconds")
        print(f"  Success Rate: {results['statistics']['success_rate']:.1f}%")

        print("\nPAGE DETAILS:")
        for i, page in enumerate(results["pages"], 1):
            print(f"  Page {i}: {page['url']}")
            print(f"    Title: {page.get('title', 'N/A')}")
            print(f"    Forms: {len(page.get('forms', []))}")
            print(f"    Links: {len(page.get('links', []))}")
            print(f"    Elements: {len(page.get('elements', []))}")
            print(f"    Load Time: {page.get('load_time', 0):.2f}s")
            if page.get("error"):
                print(f"    Error: {page['error']}")
            print()

        # Save results
        with open("demo_crawl_results.json", "w") as f:
            json.dump(results, f, indent=2)

        print("Results saved to: demo_crawl_results.json")

    except Exception as e:
        print(f"Demo failed: {e}")


def demo_api_crawler():
    """Demo API crawler usage"""
    print("=" * 60)
    print("NEO-CRAWLER API DEMO")
    print("=" * 60)

    base_url = "http://localhost:8005"

    # Check if crawler is running
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code != 200:
            print("ERROR: NEO-Crawler is not running on port 8005")
            print("Please start it with: python main.py")
            return
    except:
        print("ERROR: Cannot connect to NEO-Crawler on port 8005")
        print("Please start it with: python main.py")
        return

    print("NEO-Crawler is running!")
    print()

    # Start crawl
    print("Starting API crawl...")
    payload = {
        "start_url": "https://example.com",
        "max_pages": 2,
        "delay_range": [1, 2],
        "follow_external": False,
        "stealth_mode": True,
    }

    try:
        response = requests.post(f"{base_url}/crawl-website", json=payload)
        if response.status_code == 200:
            data = response.json()
            crawl_id = data["crawl_id"]
            print(f"Crawl started: {crawl_id}")

            # Wait for completion
            print("Waiting for completion...")
            while True:
                status_response = requests.get(f"{base_url}/crawl-status/{crawl_id}")
                if status_response.status_code == 200:
                    status_data = status_response.json()
                    status = status_data["status"]
                    progress = status_data.get("progress", 0)

                    print(f"Status: {status} - Progress: {progress}%")

                    if status == "completed":
                        print("Crawl completed!")
                        break
                    elif status == "failed":
                        print(
                            f"Crawl failed: {status_data.get('error', 'Unknown error')}"
                        )
                        return

                    time.sleep(2)
                else:
                    print("Failed to get status")
                    return

            # Get results
            print("Getting results...")
            results_response = requests.get(f"{base_url}/crawl-results/{crawl_id}")
            if results_response.status_code == 200:
                results = results_response.json()
                print(
                    f"Results: {results['total_pages']} pages, {results['total_forms']} forms, {results['total_links']} links"
                )

                # Save results
                with open("api_crawl_results.json", "w") as f:
                    json.dump(results, f, indent=2)

                print("API results saved to: api_crawl_results.json")
            else:
                print("Failed to get results")
        else:
            print(f"Failed to start crawl: {response.status_code}")
            print(response.text)

    except Exception as e:
        print(f"API demo failed: {e}")


async def main():
    """Main demo function"""
    print("NEO-CRAWLER DEMO")
    print("Choose demo mode:")
    print("1. Direct crawler usage")
    print("2. API crawler usage")
    print("3. Both")

    choice = input("Enter choice (1-3): ").strip()

    if choice == "1":
        await demo_direct_crawler()
    elif choice == "2":
        demo_api_crawler()
    elif choice == "3":
        await demo_direct_crawler()
        print("\n" + "=" * 60 + "\n")
        demo_api_crawler()
    else:
        print("Invalid choice")


if __name__ == "__main__":
    asyncio.run(main())
