import psutil

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage('/')

print("System Monitor Tool")
print("-------------------")
print(f"CPU Usage: {cpu}%")
print(f"RAM Usage: {memory.percent}%")
print(f"Disk Usage: {disk.percent}%")
