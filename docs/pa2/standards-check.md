# Standards check for the academic advising web application

Medina Nurbek, SE-2409, Astana IT University | PA2 | SRS baseline 83700c4 | Review date 24 December 2026

## 1. Applicability and findings

Can a student rely on a proposed study plan when a course offering is unknown? In P27 the checker must request the missing calendar. In P30 the plan already breaks a prerequisite rule. It must report that violation and retain the uncertainty. This distinction connects the wording of FR-10, the design of the validator and the test a reviewer can repeat.

The subject is the ten-week web application for one Software Engineering intake. Students enter grades manually and check their own plans. The intake, curriculum version and hosting arrangement still need confirmation. This review uses the published scopes and publicly available clause outlines of [1] and [2]. It documents selected design checks. Full standards conformity, legal clearance and product test results remain outside this review.

| Reference | Why it applies | Decision and evidence |
| --- | --- | --- |
| ISO/IEC/IEEE 29148:2018 [1] | A student needs an answer that a second person can verify. | Review the wording and scope of selected requirements. Trace all 23 IDs to tests and stories. Section 2 gives the checks. |
| ISO/IEC/IEEE 42010:2022 [2] | Students, academic reviewers and developers need different views of the same advising service. | Compare the three existing views with PA2. Define the ownership, revision and model boundaries in Section 3. |
| Kazakhstan Law No. 94-V [3] | A grade linked to an account or an identifiable participant record can be personal data. | The supervisor identified this law, as reported by the student. Section 4 identifies decisions still needed before processing real records. |
| Order No. 152 [4] | GPA, earned credits and prerequisites affect the advice. | Use the national definitions and check local rules separately. The test curriculum has no institutional authority. |
| Kazakhstan Law No. 230-VIII [5] | The assistant uses AI to choose tools and explain results. | Disclose AI involvement, offer direct tools and document the risk review. The system cannot enrol students. |

### Review outcome

The SRS supplies testable examples for the core decisions. The architecture review found three scope mismatches in the earlier diagrams. The privacy review found controls that the current marker and ownership tests cannot establish. Use synthetic academic records for development. A real pilot needs a documented decision on the operator, data flows and applicable safeguards.

### Evidence boundary

The student identified [3] from supervisor guidance. References [4] and [5] are additional findings of this review. No approval of the mapping, hosting provider or pilot is recorded. The proposed checks below do not change the 150-hour backlog or the status of any requirement.

## 2. Requirements review

Under 29148 [1], §§5.2.2–5.2.4 connect stakeholder needs to requirements. Sections 5.2.5–5.2.8 guide the review of individual statements, the set, wording and attributes. Sections 6.5.1–6.5.3 connect design, verification and validation. The examples below apply these topics to the PA2 SRS. The thresholds belong to this project.

| Focus and clauses | Requirement and need | Concrete review and expected evidence |
| --- | --- | --- |
| R1 · §§5.2.3–4 | FR-03. A student controls when an edit counts. | AT-03 / PB-05. Changing a zero to 2 leaves the confirmed sum at 70. Only confirmation of revision 2 changes it to 80. |
| R2 · §§5.2.5, 5.2.7 | FR-05. A missing policy must not become an assumed grade. | AT-05 / PB-08. C03 requests the repeat rule. C04 uses the supplied latest-attempt rule and returns 3.00. |
| R3 · §§5.2.5–6 | FR-06 and NFR-01. Decide feasibility before rounding. | AT-06 and NT-01 / PB-08. C05 requires 65/15 points per credit. This exceeds 4.00. The displayed maximum is 130/45 = 2.89 rounded. |
| R4 · §5.2.6 | FR-08 and NFR-03. A saved comparison must keep its inputs. | AT-08 and NT-03 / PB-09. Reopen both alternatives after restart. C20 keeps the old revision and flags it as stale. Rebasing X gives 3.00. |
| R5 · §§5.2.5–7 | FR-09 and FR-10. Separate progress from plan validity. | AT-09 / PB-10 and AT-10 / PB-11. P05 permits F with only A passed. If F is passed, B and C remain outstanding. D02 confirms that surplus electives cannot replace core courses. |
| R6 · §5.2.7 | FR-10. A missing fact differs from a failed condition. | AT-10 / PB-11. P27 returns unresolved. P30 returns invalid with both the missing B prerequisite and the unknown offering. Compare reasons as well as status. |
| R7 · §§6.5.1–2 | FR-11 and FR-12. Students need the rule and the result. | AT-11 / PB-12 and AT-12 / PB-13. Reject the wrong intake. Trace both tools to one revision. A missing credit must trigger a question. |
| R8 · §§5.2.8, 6.5.2 | NFR-02 and NFR-07. Protect records and model inputs. | NT-02 / PB-04 and NT-07 / PB-14. Deny 12 unauthorised operations. Check three markers in payloads and logs. Free text needs a further check in Section 4. |
| R9 · §§6.5.2–3 | NFR-04 and NFR-05. Check answers and student outcomes separately. | NT-04 / PB-15 requires at least 18/20 correct agent answers including 5/5 clarifications. NT-05 / PB-17 requires 16/20 unaided tasks within five minutes each. |

