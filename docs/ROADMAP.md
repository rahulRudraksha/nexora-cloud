# End-to-End Roadmap

Implement and validate each phase incrementally. Add dates and estimates
after the business blueprint and repository setup.

## Phase 0 --- Product and engineering foundation

-   [x] Finalize company/product model: B2B SaaS, global market, INR base currency.
-   [x] Define six support domains and baseline ticket lifecycle.
-   [x] Define baseline SLA targets and hybrid support model (24×7 P1; standard priorities in business hours).
-   [x] Define strict human approval boundary for sensitive AI actions.
-   [x] Define document-RAG vs authoritative transactional-data boundaries.
-   [ ] Complete detailed approval matrix, business-hours calendar and P2 after-hours escalation.
-   [ ] Ratify architecture decisions and synthetic-data/licensing rules.
-   [ ] Create GitHub repository and workflow conventions.

## Phase 1 --- Multi-source ingestion

-   [ ] TXT, PDF, scanned PDF/OCR, Excel, CSV and HTML ingestion.
-   [ ] Website ingestion.
-   [ ] REST API ingestion.
-   [ ] PostgreSQL access through application services.
-   [ ] GraphQL integration extension.
-   [ ] Validation, cleaning, metadata, lineage and deduplication.
-   [ ] Incremental ingestion, failure recovery and versioning.

## Phase 2 --- Advanced processing and indexing

-   [ ] Recursive, structure-aware and semantic chunking.
-   [ ] Parent-child retrieval.
-   [ ] Table-aware extraction/chunking.
-   [ ] Metadata and access filtering.
-   [ ] Embedding model comparison.
-   [ ] Qdrant indexing and lifecycle.
-   [ ] Custom implementations vs LangChain built-ins.

## Phase 3 --- Advanced retrieval

-   [ ] Dense retrieval and BM25.
-   [ ] Hybrid retrieval and RRF.
-   [ ] MMR.
-   [ ] Query rewriting, multi-query and decomposition.
-   [ ] HyDE.
-   [ ] Reranking and contextual compression.
-   [ ] Self-corrective and version-aware retrieval.
-   [ ] Evidence and citation validation.

## Phase 4 --- RAG evaluation

-   [ ] Ground-truth dataset: answerable, unanswerable, ambiguous and
    adversarial.
-   [ ] Precision@K, Recall@K, MRR and NDCG.
-   [ ] Correctness, relevance, completeness and faithfulness.
-   [ ] Citation correctness.
-   [ ] RAGAS and LangSmith experiments.
-   [ ] Latency, token and cost baselines.
-   [ ] Regression evaluation gates.

## Phase 5 --- Ticket triage and specialist workflows

-   [ ] Ticket schema and ingestion.
-   [ ] Pydantic structured output.
-   [ ] Category/subcategory, priority, language and sentiment.
-   [ ] Missing-information detection.
-   [ ] Billing, technical, account, refund, order/delivery and general
    workflows.
-   [ ] Confidence-based routing and fallback.

## Phase 6 --- Investigation and resolution

-   [ ] RAG with ticket history.
-   [ ] RAG with PostgreSQL-backed business services.
-   [ ] REST tools and GraphQL extension.
-   [ ] Mock payment, order and account services.
-   [ ] Evidence aggregation and contradiction handling.
-   [ ] Deterministic business rules.
-   [ ] Resolution recommendations.
-   [ ] Human approval and escalation.
-   [ ] Customer response, structured output and audit records.

## Phase 7 --- Agentic RAG and LangGraph

-   [ ] Tool calling and bounded execution.
-   [ ] ReAct-style workflows and multi-step investigation.
-   [ ] Reflection, corrective retrieval and memory where justified.
-   [ ] Retry and fallback policies.
-   [ ] LangGraph state, nodes, edges, loops and conditional routing.
-   [ ] Checkpointing, resumability and human-in-the-loop.
-   [ ] Supervisor and specialist collaboration where justified.

## Phase 8 --- Backend and frontend

-   [ ] FastAPI, API contracts and OpenAPI.
-   [ ] PostgreSQL schema and migrations.
-   [ ] Authentication, authorization and tenant isolation.
-   [ ] React support dashboard.
-   [ ] Ticket search/detail, investigation timeline and approval UI.

## Phase 9 --- Security and reliability

-   [ ] RBAC and least privilege.
-   [ ] PII detection/masking.
-   [ ] Prompt injection and untrusted-input controls.
-   [ ] Tool permission boundaries.
-   [ ] Secrets management and audit trails.
-   [ ] Rate limiting, idempotency and transaction handling.
-   [ ] Unit, integration, contract, security and load tests.
-   [ ] Backup, recovery, retention and deletion workflows.

## Phase 10 --- GitHub and CI/CD

-   [ ] Branching, pull requests and code review.
-   [ ] GitHub Actions.
-   [ ] Formatting, linting and type checking.
-   [ ] Automated test suites and RAG quality gates.
-   [ ] Dependency/security scanning.
-   [ ] Container build and registry.
-   [ ] Staging deployment and smoke tests.
-   [ ] Production approval, release verification and rollback.

## Phase 11 --- Cloud deployment

-   [ ] AWS architecture and networking.
-   [ ] Application/container hosting.
-   [ ] Managed PostgreSQL, object storage and vector hosting.
-   [ ] Background workers and queues.
-   [ ] Secrets, identity and access.
-   [ ] Scaling, availability, cost controls and disaster recovery.

## Phase 12 --- Observability and AI operations

-   [ ] OpenTelemetry instrumentation.
-   [ ] Structured logs and correlation IDs.
-   [ ] Prometheus metrics and Grafana dashboards.
-   [ ] Dynatrace APM integration.
-   [ ] LangSmith tracing and evaluations.
-   [ ] LLM token, latency and cost tracking.
-   [ ] Retrieval, answer and agent metrics.
-   [ ] Alerts, runbooks and operational reviews.

## Completion criteria

The project is complete only when it has reproducible setup/deployment,
documented architecture and trade-offs, automated tests and evaluations,
secure data/secret handling, observable workflows, bounded/auditable
tool execution, a demonstrated human approval path, CI/CD with release
controls, operational dashboards/runbooks, and documented limitations.
