import json
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

from app.core.config import settings
from app.rag.chain import build_context, rag_chain


# Locate the answer evaluation dataset.
DATASET_PATH = Path(__file__).parent / "answer_dataset.json"


# Initialize the Groq model as an independent answer-quality judge.
judge_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=settings.GROQ_API_KEY,
)


# Define strict evaluation criteria for the LLM judge.
judge_prompt = ChatPromptTemplate.from_template("""
You are an independent evaluator of an enterprise RAG system.

Evaluate the generated answer using ONLY the supplied retrieved context.

Score each metric from 0.0 to 1.0.

1. faithfulness:
   Are the answer's factual claims supported by the retrieved context?
   Penalize unsupported claims and invented policies.

2. answer_relevance:
   Does the answer directly and sufficiently address the user's question?

3. citation_correctness:
   Are the cited source documents actually present in the context?
   Do those sources support the claims attributed to them?
   Penalize missing, incorrect or unsupported citations.

Expected reference sources:
{expected_sources}

Expected concepts that a good answer should cover:
{expected_concepts}

Retrieved context:
{context}

User question:
{question}

Generated answer:
{answer}

Return ONLY valid JSON in this exact structure:

{{
    "faithfulness": 0.0,
    "answer_relevance": 0.0,
    "citation_correctness": 0.0,
    "explanation": "Brief explanation of the scores"
}}
""")


# Build the evaluation chain using LCEL.
judge_chain = judge_prompt | judge_llm | StrOutputParser()


# Load the evaluation dataset.
with open(DATASET_PATH, "r", encoding="utf-8") as file:
    evaluation_data = json.load(file)


def evaluate_answer(item: dict) -> dict:

    query = item["query"]

    # Retrieve context using Nexora's existing hybrid RAG pipeline.
    context = build_context(query)

    # Generate the answer using the existing RAG generation chain.
    answer = rag_chain.invoke({
        "context": context,
        "question": query
    })

    # Pass expected concepts so the judge can assess answer completeness.
    raw_result = judge_chain.invoke({
        "question": query,
        "context": context,
        "answer": answer,
        "expected_sources": ", ".join(item["expected_sources"]),
        "expected_concepts": "\n".join(
            f"- {concept}"
            for concept in item["expected_concepts"]
        )
    })

    # Extract JSON even if the model accidentally adds surrounding text.
    json_start = raw_result.find("{")
    json_end = raw_result.rfind("}") + 1

    if json_start == -1 or json_end == 0:
        raise ValueError(f"Invalid judge response for {item['id']}")

    scores = json.loads(raw_result[json_start:json_end])

    # Calculate the average of the three quality metrics.
    overall_score = sum([
        float(scores["faithfulness"]),
        float(scores["answer_relevance"]),
        float(scores["citation_correctness"])
    ]) / 3

    return {
        "id": item["id"],
        "scores": scores,
        "overall_score": overall_score
    }


# Evaluate all test questions.
results = [
    evaluate_answer(item)
    for item in evaluation_data
]


# Calculate average scores across the evaluation dataset.
metrics = [
    "faithfulness",
    "answer_relevance",
    "citation_correctness"
]

print("\n========== ANSWER QUALITY RESULTS ==========")

for result in results:

    print(f"\n========== {result['id']} ==========")

    for metric in metrics:
        print(f"{metric}: {float(result['scores'][metric]):.2f}")

    print(f"Overall: {result['overall_score']:.2f}")
    print("Explanation:", result["scores"]["explanation"])


# Display the overall answer-quality baseline.
print("\n========== OVERALL AVERAGES ==========")

for metric in metrics:
    average = sum(
        float(result["scores"][metric])
        for result in results
    ) / len(results)

    print(f"Average {metric}: {average:.2f}")

average_overall = sum(
    result["overall_score"] for result in results
) / len(results)

print(f"Overall answer quality: {average_overall:.2f}")