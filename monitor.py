import psutil
import shutil

def get_system_stats():
    # CPU Usage
    cpu = psutil.cpu_percent(interval=1)
    # Memory Usage
    mem = psutil.virtual_memory()
    # Disk Usage
    disk = shutil.disk_usage("/")
    return {
        "cpu": cpu,
        "memory": f"{mem.percent}%",
        "disk": f"{(disk.used / disk.total) * 100:.1f}%"
    }
