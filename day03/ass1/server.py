def server_status(server_name):

    print("Checking server:", server_name)

    return "HEALTHY"

def cpu_monitor(cpu):

    if cpu > 90:
        return "CRITICAL"

    elif cpu > 70:
        return "WARNING"

    else:
        return "NORMAL"