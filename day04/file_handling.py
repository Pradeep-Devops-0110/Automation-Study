# Write data into a file

file = open("servers.txt", "w")

file.write("web-server-01\n")
file.write("app-server-01\n")
file.write("db-server-01\n")
file.write("prod-server-01\n")


file.close()

print("File created successfully")