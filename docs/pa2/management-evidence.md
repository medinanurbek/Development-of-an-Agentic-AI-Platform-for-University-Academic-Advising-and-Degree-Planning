# PA2 project management evidence

Medina Nurbek (SE-2409) is the sole student contributor. She owns requirements, design, implementation, verification and release evidence. The YouTrack account admin identifies her on the board. Aigerim Kydyrbekova advises on scope and academic sources. PA2 approval is pending.

[Repository](https://github.com/medinanurbek/Development-of-an-Agentic-AI-Platform-for-University-Academic-Advising-and-Degree-Planning) and [YouTrack board](https://medina-academic-planner.youtrack.cloud/agiles/204-1/218-1)

The YouTrack board showed 16 assigned cards on 24 December 2026. Thirteen were Open, ACP-2 was In Progress, ACP-1 was In Review and ACP-8 was Done. ACP-8 covers the earlier prototype. Its status does not establish completion of the PA2 web release.

The board covers the wider diploma project. Its original dates and requirement numbers predate PA2. The ten-week backlog in Section 1 defines the current delivery order. It schedules 19 Must stories for 150 hours and leaves three optional stories outside that budget. Several stories share a YouTrack issue.

The local range pa1..6c4ed0d contains 11 commits attributed to Medina Nurbek. The hashes below identify that evidence snapshot. The remote check found pa1 and prob-period-1. The PA2 changes and tag pa2 were not published at this checkpoint. PR #1 belongs to the earlier baseline.

| Issue | Priority / state | Stories | Commits | Evidence |
| --- | --- | --- | --- | --- |
| [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) | Major / Open | PB-07, 19 | 83700c4, 91e281c | Requirements, prioritised backlog, test catalogue and standards review. |
| [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) | Major / Open | PB-07 | fa614fc, db9d662, 552ada7 | Seven editable views and exports, component mappings and four architecture decisions. |
| [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) | Major / Open | PB-06, 13 | 317e29b, c128104 | Local model, GPA and plan tools, offline tests and measured traces. Integration remains open. |
| [ACP-12](https://medina-academic-planner.youtrack.cloud/issue/ACP-12) | Major / Open | PB-16 | 1890a50 | Forma HTML prototype and U1–U4 browser checks. No live account or university integration. |
| [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) | Major / Open | PB-15, 17 | 6c4ed0d | Paired comparison protocol and pilot criteria. The final study remains pending. |
| [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) | Major / Open | PB-07 | 4274215, e825fc8 | Weekly allocation, task dependencies and ten risks with owners and responses. |

## Reproduce ACP-10

Follow the [PoC instructions](../../services/backend/poc/README.md) and compare with the [measured run](../../services/backend/poc/measured.json). The HTML [prototype](../../apps/pa2-ux/index.html) simulates advice. See the [verification protocol](verification-plan.md), [plan](project-plan.md) and [risk register](risk-register.md).

Next, reconcile the board with PA2 weeks and add links to the reviewed changes. Verify the intake sources and database revisions before PB-08. Publish the reviewed branch, record feedback and create pa2 only on the exact submission commit.
