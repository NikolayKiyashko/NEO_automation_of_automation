#!/usr/bin/env python3
"""
Start NEO Framework System
Launches both local services and Docker services
"""

import subprocess
import sys
import time
import threading
from pathlib import Path


def start_docker_services():
    """Start Docker services"""
    print("[DOCKER] Starting Docker services...")
    try:
        subprocess.run(["docker-compose", "up", "-d"], check=True)
        print("[OK] Docker services started")
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] Failed to start Docker services: {e}")
        return False
    return True


def start_local_services():
    """Start local services"""
    print("[START] Starting local services...")

    services = [
        ("NEO-Core", 8000, "local_services/neo-core"),
        ("NEO-Generator", 8002, "local_services/neo-generator"),
    ]

    processes = []

    try:
        for name, port, directory in services:
            print(f"Starting {name} on port {port}...")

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

            process = subprocess.Popen(cmd, cwd=directory)
            processes.append((name, process))
            time.sleep(3)  # Wait for service to start

        print("\n[OK] All services started!")
        print("\n[INFO] Service URLs:")
        print("  - NEO-Core: http://localhost:8000")
        print("  - NEO-Generator: http://localhost:8002")
        print("  - NEO-Parser: http://localhost:8001")
        print("  - Selenium Hub: http://localhost:4444")
        print("  - Allure: http://localhost:5050")
        print("\nPress Ctrl+C to stop all services")

        # Wait for all processes
        for name, process in processes:
            process.wait()

    except KeyboardInterrupt:
        print("\n\n🛑 Stopping all services...")
        for name, process in processes:
            print(f"Stopping {name}...")
            process.terminate()
        print("[OK] All services stopped")


def main():
    """Main entry point"""
    print("[TARGET] Starting NEO Framework System")
    print("=" * 50)

    # Check if local_services directory exists
    if not Path("local_services").exists():
        print("[FAIL] local_services directory not found!")
        print("Please run the migration first.")
        return

    # Start Docker services
    if not start_docker_services():
        return

    # Wait a bit for Docker services to start
    print("⏳ Waiting for Docker services to start...")
    time.sleep(10)

    # Start local services
    start_local_services()


if __name__ == "__main__":
    main()
