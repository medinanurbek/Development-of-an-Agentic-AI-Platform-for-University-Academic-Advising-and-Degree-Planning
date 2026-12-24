# Software requirements specification

Development of an Agentic AI Platform for University Academic Advising and Degree Planning

Medina Nurbek, SE-2409, Astana IT University. Supervisor: Kydyrbekova Aigerim Balgabayevna.

## 1. Scope of the web release

A student wants to know whether a target GPA is attainable and whether the courses in a proposed trimester are allowed. Both answers must use the same confirmed record. Changing a hypothetical grade must never change the record that the student relies on.

The PA1 charter [1] limits this release to one AITU Software Engineering intake, ten weeks and 150 hours. In the voluntary survey [2], 17 of 30 respondents had calculated GPA, 17 had chosen electives and 14 had checked graduation requirements. Scenario comparison was selected by 19 of 30, or 13 of 24 within the selection limit. These figures inform priorities. They do not measure the effectiveness of the proposed application.

### System boundary

| Participant or interface | Permitted responsibility | Boundary |
| --- | --- | --- |
| Student | Sign in, confirm a record, compare two scenarios, inspect missing credits and check a plan. | May access only their own data. The web app cannot register courses or amend university records. |
| Maintainer | Load a reviewed, versioned curriculum and source index for one intake. | An exact intake and approved documents are pending. Synthetic examples must display a demo label. |
| Web and API | The browser submits structured input to FastAPI. PostgreSQL stores owned revisions and scenarios. | The server derives the owner from the session and validates edits before writing. |
| Advising agent | Select an approved read-only tool, request missing information and explain its result. | The model cannot confirm records, invent grades or issue an official academic decision. |

### How to read this specification

The following requirements apply to the PA2 web release. Their identifiers form a separate namespace from the wider October register. Each acceptance test below gives a stimulus and a pass condition. Its PB number identifies the primary delivery story. Test data and scoring rules appear in the [acceptance catalogue](acceptance-cases.md).

Must requirements gate release. Should items are valuable if capacity remains. Could items are optional. The [ranked backlog](product-backlog.md) separates these from work deferred beyond the course. All acceptance results start as NOT RUN. The nine earlier browser checks exercise a scripted demonstration only.

## 2. Records and grade decisions

Each row specifies what the application shall do. Tests use synthetic accounts and the separate reference cases in the catalogue. GPA means grade point average. Only an explicitly confirmed revision can supply past grades to a calculation.

| ID and priority | Required behaviour | Acceptance test and pass condition | Story |
| --- | --- | --- | --- |
| FR-01 Must | Authenticate a student and end the session on sign-out. | AT-01. Sign in with valid credentials, try a wrong password and sign out. Only the first attempt opens the profile. A request using the expired session is denied. | PB-04 |
| FR-02 Must | Let the student add, correct and remove draft course attempts. | AT-02. Enter a course code, term, credits, status and grade. Keep zero distinct from missing. Flag nonpositive credits, a duplicate attempt key and a grade outside the scale. Correct and remove a row. | PB-05 |
| FR-03 Must | Activate a record only after explicit confirmation. | AT-03. Confirm a valid draft as revision 1. Edit it without confirming and recalculate. Revision 1 still applies. Reject incomplete graded rows. Confirm the correction as revision 2. | PB-05 |
| FR-04 Must | Validate assessment scores, weights and a target before calculation. | AT-04. Accept a recorded zero and one unknown final. Reject scores or targets outside 0–100, nonpositive weights and totals other than 100%. Request missing weights and identify multiple unknown scores. | PB-08 |
| FR-05 Must | Calculate credit-weighted GPA using the applicable attempt policy. | AT-05. Run C01–C04. Show included attempts, weighted sum, denominator and rule version. Report no result for zero eligible credits or an unresolved repeat policy. | PB-08 |
| FR-06 Must | Determine the average needed to reach a cumulative GPA and the attainable maximum. | AT-06. Run C05–C08. With 70 points, 30 existing and 15 new credits, target 3.00 requires 4.33. Flag it as unreachable and show 2.89 as the maximum. | PB-08 |
| FR-07 Must | Calculate the minimum final score or explain why it cannot be determined. | AT-07. Run C09–C16. For 60% at 80 and a 40% final, target 70 requires 55. Show a maximum for impossible targets and request missing data before giving a number. | PB-08 |
| FR-08 Must | Save, reopen and compare two named grade scenarios against one revision. | AT-08. Run C17–C20. Change one alternative, sign out and reopen both. Show both GPAs and their difference. Keep the other alternative and confirmed grades intact. Flag a stale revision. | PB-09 |

## 3. Degree planning and advising

A degree audit reports what remains. A plan check answers whether the proposed courses are allowed in their proposed terms. A valid partial plan can leave graduation requirements outstanding.

