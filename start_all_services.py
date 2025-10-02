#!/usr/bin/env python3
"""
NEO Framework v2.0 - Start All Services
Purpose: Start all NEO services in background mode
"""

import subprocess
import sys
import time
import os
import signal
from pathlib import Path


def start_service(service_name, service_dir, port):
    """Start a service in background"""
    print(f"Starting {service_name} on port {port}...")

    try:
        # Change to service directory and start
        env = os.environ.copy()
        env["PYTHONPATH"] = str(Path.cwd())

        process = subprocess.Popen(
            [sys.executable, "main.py"],
            cwd=service_dir,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0,
        )

        # Give it a moment to start
        time.sleep(2)

        # Check if it's still running
        if process.poll() is None:
            print(f"[OK] {service_name} started successfully (PID: {process.pid})")
            return process
        else:
            stdout, stderr = process.communicate()
            print(f"[FAIL] {service_name} failed to start")
            if stderr:
                print(f"  Error: {stderr.decode()[:200]}...")
            return None

    except Exception as e:
        print(f"[FAIL] Failed to start {service_name}: {str(e)}")
        return None


def main():
    """Main function"""
    print("NEO Framework v2.0 - Starting All Services")
    print("=" * 50)

    # Activate virtual environment
    venv_path = Path("venv/Scripts/activate")
    if venv_path.exists():
        print("Virtual environment detected")

    # Services to start
    services = [
        ("NEO-Core", "neo-core", 8000),
        ("NEO-Parser", "neo-parser", 8001),
        ("NEO-Generator", "neo-generator", 8002),
        ("NEO-Runner", "neo-runner", 8003),
        ("NEO-CI", "neo-ci", 8004),
    ]

    started_processes = []

    for service_name, service_dir, port in services:
        if Path(service_dir).exists():
            process = start_service(service_name, service_dir, port)
            if process:
                started_processes.append((service_name, process))
        else:
            print(f"[FAIL] {service_name} directory not found: {service_dir}")

    print(f"\nStarted {len(started_processes)} out of {len(services)} services")

    if started_processes:
        print("\nServices started successfully!")
        print("You can now run tests:")
        print("  python simple_quick_test_ascii.py")
        print("  python testing_scripts/comprehensive_test.py")
        print("\nTo stop services, press Ctrl+C or run:")
        print("  taskkill /f /im python.exe  # Windows")

        # Save PIDs for later cleanup
        with open("service_pids.txt", "w") as f:
            for service_name, process in started_processes:
                f.write(f"{service_name}:{process.pid}\n")

        print(f"\nService PIDs saved to service_pids.txt")

    else:
        print("\nNo services were started successfully!")
        return 1

    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
