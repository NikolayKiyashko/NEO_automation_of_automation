#!/usr/bin/env python3
"""
CLI для управления данными NEO Parser
"""

import argparse
import json
from pathlib import Path
from data_manager import data_manager


def show_stats():
    """Show storage statistics"""
    stats = data_manager.get_stats()

    print("[STATS] STORAGE STATISTICS")
    print("=" * 50)
    print(f"Base path: {stats['base_path']}")
    print(f"Total size: {stats['total_size_mb']} MB")
    print()

    print("[DETAILS] DETAILED STATISTICS:")
    for category, info in stats.items():
        if category in ["base_path", "total_size_mb"]:
            continue

        print(f"  {category.upper()}:")
        print(f"    Files: {info['count']}")
        print(f"    Size: {info['size_mb']} MB")
    print()


def list_sessions(limit: int = 10):
    """Show recent sessions"""
    sessions_path = data_manager.base_path / "parsing_results" / "sessions"

    print(f"[SESSIONS] LAST {limit} SESSIONS")
    print("=" * 50)

    # Collect all JSON files from all dates
    session_files = []
    for date_dir in sessions_path.iterdir():
        if date_dir.is_dir():
            for json_file in date_dir.glob("*.json"):
                session_files.append(json_file)

    # Sort by modification time
    session_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)

    for i, session_file in enumerate(session_files[:limit]):
        try:
            with open(session_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            session_info = data.get("session_info", {})
            tests_count = session_info.get("total_tests", 0)
            success_count = session_info.get("successful_tests", 0)
            timestamp = session_info.get("timestamp", "")

            success_rate = (success_count / tests_count * 100) if tests_count > 0 else 0

            print(f"{i+1:2d}. {session_file.name}")
            print(f"    Date: {timestamp[:19]}")
            print(
                f"    Tests: {tests_count}, Successful: {success_count} ({success_rate:.1f}%)"
            )
            print(f"    Path: {session_file}")
            print()

        except Exception as e:
            print(f"{i+1:2d}. {session_file.name} - Read error: {e}")


def show_session_details(session_file: str):
    """Show session details"""
    session_path = Path(session_file)

    if not session_path.exists():
        # Try to find file in data structure
        if not session_path.is_absolute():
            sessions_path = data_manager.base_path / "parsing_results" / "sessions"
            # Search file in all subdirectories
            for date_dir in sessions_path.iterdir():
                if date_dir.is_dir():
                    potential_file = date_dir / session_file
                    if potential_file.exists():
                        session_path = potential_file
                        break

    if not session_path.exists():
        print(f"[ERROR] Session file not found: {session_file}")
        return

    try:
        with open(session_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        session_info = data.get("session_info", {})
        tests = data.get("tests", {})

        print(f"[SESSION] SESSION DETAILS: {session_path.name}")
        print("=" * 50)
        print(f"Session ID: {session_info.get('session_id')}")
        print(f"Time: {session_info.get('timestamp')}")
        print(f"Total tests: {session_info.get('total_tests')}")
        print(f"Successful: {session_info.get('successful_tests')}")
        print(f"Failed: {session_info.get('failed_tests')}")
        print()

        print("[TESTS] TEST RESULTS:")
        for test_name, test_data in tests.items():
            status = "[OK]" if test_data.get("success") else "[FAIL]"
            method = test_data.get("method_used", "N/A")
            duration = test_data.get("duration", 0)

            print(f"  {status} {test_name}")
            print(f"     URL: {test_data.get('url')}")
            print(f"     Method: {method}, Time: {duration:.2f}s")

            if test_data.get("success") and test_data.get("analysis"):
                analysis = test_data["analysis"]
                elements = analysis.get("elements_count", {})
                print(
                    f"     Elements: Forms={elements.get('forms', 0)}, "
                    f"Buttons={elements.get('buttons', 0)}, "
                    f"Links={elements.get('links', 0)}"
                )
            print()

    except Exception as e:
        print(f"[ERROR] Session read error: {e}")


def cleanup_old_data(days: int = 30, dry_run: bool = False):
    """Clean old data"""
    print(f"[CLEANUP] CLEANING DATA OLDER THAN {days} DAYS")
    print("=" * 50)

    if dry_run:
        print("[WARNING] SIMULATION MODE - files will not be deleted")
        print()

    # Show statistics before cleanup
    stats_before = data_manager.get_stats()
    print(f"Before cleanup: {stats_before['total_size_mb']} MB")

    if not dry_run:
        data_manager.cleanup_old_files(days)

        # Show statistics after cleanup
        stats_after = data_manager.get_stats()
        freed_mb = stats_before["total_size_mb"] - stats_after["total_size_mb"]
        print(f"After cleanup: {stats_after['total_size_mb']} MB")
        print(f"Freed: {freed_mb:.2f} MB")
    else:
        print("Use --no-dry-run for actual deletion")


def export_session_csv(session_file: str, output_file: str = None):
    """Export session to CSV"""
    session_path = Path(session_file)

    if not session_path.exists():
        # Try to find file in data structure
        if not session_path.is_absolute():
            sessions_path = data_manager.base_path / "parsing_results" / "sessions"
            for date_dir in sessions_path.iterdir():
                if date_dir.is_dir():
                    potential_file = date_dir / session_file
                    if potential_file.exists():
                        session_path = potential_file
                        break

    if not session_path.exists():
        print(f"[ERROR] Файл сессии не найден: {session_file}")
        return

    try:
        with open(session_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Use DataManager for export
        csv_path = data_manager.export_to_csv(data, output_file)
        print(f"[SUCCESS] CSV export created: {csv_path}")

    except Exception as e:
        print(f"[ERROR] Export error: {e}")


def main():
    parser = argparse.ArgumentParser(description="NEO Parser Data Management")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Statistics
    stats_parser = subparsers.add_parser("stats", help="Show storage statistics")

    # Session list
    list_parser = subparsers.add_parser("list", help="Show recent sessions")
    list_parser.add_argument(
        "--limit", type=int, default=10, help="Number of sessions to show"
    )

    # Session details
    show_parser = subparsers.add_parser("show", help="Show session details")
    show_parser.add_argument("session_file", help="Session file")

    # Cleanup
    cleanup_parser = subparsers.add_parser("cleanup", help="Clean old data")
    cleanup_parser.add_argument("--days", type=int, default=30, help="Days to keep")
    cleanup_parser.add_argument(
        "--no-dry-run", action="store_true", help="Actually delete files"
    )

    # Export
    export_parser = subparsers.add_parser("export", help="Export session to CSV")
    export_parser.add_argument("session_file", help="Session file")
    export_parser.add_argument("--output", help="Output CSV file")

    args = parser.parse_args()

    if args.command == "stats":
        show_stats()
    elif args.command == "list":
        list_sessions(args.limit)
    elif args.command == "show":
        show_session_details(args.session_file)
    elif args.command == "cleanup":
        cleanup_old_data(args.days, not args.no_dry_run)
    elif args.command == "export":
        export_session_csv(args.session_file, args.output)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
