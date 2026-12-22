class Server:

    def __init__(self, name, region):

        self.name = name
        self.region = region

    def describe(self):

        print("Server:", self.name)
        print("Region:", self.region)


class WebServer(Server):

    def web_service(self):

        print("Web service running")


class DatabaseServer(Server):

    def database_service(self):

        print("Database service running")


web = WebServer("web-01", "ap-south-1")

db = DatabaseServer("db-01", "ap-south-1")


web.describe()
web.web_service()

print("------------")

db.describe()
db.database_service()