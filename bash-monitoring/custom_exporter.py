from prometheus_client import start_http_server, Gauge
import psutil
import time
import random

# --- Metrics Definition ---
# These are the "Variables" Prometheus will track
APP_REQUEST_COUNT = Gauge('my_app_requests_total', 'Total number of requests processed')
APP_MEMORY_USAGE = Gauge('my_app_memory_mb', 'Memory used by the application')
SYSTEM_CPU_LOAD = Gauge('custom_system_cpu_load', 'CPU Load percentage')

def collect_metrics():
    """Simulate collecting metrics from a real app"""
    while True:
        # 1. Real System Metric
        cpu = psutil.cpu_percent(interval=1)
        SYSTEM_CPU_LOAD.set(cpu)

        # 2. Simulated App Metric (Pretend your app is working)
        # In a real scenario, you would read this from a database or log file
        memory = random.randint(200, 500)
        APP_MEMORY_USAGE.set(memory)

        requests = random.randint(1, 10)
        APP_REQUEST_COUNT.inc(requests)

        print(f"[Metrics Updated] CPU: {cpu}% | Mem: {memory}MB")
        # Wait for next scrape
        time.sleep(5)

if __name__ == '__main__':
    # Start the server to expose metrics
    print("Starting Custom Exporter on port 8000...")
    start_http_server(8000)

    # Start collecting
    collect_metrics()
