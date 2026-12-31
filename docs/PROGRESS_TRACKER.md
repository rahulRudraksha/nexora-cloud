# Project Progress Tracker

Update after each validated task. A task is not complete until
implementation, execution output and relevant tests have been reviewed.

## Status definitions

-   `NOT STARTED` --- not begun
-   `IN PROGRESS` --- learning or implementation underway
-   `BLOCKED` --- waiting on a dependency or decision
-   `VALIDATED` --- implemented, executed and reviewed
-   `DEFERRED` --- intentionally postponed with reason

## Current status

**Overall:** Milestone 0 business decisions approved and business blueprint finalized. Engineering setup and implementation remain pending.

  -----------------------------------------------------------------------
  Workstream              Status                  Evidence / notes
  ----------------------- ----------------------- -----------------------
  Business blueprint      VALIDATED               B2B, global market, INR,
                                                  hybrid support and strict
                                                  human approval finalized

  Architecture            IN PROGRESS             Logical architecture
                                                  documented; ADRs
                                                  proposed

  Knowledge corpus        NOT STARTED             TXT corpus and selected
                                                  PDFs pending

  GitHub repository       NOT STARTED             Create repository and
                                                  initial commit

  Advanced RAG            NOT STARTED             Prior learning exists;
                                                  new project
                                                  implementation pending

  Agentic workflows       NOT STARTED             Pending RAG foundation

  Backend/database        NOT STARTED             PostgreSQL/FastAPI
                                                  design pending

  CI/CD                   NOT STARTED             GitHub Actions pending

  Cloud deployment        NOT STARTED             AWS design and cost
                                                  review pending

  Observability           NOT STARTED             OpenTelemetry,
                                                  Prometheus, Grafana and
                                                  Dynatrace pending
  -----------------------------------------------------------------------

## Milestone 0 --- Product foundation

-   [x] Finalize company/product model and approved business choices.
-   [x] Finalize six support domains.
-   [x] Define baseline ticket lifecycle.
-   [x] Define baseline policy scenarios, SLA targets and strict AI action boundary.
-   [x] Define source-of-truth boundaries for vector knowledge vs transactional data.
-   [ ] Complete detailed approval matrix and operational calendars.
-   [ ] Review and ratify initial ADRs.
-   [ ] Create GitHub repository.
-   [ ] Add repository documentation and contribution conventions.

## Validation log

  ---------------------------------------------------------------------------
  Date           Task           Command / test Result          Status
  -------------- -------------- -------------- --------------- --------------
  2026-12-31   Business       User-approved   Blueprint      VALIDATED
              blueprint      choices          finalized;
                                             Milestone 0
                                             business scope approved  

  ---------------------------------------------------------------------------

## Decisions and blockers

Record unresolved questions here. Do not silently invent business rules
or allow inconsistent values across documents.

## Next action

Next: review/ratify the architecture decisions, complete the remaining operational details (approval matrix and support calendars), then create the GitHub repository and begin the synthetic knowledge corpus. Do not start policy-corpus authoring until each policy has an approved owner, version and effective date.
