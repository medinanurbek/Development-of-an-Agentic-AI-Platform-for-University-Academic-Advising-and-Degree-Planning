# PA2 project plan

Medina Nurbek is the sole developer. The web release covers one Software Engineering intake at AITU. Five two-week sprints allow 15 hours per week, or 150 hours in total. Weeks 1–4 account for 60 planned hours. The remaining six weeks have 90 hours allocated.

## Weekly schedule

Estimates cover implementation, checks and evidence. The weekly schedule splits work across weeks where necessary. Numbers after task names refer to PB items. Parentheses show hours allocated that week. Each row totals 15 hours.

| Sprint / week | Task, PB number and weekly hours | Checkpoint |
| --- | --- | --- |
| 1 / W1 | Release scope 01 (10), Intake rules 02 (5) | Agree on scope and identify missing intake documents. |
| 1 / W2 | Intake rules 02 (5), Reference cases 03 (10) | Review rule versions and independent answers. |
| 2 / W3 | Access controls 04 (9), Record revisions 05 (4), PA2 package 07 (2) | Check sign-in and ownership with two accounts. |
| 2 / W4 | Record revisions 05 (4), Agent PoC 06 (8), PA2 package 07 (3) | Demonstrate the GPA tool and review PA2 evidence. |
| 3 / W5 | Grade tools 08 (9), Saved scenarios 09 (6) | Reopen both alternatives after a restart. |
| 3 / W6 | Degree audit 10 (6), Plan validation 11 (9) | Match four audits and 30 plan outcomes with reasons. |
| 4 / W7 | Rule retrieval 12 (6), Tool integration 13 (9) | Trace a combined GPA and plan request to one revision. |
| 4 / W8 | Failure handling 14 (6), Paired evaluation 15 (9) | Compare 20 pairs and retain both scores and failures. |
| 5 / W9 | Browser workflow 16 (7), Student pilot 17 (8) | Record a full session and 20 pilot attempts. |
| 5 / W10 | Fixes and retests 18 (9), Release evidence 19 (6) | Link retests and limitations to the assessed commit. |

The PA2 prototype and local PoC demonstrate workflows on synthetic records. Before PB-08, verify the intake rules, independent keys and database-backed record revisions. Sign-in, ownership and persistence need separate evidence. No completed hours are inferred from the schedule.

## Mandatory estimates and dependencies

Needs refers to PB numbers. See the [product backlog](product-backlog.md) and [acceptance cases](acceptance-cases.md).

| ID | Task | Hours | Needs | Evidence | Issue |
| --- | --- | --- | --- | --- | --- |
| PB-01 | Release scope | 10 | — | Set the ten-week web scope and measurable targets. | [ACP-1](https://medina-academic-planner.youtrack.cloud/issue/ACP-1) |
| PB-02 | Intake rules | 10 | 01 | Identify programme, intake, terms and rule versions. | [ACP-3](https://medina-academic-planner.youtrack.cloud/issue/ACP-3) |
| PB-03 | Reference cases | 10 | 01 | Prepare manual keys and document survey limitations. | [ACP-2](https://medina-academic-planner.youtrack.cloud/issue/ACP-2) |
| PB-04 | Access controls | 9 | 01 | Test valid and expired sessions and two-account access. | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) |
| PB-05 | Record revisions | 8 | 04 | Store draft and confirmed grades in PostgreSQL. | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) |
| PB-06 | Agent PoC | 8 | 03, 05 | Replay a tool call, missing input and failure on test data. | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) |
| PB-07 | PA2 package | 5 | 01, 03 | Reconcile the report, decisions, risks and AI use log. | [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) |
| PB-08 | Grade tools | 9 | 02, 03, 05 | Verify weighted GPA, targets and minimum final scores. | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) |
| PB-09 | Saved scenarios | 6 | 08 | Persist X and Y, reopen them and test ownership. | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) |
| PB-10 | Degree audit | 6 | 02, 05 | Match compulsory courses and elective deficits. | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) |
| PB-11 | Plan validation | 9 | 03, 10 | Check prerequisites, offerings, limits and unknowns. | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) |
| PB-12 | Rule retrieval | 6 | 02 | Return applicable clauses and flag conflicting sources. | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) |
| PB-13 | Tool integration | 9 | 06, 09, 11, 12 | Call both tools against one confirmed record. | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) |
| PB-14 | Failure handling | 6 | 13 | Test direct access during outages and inspect logs. | [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14) |
| PB-15 | Paired evaluation | 9 | 14 | Score 40 responses and replay agent traces. | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) |
| PB-16 | Browser workflow | 7 | 09, 11, 14 | Run all four workflows using a fresh student account. | [ACP-12](https://medina-academic-planner.youtrack.cloud/issue/ACP-12) |
| PB-17 | Student pilot | 8 | 16 | Observe five consenting students on U1–U4. | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) |
| PB-18 | Fixes and retests | 9 | 15, 17 | Fix defects and keep first failures alongside reruns. | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) |
| PB-19 | Release evidence | 6 | 18 | Check evidence, review notes and reproduction steps. | [ACP-16](https://medina-academic-planner.youtrack.cloud/issue/ACP-16) |

## Sprint reviews

| Week | Output | Review criteria |
| --- | --- | --- |
| M1 / W2 | Scope and references | Record missing documents explicitly. Synthetic rules support development only. |
| M2 / W4 | Design and PoC | Review the report and reproduce the PoC. Check access and record revisions separately before relying on them. |
| M3 / W6 | Academic services | Match 20 numerical cases, four audits and 30 plans. Verify both scenarios after restart and deny all 12 unauthorised requests. |
| M4 / W8 | Controlled comparison | Freeze inputs and scoring. Compare B1 and the agent. Require 18/20 agent answers including all five clarifications. Retain 20 replayable traces. |
| M5 / W10 | Release review | Review 20 student attempts against the 16/20 target, rerun failed checks and report every outstanding Must item. |

## Review and change control

Medina Nurbek owns all tasks, from development through testing and reporting. Aigerim Kydyrbekova is the proposed reviewer. Record actual effort weekly. Link each issue and commit in both directions. Keep failed requirements open and retain original evidence.

All 90 remaining hours are committed. PB-18 includes nine hours for fixes and regression. If work carries over, estimate the gap, preserve mandatory tests and agree a revised scope or date before changing the baseline. PB-20–22 remain outside the budget.
