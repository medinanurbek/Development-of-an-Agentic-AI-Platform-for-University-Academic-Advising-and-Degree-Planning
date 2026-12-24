# Product backlog

## 1. Priority and delivery order

Medina Nurbek owns every item. PB numbers are local backlog IDs in delivery order. ACP links point to related YouTrack issues in the wider diploma project. They do not imply that a new card exists for each story or that the work has passed review.

The ten-week budget is 150 hours [1]. Estimates include design, implementation and the checks named in each row. Week numbers are proposed course deadlines. The first two weeks carry the PA1 allocation, not a retrospective timesheet. The estimates below replace the older 16-week schedule for this release only.

Build trusted inputs before relying on calculated answers. Test the risky agent route early using a narrow working example. Complete the independent tools before the controlled comparison. Reserve time to fix defects after user testing.

### Sprint 1. Scope and reference data

| Rank / priority | Value or deliverable | Due / hours | Depends on | Related issue | Acceptance and evidence |
| --- | --- | --- | --- | --- | --- |
| PB-01 Must | As a student, I need a first release that covers the decisions I actually make. | W1 / 10 | None | [ACP-1](https://medina-academic-planner.youtrack.cloud/issue/ACP-1) | The charter names the target users, decisions, exclusions and measurable targets. Link the PA1 version. |
| PB-02 Must | As a student, I need to know which rules apply to my intake. | W2 / 10 | 01 | [ACP-3](https://medina-academic-planner.youtrack.cloud/issue/ACP-3) | Record intake, source, version and terms. Flag missing rules and block unsupported advice. |
| PB-03 Must | As a reviewer, I need evidence for the priorities and reference answers. | W2 / 10 | 01 | [ACP-2](https://medina-academic-planner.youtrack.cloud/issue/ACP-2) | Link survey totals and limits, independently checked examples and pending feedback. Exclude personal responses. |

### Sprint 2. Identity, records and early proof of concept

| Rank / priority | Value or deliverable | Due / hours | Depends on | Related issue | Acceptance and evidence |
| --- | --- | --- | --- | --- | --- |
| PB-04 Must | As a student, I can sign in and keep my record private. | W3 / 9 | 01 | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) | Deliver authenticated routes and a two-account fixture. Run AT-01 and the applicable NT-02 checks. Repeat all 12 after scenarios exist. |
| PB-05 Must | As a student, I can correct draft grades and choose when they take effect. | W4 / 8 | 04 | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) | Store draft and confirmed revisions in PostgreSQL. Show the before-and-after record and pass AT-02 and AT-03. |
| PB-06 Must | As a reviewer, I can reproduce an early agent decision. | W4 / 8 | 03, 05 | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) | Run a real GPA tool on synthetic data. Include commands, tests and traces for success, missing input and failure. Partially covers FR-12–13. |
| PB-07 Must | As a reviewer, I can trace PA2 design choices to tests and tasks. | W4 / 5 | 01, 03 | [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) | Link requirements, backlog, design, standards, risks, plan and AI log. Check the report and version against PB-06 evidence. |

### Sprint 3. Calculations and degree checks

| Rank / priority | Value or deliverable | Due / hours | Depends on | Related issue | Acceptance and evidence |
| --- | --- | --- | --- | --- | --- |
| PB-08 Must | As a student, I can see the score I need and whether my goal is possible. | W5 / 9 | 02, 03, 05 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | Deliver the assessment editor and calculation service. Match AT-04–07 and NT-01. Verify the scenario calculations in memory before persistence. |
| PB-09 Must | As a student, I can reopen two alternatives without changing my real grades. | W5 / 6 | 08 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | Compare saved alternatives after restart. Pass AT-08 and NT-03. Finish the scenario ownership checks in NT-02. |
| PB-10 Must | As a student, I can identify missing core courses and elective credits. | W6 / 6 | 02, 05 | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) | Return a group-by-group audit and a mapping warning. Pass AT-09 with all four manual references. |
| PB-11 Must | As a student, I can see why a proposed course is blocked and what must change. | W6 / 9 | 03, 10 | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) | Validate P01–P30, explain every violation and repeat after a revision. Pass AT-10. |

### Sprint 4. Advising and comparison

