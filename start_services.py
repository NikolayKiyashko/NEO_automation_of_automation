"""
NEO Framework - Service Starter
Starts all services for development
"""

import subprocess
import time
import sys
import os
from pathlib import Path


def start_service(service_name, port, directory):
    """Start a single service"""
    print(f"🚀 Starting {service_name} on port {port}...")

    try:
        # Change to service directory
        os.chdir(directory)

        # Start the service
        process = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "uvicorn",
                "main:app",
                "--host",
                "0.0.0.0",
                "--port",
                str(port),
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )

        print(f"✅ {service_name} started with PID {process.pid}")
        return process

    except Exception as e:
        print(f"❌ Failed to start {service_name}: {e}")
        return None


def main():
    """Start all NEO services"""
    print("🚀 Starting NEO Framework Services")
    print("=" * 50)

    # Get project root
    project_root = Path(__file__).parent

    # Services configuration
    services = [
        {"name": "neo-core", "port": 8000, "directory": project_root / "neo-core"},
        {"name": "neo-parser", "port": 8001, "directory": project_root / "neo-parser"},
        {
            "name": "neo-generator",
            "port": 8002,
            "directory": project_root / "neo-generator",
        },
        {
            "name": "neo-runner",
            "port": 8003,
            "directory": project_root / "neo-runner",
        },
        {
            "name": "neo-ci",
            "port": 8004,
            "directory": project_root / "neo-ci",
        },
    ]

    processes = []

    # Start all services
    for service in services:
        process = start_service(service["name"], service["port"], service["directory"])
        if process:
            processes.append(process)
        time.sleep(2)  # Wait between starts

    if processes:
        print(f"\n✅ Started {len(processes)} services")
        print("🌐 Services available at:")
        print("  - neo-core: http://localhost:8000")
        print("  - neo-parser: http://localhost:8001")
        print("  - neo-generator: http://localhost:8002")
        print("  - neo-runner: http://localhost:8003")
        print("  - neo-ci: http://localhost:8004")
        print("\n⏳ Waiting for services to be ready...")
        time.sleep(5)

        # Test services
        test_services()

        print("\n🛑 Press Ctrl+C to stop all services")
        try:
            # Keep running until interrupted
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n🛑 Stopping all services...")
            for process in processes:
                process.terminate()
            print("✅ All services stopped")
    else:
        print("❌ No services started successfully")


def test_services():
    """Test if services are responding"""
    import requests

    services = [
        ("neo-core", "http://localhost:8000/health"),
        ("neo-parser", "http://localhost:8001/health"),
        ("neo-generator", "http://localhost:8002/health"),
        ("neo-runner", "http://localhost:8003/health"),
        ("neo-ci", "http://localhost:8004/health"),
    ]

    print("\n🏥 Testing service health...")
    for name, url in services:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"✅ {name} is healthy")
            else:
                print(f"❌ {name} returned {response.status_code}")
        except Exception as e:
            print(f"❌ {name} is not responding: {e}")


if __name__ == "__main__":
    main()
