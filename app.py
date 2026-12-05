import os
import shutil

print("=== MERA SYSTEM MONITOR ===")

# 1. Disk Space Check
total, used, free = shutil.disk_usage("/")
gb = 1024 ** 3
disk_percent = round((used / total) * 100, 1)
print(f"Disk Free : {free // gb} GB / {total // gb} GB ({disk_percent}% used)")

# 2. CPU Load Check
load = round(os.getloadavg()[0], 2)
print(f"CPU Load  : {load}")

# 3. RAM Usage Check (Linux /proc/meminfo se)
with open("/proc/meminfo") as f:
    lines = f.readlines()
ram_total = int(lines[0].split()[1]) // 1024
ram_avail = int(lines[2].split()[1]) // 1024
ram_used = ram_total - ram_avail
ram_percent = round((ram_used / ram_total) * 100, 1)
print(f"RAM Usage : {ram_used} MB / {ram_total} MB ({ram_percent}%)")

# 4. Health Alert Check
if disk_percent > 80 or ram_percent > 80:
    print("STATUS    : [WARNING] Storage ya RAM zyada bhar gayi hai!")
else:
    print("STATUS    : [OK] System bilkul healthy hai.")
from datetime import datetime
now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
with open("log.txt", "a") as log:
    log.write(f"{now} | CPU: {load} | RAM: {ram_percent}%\n")
print("Log saved in log.txt")
