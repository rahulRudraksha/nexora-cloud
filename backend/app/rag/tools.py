
from langchain.tools import tool

from app.rag.retriever import retrieve_hybrid_documents_with_scores


# Limit retrieval calls per agent execution.
MAX_RETRIEVAL_ATTEMPTS = 2

# Track retrieval attempts for the current execution.
retrieval_attempts = 0


@tool
def search_knowledge_base(query: str) -> str:
    """
    Search Nexora's approved knowledge base for policies,
    technical documentation, troubleshooting procedures,
    billing rules and support guidelines.
    """

    global retrieval_attempts

    # Stop the agent from exceeding the configured retrieval limit.
    if retrieval_attempts >= MAX_RETRIEVAL_ATTEMPTS:
        return (
            "RETRIEVAL_LIMIT_REACHED: No more knowledge searches "
            "are permitted in this execution. Use the evidence "
            "already retrieved and abstain if it is insufficient."
        )

    retrieval_attempts += 1

    results = retrieve_hybrid_documents_with_scores(
        query=query,
        k=4,
        fetch_k=10
    )

    if not results:
        return "No relevant knowledge documents were found."

    context_parts = []

    # Return retrieved evidence with source metadata.
    for document, score in results:
        source = document.metadata.get("source", "Unknown source")
        page = document.metadata.get("page", "N/A")

        context_parts.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {document.page_content}"
        )

    return "\n\n".join(context_parts)


# Reset the retrieval counter before each new agent execution.
def reset_retrieval_attempts():
    global retrieval_attempts
    retrieval_attempts = 0
