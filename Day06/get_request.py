import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url, timeout=10)

if response.status_code == 200:
    posts = response.json()

    print("Total posts:", len(posts))

    for post in posts[:5]:
        print("Post ID:", post["id"])
        print("Title:", post["title"])
        print("------------------")

else:
    print("API request failed:", response.status_code)