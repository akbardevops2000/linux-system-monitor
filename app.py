import os
import shutil

print("=== MERA SYSTEM MONITOR ===")

total, used, free = shutil.disk_usage("/")
gb = 1024 ** 3
print(f"disk free: {free // gb} GB / {total // gb} GB")

load = os.getloadavg()[0]
print(f"CPU load : {load}")
