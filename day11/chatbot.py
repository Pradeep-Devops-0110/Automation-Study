import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

MODEL = "llama3.2:1b"

messages = [
    {
        "role": "system",
        "content": (
            "You are a beginner-friendly Cloud DevOps "
            "assistant. Explain technical topics simply."
        )
    }
]

def chat(question):

    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    answer = result["message"]["content"]

    messages.append({
        "role": "assistant",
        "content": answer
    })

    return answer

print("Cloud DevOps AI Assistant")
print("Type 'exit' to quit.")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    try:
        answer = chat(question)
        print("\nAI:", answer)

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)