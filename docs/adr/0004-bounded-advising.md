# ADR-0004. Limit the agent to read-only academic tools

Status: Proposed | Date: 24 December 2026 | Owner: Medina Nurbek | Supervisor review: Pending

## Context

A student may ask for a GPA calculation and an eligibility decision in a single message. Both answers must refer to the same authorised record. A fluent answer alone cannot establish which credits, prerequisites or policy sections were used.

## Decision

Let the model propose a route and explain verified outputs. C03 admits only GPA and score calculations, degree audit, plan validation and evidence lookup. It may ask for clarification. The server controls access and versions. Record confirmation, rule publication and enrolment are outside the tool list. This follows the least-privilege guidance in [4].

## Alternatives and trade-offs

| Option | Advantage for PA2 | Cost or limitation |
| --- | --- | --- |
| Read-only tools | Deterministic services produce the values. Both calls can share a checked revision and a trace. | Schemas, routing checks and error handling require work. An incorrect route can still lead to a poor answer. |
| Document-only chat | A single prompt with retrieved rules provides a straightforward comparison baseline. | It has no independent execution trace for a calculation or plan check. A plausible explanation can conceal a wrong result. |
| Direct forms only | Students can run each task without a provider and inspect the inputs. | Students must select and combine tools themselves. This option remains the fallback for an outage. |

The first row is the proposed choice. The comparison is a design assessment. Performance and user outcomes have not been measured.

## Consequences for implementation

For POST /advice, C02 binds the owner, revision and rule version. C11 screens the request. C03 validates the proposed operation and arguments, rejects owner overrides and checks each result before display. C12 retains version IDs and synthetic replay references. Exclude private prompt text from diagnostics.

## Worked scenario

One request can report a GPA of 70 / 30 = 2.33 and a missing prerequisite B for E. If credits are absent, ask for them and keep any independently established plan violations. C05 also validates weights, calculates the attainable GPA and finds the minimum final score. The model must preserve those results.

## Verification plan

AT-12 requires both calls on one revision. NT-01 checks 20 numerical cases. NT-04 compares 20 matched bilingual questions with and without tools. Require at least 18/20 complete agent answers, including all five clarifications. NT-06 checks replay and NT-07 checks private markers.

## When to reconsider

Keep direct forms available if the agent misses the target. Inspect routing and evidence errors before adding tools. Reassess the provider if SC-03 cannot establish a permitted data route. No provider has been approved for real records.

## Traceability

- Quality attributes: Accuracy, privacy and traceability
- Requirements: FR-04 FR-05 FR-06 FR-07 FR-11 FR-12 FR-13 NFR-01 NFR-04 NFR-06 NFR-07
- Views: V1 V3 V4 V5 V6
- Components: C01 C02 C03 C05 C06 C08 C10 C11 C12
- Acceptance tests: AT-04 AT-05 AT-06 AT-07 AT-11 AT-12 AT-13 NT-01 NT-04 NT-06 NT-07
- Related backlog items: PB-08 PB-12 PB-13 PB-14 PB-15
- Related issues: [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14) [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15)

[Decision register](../pa2/architecture-decisions.md) · [Architecture](../pa2/architecture.md) · [Implementation map](../pa2/architecture-map.md) · [SRS](../pa2/requirements.md) · [Acceptance catalogue](../pa2/acceptance-cases.md) · [Pilot checks](../pa2/standards-evidence.md)

## Evidence

[4] OWASP Gen AI Security Project, “LLM06:2025 Excessive Agency,” 2025. [Online]. Available: [Publisher](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/). Accessed Dec. 24, 2026.
