
from app.rag.loaders import load_knowledge_documents
from app.rag.chunking import chunk_documents
from app.rag.vector_store import create_vector_store


# Load original knowledge documents.
documents = load_knowledge_documents()
print(f"Documents loaded: {len(documents)}")

# Split documents into searchable chunks.
chunks = chunk_documents(documents)
print(f"Chunks generated: {len(chunks)}")

# Generate embeddings and store chunks in Qdrant.
vector_store = create_vector_store(chunks)
print("Qdrant indexing completed successfully.")

# Display the collection name for confirmation.
print(f"Collection: {vector_store.collection_name}")
