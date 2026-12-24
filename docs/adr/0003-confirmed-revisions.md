# ADR-0003. Preserve the inputs behind every saved scenario

Status: Proposed | Date: 24 December 2026 | Owner: Medina Nurbek | Supervisor review: Pending

## Context

A student may try a hypothetical grade, sign out and later correct an earlier course. Reopening a saved scenario must show which grades and rules produced its original result. An edit in progress must have no effect on a confirmed calculation.

## Decision

Keep one editable draft per account. Explicit confirmation creates a new, immutable record revision. Each saved scenario points to its original revision and rule set. Show a stale label when either changes. Recalculate on a new version only by creating an explicitly requested copy.

## Alternatives and trade-offs

| Option | Advantage for PA2 | Cost or limitation |
| --- | --- | --- |
| Confirmed revisions | Reopening two scenarios reconstructs their inputs, including the grading rule in force. | Old versions consume space. The interface must explain stale results and handle retention limits. |
| Overwrite the profile | One current record is simple to edit and query. | Recalculation changes the meaning of a saved scenario unless its original inputs are stored separately. |
| Replay an event log | Each correction has a history and the record can be rebuilt at a chosen point. | Replay and event migration add work. PA2 needs confirmed snapshots, not every keystroke. |

The first row is the proposed choice. The comparison is a design assessment. Performance and user outcomes have not been measured.

## Consequences for implementation

C04 passes the expected draft version to C12. In one transaction, verify the owner and version, validate attempts, then confirm the revision [2]. A stale draft edit returns 409. Foreign keys bind each scenario to its inputs [3]. The application also checks ownership and intake compatibility.

## Worked scenario

In C17 the original X gives (70 + 40) / 40 = 2.75. After the correction in C20, the original X stays at 2.75 and displays a warning. A new X using the corrected record gives (80 + 40) / 40 = 3.00. The GPA difference reflects the changed record.

## Verification plan

AT-03 checks that an unconfirmed correction leaves the weighted sum at 70. AT-08 checks C17–C20. NT-03 must recover both scenarios after restart. As a further check, submit two confirmations for one draft version and require at most one new revision.

## When to reconsider

Review the design if SC-04 identifies a conflict between retention limits and replay. Immutability governs ordinary edits. Deletion and backup recovery still need an approved process for linked records.

## Traceability

- Quality attributes: Data integrity and reproducibility
- Requirements: FR-02 FR-03 FR-08 NFR-02 NFR-03
- Views: V2 V3 V4 V6
- Components: C02 C04 C05 C12 D01
- Acceptance tests: AT-02 AT-03 AT-08 NT-02 NT-03
- Related backlog items: PB-05 PB-09 PB-04
- Related issues: [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6)

[Decision register](../pa2/architecture-decisions.md) · [Architecture](../pa2/architecture.md) · [Implementation map](../pa2/architecture-map.md) · [SRS](../pa2/requirements.md) · [Acceptance catalogue](../pa2/acceptance-cases.md) · [Pilot checks](../pa2/standards-evidence.md)

## Evidence

[2] PostgreSQL Global Development Group, “3.4. Transactions,” PostgreSQL 17 Documentation. [Online]. Available: [Publisher](https://www.postgresql.org/docs/17/tutorial-transactions.html). Accessed Dec. 24, 2026.

[3] PostgreSQL Global Development Group, “5.5. Constraints,” PostgreSQL 17 Documentation, secs. 5.5.3–5.5.5. [Online]. Available: [Publisher](https://www.postgresql.org/docs/17/ddl-constraints.html). Accessed Dec. 24, 2026.
