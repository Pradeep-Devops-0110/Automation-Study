class Server:

    def __init__(self, name, region, status):

        self.name = name
        self.region = region
        self.status = status

    def describe(self):

        print("Server Name:", self.name)
        print("Region:", self.region)
        print("Status:", self.status)


# Create objects

server1 = Server("web-01", "ap-south-1", "running")

server2 = Server("app-01", "ap-south-1", "stopped")


server1.describe()

print("----------------")

server2.describe()