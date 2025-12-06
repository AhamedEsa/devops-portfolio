import psutil
import datetime
import os

# --- Configuration: Colors ---
GREEN = '\033[92m'
RED = '\033[91m'
BOLD = '\033[1m'
RESET = '\033[0m'

def print_header():
    os.system('clear')  # Clear the terminal first
    print(f"{BOLD}--- SERVER HEALTH REPORT (PYTHON) ---{RESET}")
    print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 30)

def check_cpu():
    # interval=1 blocks for 1 second to calculate usage, just like 'top'
    load = psutil.cpu_percent(interval=1)
    print(f"CPU Load: {GREEN}{load}%{RESET}")

def check_memory():
    mem = psutil.virtual_memory()
    # Convert bytes to MB
    total_mb = mem.total // (1024 * 1024)
    used_mb = mem.used // (1024 * 1024)
    percent = mem.percent

    # Logic: Warning if memory > 80%
    color = RED if percent > 80 else GREEN
    status = "CRITICAL" if percent > 80 else "NORMAL"
    
    print(f"Memory:   {color}{used_mb}MB / {total_mb}MB ({percent}% - {status}){RESET}")

def check_disk():
    disk = psutil.disk_usage('/')
    percent = disk.percent
    print(f"Disk:     {GREEN}{percent}% used{RESET}")

# --- Main Execution ---
if __name__ == "__main__":
    print_header()
    check_cpu()
    check_memory()
    check_disk()
    print("-" * 30)
    print(f"{BOLD}System Check Complete.{RESET}")
