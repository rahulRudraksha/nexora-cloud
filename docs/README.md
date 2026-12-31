# Nexora AI Support Automation Platform

An enterprise-oriented learning and portfolio project combining Advanced
RAG, Agentic AI, LangChain, LangGraph, backend engineering, data
architecture, CI/CD, cloud deployment, security, and observability.

## Objective

Build a support automation platform that understands tickets, retrieves
evidence from approved knowledge sources, investigates cases using
authoritative business systems, recommends or performs permitted
actions, requests human approval when required, and generates traceable
customer responses.

All fictional company data will be synthetic.

## Documentation map

-   `PROJECT_BLUEPRINT.md` --- scope, principles, architecture and
    technology direction.
-   `BUSINESS_BLUEPRINT.md` --- fictional company, support domains and
    business rules.
-   `ROADMAP.md` --- end-to-end implementation and learning sequence.
-   `PROGRESS_TRACKER.md` --- milestones, task status and validation
    evidence.
-   `ADR_LOG.md` --- architecture decisions and trade-offs.
-   `DATA_CATALOG.md` --- knowledge sources, datasets and metadata.

## Working agreement

1.  Work incrementally; do not generate the whole application at once.
2.  For each task: explain, identify the exact file, provide commented
    code, explain design choices, run, inspect and validate.
3.  Do not move on until the current task is understood and validated.
4.  Distinguish custom implementations from framework-provided
    components.
5.  Never commit secrets, credentials or real customer data.
6.  Keep business policies, test data and evaluation ground truth
    consistent.
7.  Record important decisions in `ADR_LOG.md`.
8.  Update `PROGRESS_TRACKER.md` after validated milestones.
9.  Label synthetic data clearly and respect external dataset licences.
10. Avoid unnecessary infrastructure complexity; introduce distributed
    services only when justified.

## Initial technology direction

Python, LangChain, LangGraph, Groq-hosted LLM, Jina
embeddings/reranking, Qdrant, BM25, PostgreSQL, FastAPI, React, GitHub
Actions, Docker, OpenTelemetry, Prometheus, Grafana, Dynatrace,
LangSmith, and AWS as the reference cloud.

Check versions, APIs, compatibility and cost at implementation time.


## Milestone 0 decision baseline

The Nexora Cloud business blueprint is approved: B2B SaaS, global customer market, INR base/reference currency, hybrid support (24×7 P1 critical coverage with standard priorities handled during business hours), and strict human approval for sensitive actions. See `BUSINESS_BLUEPRINT.md` for the detailed synthetic business model, support domains, lifecycle, sample SLA targets, data boundaries and open operational decisions.
