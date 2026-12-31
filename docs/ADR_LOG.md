# Architecture Decision Records

Record context, decision, alternatives, consequences and reconsideration
triggers.

## ADR-001 --- PostgreSQL for authoritative transactional business data

**Status:** Proposed

**Context:** Tickets, accounts, orders, subscriptions, payments,
approvals and action history require consistency and structured
relationships.

**Decision:** Use PostgreSQL as the initial relational system of record.
Access it through application services and controlled APIs. Do not allow
unrestricted LLM-generated production SQL.

**Alternatives:** MongoDB or another document database; direct database
access from agent code.

**Consequences:** Relational constraints, transactions, indexes and
mature tooling. Requires schema design, migrations, access controls and
connection management.

**Reconsider when:** Workload patterns or organizational constraints
demonstrate a concrete need for another persistence technology.

## ADR-002 --- GraphQL is an API option, not a database

**Status:** Proposed

**Context:** GraphQL was considered alongside PostgreSQL.

**Decision:** Use PostgreSQL for persistence and FastAPI REST endpoints
initially. Add GraphQL later as an integration/API-design exercise if
useful.

**Consequences:** Storage and API responsibilities remain distinct; REST
and GraphQL can be compared independently.

## ADR-003 --- Qdrant for initial vector retrieval

**Status:** Proposed

**Context:** Existing Qdrant experience and modest local hardware.

**Decision:** Use Qdrant locally first; evaluate managed hosting or
alternatives before production.

**Consequences:** Convenient development. Production must address
persistence, backups, availability, access control and scaling.

## ADR-004 --- Start with a modular monolith

**Status:** Proposed

**Context:** Immediate microservices would add operational overhead
before boundaries and scaling needs are known.

**Decision:** Start with a modular backend and separately runnable
workers where needed. Split services only when justified.

**Consequences:** Simpler development, testing and deployment. Modules
need clear interfaces.

## ADR-005 --- Separate knowledge retrieval from live business data

**Status:** Proposed

**Context:** Policies and technical guidance are document-oriented;
ticket status, account state, orders and payments are transactional and
time-sensitive.

**Decision:** Use RAG for approved knowledge documents and authoritative
APIs/database services for live business facts. Combine evidence in the
investigation layer.

**Consequences:** Better freshness and source-of-truth discipline, with
additional integration and error-handling work.

## ADR-006 --- OpenTelemetry as instrumentation foundation

**Status:** Proposed

**Context:** The project targets open-source observability and
enterprise APM.

**Decision:** Instrument traces and metrics with OpenTelemetry where
supported. Integrate Prometheus/Grafana and evaluate Dynatrace as an APM
backend. Use LangSmith for LLM/agent tracing and evaluation.

**Consequences:** Vendor-neutral instrumentation and cross-layer
correlation. Sensitive-data filtering is essential.

## ADR template

### ADR-NNN --- Title

-   **Status:** Proposed / Accepted / Rejected / Superseded
-   **Context:**
-   **Decision:**
-   **Alternatives:**
-   **Consequences:**
-   **Security / operational considerations:**
-   **Reconsider when:**
