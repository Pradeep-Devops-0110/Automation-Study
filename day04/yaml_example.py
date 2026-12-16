import yaml

with open("config.yaml", "r") as file:
    config = yaml.safe_load(file)

print("Application:", config["application"]["name"])
print("Environment:", config["application"]["environment"])
print("AWS Region:", config["aws"]["region"])
print("CPU Threshold:", config["monitoring"]["cpu_threshold"])

for server in config["servers"]:
    print("Server:", server)
