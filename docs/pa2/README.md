# PA2 requirements, standards and architecture

This package specifies the ten-week, single-intake web application in the [PA1 charter](../project-charter.md). The [earlier diploma requirements](../requirements.md) remain a separate historical baseline. Use the PA2 IDs below when citing this release.

1. [Software requirements specification](requirements.md) defines 15 functional and 8 quality requirements.
2. [Product backlog](product-backlog.md) ranks 22 items and allocates the 150 course hours.
3. [Traceability matrix](traceability.md) links each requirement to its test, fixture, story and related YouTrack issue.
4. [Acceptance test catalogue](acceptance-cases.md) defines synthetic numerical, audit, plan, access, bilingual and usability fixtures.
5. [AI use record](../ai-log.md) identifies assisted work and prompts.
6. [Standards check](standards-check.md) applies selected 29148 and 42010 guidance and screens domestic sources, including Law No. 94-V identified with the supervisor.
7. [View mappings and review actions](standards-evidence.md) records the scope changes, two additional views and the proposed pilot checks. Run `node scripts/check-pa2-standards.cjs` for the reference check.
8. [Architecture and diagrams](architecture.md) explains seven views, design alternatives and their links to the proposed implementation. Use the [diagram index](../../diagrams/pa2/README.md) to edit or print each figure.
9. [Implementation map](architecture-map.md) connects the 23 requirements with components, views, acceptance tests and proposed API routes. Run `node scripts/check-pa2-architecture.cjs` to check its references.
10. [Architecture decision records](architecture-decisions.md) compare deployment, record versioning, agent permissions and course-plan validation options. Run `node scripts/check-pa2-adr.cjs` to check links to requirements and planned tests.

11. [Proof of concept](../../services/backend/poc/README.md) covers part of FR-12 and FR-13 with [recorded traces](../../services/backend/poc/measured.json).

12. [Project plan](project-plan.md) maps 19 mandatory stories to weekly hours, dependencies and review evidence.

13. [Risk register](risk-register.md) records ten planning estimates, financial exposure, responses and review evidence.

14. [Management evidence](management-evidence.md) connects the board to commits, the [Forma prototype](../../apps/pa2-ux/index.html) and [verification plan](verification-plan.md).

To check the links, priorities, dependencies and effort totals, run `node scripts/check-pa2.cjs` at the repository root. To regenerate the matrix after editing the Markdown tables, run `node scripts/check-pa2.cjs --write` and review the diff. Test execution records belong in separate result files. A successful documentation check makes no claim about the application.
