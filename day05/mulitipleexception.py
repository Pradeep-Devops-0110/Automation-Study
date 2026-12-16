try:
    with open("servers.txt", "r") as file:
        content = file.read()

    number = int("abc")

except FileNotFoundError:
    print("Server inventory file not found")

except ValueError:
    print("Invalid number format")

except Exception as error:
    print("Unexpected error:", error)