
import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "CloudOps Automation",
    "body": "Python API integration practice",
    "userId": 1
}

response = requests.post(
    url,
    json=payload,
    timeout=10
)

print("Status Code:", response.status_code)
print("Response:", response.json())
