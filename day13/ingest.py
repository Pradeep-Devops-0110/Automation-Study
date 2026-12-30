import os
import requests
import chromadb

DOCUMENT_FOLDER = "./documents"

OLLAMA_URL = "http://localhost:11434/api/embed"

EMBEDDING_MODEL = "nomic-embed-text"


client = chromadb.PersistentClient(
    path="./rag_database"
)

collection = client.get_or_create_collection(
    name="cloudops_runbooks"
)


def load_documents():

    documents = []

    for filename in os.listdir(DOCUMENT_FOLDER):

        if not filename.endswith(".txt"):
            continue

        filepath = os.path.join(
            DOCUMENT_FOLDER,
            filename
        )

        with open(filepath, "r") as file:
            content = file.read()

        documents.append({
            "filename": filename,
            "content": content
        })

    return documents


def chunk_text(text, chunk_size=100, overlap=20):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def create_embedding(text):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": EMBEDDING_MODEL,
            "input": text
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["embeddings"][0]


def ingest_documents():

    documents = load_documents()

    for document in documents:

        filename = document["filename"]

        content = document["content"]

        chunks = chunk_text(content)

        for index, chunk in enumerate(chunks):

            embedding = create_embedding(chunk)

            collection.upsert(
                ids=[
                    f"{filename}_{index}"
                ],
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[{
                    "source": filename,
                    "chunk_id": index
                }]
            )

    print("Document ingestion completed!")

    print("Total chunks:", collection.count())


if __name__ == "__main__":

    ingest_documents()