
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

from app.core.config import settings
from app.rag.retriever import retrieve_hybrid_documents_with_scores


# Initialize the Groq-hosted language model.
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=settings.GROQ_API_KEY,
)


# Define instructions to prevent answers unsupported by retrieved documents.
prompt = ChatPromptTemplate.from_template("""
You are Nexora Cloud's enterprise support assistant.

Answer the user's question using only the supplied knowledge context.

Rules:
- Do not invent policies, limits, or procedures.
- If the context does not contain the answer, say so.
- Distinguish documented procedures from live customer data.
- Never claim to have checked a payment or subscription record.
- Cite the source document names used in your answer.

Knowledge Context:
{context}

User Question:
{question}

Answer:
""")


# Retrieve and format relevant knowledge using hybrid search.
def build_context(question: str) -> str:

    results = retrieve_hybrid_documents_with_scores(
        query=question,
        k=4,
        fetch_k=10
    )

    context_parts = []

    for document, score in results:
        source = document.metadata.get("source", "Unknown source")
        page = document.metadata.get("page", "N/A")

        context_parts.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {document.page_content}"
        )

    return "\n\n".join(context_parts)

# Create the LCEL chain for grounded answer generation.
rag_chain = (
    prompt
    | llm
    | StrOutputParser()
)


# Run the complete retrieval and generation workflow.
def ask_question(question: str) -> str:

    context = build_context(question)

    return rag_chain.invoke({
        "context": context,
        "question": question
    })