| ID and priority | Required behaviour | Acceptance test and pass condition | Story |
| --- | --- | --- | --- |
| FR-09 Must | Match passed attempts to compulsory courses and elective groups for the selected intake. | AT-09. Replay D01–D04. Show missing codes and credit deficits per group. Exclude failed and ongoing attempts, count a repeat once and flag unmapped credits. | PB-10 |
| FR-10 Must | Validate a student-entered plan against prerequisites, offerings, credit caps and elective rules. | AT-10. Run P01–P30. Match status and every reason. Name the affected course or group, term and condition. Recheck after a change to the plan, profile or rules. | PB-11 |
| FR-11 Must | Retrieve only applicable academic rules and cite each policy claim. | AT-11. Provide an applicable, expired and wrong-intake rule. Cite the matching title, version and section. With conflicting or missing evidence, identify the gap and withhold the conclusion. | PB-12 |
| FR-12 Must | Route a question to a calculation, audit, plan check, rule lookup or clarification. | AT-12. Ask for a GPA and a plan check together. Observe both real calls on one revision. Compare the reply with both outputs. Omit credits and verify that the agent asks for them without guessing. | PB-13 |
| FR-13 Must | Handle unavailable tools and model failures without losing the record. | AT-13. Inject a tool error and a model outage separately. Show which step failed. Suppress unsupported conclusions. With the model offline, the direct calculator and plan form still work. | PB-14 |
| FR-14 Should | Let the student jump from a violation to the relevant plan entry. | AT-14. Open the missing-B violation in P08. Focus course E in term 1, edit the plan and rerun the check. Unrelated entries stay unchanged. | PB-20 |
| FR-15 Could | Export a comparison for discussion with an advisor. | AT-15. Export two owned scenarios. The file contains their labels, GPAs and revision IDs. Compare with the screen and verify that no other account or session data appear. | PB-22 |

### Decision rules

Use completed prerequisites from strictly earlier terms unless the selected rule explicitly allows concurrency. Evaluate AND and OR separately. A known violation makes a plan invalid even if some evidence is missing. With only missing evidence return unresolved. Return valid only after all applicable checks succeed. Retain every reason, including uncertainty.

## 4. Quality requirements

The PA1 targets [1] define accuracy, access, agent performance and usability. The response-time target and the detailed privacy and replay checks below are proposed engineering criteria for this web release.

| ID and priority | Quality requirement | Acceptance test and pass condition | Story |
| --- | --- | --- | --- |
| NFR-01 Must | Numerical services shall return reproducible values and feasibility decisions. | NT-01. Match all 20 C cases to independent reference values or flags. Use full precision for decisions. Round displayed values once as specified in the fixture. | PB-08 |
| NFR-02 Must | The API shall enforce ownership on every protected operation. | NT-02. Deny all 12 X cases using an anonymous client or a second account. Return no protected fields and leave all owner records unchanged. Run an owner control for each operation. | PB-04 |
| NFR-03 Must | Confirmed revisions and saved scenarios shall persist across sessions and restarts. | NT-03. Save revision 2 and two scenarios. Sign out, restart the API and database with the same volume, then sign in. Compare owner, revision IDs, values and rule versions field by field. | PB-09 |
| NFR-04 Must | The agent shall answer correctly in Russian and English under the PA1 comparison protocol. | NT-04. Score Q01–Q20 once per condition. Require at least 18/20 complete agent responses, including 5/5 clarifications. Report both scores, the difference and tool choices separately. | PB-15 |
| NFR-05 Must | Students shall complete the four core workflows without coaching. | NT-05. Five students each attempt U1–U4 once. Require at least 16/20 correct unaided completions within five minutes per task. Keep assisted attempts and timeouts in the denominator. | PB-17 |
| NFR-06 Must | Each agent decision shall be traceable to its inputs, tool outcome and applicable sources. | NT-06. For all 20 agent runs, retrieve the request ID, revision, rule and model versions, route and result or error. Replay deterministic calls on synthetic inputs. Require identical values and statuses. | PB-13 |
| NFR-07 Must | Secrets and identifying student fields shall stay out of model input and diagnostics. | NT-07. Seed synthetic email, password and session markers. Inspect captured outbound payloads, logs and errors for all three. Require zero occurrences. Verify a foreign account ID cannot override the session. | PB-14 |
| NFR-08 Should | Direct academic tools should respond within two seconds at the 95th percentile. | NT-08. On a documented local build, warm up ten calls. Measure 50 GPA and 50 plan requests across ten sessions. Require the 95th ordered time ≤2 s and zero failed calls. Exclude model calls. | PB-21 |

## 5. Acceptance and release decisions

The [test catalogue](acceptance-cases.md) defines the reference inputs. Preserve the test ID, build commit, fixture version, environment, expected and observed outcomes, elapsed time, result and evidence location. Keep raw student information outside the repository.

An executed check passes only if every stated condition holds. Record mismatches as FAIL, missing prerequisites as BLOCKED and unexecuted checks as NOT RUN. A mandatory check that is blocked prevents a release claim. A labelled synthetic demonstration can establish technical behaviour while official intake coverage is still unverified.

Medina Nurbek is responsible for recording decisions and results. The supervisor can review ambiguous rules and scope changes. The specific intake, the official curriculum, the model version and the available service budget still require confirmation. No interviews, institutional approval or user-study results are claimed here.

### Sources

[1] M. Nurbek, “PA1 project charter,” Capstone Project, Astana IT University, Git tag pa1, commit c3ec503. [Online]. Available: [Project charter](../project-charter.md).

[2] M. Nurbek, “Evidence of relevance,” aggregate survey, Oct. 20, 2026, Tables 3–4. [Online]. Available: [Survey analysis](../evidence-of-relevance.md).

[3] Astana IT University, “PA2. Project Plan, Requirements and Design,” Capstone Project, 6B06102 Software Engineering, secs. 4–7, course brief.
