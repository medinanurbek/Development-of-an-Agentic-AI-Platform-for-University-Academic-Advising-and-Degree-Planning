# ADR-0005. Distinguish invalid plans from missing evidence

Status: Proposed | Date: 24 December 2026 | Owner: Medina Nurbek | Supervisor review: Pending

## Context

A missing offering calendar and a known prerequisite violation have different consequences. The student needs to know whether to edit the plan, request a document or do both. The student also needs to distinguish an allowable partial plan from a completed degree.

## Decision

Use a deterministic validator for the student’s own plan. Return invalid if any violation is proven. Otherwise return unresolved if evidence is incomplete or conflicting. Return valid only after all applicable checks succeed. Preserve all reasons and calculate degree progress separately.

## Alternatives and trade-offs

| Option | Advantage for PA2 | Cost or limitation |
| --- | --- | --- |
| Three outcomes | Separates known errors from missing evidence. A student can repair one issue and request evidence for another. | Rules must represent unknown values explicitly. The interface must distinguish pending evidence from a blocked course. |
| Binary pass or fail | A single flag is easy to display and filter. | A missing calendar could be mistaken for a prohibition or permission. The student cannot tell which action to take. |
| Generate a schedule | A solver could search alternative terms and optimise a completion date. | It still needs trustworthy offerings and prerequisites. Search adds scope beyond checking a student-entered plan. |

The first row is the proposed choice. The comparison is a design assessment. Performance and user outcomes have not been measured.

## Consequences for implementation

C10 publishes reviewed versions. C08 supplies rules for the selected intake and term. C06 checks prerequisites, availability, credit limits, groups and duplicate attempts. Courses in the same term count as prerequisites only under an explicit concurrency rule. Later terms may assume earlier courses pass. The audit counts actual completions only.

## Worked scenario

P02 passes. P27 has no offering calendar, so the student needs more evidence. P30 also lacks prerequisite B. The result is invalid and the missing calendar remains visible. In P09 and P25 the same proposed pair changes status only when the rule permits concurrent study.

## Verification plan

AT-10 requires the expected status and every reason for all 30 plans. AT-09 compares four degree audits. In AT-11, reject an expired or wrong-intake source. In the NT-05 usability study, U4 checks whether a student can repair P08 without dropping a course.

## When to reconsider

Extend the rule model if a reviewed curriculum introduces an unrepresentable exception. Reconsider schedule search only if automatic planning enters scope and the offering data have been verified. Keep the validator as an independent check on any generated plan.

## Traceability

- Quality attributes: Correctness and explainability
- Requirements: FR-09 FR-10 FR-11 NFR-05
- Views: V2 V3 V4 V6 V7
- Components: C01 C06 C08 C10 C12
- Acceptance tests: AT-09 AT-10 AT-11 NT-05
- Related backlog items: PB-10 PB-11 PB-12 PB-17
- Related issues: [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15)

[Decision register](../pa2/architecture-decisions.md) · [Architecture](../pa2/architecture.md) · [Implementation map](../pa2/architecture-map.md) · [SRS](../pa2/requirements.md) · [Acceptance catalogue](../pa2/acceptance-cases.md) · [Pilot checks](../pa2/standards-evidence.md)

## Evidence

The decision follows the project scope and synthetic plan fixtures in the linked acceptance catalogue. The example rules have no institutional authority.
