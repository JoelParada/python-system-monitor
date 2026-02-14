import psutil
import time
from datetime import datetime
import os

LOG_FILE = "../logs/system.log"

def monitor_system():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = f"[{now}] CPU: {cpu}% | RAM: {ram}% | DISK: {disk}%"
    
    print(message)

    with open (LOG_FILE, "a") as log:
        log.write(message + "\n")

if __name__ == "__main__":
    while True:
        monitor_system()
        time.sleep(5)

 