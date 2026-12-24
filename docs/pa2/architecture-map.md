# Requirements and implementation map

The [PA2 architecture](architecture.md) uses V1 to V7 for views and C01 to C12 for modules. D01 is PostgreSQL. The [traceability matrix](traceability.md) supplies priority, execution status and issue links. FR-14, FR-15 and NFR-08 are optional. All product checks remain pending.

| ID | Views | Components | Test | Story | Proposed verification |
| --- | --- | --- | --- | --- | --- |
| FR-01 | V1 V2 V3 V5 | C01 C02 C12 | AT-01 | PB-04 | Sign in, sign out and reject an expired session. |
| FR-02 | V2 V3 V6 | C01 C02 C04 C12 | AT-02 | PB-05 | Keep a recorded zero and reject a duplicate attempt. |
| FR-03 | V2 V3 V6 | C02 C04 C12 | AT-03 | PB-05 | Confirm an owned revision in a single transaction. |
| FR-04 | V2 V3 | C01 C05 | AT-04 | PB-08 | Validate all assessment weights before calculation. |
| FR-05 | V2 V3 V4 | C05 C12 | AT-05 | PB-08 | Return a reproducible weighted sum and denominator. |
| FR-06 | V2 V3 | C05 | AT-06 | PB-08 | Compare the unrounded target with the grade ceiling. |
| FR-07 | V2 V3 | C05 | AT-07 | PB-08 | Round the minimum exam score up or explain the gap. |
| FR-08 | V2 V3 V6 | C04 C05 C12 | AT-08 | PB-09 | Save two scenarios, then compare their original inputs. |
| FR-09 | V2 V3 V6 | C06 C08 | AT-09 | PB-10 | Count passed courses and missing credits by group. |
| FR-10 | V2 V3 V4 V7 | C06 C08 | AT-10 | PB-11 | Return every reason and recheck after a change. |
| FR-11 | V1 V3 V6 | C08 C10 | AT-11 | PB-12 | Select applicable sources by intake, version and term. |
| FR-12 | V1 V3 V4 | C03 C11 | AT-12 | PB-13 | Call both tools with the same authorised context. |
| FR-13 | V3 V4 V5 | C01 C03 C11 | AT-13 | PB-14 | Isolate a failed step and preserve both direct forms. |
| FR-14 | V2 V7 | C01 C06 | AT-14 | PB-20 | Focus the affected course and revalidate the edit. |
| FR-15 | V2 V6 | C01 C02 C04 | AT-15 | PB-22 | Export only two authorised alternatives on request. |
| NFR-01 | V3 V4 | C05 | NT-01 | PB-08 | Match all 20 numerical references or expected flags. |
| NFR-02 | V1 V3 V5 V6 | C02 C12 | NT-02 | PB-04 | Deny all 12 unauthorised attempts without changes. |
| NFR-03 | V5 V6 | C04 C12 D01 | NT-03 | PB-09 | Verify saved data after restarting the API and DB. |
| NFR-04 | V3 V4 | C03 C08 C11 | NT-04 | PB-15 | Score 18/20 or better, including 5/5 clarifications. |
| NFR-05 | V2 V7 | C01 | NT-05 | PB-17 | Observe 16/20 unaided successes within five minutes each. |
| NFR-06 | V3 V4 V6 | C02 C03 C12 | NT-06 | PB-13 | Replay deterministic calls for 20 synthetic requests. |
| NFR-07 | V1 V3 V5 | C02 C11 | NT-07 | PB-14 | Exclude private markers from model input and logs. |
| NFR-08 | V3 V5 | C02 C05 C06 | NT-08 | PB-21 | Verify the 95th time is at most 2 s across 100 requests. |

## Proposed HTTP contracts

| Proposed route | Input and responsibility | Observable outcome |
| --- | --- | --- |
| POST /sessions | C02 verifies credentials. DELETE /sessions/current invalidates the session. | Return an opaque session. A reused expired session receives 401. |
| PUT /me/draft | C04 accepts attempts and the draft version. Validate the owner and unique attempt key. | Return the updated draft or field errors. A stale edit returns 409. |
| POST /me/confirm | C04 freezes the expected draft version. C12 commits all attempts atomically. | Return the new confirmed revision. Reject a stale version or incomplete graded attempt. |
| POST /calculations | C05 receives the revision, target and optional assessment weights. | Return inputs, formula, result and feasibility. Request missing values. |
| POST /scenarios | C04 stores a name and assumptions. C05 computes the comparison on the chosen revision. | GET /scenarios reloads owned alternatives. Editing one preserves the other. |
| POST /audit | C06 compares passed attempts with the selected curriculum. | Return missing course codes, group deficits and any unresolved equivalents. |
| POST /plans/check | C06 receives a proposed term list. C08 resolves the applicable source sections. | Return a status and reason list. Include course, term, rule and relevant source. |
| POST /advice | C03 receives a question and optional plan. C02 supplies owner and versions after authorisation. | Report supporting results, citations and missing information. Deny a foreign revision before model use. |
| POST /rules/publish | C10 accepts a reviewed package, effective terms and source references from a maintainer. | Publish a new immutable rule version. Refuse unauthorised writes. |

### Decision and tool-call records

C02 records an authorised request through C12, including the revision, rule version and final route. C03 provides the tool history. The pair of request ID and step number identifies each call. Clarification may have zero calls. Replay uses synthetic fixture references. Raw student prompts stay out of diagnostic logs.

### Rule and scenario versions

Use structured rule types for AND, OR, concurrent permission, term offerings, credit limits, group membership and effective dates. A rule points to its source section. A scenario keeps its original grade assumptions and rule set. Compare like versions or ask the student to create a new copy.

### Verification boundary

Use a separate test database. Compare the two service outputs with independent examples and the displayed answer. A valid HTTP response alone cannot demonstrate correct advice. The proposed routes are design contracts and remain unimplemented.