### Change control

For a rule change, record its source, intake and effective term. Review the affected FR, test, backlog item and view together. For example, permission to take B concurrently changes P09 into P25. Keep both fixtures and preserve past results. A new rule version must not silently change an earlier scenario.

## 3. Architecture review

The entity of interest is the web advising application. Under 42010 [2], §§6.1–6.5 identify its scope, stakeholders, perspectives, concerns and aspects. Sections 6.6–6.8 distinguish the conventions for a viewpoint from the actual view. Here the first three views are PA2 projections of the October diagrams. V4 adds an interaction model and V5 describes the proposed data boundary.

| View and convention | Stakeholder and concern | Application and supporting check |
| --- | --- | --- |
| V1 Context. Actors, external systems and labelled flows. | Student and operator. Who receives student information? | Retain the browser, rules and controlled model path. Exclude LMS and mobile flows from PA2. FR-01, NFR-07. Inspect AT-01 and NT-07. |
| V2 Use cases. Actor goals and preconditions. | Student and adviser. What decision can the student make? | Confirm manual edits, compare two alternatives and validate a proposed plan. Separate the audit from the check. FR-03, FR-08, FR-09, FR-10. Use AT-03 and AT-08 through AT-10. |
| V3 Components. Modules and permitted dependencies. | Developer. Which component owns each answer? | The API checks ownership. C05 calculates. C06 audits and validates. C08 resolves sources. C03 coordinates through C11. FR-05, FR-10, FR-11, FR-12, NFR-02. Use AT-12 and NT-02. |
| V4 Interaction. Ordered calls and alternatives. | Reviewer. Can an answer be replayed after a failure? | Authorise one revision, invoke both tools, record their versions and suppress failed claims. Keep direct forms available. FR-12, FR-13, NFR-06. Use AT-12, AT-13 and NT-06. |
| V5 Data boundary. Stores, locations and permitted flows. | Data operator. Can a record leave the approved environment? | Keep confirmed revisions and scenarios in the protected store. Inspect external requests and diagnostics separately. NFR-03, NFR-07. NT-03 and NT-07 cover only part of this concern. |

### Cross-view checks and rationale

Under §§6.9–6.10, compare the views and record why the scope changed. The October context includes the LMS and mobile clients. The use cases include automated plan generation. The component view includes a search planner. PA2 removes those paths from the active design. A student still needs to check a plan even when the model is unavailable.

| Consistency rule | Evidence to inspect |
| --- | --- |
| V1 ↔ V3. Every personal operation passes the access check. | In X06 and X12, reject a plan request for another owner before the validator runs. The model has no database route. |
| V2 ↔ V4. Calculations and plan checks use one confirmed revision. | Compare both AT-12 call records. If the student confirms a change during the request, finish on the original snapshot or request a fresh run. |
| V3 ↔ V5. Logs support replay without copying private text. | In NT-06, use synthetic fixture references and version IDs. Inspect outbound messages and error paths separately under NT-07. |

## 4. Kazakhstan personal data review

Law No. 94-V [3] is the domestic source identified with the supervisor. The article references below distinguish legal topics from proposed safeguards. The proposed evidence must be collected before the corresponding use. Student confirmation of a grade under FR-03 has a different purpose from consent to process personal data.

| Legal topic [3] | Application and existing coverage | Additional check or decision required |
| --- | --- | --- |
| K1 · Arts. 7–9, 10-1. Basis and notice | Before collecting identifiable records, identify the operator, purpose, legal basis and any applicable notification duty or exception. FR-01 covers authentication only. | Record the responsible organisation and decision. Where consent applies, retain proof covering the listed fields, term, recipients and transfers. Test decline and withdrawal. |
| K2 · Arts. 10–12, 22. Access and minimisation | Separate account identity from grades. Restrict the record, draft and scenarios to the owner. NFR-02 and NFR-07 address only part of this duty. | Run X01–X12 with owner controls. Add a seeded name and student number in free text. Inspect failed requests, logs and the model payload. Record incident handling responsibility. |
| K3 · Arts. 12, 16. Storage and transfers | Personal data storage must be located in Kazakhstan. A foreign model endpoint raises a separate transfer question even when PostgreSQL is local. V5 records both paths. | Inventory the primary store, copies, logs and destinations. Verify locations and transfer conditions. Use only synthetic examples with external services pending review. |
| K4 · Arts. 8(7), 12, 18. Withdrawal and deletion | NFR-03 preserves scenarios across restarts. Define the retention trigger and any legal exception for each store. | On withdrawal, check cessation or a reasoned refusal within 15 working days under art. 8(7). Separately test expiry, deletion and restoration from a backup. |
| K5 · Art. 17(1). Research transfer | PB-17 uses fictional grades. Identifiable participation records can still arise. A participant code can remain linkable. | Keep consent evidence separately. Review de-identification before transmitting research data. Publish aggregate outcomes only and keep raw session records out of Git. |
| K6 · Art. 19-1. Automated processing | Explain the process and its consequences. Keep enrolment and official decisions with people. FR-12 supplies advice. FR-13 preserves direct access to tools. | Provide an objection route and explain available remedies. Rehearse review within three working days and notification of the result. Escalate any proposal to automate a rights-affecting decision. |

