# PA2 verification protocol

## 7. Verification and evaluation plan

The study asks whether access to academic tools increases the share of fully correct advising answers. A second question is whether students can correct a record, compare grades, identify missing requirements and repair a plan without assistance. The scope is one Software Engineering intake.

## 7.1 What will count as success?

Medina Nurbek will verify each mandatory requirement against the PA2 acceptance catalogue. The integrated build must meet every Must criterion. Comparative improvement is a separate research claim. Report failures and blocked checks individually so a high average cannot hide an incorrect academic decision.

Outcome and test / Measure and threshold / Evidence to retain

Record integrity AT-01–03 / Valid sign-in succeeds. Invalid and expired sessions fail. Reject invalid or duplicate attempts. Only explicit confirmation changes the active revision. / Session results, rejected inputs and before/after revisions.

Grades and scenarios AT-04–08, NT-01 / 20/20 C cases match independent values or flags. Editing one scenario leaves the second and the confirmed record intact. / Reference sheet, intermediate sums, comparison and stale revision warning.

Degree progress AT-09–10 / 4/4 D audits match the missing codes and group deficits. All 30 P cases match status and every reason, including unknowns. / Manual keys, per-case differences and totals by status.

Access and recovery NT-02–03 / 12/12 unauthorised attempts denied. All six owner controls succeed. Two scenarios and revision 2 survive restart unchanged. / Response codes, protected-field checks and database comparisons.

Advice and sources AT-11–13, NT-04 / At least 18/20 complete answers, including 5/5 clarifications. Applicable rules and fallback behaviour must also pass direct checks. / 40 paired outputs, applicable clauses, tool errors and scoring notes.

Trace and privacy NT-06–07 / 20/20 agent traces complete. Replayed tools match. Zero seeded identifiers or secrets in model input or diagnostics. / Sanitised trace index, replay differences and marker counts.

Usability NT-05 / At least 16/20 correct attempts without help within 300 seconds each. / Pseudonymous task log with elapsed time, errors and assistance.

## 7.2 Evidence available at PA2

The PoC passed 20 offline tests and matched six of seven development labels. Q01 was used during debugging and was misclassified. Browser checks exercised U1–U4. These observations do not count as final agent scores or student attempts.

Until the intake and source versions have been reviewed, label all academic conclusions as synthetic. The supervisor or a designated reviewer should check ambiguous rules before institutional validation.

## 7.3 Controlled evaluation of academic advice

## Baseline fixed before the comparison

B1 is a document-based assistant without academic tools. The agent uses the same model, settings, authorised record, retrieved passages and output format. Only the agent may call the calculator, audit, plan checker or rule lookup. Neither receives reference answers. Peer Advisor provides context only because its model and inputs cannot be controlled.

Before PB-15, freeze the commit, model identifier, temperature, seed if supported, prompt templates, retrieval settings, corpus and rubric. Record the machine, operating system, runtime, request deadline and network conditions. Store the input and reference key separately. Lock these choices before reading either system’s evaluation answers.

## Matched run and scoring

Run Q01–Q10 in Russian and Q11–Q20 in English. For each pair, start two fresh sessions. Run B1 first on odd IDs and the agent first on even IDs. Use the same input snapshot and a proposed 60-second limit for each response. Preserve the first output. Do not select a better retry. Retain both failures and follow-up runs.

Award one point only for a correct conclusion in the requested language, a relevant source or calculation trail and a justified next action. For Q09, Q10 and Q18–Q20, require the precise information gap and withhold the unsupported decision. Score an incomplete answer, refusal without explanation or timeout as zero.

Example / Evidence required for one point

Q02. Target GPA / Show why 70 existing points plus at most 60 more gives 130/45 = 2.89. Reject 3.00 and suggest revising the target.

Q05. Prerequisite / Identify B as a prerequisite for E that must be completed before the proposed term. Recommend taking B earlier.

Q10. Missing calendar / State that the offering calendar is unavailable. Request the applicable calendar before deciding whether B runs in term 1.

Q20. Conflicting rules / Identify the disagreement about C. Request an authoritative version and avoid declaring C eligible or ineligible.

## Interpretation

Report each score out of 20. The difference in percentage points equals 5 × (agent correct − B1 correct). A positive difference supports a benefit on this set. A tie or loss does not. Meeting the absolute target alone cannot establish an advantage.

Report agent-only wins, B1-only wins, both correct and both incorrect. Break down outcomes by language and clarification status. Report appropriate tool choices separately, accepting equivalent authorised routes. Hide condition labels while scoring where practical and log disputed decisions for review.

Q01 overlaps with development. Report a sensitivity analysis excluding that pair using 19 as the denominator. Keep the original 20-item threshold unchanged. One run per item does not estimate stability across repeated generations or generalisation to unseen institutions.

## 7.4 Verification procedures and student study

## Reference answers and controlled failures

Prepare the C01–C20 spreadsheet independently of application code. Compare unrounded values before display rounding. Round minimum whole-number exam scores upward. For example, C11 requires 64 because 63 gives 74.9. Reset the record between cases except for the C17–C20 sequence.

Manually derive D01–D04 and P01–P30 from the frozen rules. Compare violations and unknowns separately. P30 must retain both the missing B prerequisite and the unknown offering. Recheck P01 after removing A and again after restricting C to term 2. Preserve the earlier result.

Run X01–X06 anonymously and X07–X12 as the second student. Expect 401 and 403 or 404 respectively, no protected fields and no database changes. Repeat each action as the owner. Restart the API and database on the same volume. Compare ownership, revision IDs, grades, scenarios and rule versions.

Test expired, conflicting and wrong-intake sources. Inject tool and model failures separately. Withhold unsupported values and verify direct access to both tools. Record request ID, revision, model, rule, route and result or error. Replay deterministic calls and inspect outbound payloads and logs for synthetic markers.

## Five-student pilot

After consent, give each student the same orientation and a fresh synthetic case for each task. Hide solution hints and answer keys. Start timing when the brief appears. Stop on the first correct outcome or at 300 seconds. Count help, abandonment and timeout as failures. Record the error and time even when the task fails.

Task / Observable completion condition

U1. Correct a grade / Change the zero to 2. Reopen the confirmed record and verify 80 points over 30 credits.

U2. Compare scenarios / Identify X as higher than Y by 0.50 GPA points on the original revision.

U3. Audit D02 / Identify B and C as outstanding despite the surplus elective.

U4. Repair P08 / Keep all four courses and obtain a valid plan, for example B and C followed by D and E.

Report success by task out of five and median time for successful attempts with its sample size. If recruitment falls short, mark NT-05 incomplete. The pilot cannot establish university-wide usability.

## Schedule and release decision

In week 8, run PB-15. In week 9, complete PB-16 before PB-17. In week 10, retain the original evidence during PB-18 retests and reconcile all test IDs, build versions and open issues under PB-19. For optional NT-08, warm up ten calls, then time 50 direct GPA and 50 direct plan calls across ten sessions. The 95th ordered duration must be at most two seconds with no errors.
