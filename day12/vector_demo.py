import chromadb

# Create local persistent database
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Create collection
collection = client.get_or_create_collection(
    name="devops_knowledge"
)

# Add documents
documents = [
    "EC2 high CPU can be investigated using the top command.",
    "Kubernetes CrashLoopBackOff requires checking pod logs.",
    "Docker containers can be inspected using docker logs.",
    "High memory utilization can cause application performance issues.",
    "AWS CloudWatch monitors EC2 infrastructure metrics."
]

ids = [
    "doc1",
    "doc2",
    "doc3",
    "doc4",
    "doc5"
]

# Store documents
collection.add(
    documents=documents,
    ids=ids
)

print("Documents added successfully!")

print("Total documents:", collection.count())