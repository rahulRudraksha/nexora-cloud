from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

from app.rag.config import KNOWLEDGE_DIR


# Load supported knowledge documents from the knowledge directory.
def load_knowledge_documents() -> list[Document]:

    documents = []

    # Ensure the knowledge directory exists before scanning it.
    KNOWLEDGE_DIR.mkdir(parents=True, exist_ok=True)

    # Load all PDF files.
    for file_path in KNOWLEDGE_DIR.rglob("*.pdf"):
        loader = PyPDFLoader(str(file_path))
        documents.extend(loader.load())

    # Load all TXT files.
    for file_path in KNOWLEDGE_DIR.rglob("*.txt"):
        loader = TextLoader(str(file_path), encoding="utf-8")
        documents.extend(loader.load())

    # Return all loaded pages and documents.
    return documents