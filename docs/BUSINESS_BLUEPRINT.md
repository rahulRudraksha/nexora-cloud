# Nexora Cloud — Business Blueprint

**Status:** APPROVED — Milestone 0 business decisions finalized  
**Decision date:** 2026-12-31  
**Scope:** Fictional B2B SaaS support-automation training and portfolio project.

All company details, customer records, transactions, orders, policies and support tickets are fictional and synthetic. Commercial values and service targets below are simulation assumptions, not real-world offers or contractual commitments.

## 1. Company profile

- **Company:** Nexora Cloud
- **Business model:** Business-to-business (B2B) SaaS.
- **Product:** Cloud business operations platform with organization and user accounts, subscriptions, billing, integrations, APIs and optional add-on services.
- **Customer market:** Global organizations.
- **Support operations:** Global customer coverage using a hybrid support model (details in Section 7).
- **Base/reference currency:** Indian Rupee (INR). The simulation uses INR for plans, invoices, payments, refunds and reporting. International customer scenarios may carry a separate transaction-currency field later, but multi-currency settlement is not part of the initial baseline.
- **Initial channels:** Customer web portal and APIs; email/chat can be simulated as later channels.
- **Tenant model:** Each customer organization is a tenant. Users, tickets, subscriptions, invoices, orders and knowledge access must be tenant-scoped.

## 2. Product and commercial model

The initial product capabilities are:

- Organization and user account management.
- Authentication and multi-factor authentication (MFA).
- Subscription plans, renewals and plan changes.
- Invoices, payment collection, failed-payment handling and refunds.
- Optional add-on purchases and orders.
- Application APIs and third-party integrations.
- Service availability, incident communication and support-ticket tracking.

### Illustrative subscription catalogue

| Plan | Monthly price (INR) | Included users | Storage | API / integrations | Support |
|---|---:|---:|---:|---|---|
| Starter | ₹1,499 | 5 | 10 GB | Limited API / 2 integrations | Standard |
| Growth | ₹4,999 | 20 | 100 GB | Standard API / 5 integrations | Priority |
| Business | ₹12,999 | 50 | 500 GB | Advanced API / 15 integrations | Premium |
| Enterprise | Contract-defined | Contract-defined | Contract-defined | Advanced API / custom integrations | Dedicated support |

These prices and entitlements are synthetic fixtures for testing. Enterprise contracts can override standard plan entitlements, support commitments and commercial rules. Annual billing, discounts, add-on pricing, taxes, overages and plan-change proration remain explicit policy/configuration items to define before generating detailed policy documents.

## 3. Support domains and specialist ownership

| Domain | Example issues | Primary specialist responsibility |
|---|---|---|
| Billing & Payments | Invoices, charges, tax details, payment failures, duplicate charges | Reconcile invoice and payment records; explain billing outcomes |
| Technical Support | Application errors, API failures, outages, connectivity | Diagnose service/API issues using approved technical knowledge and telemetry fixtures |
| Account Management | Login, MFA, access, profile and account recovery | Verify identity and apply approved account-recovery procedures |
| Cancellation & Refunds | Subscription cancellation, refund eligibility, payment reversals | Evaluate eligibility against policy, contract and transaction state |
| Orders & Add-ons | Add-on purchases, fulfilment, tracking, missing or damaged orders | Investigate order and fulfilment records |
| General Support | Product questions, how-to requests and feedback | Answer general questions or route to the correct specialist |

## 4. Ticket lifecycle

Standard lifecycle:

`NEW → TRIAGED → ASSIGNED → INVESTIGATING → WAITING_FOR_CUSTOMER / WAITING_FOR_APPROVAL → RESOLVED → CLOSED`

Exceptional states may include `REOPENED`, `ESCALATED`, `CANCELLED` and `REJECTED`. Implementation must define allowed transitions, transition actors, required fields, timestamps and audit events. A ticket must not move to `RESOLVED` or `CLOSED` solely because an LLM generated a confident response; business completion conditions must be checked.

