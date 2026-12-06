servers = ["server1", "server2", "server3", "server4", "server5","server6", "server7", "server8", "server9", "server10"]

servers.append("server11")
servers.append("server12")

print("after added 2 server")

print("total:",len(servers))
print("after one remove")


servers.remove("server2")

print("total:",len(servers))

