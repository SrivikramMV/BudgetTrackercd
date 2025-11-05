import subprocess
import sys
import os
import time

def main():
    print("Starting Budget Tracker Microservices...")
    print("=" * 60)

    processes = []

    services = [
        ("Auth Service", "services/auth-service", 5001),
        ("Transactions Service", "services/transactions-service", 5002),
        ("Categories Service", "services/categories-service", 5003),
        ("Analytics Service", "services/analytics-service", 5004),
        ("Web App (UI)", "web-app", 5000),
    ]

    for service_name, path, port in services:
        print(f"Starting {service_name} on port {port}...")
        app_path = os.path.join(path, "app.py")
        process = subprocess.Popen(
            [sys.executable, app_path],
            cwd=path,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        processes.append((service_name, process, port))
        time.sleep(0.5)

    print("=" * 60)
    print("\nAll services started successfully!")
    print("\nService URLs:")
    print(f"  Web App (UI):          http://localhost:5000")
    print(f"  Auth Service API:      http://localhost:5001/api/health")
    print(f"  Transactions API:      http://localhost:5002/api/health")
    print(f"  Categories API:        http://localhost:5003/api/health")
    print(f"  Analytics API:         http://localhost:5004/api/health")
    print("\nPress Ctrl+C to stop all services")
    print("=" * 60)

    try:
        while True:
            time.sleep(1)
            for service_name, process, port in processes:
                if process.poll() is not None:
                    print(f"\n{service_name} has stopped unexpectedly!")
                    raise KeyboardInterrupt
    except KeyboardInterrupt:
        print("\n\nStopping all services...")
        for service_name, process, port in processes:
            process.terminate()
            print(f"Stopped {service_name}")
        print("All services stopped.")

if __name__ == '__main__':
    main()
