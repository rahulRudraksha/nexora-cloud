
import re
from functools import lru_cache

from rank_bm25 import BM25Okapi

from app.rag.loaders import load_knowledge_documents
from app.rag.chunking import chunk_documents
from app.rag.vector_store import get_vector_store


# Existing semantic retrieval.
def retrieve_documents(query: str, k: int = 4):
    vector_store = get_vector_store()

    return vector_store.similarity_search(
        query=query,
        k=k
    )


# Existing semantic retrieval with similarity scores.
def retrieve_documents_with_scores(query: str, k: int = 4):
    vector_store = get_vector_store()

    return vector_store.similarity_search_with_score(
        query=query,
        k=k
    )


# Tokenize text for BM25 keyword retrieval.
def tokenize(text: str) -> list[str]:
    return re.findall(r"\b\w+\b", text.lower())


# Build the BM25 index once and reuse it during this process.
@lru_cache(maxsize=1)
def get_bm25_index():

    documents = load_knowledge_documents()
    chunks = chunk_documents(documents)

    tokenized_chunks = [
        tokenize(chunk.page_content)
        for chunk in chunks
    ]

    bm25 = BM25Okapi(tokenized_chunks)

    return chunks, bm25


# Retrieve documents using keyword matching.
def retrieve_bm25_documents(query: str, k: int = 4):

    chunks, bm25 = get_bm25_index()

    query_tokens = tokenize(query)
    scores = bm25.get_scores(query_tokens)

    # Rank chunk indexes by their BM25 scores.
    ranked_indexes = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True
    )

    return [
        (chunks[index], float(scores[index]))
        for index in ranked_indexes[:k]
        if scores[index] > 0
    ]


# Combine semantic and keyword rankings using Reciprocal Rank Fusion.
def retrieve_hybrid_documents_with_scores(
    query: str,
    k: int = 4,
    fetch_k: int = 10,
    rrf_constant: int = 60
):

    # Retrieve candidates independently from both search methods.
    vector_store = get_vector_store()

    semantic_results = vector_store.similarity_search(
        query=query,
        k=fetch_k
    )

    bm25_results = retrieve_bm25_documents(
        query=query,
        k=fetch_k
    )

    bm25_documents = [doc for doc, score in bm25_results]

    # Store documents and their combined reciprocal-rank scores.
    combined = {}

    ranked_lists = [
        semantic_results,
        bm25_documents
    ]

    for ranked_documents in ranked_lists:

        for rank, document in enumerate(ranked_documents, start=1):

            # Identify chunks using their source and content.
            document_id = (
                document.metadata.get("source"),
                document.metadata.get("page"),
                document.page_content
            )

            # Add the document's contribution to the RRF score.
            combined[document_id] = combined.get(
                document_id,
                {"document": document, "score": 0.0}
            )

            combined[document_id]["score"] += (
                1 / (rrf_constant + rank)
            )

    # Return the highest-ranked unique documents.
    results = sorted(
        combined.values(),
        key=lambda item: item["score"],
        reverse=True
    )

    return [
        (item["document"], item["score"])
        for item in results[:k]
    ]
