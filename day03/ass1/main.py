import server

status = server.server_status("web01")

cpu_status = server.cpu_monitor(int(input("Enter the CPU Value:")))

print("Server Status:", status)

print("CPU Status:", cpu_status)