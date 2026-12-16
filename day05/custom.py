def check_cpu(cpu_usage):

    if cpu_usage < 0 or cpu_usage > 100:
        raise ValueError("CPU usage must be between 0 and 100")

    if cpu_usage > 90:
        raise Exception("Critical CPU usage detected")

    print("CPU usage is normal")


try:
    check_cpu(66)

except ValueError as error:
    print("Validation error:", error)

except Exception as error:
    print("Monitoring alert:", error)