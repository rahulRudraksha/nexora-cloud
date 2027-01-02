from langchain_community.embeddings import JinaEmbeddings

from app.core.config import settings
from app.rag.config import JINA_EMBEDDING_MODEL

# Initialize Jina embeddings for document and query vector generation.
def get_embeddings():
    return JinaEmbeddings(
        jina_api_key=settings.JINA_API_KEY,
        model_name=JINA_EMBEDDING_MODEL
    )