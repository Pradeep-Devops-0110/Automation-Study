
def display_report(server):

    print("-" * 40)

    print("Server Name:", server["name"])
    print("Environment:", server["environment"])
    print("CPU:", server["cpu"], "%")
    print("Memory:", server["memory"], "%")
    print("CPU Status:", server["cpu_status"])
    print("Memory Status:", server["memory_status"])
    print("Overall Health:", server["health"])

    print("-" * 40)