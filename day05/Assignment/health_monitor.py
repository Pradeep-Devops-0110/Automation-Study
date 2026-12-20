import json
import logging

logging.basicConfig(
    filename="logs/health_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def check_server(server):

    name = server.get("name", "unknown")

    try:
        cpu = int(server["cpu"])

        if cpu < 0 or cpu > 100:
            raise ValueError("CPU must be between 0 and 100")

        if cpu >= 90:
            status = "CRITICAL"

        elif cpu >= 80:
            status = "WARNING"

        else:
            status = "HEALTHY"

        logging.info("%s status: %s", name, status)

        return status

    except (ValueError, TypeError, KeyError) as error:

        logging.error("%s validation failed: %s", name, error)

        return "INVALID"


def main():

    logging.info("Health monitoring started")

    try:
        with open("servers.json", "r") as file:
            data = json.load(file)

        for server in data["servers"]:

            status = check_server(server)

            print(server.get("name", "unknown"), ":", status)

        logging.info("Health monitoring completed")

    except (FileNotFoundError, json.JSONDecodeError, KeyError) as error:

        logging.exception("Unable to process server inventory: %s", error)


if __name__ == "__main__":
    main()