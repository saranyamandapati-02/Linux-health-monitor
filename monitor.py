import psutil
import platform
from datetime import datetime

print("=== Linux Health Monitor ===")
print("Time:", datetime.now())

print("\nSystem:", platform.system())
print("Release:", platform.release())

print("\nCPU Usage:", psutil.cpu_percent(), "%")

memory = psutil.virtual_memory()
print("Memory Usage:", memory.percent, "%")

disk = psutil.disk_usage('/')
print("Disk Usage:", disk.percent, "%")