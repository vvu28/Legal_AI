# ChromaDB/Qdrant interface
import chromadb

# Initialize the client (in-memory)
client = chromadb.Client()

# Create a collection
collection = client.create_collection("my_collection")

# Add documents and automatically handle embeddings
collection.add(
    documents=["This is a document about cats", "This is a document about dogs"],
    metadatas=[{"animal": "cat"}, {"animal": "dog"}],
    ids=["doc1", "doc2"]
)

# Query the collection
results = collection.query(
    query_texts=["What are dogs like?"],
    n_results=1
)

print(results)
