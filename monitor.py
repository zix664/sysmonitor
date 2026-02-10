import psutil
import time

while True:
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print("===System Monitor===\n")
    print(f"CPU Usage : {cpu}%")
    print(f"RAM Usage : {mem}%")
    print(f"Disk Used : {disk}%")
    print("\nPress Ctrl+C to exit")
    
time.sleep(3)

