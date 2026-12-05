 # Linux System Health Monitor

A lightweight Python CLI tool that monitors live Linux system resources (CPU load, RAM usage, and Disk space) and triggers alerts with logging when usage crosses the 80% threshold.

## Features
- *Disk Usage:* Checks free and used storage on the root partition (/).
- *CPU Load:* Calculates the system's 1-minute load average.
- *RAM Monitor:* Reads live memory usage directly from Linux's /proc/meminfo.
- *Health Alerts:* Displays warnings and logs events when resource usage exceeds 80%.

## How to Run

1. *Clone the repository:*
   bash
   git clone https://github.com/akbardevops2000/linux-system-monitor.git
   

3. *Run the script:*
   bash
   python3 app.py
   