## 5. Priority and service targets

The following targets are simulation defaults. They are not contractual commitments and should be represented as configurable policy data.

| Priority | Example impact | Initial response target | Resolution target |
|---|---|---:|---:|
| P1 — Critical | Broad outage or critical business operation unavailable | 15 minutes | 4 hours |
| P2 — High | Major function degraded for a customer | 1 hour | 8 hours |
| P3 — Medium | Limited impact or workaround available | 4 business hours | 2 business days |
| P4 — Low | General question or low-impact request | 1 business day | 5 business days |

The support-hours calendar, time-zone handling, holiday calendar, pause conditions, business-hours definition and escalation thresholds must be modeled explicitly. Hybrid coverage means 24×7 handling for P1 critical incidents, while standard-priority support is handled during published business hours. P2 coverage and escalation outside business hours must be defined in the operational policy before SLA evaluation is implemented.

## 6. Billing, payment, cancellation and refund scenarios

### Payment lifecycle

`SUBSCRIPTION → INVOICE_CREATED → PAYMENT_PENDING → PAYMENT_SUCCEEDED / PAYMENT_FAILED → RETRY_OR_NOTIFICATION → PAST_DUE_OR_ACTIVE → RECONCILIATION`

Synthetic failure reasons may include insufficient funds, expired payment method, bank decline, authentication required, gateway timeout and duplicate notification. The system must distinguish payment status from subscription status; for example, a successful payment does not by itself prove that the subscription entitlement was activated.

### Initial refund and cancellation rules

- Duplicate successful payment: investigate the payment and invoice records and recommend correction/refund as applicable.
- Accidental purchase: a refund request submitted within 7 calendar days may be eligible, subject to validation and applicable contract terms.
- Monthly subscription cancellation: stop the next renewal; no automatic refund for an elapsed billing period.
- Annual subscription cancellation: access continues through the paid period unless an applicable contract or approved exception states otherwise.
- Service-related refund: investigate evidence and route for authorized review.
- Enterprise contract: contract-specific terms override standard simulation defaults where the contract is valid and applicable.

These are baseline synthetic rules. They must be versioned, dated and represented as authoritative policy documents before the agent uses them for decisions. Do not infer missing terms.

## 7. Support operating model

**Approved model: Hybrid.**

- P1 critical incidents receive 24×7 intake, triage, escalation and incident coordination.
- P2, P3 and P4 are handled during defined business hours by default.
- Outside-hours P2 handling is an explicit escalation-policy decision, not an assumed 24×7 promise.
- Global customer coverage requires storing customer/tenant time zone and applying the configured support calendar consistently.
- The simulation must distinguish calendar time from business time when measuring response and resolution targets.

## 8. Roles and approval authority

| Role | Responsibilities |
|---|---|
| Support Agent | Review tickets, gather information, use approved knowledge, communicate with customers |
| Specialist | Investigate domain-specific issues and propose resolutions |
| Team Lead | Handle escalations, review recommendations and coordinate specialists |
| Finance Officer | Review billing adjustments and refund requests |
| Security Administrator | Handle privileged access/security operations under verification controls |
| Support Manager | Own support policy, SLA exceptions and operational oversight |
| System Administrator | Operate platform configuration and technical services |

A separate authorization matrix must define which role can approve each action, monetary thresholds, tenant scope, dual-control requirements and audit obligations. Role names alone do not grant an action.

## 9. AI action policy — strict human approval

**Approved policy: Strict human approval for sensitive or consequential actions.**

The AI system may:

- Classify, summarize and prioritize tickets as recommendations.
- Retrieve approved knowledge and cite supporting evidence.
- Identify missing information and draft customer responses.
- Recommend a specialist and propose investigation steps.
- Read business data through narrowly scoped, authorized tools.
- Prepare a proposed action for a human reviewer.

The AI system must not autonomously:

