#!/usr/bin/env python3
"""
Simple service starter
"""

import subprocess
import sys
import time
import os
from pathlib import Path


def start_service(name, port, service_path):
    """Start a service"""
    print(f"Starting {name} on port {port}...")
    print(f"  Path: {service_path}")

    cmd = [
        sys.executable,
        "-m",
        "uvicorn",
        "main:app",
        "--host",
        "0.0.0.0",
        "--port",
        str(port),
        "--reload",
    ]

    try:
        process = subprocess.Popen(cmd, cwd=service_path)
        print(f"  Started {name} with PID: {process.pid}")
        return process
    except Exception as e:
        print(f"  Failed to start {name}: {e}")
        return None


def main():
    """Start services"""
    print("Starting NEO Services")
    print("=" * 40)

    # Get current directory
    current_dir = Path.cwd()
    print(f"Current directory: {current_dir}")

    # Service paths
    services = [
        ("NEO-Core", 8000, current_dir / "local_services" / "neo-core"),
        ("NEO-Generator", 8002, current_dir / "local_services" / "neo-generator"),
    ]

    processes = []

    for name, port, service_path in services:
        if service_path.exists():
            process = start_service(name, port, service_path)
            if process:
                processes.append((name, process))
            time.sleep(3)
        else:
            print(f"Path not found: {service_path}")

    if processes:
        print(f"\nStarted {len(processes)} services!")
        print("Press Ctrl+C to stop all services")

        try:
            # Wait for all processes
            for name, process in processes:
                process.wait()
        except KeyboardInterrupt:
            print("\nStopping services...")
            for name, process in processes:
                print(f"Stopping {name}...")
                process.terminate()
    else:
        print("No services started!")


if __name__ == "__main__":
    main()
