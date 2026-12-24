# PA2 risk register

Medina Nurbek (MN) owns all ten open risks for the single-intake web release in weeks 5–10. The estimates are planning assumptions at the PA2 review. They are neither measured frequencies nor approved expenditure.

P estimates the chance of at least one occurrence during weeks 5–10. Likelihood scores 1–5 use upper bounds of 10%, 20%, 30%, 40% and 100%. Impact (I) ranges from 1 (cosmetic) to 2 (minor rework), 3 (degraded service), 4 (missed mandatory target) and 5 (unsafe disclosure or invalid academic approval).

Priority uses likelihood × impact. Scores 1–5 are Low, 6–14 Medium and 15–25 High. Any impact of 5 is High regardless of probability.

Cost per event in KZT equals recovery hours × 2,000 plus direct cash. The hourly rate is an illustrative value for student time. Cash estimates assume a paid fallback only if authorised. Zero cash means recovery uses available resources.

| ID | Risk and consequence | P | I | Score / tier | Hours | Cash | Cost | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RK-01 | Intake rules remain unverified, blocking institutional advice. | 40% | 5 | 20 High | 5 | 0 | 10,000 | MN |
| RK-02 | Unfinished record storage delays calculations. | 35% | 4 | 16 High | 6 | 0 | 12,000 | MN |
| RK-03 | Rounding or zero handling gives an incorrect grade target. | 25% | 4 | 12 Medium | 3 | 0 | 6,000 | MN |
| RK-04 | A plan passes despite missing prerequisites or offering data. | 30% | 5 | 15 High | 5 | 0 | 10,000 | MN |
| RK-05 | The agent selects the wrong tool or guesses missing inputs. | 40% | 4 | 16 High | 5 | 0 | 10,000 | MN |
| RK-06 | A second account or a diagnostic log exposes student data. | 10% | 5 | 5 High | 6 | 0 | 12,000 | MN |
| RK-07 | Local inference fails and a paid alternative exceeds available funds. | 20% | 3 | 6 Medium | 2 | 5,000 | 9,000 | MN |
| RK-08 | Equipment failure creates an unplanned recovery expense. | 10% | 4 | 4 Low | 4 | 10,000 | 18,000 | MN |
| RK-09 | Fewer than five students complete the pilot. | 30% | 4 | 12 Medium | 3 | 0 | 6,000 | MN |
| RK-10 | Missing test evidence prevents reproduction at submission. | 20% | 4 | 8 Medium | 3 | 0 | 6,000 | MN |

## Triggers and closure checks

| ID | Week / PB | Trigger and response | Evidence |
| --- | --- | --- | --- |
| RK-01 | W5 / 02, 12 | If the intake or source version is missing, request review and limit results to labelled examples. | Index approved sources and pass AT-11. |
| RK-02 | W5 / 04, 05, 09 | If revision 2 disappears after restart, fix persistence before integrating scenarios. | Reopen both scenarios and pass NT-03. |
| RK-03 | W5 / 08 | On any C-case mismatch, withhold the result. Check raw weights and round only at display. | Match all 20 independent C references. |
| RK-04 | W6 / 10, 11 | If P30 loses a reason, block the verdict. Separate violations from unknowns and rerun the plan suite. | Match all 30 plans and four audits. |
| RK-05 | W7–8 / 13, 15 | On a route mismatch, stop the call and offer direct tools. Retain the failed prompt and rerun after repair. | Check AT-12 and NT-04, including all five clarifications. |
| RK-06 | W5–8 / 04, 14 | On one leak, stop the affected route, contain exposure and inspect ownership checks and outbound fields. | Pass 12 denials and six owner controls. Verify zero markers under NT-07. |
| RK-07 | W7 / 14, 15 | If a paid service is needed, pause spending. Try local recovery. Switch only with approval before freezing both conditions. | Record the decision and model version. Run paired checks or report blockage. |
| RK-08 | W5–10 / 18, 19 | If the device fails, restore a clean copy on a borrowed machine before considering rental. | Reproduce the build and compare fixture hashes. Log actual expense. |
| RK-09 | W8–9 / 16, 17 | If fewer than five confirm by W8, invite reserves. Retain failed attempts and report any shortfall. | Account for all 20 attempts or mark NT-05 incomplete. |
| RK-10 | W10 / 18, 19 | If a result lacks a build ID, reopen the task. Restore links and rerun on the assessed commit. | Match every Must result to the tested revision and review record. |

The sum of probability-weighted estimates is 11.25 recovery hours and KZT 2,000 in cash, or KZT 24,500 including time. These figures describe exposure under the stated assumptions. They do not authorise spending or extend the 150-hour plan.

RK-07 and RK-08 cash assumptions are illustrative, with preferred cash spending of zero. Record actual costs and avoid double-counting shared fixes. Reassess weekly against the [project plan](project-plan.md). Escalate any excess over remaining capacity to the supervisor. PB-18 includes regression and is not extra capacity. Link failures and retests to the [acceptance cases](acceptance-cases.md).
