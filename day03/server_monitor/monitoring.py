
def check_cpu(cpu):

    if cpu > 90:
        return "CRITICAL"

    elif cpu > 75:
        return "WARNING"

    else:
        return "NORMAL"

def check_memory(memory):

    if memory > 90:
        return "CRITICAL"

    elif memory > 75:
        return "WARNING"

    else:
        return "NORMAL"

def server_health(cpu_status, memory_status):

    if "CRITICAL" in [cpu_status, memory_status]:
        return "CRITICAL"

    elif "WARNING" in [cpu_status, memory_status]:
        return "WARNING"

    else:
        return "HEALTHY"