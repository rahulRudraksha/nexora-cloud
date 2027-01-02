
from langchain_qdrant import QdrantVectorStore

from app.rag.config import QDRANT_COLLECTION, QDRANT_PATH
from app.rag.embeddings import get_embeddings


# Create or connect to the persistent local Qdrant vector store.
def get_vector_store() -> QdrantVectorStore:

    embeddings = get_embeddings()

    vector_store = QdrantVectorStore.from_existing_collection(
        embedding=embeddings,
        collection_name=QDRANT_COLLECTION,
        path=str(QDRANT_PATH),
    )

    return vector_store


# Index document chunks in Qdrant.
def create_vector_store(chunks) -> QdrantVectorStore:

    embeddings = get_embeddings()

    vector_store = QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=QDRANT_COLLECTION,
        path=str(QDRANT_PATH),
        force_recreate=True,
    )

    return vector_store
