#!/usr/bin/env python3
"""
NEO Framework - Test Results Management Script
Comprehensive script for managing test results and reports
"""

import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime
from test_results_manager import TestResultsManager


def main():
    """Main entry point for test results management"""
    parser = argparse.ArgumentParser(
        description="NEO Framework - Test Results Management",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python manage_results.py organize                    # Organize all test results
  python manage_results.py summary                    # Show summary of all results
  python manage_results.py analyze                    # Analyze all test results
  python manage_results.py analyze --category comprehensive  # Analyze specific category
  python manage_results.py cleanup --days 7           # Clean up old results
  python manage_results.py archive                    # Create archive
  python manage_results.py report                     # Generate comprehensive report
  python manage_results.py status                     # Show current status
        """,
    )

    parser.add_argument(
        "command",
        choices=[
            "organize",
            "summary",
            "analyze",
            "cleanup",
            "archive",
            "report",
            "status",
        ],
        help="Command to execute",
    )

    parser.add_argument("--category", help="Specific category to analyze")
    parser.add_argument(
        "--days", type=int, default=30, help="Days for cleanup (default: 30)"
    )
    parser.add_argument("--output", help="Output file for report")
    parser.add_argument(
        "--source", default=".", help="Source directory for organize (default: current)"
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")

    args = parser.parse_args()

    # Initialize results manager
    manager = TestResultsManager()

    try:
        if args.command == "organize":
            print("[ORGANIZE] Organizing test results...")
            organized = manager.organize_results(args.source)

            if args.verbose:
                print(f"[FILES] Organized {sum(organized.values())} files:")
                for category, count in organized.items():
                    if count > 0:
                        print(f"   [CATEGORY] {category}: {count} files")
            else:
                print(
                    f"[SUCCESS] Organized {sum(organized.values())} files into categories"
                )

        elif args.command == "summary":
            print("[SUMMARY] Generating summary...")
            summary = manager.generate_summary()

            print(f"[TOTAL] Total files: {summary['total_files']}")
            print("[CATEGORIES] Categories:")
            for category, data in summary["categories"].items():
                if data["file_count"] > 0:
                    print(f"   [CATEGORY] {category}: {data['file_count']} files")

            if summary["latest_results"]:
                print("\n[LATEST] Latest results:")
                for category, info in summary["latest_results"].items():
                    print(f"   [FILE] {category}: {info['file']} ({info['modified']})")

        elif args.command == "analyze":
            print("[ANALYZE] Analyzing test results...")
            analysis = manager.analyze_results(args.category)

            print(f"[RESULTS] Analysis Results:")
            print(f"   Total tests: {analysis['total_tests']}")
            print(f"   Passed: {analysis['passed_tests']}")
            print(f"   Failed: {analysis['failed_tests']}")
            print(f"   Success rate: {analysis['success_rate']:.1f}%")

            if args.category:
                cat_data = analysis["categories"].get(args.category, {})
                if cat_data:
                    print(f"\n[CATEGORY] {args.category.upper()} Analysis:")
                    print(f"   Files analyzed: {cat_data.get('files_analyzed', 0)}")
                    print(f"   Success rate: {cat_data.get('success_rate', 0):.1f}%")
            else:
                print("\n[BREAKDOWN] Category Breakdown:")
                for category, cat_data in analysis["categories"].items():
                    if cat_data.get("files_analyzed", 0) > 0:
                        print(
                            f"   {category}: {cat_data.get('success_rate', 0):.1f}% success rate"
                        )

        elif args.command == "cleanup":
            print(f"[CLEANUP] Cleaning up results older than {args.days} days...")
            cleaned = manager.cleanup_old_results(args.days)
            print(f"[SUCCESS] Cleaned up {cleaned} files")

        elif args.command == "archive":
            print("[ARCHIVE] Creating archive...")
            archive_path = manager.archive_results()
            print(f"[SUCCESS] Archive created: {archive_path}")

        elif args.command == "report":
            print("[REPORT] Generating comprehensive report...")
            report_path = manager.generate_report(args.output)
            print(f"[SUCCESS] Report generated: {report_path}")

            # Show report summary
            with open(report_path, "r") as f:
                report_data = json.load(f)

            print(f"\n[SUMMARY] Report Summary:")
            print(f"   Generated: {report_data['generated_at']}")
            print(f"   Total files: {report_data['summary']['total_files']}")
            print(f"   Total tests: {report_data['analysis']['total_tests']}")
            print(f"   Success rate: {report_data['analysis']['success_rate']:.1f}%")

            if report_data["recommendations"]:
                print(f"\n[RECOMMENDATIONS] Recommendations:")
                for i, rec in enumerate(report_data["recommendations"], 1):
                    print(f"   {i}. {rec}")

        elif args.command == "status":
            print("[STATUS] Test Results Status")
            print("=" * 50)

            summary = manager.generate_summary()
            analysis = manager.analyze_results()

            print(f"[FILES] Total files: {summary['total_files']}")
            print(f"[TESTS] Total tests: {analysis['total_tests']}")
            print(f"[SUCCESS] Success rate: {analysis['success_rate']:.1f}%")

            print(f"\n[CATEGORIES] Categories:")
            for category, data in summary["categories"].items():
                if data["file_count"] > 0:
                    cat_analysis = analysis["categories"].get(category, {})
                    success_rate = cat_analysis.get("success_rate", 0)
                    print(
                        f"   [CATEGORY] {category}: {data['file_count']} files ({success_rate:.1f}% success)"
                    )

            # Check for recent activity
            recent_files = 0
            cutoff_time = datetime.now().timestamp() - (24 * 60 * 60)  # 24 hours ago

            for subdir in manager.subdirs.values():
                for file_path in subdir.glob("*"):
                    if file_path.is_file() and file_path.stat().st_mtime > cutoff_time:
                        recent_files += 1

            print(
                f"\n[ACTIVITY] Recent activity: {recent_files} files in last 24 hours"
            )

            if recent_files == 0:
                print("   [TIP] No recent test activity. Consider running tests.")
            elif recent_files > 10:
                print(
                    "   [WARNING] High test activity. Consider archiving old results."
                )
            else:
                print("   [OK] Normal test activity level.")

    except Exception as e:
        print(f"[ERROR] Error: {e}")
        if args.verbose:
            import traceback

            traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
