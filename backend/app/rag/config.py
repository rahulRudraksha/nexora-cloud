from pathlib import Path


# Resolve the backend directory.
BACKEND_DIR = Path(__file__).resolve().parents[2]

# Store knowledge documents in the repository-level knowledge-base directory.
KNOWLEDGE_DIR = BACKEND_DIR.parent / "knowledge-base"

# Local persistent storage for Qdrant.
QDRANT_PATH = BACKEND_DIR / "qdrant_storage"

# Qdrant collection configuration.
QDRANT_COLLECTION = "nexora_knowledge"

# Document chunking configuration.
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120

# Embedding model configuration.
JINA_EMBEDDING_MODEL = "jina-embeddings-v3"