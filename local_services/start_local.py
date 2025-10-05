#!/usr/bin/env python3
"""
Start local NEO services
"""

import subprocess
import sys
import time
from pathlib import Path


def start_service(name, port, directory):
    """Start a local service"""
    print(f" Starting {name} on port {port}...")

    # Get the full path to the service directory
    service_path = Path(__file__).parent / directory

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

    print(f"  Working directory: {service_path}")
    return subprocess.Popen(cmd, cwd=service_path)


def main():
    """Start all local services"""
    print(" Starting NEO Local Services")
    print("=" * 50)

    services = [
        ("NEO-Core", 8000, "neo-core"),
        ("NEO-Generator", 8002, "neo-generator"),
    ]

    processes = []

    try:
        for name, port, directory in services:
            process = start_service(name, port, directory)
            processes.append((name, process))
            time.sleep(2)

        print("\n All services started!")
        print("\n Service URLs:")
        print("  - NEO-Core: http://localhost:8000")
        print("  - NEO-Generator: http://localhost:8002")
        print("\nPress Ctrl+C to stop all services")

        # Wait for all processes
        for name, process in processes:
            process.wait()

    except KeyboardInterrupt:
        print("\n\n Stopping all services...")
        for name, process in processes:
            print(f"Stopping {name}...")
            process.terminate()
        print(" All services stopped")


if __name__ == "__main__":
    main()