| Rank / priority | Value or deliverable | Due / hours | Depends on | Related issue | Acceptance and evidence |
| --- | --- | --- | --- | --- | --- |
| PB-12 Must | As a student, I can open the rule behind an answer. | W7 / 6 | 02 | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) | Filter by programme, intake, version and term. Resolve cited sections. Pass AT-11. |
| PB-13 Must | As a student, I can combine a grade question and a plan check in one request. | W7 / 9 | 06, 09, 11, 12 | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) | Connect the agent to the services. Pass AT-12. Collect traces for NT-06 and complete the replay check with PB-15. |
| PB-14 Must | As a student, I can keep using direct tools during an outage without exposing my record. | W8 / 6 | 13 | [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14) | Demonstrate both failure modes, inspect captured requests and pass AT-13 and NT-07. |
| PB-15 Must | As a reviewer, I can compare the same assistant with and without tools. | W8 / 9 | 14 | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) | Freeze the scoring key, run 20 matched pairs and report both scores. Evaluate NT-04 and NT-06. Record failures even if the result is below target. |

### Sprint 5. End-to-end evaluation and release

| Rank / priority | Value or deliverable | Due / hours | Depends on | Related issue | Acceptance and evidence |
| --- | --- | --- | --- | --- | --- |
| PB-16 Must | As a student, I can complete a full advising session in a browser. | W9 / 7 | 09, 11, 14 | [ACP-12](https://medina-academic-planner.youtrack.cloud/issue/ACP-12) | With a fresh account, confirm grades, compare two outcomes, find a missing course and repair an invalid proposal. Retain an end-to-end run. |
| PB-17 Must | As a reviewer, I can see where students complete tasks unaided or need help. | W9 / 8 | 16 | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) | Obtain consent, observe five students, record all 20 attempts and evaluate NT-05. Document blockers if recruitment falls short. |
| PB-18 Must | As a student, I need fixes that do not break earlier calculations or plans. | W10 / 9 | 15, 17 | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) | Reserve nine hours for fixes and regression. Retain the first result and each retest. Reopen failed mandatory items. |
| PB-19 Must | As a reviewer, I can reproduce the assessed build and see outstanding limits. | W10 / 6 | 18 | [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) | Reconcile all mandatory checks, evidence links, run commands and review notes against the final commit. Report blocked or failed checks explicitly. |

## 2. Optional and deferred work

| Rank / priority | Value or deliverable | Due / hours | Depends on | Related issue | Acceptance and evidence |
| --- | --- | --- | --- | --- | --- |
| PB-20 Should | As a student, I can jump directly to a blocked course to correct it. | Unscheduled / 2 | 11 | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) | Pass AT-14. |
| PB-21 Should | As a student, I receive direct calculation results promptly. | Unscheduled / 3 | 11, 16 | [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14) | Record the load-test conditions and pass NT-08. |
| PB-22 Could | As a student, I can share a comparison with my advisor. | Unscheduled / 3 | 09 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | Pass AT-15 after reviewing the export for personal data. |

The eight optional hours are outside the 150-hour commitment. Take an optional item only after re-estimating capacity and protecting mandatory tests. PDF import, live LMS integration, automatic scheduling, other intakes, mobile clients, graduate admissions and model training are outside the course release.

## 3. Capacity and definition of done

| Week | Allocation in hours | Total |
| --- | --- | --- |
| 1 | PB-01 (10), PB-02 (5) | 15 |
| 2 | PB-02 (5), PB-03 (10) | 15 |
| 3 | PB-04 (9), PB-05 (4), PB-07 (2) | 15 |
| 4 | PB-05 (4), PB-06 (8), PB-07 (3) | 15 |
| 5 | PB-08 (9), PB-09 (6) | 15 |
| 6 | PB-10 (6), PB-11 (9) | 15 |
| 7 | PB-12 (6), PB-13 (9) | 15 |
| 8 | PB-14 (6), PB-15 (9) | 15 |
| 9 | PB-16 (7), PB-17 (8) | 15 |
| 10 | PB-18 (9), PB-19 (6) | 15 |

Each sprint spans two weeks and 30 hours. Dependencies refer to PB numbers. They identify the minimum inputs needed to start. Signed-off evidence may depend on later integration. For example, PB-04 remains open until the last scenario ownership checks are complete. A synthetic rule set enables development when official data are missing, but cannot close institutional validation.

An item is done when its output is present, all assigned checks pass, the relevant issue and commit or pull request link to one another, and any required review is recorded. An evaluation can be reported even if a product target fails. Keep the affected requirement open. If time runs short, preserve the first failing evidence, remove optional work and agree any change to the PA1 scope before rescheduling.

[1] M. Nurbek, [PA1 project charter](../project-charter.md), Capstone Project, Astana IT University, git tag pa1. See also the [YouTrack project](https://medina-academic-planner.youtrack.cloud/issues/ACP) and the [requirements](requirements.md).
