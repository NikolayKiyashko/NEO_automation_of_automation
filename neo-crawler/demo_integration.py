#!/usr/bin/env python3
"""
NEO Framework - Crawler Integration Demo
Demonstrate integration between NEO-Crawler and other services
"""

import asyncio
import json
from integration_manager import CrawlerIntegrationManager


async def demo_integration_status():
    """Demo integration status check"""
    print("=" * 60)
    print("NEO-CRAWLER INTEGRATION STATUS")
    print("=" * 60)

    integration = CrawlerIntegrationManager()
    status = integration.get_integration_status()

    print(f"Available Services: {status['available_count']}/{status['total_services']}")
    print()

    for service, health in status.items():
        if service not in ["available_services", "total_services", "available_count"]:
            status_icon = "[OK]" if health else "[FAIL]"
            print(
                f"{status_icon} {service.upper()}: {'Available' if health else 'Not Available'}"
            )

    print()
    if status["available_count"] > 0:
        print("Ready for integration testing!")
    else:
        print("No services available for integration.")

    return status


async def demo_crawl_and_parse():
    """Demo crawl and parse integration"""
    print("\n" + "=" * 60)
    print("CRAWL + PARSE INTEGRATION DEMO")
    print("=" * 60)

    integration = CrawlerIntegrationManager()

    # Check if services are available
    status = integration.get_integration_status()
    if not status["crawler"]:
        print("[FAIL] NEO-Crawler not available")
        return
    if not status["parser"]:
        print("[FAIL] NEO-Parser not available")
        return

    print("[OK] Both services available, starting integration...")

    try:
        # Test with a simple website
        result = await integration.crawl_and_parse_website(
            start_url="https://example.com",
            max_pages=2,
            stealth_mode=False,  # Disable stealth for demo
        )

        if "error" in result:
            print(f"[FAIL] Integration failed: {result['error']}")
        else:
            print("[OK] Integration successful!")
            print(f"  - Pages crawled: {result['total_pages_crawled']}")
            print(f"  - Pages parsed: {result['total_pages_parsed']}")

            # Save results
            with open("integration_crawl_parse_results.json", "w") as f:
                json.dump(result, f, indent=2)
            print("  - Results saved to: integration_crawl_parse_results.json")

    except Exception as e:
        print(f"[ERROR] Integration error: {e}")


async def demo_crawl_and_generate():
    """Demo crawl and test generation integration"""
    print("\n" + "=" * 60)
    print("CRAWL + TEST GENERATION INTEGRATION DEMO")
    print("=" * 60)

    integration = CrawlerIntegrationManager()

    # Check if services are available
    status = integration.get_integration_status()
    if not status["crawler"]:
        print("[FAIL] NEO-Crawler not available")
        return
    if not status["generator"]:
        print("[FAIL] NEO-Generator not available")
        return

    print("[OK] Both services available, starting integration...")

    try:
        # Test with a form-heavy website
        result = await integration.crawl_and_generate_tests(
            start_url="https://httpbin.org/forms/post",
            test_framework="python_selenium",
            max_pages=1,
        )

        if "error" in result:
            print(f"[FAIL] Integration failed: {result['error']}")
        else:
            print("[OK] Integration successful!")
            print(
                f"  - Pages crawled: {result['crawl_results']['total_pages_crawled']}"
            )
            print(f"  - Tests generated: {result['total_tests_generated']}")

            # Save results
            with open("integration_crawl_generate_results.json", "w") as f:
                json.dump(result, f, indent=2)
            print("  - Results saved to: integration_crawl_generate_results.json")

    except Exception as e:
        print(f"[ERROR] Integration error: {e}")


async def demo_full_integration():
    """Demo full integration with all services"""
    print("\n" + "=" * 60)
    print("FULL INTEGRATION DEMO")
    print("=" * 60)

    integration = CrawlerIntegrationManager()

    # Check if all services are available
    status = integration.get_integration_status()
    available_services = status["available_services"]

    print(f"Available services: {', '.join(available_services)}")

    if "crawler" not in available_services:
        print("[FAIL] NEO-Crawler not available - cannot run full integration")
        return

    if len(available_services) < 2:
        print("[WARNING] Only crawler available - running basic crawl only")
        try:
            result = await integration.crawl_and_parse_website(
                start_url="https://example.com", max_pages=1, stealth_mode=False
            )
            print("[OK] Basic crawl completed")
        except Exception as e:
            print(f"[ERROR] Basic crawl failed: {e}")
        return

    print("[OK] Multiple services available, running full integration...")

    try:
        # Run full integration
        result = await integration.crawl_and_ci_analysis(
            start_url="https://example.com", max_pages=2
        )

        if "error" in result:
            print(f"[FAIL] Full integration failed: {result['error']}")
        else:
            print("[OK] Full integration successful!")
            print(
                f"  - Pages crawled: {result['crawl_results']['total_pages_crawled']}"
            )
            print(f"  - Pages parsed: {result['crawl_results']['total_pages_parsed']}")
            print(
                f"  - CI analysis: {'Completed' if 'error' not in result['ci_analysis'] else 'Failed'}"
            )

            # Save results
            with open("full_integration_results.json", "w") as f:
                json.dump(result, f, indent=2)
            print("  - Results saved to: full_integration_results.json")

    except Exception as e:
        print(f"[ERROR] Full integration error: {e}")


async def main():
    """Main demo function"""
    print("NEO-CRAWLER INTEGRATION DEMO")
    print("This demo shows how NEO-Crawler integrates with other NEO services")
    print()

    # Check integration status
    await demo_integration_status()

    # Run integration demos
    await demo_crawl_and_parse()
    await demo_crawl_and_generate()
    await demo_full_integration()

    print("\n" + "=" * 60)
    print("INTEGRATION DEMO COMPLETED")
    print("=" * 60)
    print("Check the generated JSON files for detailed results.")


if __name__ == "__main__":
    asyncio.run(main())
