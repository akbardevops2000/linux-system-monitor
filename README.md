# Linux System Health Monitor

Ek lightweight Python tool jo Linux system ke live resources (CPU, RAM, aur Disk) ko monitor karta hai aur threshold (80%) cross hone par alert deta hai.

## Features
- *Disk Usage:* Root partition (/) ki free aur used storage check karta hai.
- *CPU Load:* System ka 1-minute load average nikalta hai.
- *RAM Monitor:* Linux ke /proc/meminfo se live memory usage calculate karta hai.
- *Health Alert:* Resources 80% se zyada hone par warning dikhata hai.

## Kaise Chalayein
python3 app.py
