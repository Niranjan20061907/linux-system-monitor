import os
from datetime import datetime

def save_report(stats):
    if not os.path.exists("reports"):
        os.makedirs("reports")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"reports/report_{timestamp}.txt"
    with open(filename, "w") as f:
        f.write(f"System Report - {datetime.now()}\n")
        f.write(f"CPU Usage: {stats['cpu']}%\n")
        f.write(f"Memory Usage: {stats['memory']}\n")
        f.write(f"Disk Usage: {stats['disk']}\n")
    return filename