### Pilot decision

Medina Nurbek prepares the inventory and tests. The responsible institutional contact must be identified for any live pilot. Before recruiting participants, agree how to handle study records. Use fictional accounts and grades for the tasks. Only a documented review can resolve the open hosting, transfer and retention decisions.

## 5. Academic rules and AI use

Order No. 152 [4] guides the interpretation of credit-based education. Law No. 230-VIII [5] informs the AI interaction. These additional sources are relevant to different parts of the design. Any local policy must identify its programme, intake, version and effective dates before the system uses it for real advice.

| Source and topic | Design consequence | What the reviewer should inspect |
| --- | --- | --- |
| Order 152 [4], para. 2(28) and para. 36 | FR-05 uses credits and digital grade equivalents. FR-07 uses assessment weights. A component score is a different input from a final grade point. | C01 gives 70/30 = 2.33. C09 gives a minimum exam score of 55. Confirm repeat rules, rounding and actual assessment weights with AITU. |
| Order 152 [4], paras. 33, 35(3) and 39 | FR-09 counts earned credit. FR-10 checks previously completed prerequisites against the curriculum. | Compare D02, P08 and P02. The ten-credit cap and course labels belong to the test fixture. A missing calendar remains unresolved in P27. |
| AI law [5], arts. 15–16 and 21(1) | Identify the AI service, make terms accessible before use and allow students to decline AI interaction here. FR-13 already covers operation during an outage. | Check the notice before the first prompt. Decline AI while it is available. Verify that both direct tools work and no model call occurs. This voluntary choice extends AT-13. |
| AI law [5], arts. 17–18 | The assistant recommends and the student acts. Record autonomy separately from risk level. The owner assesses risk and reviews it at least annually. | Document the owner and risk decision. Include an incorrect prerequisite, a private prompt and an outage. Link controls to AT-10, NT-07 and AT-13. |

### Matters to resolve

The project should confirm the intake and course sources with the supervisor. The operator should decide how to handle identifiable pilot data, terms, notices and objections. If the system later distributes synthetic outputs within the meaning of art. 1(4) of [5], review the marking rules in art. 21(2) separately. No blanket risk classification is assumed.

### References

[1] ISO/IEC/IEEE 29148:2018, Systems and software engineering — Life cycle processes — Requirements engineering, 2nd ed., 2018. [ISO](https://www.iso.org/standard/72089.html) · [Clause outline](https://cdn.standards.iteh.ai/samples/72089/d67a2360308046938cad282e229a39ca/ISO-IEC-IEEE-29148-2018.pdf)

[2] ISO/IEC/IEEE 42010:2022, Software, systems and enterprise — Architecture description, 2nd ed., 2022. [ISO](https://www.iso.org/standard/74393.html) · [Clause outline](https://cdn.standards.iteh.ai/samples/74393/fc7b7f103d8446a4b87a3261e31370d3/ISO-IEC-IEEE-42010-2022.pdf)

[3] Republic of Kazakhstan, On Personal Data and Their Protection, Law No. 94-V, May 21, 2013, as amended. [Adilet](https://old.adilet.zan.kz/rus/docs/Z1300000094) · [Supervisor’s reference](https://zakon.uchet.kz/rus/docs/Z1300000094)

[4] Ministry of Education and Science of Kazakhstan, Rules for organising the educational process using credit technology in higher and postgraduate education, Order No. 152, Apr. 20, 2011, as amended. [Adilet](https://old.adilet.zan.kz/rus/docs/V1100006976)

[5] Republic of Kazakhstan, On Artificial Intelligence, Law No. 230-VIII, Nov. 17, 2025. [Adilet](https://old.adilet.zan.kz/rus/docs/Z2500000230)

Links checked for the review on 24 December 2026. English titles of domestic sources are descriptive translations. Use the applicable official text when deciding how the law applies to a deployment.

### Project evidence

[Project charter](../project-charter.md) · [SRS](requirements.md) · [Traceability matrix](traceability.md) · [Acceptance cases](acceptance-cases.md) · [Backlog](product-backlog.md) · [Architecture views and follow-up checks](standards-evidence.md) · [AI use record](../ai-log.md)
