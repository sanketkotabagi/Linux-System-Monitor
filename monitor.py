import psutil
import socket
import platform
import time
from datetime import datetime

# CPU Usage
cpu_usage = psutil.cpu_percent(interval=1)

# Memory Usage
memory = psutil.virtual_memory()
memory_usage = memory.percent

# Disk Usage
disk = psutil.disk_usage('/')
disk_usage = disk.percent

# Alerts
disk_alert = ""
memory_alert = ""

if disk_usage > 80:
    disk_alert = "WARNING: Disk Usage is above 80%"

if memory_usage > 80:
    memory_alert = "WARNING: Memory Usage is above 80%"

# System Info
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

system = platform.system()
release = platform.release()

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# System Uptime
boot_time = psutil.boot_time()
uptime_seconds = time.time() - boot_time

hours = int(uptime_seconds // 3600)
days = hours // 24
remaining_hours = hours % 24

uptime = f"{days} Days {remaining_hours} Hours"

# Top Processes
processes = []

for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
    try:
        processes.append(proc.info)
    except:
        pass

top_processes = sorted(
    processes,
    key=lambda x: x['memory_percent'],
    reverse=True
)[:5]

process_report = ""

for proc in top_processes:
    process_report += (
        f"{proc['name']} "
        f"({proc['memory_percent']:.2f}% Memory)\n"
    )

# Service Monitoring
services_to_check = [
    "Code.exe",
    "chrome.exe",
    "explorer.exe"
]

service_report = ""

running_processes = []

for process in psutil.process_iter():
    try:
        running_processes.append(process.name())
    except:
        pass

for service in services_to_check:
    if service in running_processes:
        service_report += f"{service} : RUNNING\n"
    else:
        service_report += f"{service} : NOT RUNNING\n"

# Final Report
report = f"""
==============================
      SYSTEM HEALTH REPORT
==============================

Generated At : {current_time}

System       : {system}
Release      : {release}

Hostname     : {hostname}
IP Address   : {ip_address}

System Uptime: {uptime}

CPU Usage    : {cpu_usage}%
Memory Usage : {memory_usage}%
Disk Usage   : {disk_usage}%

{memory_alert}
{disk_alert}

==============================
TOP 5 MEMORY CONSUMING PROCESSES
==============================

{process_report}

==============================
SERVICE STATUS
==============================

{service_report}
"""

print(report)

with open("health_report.txt", "w") as file:
    file.write(report)

with open("system.log", "a") as log:
    log.write(report + "\n")