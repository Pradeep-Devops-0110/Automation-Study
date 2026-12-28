import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="devops_knowledge"
)

query = "How can I investigate an EC2 performance issue?"

results = collection.query(
    query_texts=[query],
    n_results=3
)

print("User question:", query)

print("\nRelevant documents:")

for document in results["documents"][0]:
    print("-", document)