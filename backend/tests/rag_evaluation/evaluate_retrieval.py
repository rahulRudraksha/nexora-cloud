import json
from pathlib import Path

from app.rag.retriever import retrieve_hybrid_documents_with_scores


# Locate the evaluation dataset relative to this script.
DATASET_PATH = Path(__file__).parent / "dataset.json"

K = 4


# Load the predefined evaluation queries and expected source documents.
with open(DATASET_PATH, "r", encoding="utf-8") as file:
    evaluation_data = json.load(file)


def evaluate_query(item: dict) -> dict:

    query = item["query"]
    relevant_sources = set(item["relevant_sources"])

    # Retrieve more chunks to allow for duplicate source documents.
    results = retrieve_hybrid_documents_with_scores(
        query=query,
        k=20,
        fetch_k=20
    )

    # Convert chunk results into unique source-document rankings.
    retrieved_sources = []

    for document, score in results:
        source = Path(
            document.metadata.get("source", "")
        ).name

        if source and source not in retrieved_sources:
            retrieved_sources.append(source)

        # Stop after collecting four unique source documents.
        if len(retrieved_sources) == K:
            break

    # Identify relevant source documents in the retrieved ranking.
    relevant_retrieved = [
        source for source in retrieved_sources
        if source in relevant_sources
    ]

    # Calculate Precision@K.
    precision = len(relevant_retrieved) / K

    # Calculate Recall@K.
    recall = len(relevant_retrieved) / len(relevant_sources)

    # Calculate reciprocal rank of the first relevant source.
    reciprocal_rank = 0

    for rank, source in enumerate(retrieved_sources, start=1):
        if source in relevant_sources:
            reciprocal_rank = 1 / rank
            break

    return {
        "id": item["id"],
        "precision": precision,
        "recall": recall,
        "mrr": reciprocal_rank,
        "retrieved_sources": retrieved_sources,
        "relevant_sources": relevant_sources
    }


# Evaluate every query and collect its metrics.
results = [
    evaluate_query(item)
    for item in evaluation_data
]


# Calculate average metrics across the evaluation dataset.
average_precision = sum(r["precision"] for r in results) / len(results)
average_recall = sum(r["recall"] for r in results) / len(results)
average_mrr = sum(r["mrr"] for r in results) / len(results)


# Display individual query results.
for result in results:

    print(f"\n========== {result['id']} ==========")
    print(f"Precision@{K}: {result['precision']:.2f}")
    print(f"Recall@{K}:    {result['recall']:.2f}")
    print(f"MRR:           {result['mrr']:.2f}")

    print("Retrieved sources:")
    for source in result["retrieved_sources"]:
        print(f"  - {source}")


# Display the overall retrieval quality baseline.
print("\n========== OVERALL RESULTS ==========")
print(f"Average Precision@{K}: {average_precision:.2f}")
print(f"Average Recall@{K}:    {average_recall:.2f}")
print(f"Mean Reciprocal Rank:  {average_mrr:.2f}")