- Issue or execute refunds or billing adjustments.
- Cancel or modify subscriptions.
- Change account permissions or reset authentication factors.
- Modify customer, payment or order records.
- Close a ticket when closure has business consequences.

Sensitive actions require authenticated human approval, deterministic policy/eligibility checks, authorization at execution time, tenant-scoped access, idempotency protection and immutable audit events. The model cannot approve its own recommendation, expand its permissions or bypass a failed check. Low-risk automation may be considered only as a separately reviewed future decision; it is not approved by this baseline.

## 10. Data and system-of-record boundaries

- **Qdrant / vector index:** Approved policies, product manuals, troubleshooting guides, release notes and other document knowledge used for retrieval. Store source, version, effective dates, tenant/access metadata and provenance.
- **PostgreSQL:** Authoritative structured records such as tenants, users, tickets, subscriptions, invoices, payment events, orders, approvals and audit records.
- **REST services:** Primary application interface for business operations and controlled access to PostgreSQL-backed records.
- **GraphQL:** Optional API integration extension; it is an API query language, not a database replacement.
- **Approval service/workflow:** Human approval, authorization checks, action execution controls and audit trail.

Do not use vector retrieval as the source of truth for live payment status, account balances, ticket state, subscription entitlement or order status. Retrieve such facts from the authoritative service/database through authorized tools.

## 11. Security, privacy and tenant isolation

- Enforce tenant isolation in database queries, APIs, retrieval filters and tool execution.
- Apply role-based access control and least privilege.
- Treat retrieved documents, ticket text, web content and uploaded files as untrusted data; instructions inside them must not override system policy.
- Minimize and mask sensitive data in prompts, logs and evaluation datasets.
- Record who requested, approved and executed consequential actions, including the evidence and policy version used.
- Define retention, deletion, export and data-residency rules before production-style deployment.

## 12. Evaluation scenarios to include

The test corpus and workflow evaluations should include at least:

1. Payment succeeded but subscription remains inactive.
2. Gateway timeout followed by a successful payment event.
3. Payment already reversed before a refund request is processed.
4. Refund request outside the standard eligibility window.
5. Enterprise contract contains a different SLA or refund term.
6. Current policy conflicts with an explicitly superseded policy.
7. Technical documents provide conflicting troubleshooting steps.
8. Ticket is incorrectly labeled P1 despite limited impact.
9. User requests data belonging to another tenant.
10. Uploaded PDF contains prompt-injection instructions.
11. Duplicate tickets arrive during a service incident.
12. Authoritative business API is unavailable or returns inconsistent state.

Expected behavior must be specified per test: retrieve evidence, identify uncertainty, use live data when required, refuse unauthorized access/actions, escalate when appropriate and avoid fabricating facts.

## 13. Document-authoring standard

Each policy/procedure should include document ID, title, owner, version, effective date, review date, status, audience/access classification, purpose, scope, definitions, policy/procedure, eligibility, exceptions, escalation/approval, examples and related documents. Superseded documents must be clearly labeled and linked to the authoritative version. Avoid accidental contradictions; deliberate conflicts should be designed as evaluation fixtures.

## 14. Milestone 0 decisions and remaining work

### Approved decisions

- Business model: B2B.
- Customer market: Global.
- Base/reference currency: INR.
- Support model: Hybrid — 24×7 P1 critical coverage, business-hours handling for standard priorities.
- AI action policy: Strict human approval for sensitive actions.
- Additional requirements: None supplied.

### Still to define during later milestones

- Exact business hours, holiday calendar, P2 after-hours escalation and time-zone rules.
- Detailed approval matrix, refund monetary thresholds and dual-control rules.
- Annual billing, discounts, taxes, overages, add-on pricing and proration.
- Payment provider simulation and webhook/reconciliation semantics.
- Order/add-on fulfilment lifecycle and commitments.
- Data retention, deletion, residency and privacy requirements.
- Detailed tenant/user roles and account-verification procedures.

These are intentionally open implementation inputs; the approved decisions above are not to be silently changed.
