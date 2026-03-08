import psutil
import time
import os

def get_top_processes(n=5):
    procs = []

    for p in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            procs.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    procs = sorted(
        procs,
        key=lambda x: x['cpu_percent'],
        reverse=True
    )

    return procs[:n]


while True:
    print("\033[H\033[J", end="")

    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print("=== System Monitor ===\n")
    print(f"CPU Usage  : {cpu}%")
    print(f"RAM Usage  : {mem}%")
    print(f"Disk Usage : {disk}%\n")

    print("Top Processes (by CPU):")
    print("-" * 40)

    top = get_top_processes()

    for p in top:
        name = p['name'][:20] if p['name'] else "N/A"
        pid = p['pid']
        cpu_p = p['cpu_percent']

        print(f"{name:<22} PID:{pid:<6} CPU:{cpu_p:>5}%")

    print("\nPress Ctrl+C to exit")

    time.sleep(1)

