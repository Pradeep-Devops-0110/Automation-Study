def cpu_monitor(cpu_usage):
    if cpu_usage > 90:
        return "CRITICAL"
    elif cpu_usage > 75:
        return "WARNING"
    else:
        return "NORMAL"


servers = {
    "web-server-1": 65,
    "web-server-2": 82,
    "web-server-3": 92,
    "app-server-1": 45,
    "app-server-2": 78,
    "db-server-1": 96,
    "db-server-2": 88,
    "cache-server-1": 55,
    "cache-server-2": 91,
    "monitoring-server": 73
}

healthy_count = 0
warning_count = 0
critical_count = 0

print("===== Server Health Report =====")

for server, cpu in servers.items():
    status = cpu_monitor(cpu)

    print(f"{server}: CPU={cpu}% -> {status}")

    if status == "NORMAL":
        healthy_count += 1
    elif status == "WARNING":
        warning_count += 1
    elif status == "CRITICAL":
        critical_count += 1

print("\n===== Summary =====")
print(f"Healthy Servers : {healthy_count}")
print(f"Warning Servers : {warning_count}")
print(f"Critical Servers: {critical_count}")
print(f"Total Servers   : {len(servers)}")