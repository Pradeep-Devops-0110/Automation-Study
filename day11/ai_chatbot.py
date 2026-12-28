import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "llama3.2:1b"

def ask_ai(question):

    payload = {
        "model": MODEL,
        "prompt": question,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        return result["response"]

    except requests.exceptions.RequestException as error:
        return f"API Error: {error}"

question = input("Ask your AI assistant: ")

answer = ask_ai(question)

print("\nAI Response:")
print(answer)