def cpu_monitor(cpu_usage):
    if cpu_usage > 90:
        return "CRITICAL"
    elif cpu_usage > 75:
        return "WARNING"
    else:
        return "NORMAL"


# Example
print(cpu_monitor(95))  # CRITICAL
print(cpu_monitor(80))  # WARNING
print(cpu_monitor(60))  # NORMAL