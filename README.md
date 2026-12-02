<div align="center">

<img src=".github/banner.svg" width="100%" alt="Linux System Monitor: CPU, memory and disk snapshots written to timestamped reports" />

<img src="https://img.shields.io/badge/python-3.x-0D1219?style=flat-square&logo=python&logoColor=00FF9C&labelColor=080B10" alt="Python" />
<img src="https://img.shields.io/badge/psutil-metrics-0D1219?style=flat-square&labelColor=080B10" alt="psutil" />
<img src="https://img.shields.io/badge/platform-Linux-0D1219?style=flat-square&logo=linux&logoColor=00D9FF&labelColor=080B10" alt="Linux" />

</div>

## Overview

A small command-line tool that takes a **snapshot of host resource usage** (CPU, memory and root-disk utilisation) and writes it to a timestamped text report. It is the starting point for host monitoring: a baseline you can schedule with `cron` and diff over time.

```mermaid
flowchart LR
    M["main.py"] --> S["monitor.get_system_stats()<br/>psutil.cpu_percent(interval=1)<br/>psutil.virtual_memory()<br/>shutil.disk_usage('/')"]
    S --> R["report.save_report()<br/>reports/report_YYYYMMDD_HHMMSS.txt"]

    classDef s fill:#0B2A1F,stroke:#00FF9C,color:#E6EDF3
    class M,S,R s
```

| File | Responsibility |
|---|---|
| `monitor.py` | CPU usage sampled over 1 second, memory utilisation, disk utilisation of `/` |
| `report.py` | Creates `reports/` if needed and writes a timestamped report |
| `main.py` | Collects stats, prints them, saves the report |

## Run it

```bash
git clone https://github.com/Niranjan20061907/linux-system-monitor.git
cd linux-system-monitor
pip install -r requirements.txt
python3 main.py
```

Example run:

```text
Gathering system statistics...
Stats collected: {'cpu': 6.0, 'memory': '68.2%', 'disk': '84.0%'}
Report saved to reports/report_20261202_141758.txt
```

```text
System Report - 2026-12-02 14:17:58.816093
CPU Usage: 6.0%
Memory Usage: 68.2%
Disk Usage: 84.0%
```

Schedule a snapshot every 5 minutes:

```bash
*/5 * * * * cd /path/to/linux-system-monitor && /usr/bin/python3 main.py
```

## Roadmap

- [ ] Per-process view (top CPU and memory consumers)
- [ ] Threshold alerts (e.g. disk > 90%)
- [ ] Network I/O and load average
- [ ] JSON/CSV output for plotting trends

---

<div align="center"><sub><code>01 // SECURITY ENGINEERING</code> · part of <a href="https://github.com/Niranjan20061907">Niranjan K's portfolio</a></sub></div>
