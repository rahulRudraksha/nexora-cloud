from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.rag.config import CHUNK_SIZE, CHUNK_OVERLAP


# Split documents into overlapping chunks while preserving source metadata.
def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    # Split the documents into overlapping chunks.
    return splitter.split_documents(documents)