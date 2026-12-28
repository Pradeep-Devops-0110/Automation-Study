import chromadb
import requests

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="devops_knowledge"
)

question = input("Ask your DevOps question: ")

# Retrieve relevant documents
results = collection.query(
    query_texts=[question],
    n_results=3
)

context = "\n".join(
    results["documents"][0]
)

prompt = f"""
You are a Cloud DevOps assistant.

Answer using only the supplied context.

If the answer is not available,
say that the knowledge base does not
contain enough information.

Context:
{context}

Question:
{question}
"""

response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "llama3.2:1b",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    },
    timeout=180
)

response.raise_for_status()

answer = response.json()["message"]["content"]

print("\nAI Answer:")
print(answer)