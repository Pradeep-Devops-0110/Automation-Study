
from monitoring import check_cpu, check_memory, server_health
from report import display_report

servers = [
    {
        "name": "web01",
        "environment": "Production",
        "cpu": 95,
        "memory": 80
    },
    {
        "name": "app01",
        "environment": "Development",
        "cpu": 65,
        "memory": 60
    },
    {
        "name": "db01",
        "environment": "Production",
        "cpu": 80,
        "memory": 95
    }
]

for server in servers:

    cpu_status = check_cpu(server["cpu"])

    memory_status = check_memory(server["memory"])

    health = server_health(cpu_status, memory_status)

    server["cpu_status"] = cpu_status
    server["memory_status"] = memory_status
    server["health"] = health

    display_report(server)