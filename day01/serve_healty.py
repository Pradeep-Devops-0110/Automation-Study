server_name = "production-server"
cpu_usage = 92
memory_usage = 75
disk_usage = 88

print("Server Health Report")
print("--------------------")

print("Server:", server_name)
print("CPU:", cpu_usage, "%")
print("Memory:", memory_usage, "%")
print("Disk:", disk_usage, "%")

if cpu_usage > 90:
    print("CPU STATUS: CRITICAL")
elif cpu_usage > 80:
    print("CPU STATUS: WARNING")
else:
    print("CPU STATUS: HEALTHY")

if memory_usage > 90:
    print("MEMORY STATUS: CRITICAL")
elif memory_usage > 80:
    print("MEMORY STATUS: WARNING")
else:
    print("MEMORY STATUS: HEALTHY")

if disk_usage > 90:
    print("DISK STATUS: CRITICAL")
elif disk_usage > 80:
    print("DISK STATUS: WARNING")
else:
    print("DISK STATUS: HEALTHY")
