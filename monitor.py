import psutil
import logging
import socket
from datetime import datetime

# Logging configuration
logging.basicConfig(
    filename="health.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# System information
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

# CPU, Memory, Disk usage
cpu = psutil.cpu_percent()
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

# Network information
network = psutil.net_io_counters()

# Alert checks
alerts = []

if cpu > 80:
    alerts.append("WARNING: High CPU Usage")

if memory > 80:
    alerts.append("WARNING: High Memory Usage")

if disk > 80:
    alerts.append("WARNING: High Disk Usage")

# Main monitoring message
message = (
    f"Time: {datetime.now()}\n"
    f"Hostname: {hostname}\n"
    f"IP Address: {ip_address}\n"
    f"CPU Usage: {cpu}%\n"
    f"Memory Usage: {memory}%\n"
    f"Disk Usage: {disk}%\n"
    f"Bytes Sent: {network.bytes_sent}\n"
    f"Bytes Received: {network.bytes_recv}\n"
)

# Print output
print("=== Linux Health Monitor ===")
print(message)

# Print alerts
if alerts:
    print("=== ALERTS ===")
    for alert in alerts:
        print(alert)

# Save logs
logging.info(message)

for alert in alerts:
    logging.warning(alert)