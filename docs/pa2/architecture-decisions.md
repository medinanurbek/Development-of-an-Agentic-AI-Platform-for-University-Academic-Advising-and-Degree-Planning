# Architecture decision records for PA2

One student has ten weeks and 150 hours to deliver the advising application for one Software Engineering intake. The design keeps academic calculations available when the language model fails. It also preserves the record and rules behind each result.

| Record | Proposed choice | Quality attributes | Views |
| --- | --- | --- | --- |
| [ADR-0002](../adr/0002-web-deployment.md) | One FastAPI application with separate modules | Maintainability and availability | V1 V3 V5 |
| [ADR-0003](../adr/0003-confirmed-revisions.md) | Preserve the inputs behind every saved scenario | Data integrity and reproducibility | V2 V3 V4 V6 |
| [ADR-0004](../adr/0004-bounded-advising.md) | Limit the agent to read-only academic tools | Accuracy, privacy and traceability | V1 V3 V4 V5 V6 |
| [ADR-0005](../adr/0005-plan-validation.md) | Distinguish invalid plans from missing evidence | Correctness and explainability | V2 V3 V4 V6 V7 |

## Relationship to the earlier design

ADR-0001 describes the wider diploma. ADR-0002 narrows the deployment decision to the PA2 web release. ADR-0003 defines the versions used by ADR-0004 and ADR-0005. The four records leave mobile clients, automatic scheduling, LMS access and model training outside this release.

See [ADR-0001](../adr/0001-modular-backend.md), the [PA1 charter](../project-charter.md) and the [seven diagrams](../../diagrams/pa2/README.md). The records are part of PB-07 and the related [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) submission work. They do not create new implementation hours or issue IDs.

## Evidence to prepare

| Record | Demonstration with synthetic data | Evidence |
| --- | --- | --- |
| ADR-0002 | Block the model endpoint and open the direct GPA and plan forms. Capture the outage response and the absence of provider calls from both forms. | AT-13 and NT-02 |
| ADR-0003 | Save X on r1. Confirm the correction as r2. Restart the API and database. Compare the original X with a copy recalculated on r2. | AT-03, AT-08 and NT-03 |
| ADR-0004 | Use one request for GPA and a plan check. Match the request, revision and rule IDs in both tool records. Repeat with missing credits and examine the clarification. | AT-12, NT-04 and NT-06 |
| ADR-0005 | Run P02, P27 and P30. Show the three different states. In P30, preserve the missing calendar as well as the failed prerequisite. | AT-09, AT-10 and AT-11 |

See [requirements](requirements.md), [implementation map](architecture-map.md), [acceptance cases](acceptance-cases.md), [backlog](product-backlog.md) and [AI use record](../ai-log.md).

## Status and review

Medina Nurbek owns these proposals. Supervisor review is pending. Record the review date, reviewer, decision, rationale and affected tests when feedback arrives. Preserve the previous decision if a later ADR replaces it. Product verification remains separate from design approval.

The PA2 architecture at db9d662 and the SRS at 83700c4 establish the project baseline. The numbered technical sources support particular mechanisms. The project defines the acceptance thresholds. No decision selects a model provider or authorises processing real student records.

Use `node scripts/check-pa2-adr.cjs` at the repository root to validate the cross-references. This checks the documentation only.

## References

[1] FastAPI, “Bigger Applications – Multiple Files,” FastAPI documentation. [Online]. Available: [Publisher](https://fastapi.tiangolo.com/tutorial/bigger-applications/). Accessed Dec. 24, 2026.

[2] PostgreSQL Global Development Group, “3.4. Transactions,” PostgreSQL 17 Documentation. [Online]. Available: [Publisher](https://www.postgresql.org/docs/17/tutorial-transactions.html). Accessed Dec. 24, 2026.

[3] PostgreSQL Global Development Group, “5.5. Constraints,” PostgreSQL 17 Documentation, secs. 5.5.3–5.5.5. [Online]. Available: [Publisher](https://www.postgresql.org/docs/17/ddl-constraints.html). Accessed Dec. 24, 2026.

[4] OWASP Gen AI Security Project, “LLM06:2025 Excessive Agency,” 2025. [Online]. Available: [Publisher](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). Accessed Dec. 24, 2026.
