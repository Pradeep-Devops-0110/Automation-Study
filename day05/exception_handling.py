try:
    number = 10
    result = number / 0

    print(result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

print("Application continues running")