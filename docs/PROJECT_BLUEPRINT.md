# Project Blueprint

## 1. Product vision

**Nexora AI Support Automation Platform** is a fictional enterprise SaaS
support platform combining RAG, controlled agentic workflows,
business-system integrations and human oversight.

It should ingest governed knowledge, classify tickets, route to
specialists, retrieve authorized evidence, investigate customer-specific
facts through APIs/databases, recommend resolutions, execute only
authorized actions, request human approval when needed, and produce
traceable responses.

## 2. Scope decisions

### Included knowledge sources

-   TXT
-   PDF, including scanned PDFs through OCR
-   Excel
-   CSV
-   HTML
-   Websites
-   REST APIs
-   PostgreSQL data through controlled application services
-   GraphQL integration as an extension

### Excluded ingestion formats

-   DOCX
-   Markdown

Markdown remains the canonical format for project documentation,
tracking, ADRs, runbooks and learning notes.

### Separate knowledge from live business data

  -----------------------------------------------------------------------
  Information                         Preferred source
  ----------------------------------- -----------------------------------
  Policies, troubleshooting guides,   Document knowledge base and
  technical manuals                   vector/keyword retrieval

  Current ticket status and history   PostgreSQL/application API

  Customer account state              Authoritative account
                                      service/database

  Order and delivery status           Order service/API

  Payment and transaction status      Payment service/API

  SLA policy                          Knowledge base

  SLA deadline calculation            Deterministic application logic
  -----------------------------------------------------------------------

PostgreSQL is a database. GraphQL is an API query language, not a
database alternative. Start with PostgreSQL and FastAPI; add GraphQL
later as an integration exercise.

## 3. Specialist domains

1.  Billing
2.  Technical support
3.  Account management
4.  Cancellation and refunds
5.  Orders and delivery
6.  General support

Use specialist chains and tools where appropriate. Do not create
autonomous agents where a deterministic chain or service is sufficient.

## 4. Logical architecture

1.  Experience: React dashboard, ticket submission, response review and
    approvals.
2.  Application: FastAPI, REST APIs, validation, authentication and rate
    limiting.
3.  Orchestration: LangChain, LCEL, specialist chains, tools and
    LangGraph.
4.  Intelligence: retrieval, embeddings, BM25, hybrid search, reranking,
    compression and evaluation.
5.  Data/integrations: PostgreSQL, Qdrant, object storage, REST/GraphQL
    services.
6.  Infrastructure: containers, cloud hosting, queues, secrets and
    CI/CD.
7.  Observability: OpenTelemetry, Prometheus, Grafana, Dynatrace and
    LangSmith.
8.  Governance/security: RBAC, tenant isolation, PII controls, audit,
    approvals and model governance.

These are logical layers, not a requirement for eight microservices.
Start with a modular application.

## 5. Advanced RAG

Multi-format ingestion; metadata and lineage; recursive,
structure-aware, semantic and parent-child chunking; built-in vs custom
retrievers; dense and BM25 retrieval; hybrid search/RRF; metadata and
access filtering; MMR; query rewriting, multi-query and decomposition;
HyDE; reranking; contextual compression; self-corrective retrieval;
version-aware retrieval; citations and evaluation.

## 6. Agentic capabilities

Structured triage; specialist routing; tool calling; RAG with APIs and
SQL-backed services; multi-step investigation; evidence aggregation;
resolution recommendations; bounded retries and fallback; memory where
justified; human approval; LangGraph state, loops, checkpointing and
supervisor patterns.

## 7. Enterprise engineering

Modular architecture, API contracts, PostgreSQL transactions,
authentication, authorization, RBAC, tenant isolation, PII protection,
prompt-injection controls, tool permissions, idempotency, audit trails,
automated tests, GitHub workflow, CI/CD, container builds, deployment,
rollback, backups, secrets, cost controls and observability.

## 8. Initial technology direction

  Concern                  Initial choice
  ------------------------ ----------------------------------
  Language                 Python
  AI framework             LangChain, then LangGraph
  LLM                      Groq-hosted model initially
  Embeddings/reranking     Jina initially
  Vector store             Qdrant
  Keyword retrieval        BM25
  Transactional database   PostgreSQL
  Backend                  FastAPI
  Frontend                 React
  Evaluation               Custom metrics, RAGAS, LangSmith
  Telemetry                OpenTelemetry
  Metrics/dashboard        Prometheus and Grafana
  Enterprise APM           Dynatrace
  Source control/CI        GitHub and GitHub Actions
  Containers               Docker
  Reference cloud          AWS

These choices are provisional until validated for requirements,
compatibility, cost and deployment.

## 9. Non-negotiable principles

-   LLM output is not the source of truth for transactions.
-   Retrieval must respect user and tenant permissions.
-   Sensitive actions require deterministic authorization and
    appropriate approval.
-   Automated resolutions retain evidence and audit history.
-   Agent loops, retries, tool calls and costs are bounded.
-   Evaluation is part of development and CI/CD.
-   Synthetic data is labelled.
-   Never commit secrets or real customer data.
-   Prefer a modular monolith until service separation is justified.
