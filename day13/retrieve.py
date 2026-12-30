import requests
import chromadb

client = chromadb.PersistentClient(
    path="./rag_database"
)

collection = client.get_collection(
    name="cloudops_runbooks"
)

question = input("Ask your question: ")

response = requests.post(
    "http://localhost:11434/api/embed",
    json={
        "model": "nomic-embed-text",
        "input": question
    },
    timeout=180
)

response.raise_for_status()

query_embedding = response.json()["embeddings"][0]

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3,
    include=["documents", "metadatas", "distances"]
)

print("\nRelevant runbook sections:\n")

for document, metadata, distance in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0]
):

    print("Source:", metadata["source"])
    print("Chunk:", metadata["chunk_id"])
    print("Distance:", distance)
    print("Content:", document)
    print("-" * 40)