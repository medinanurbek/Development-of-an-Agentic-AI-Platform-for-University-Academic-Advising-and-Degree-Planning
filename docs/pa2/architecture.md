# Architecture and diagrams

Development of an Agentic AI Platform for University Academic Advising and Degree Planning

Medina Nurbek, SE-2409, Astana IT University. Supervisor: Kydyrbekova Aigerim Balgabayevna.

The [decision register](architecture-decisions.md) explains the proposed choices behind the seven views, their alternatives and the evidence that could change them.

This draft covers the ten-week [web release](../project-charter.md). It follows the [SRS](requirements.md), [standards check](standards-check.md) and [backlog](product-backlog.md). The [browser prototype](../../apps/web-prototype/README.md) demonstrates scripted interactions. The following services, routes and tables are proposed implementation targets. No deployment, institutional approval or application test result is inferred.

## V1. System context

A student can ask “Can I reach my target GPA, and may I take these courses?” The application answers both questions using one confirmed record and the rules for one Software Engineering intake. It cannot register courses, change university grades or award a degree.

![Student and maintainer exchanges, optional model route and sanitised review evidence](../../diagrams/pa2/exports/01_context.png)

The arrows identify who supplies and receives each type of information. The dashed model route is optional for the student. The maintainer publishes reviewed sources. The academic reviewer examines sanitised evidence outside the application and has no access to student profiles.

### Implementation and boundaries

| Exchange | Proposed implementation | Constraint or acceptance evidence |
| --- | --- | --- |
| Student and application | C01 sends edits through C02. Each personal operation uses the authenticated owner. | FR-01 to FR-03. Sign-out invalidates the session. A draft never replaces confirmed values by itself. |
| Maintainer and application | C10 validates a curriculum package and its source index for one intake. | PB-02 and FR-11. Show a demo label until the intake, version and source are confirmed. Reject a student attempting to publish rules. |
| Application and model | C11 sends screened intent. A tool proposal returns to C03 for validation. | FR-12 and NFR-07. The model receives no session secret, database credentials or unrestricted record access. |
| Application and reviewer | Medina prepares a review package from synthetic runs and approved aggregates. | PB-15 and PB-17. Exclude raw prompts, identities and participant keys from the public repository. |

### Alternative and consequence

A live LMS connector would reduce manual entry but depends on permissions and field mappings that remain unconfirmed. Manual entry is feasible within the course budget. The student must check course codes, grades and credits before confirmation. Mobile clients, transcript import, automatic scheduling and graduate admissions remain in the wider diploma scope.

## V2. Use cases

The student controls the record and the questions asked about it. The maintainer controls the evidence that supports academic rules. The two student symbols represent the same role. The enclosing rectangle is the application boundary. Lines show participation, not a sequence of clicks.

![Student goals and the separate rule publication role](../../diagrams/pa2/exports/02_use_cases.png)

### Preconditions and outcomes

| Goal | Entry condition and success result | Exception and check |
| --- | --- | --- |
| UC01, UC03 | After sign-in, edit attempts and explicitly confirm a new revision. | Reject duplicates and incomplete graded rows. AT-02 and AT-03 distinguish zero from a missing grade. |
| UC04, UC05, UC09 | Enter scores and weights. Calculate a target, then save two alternatives against the same revision. | Request missing inputs. Mark unreachable targets or stale scenarios. AT-04 through AT-08. |
| UC08a, UC08b | Audit passed credits or check a proposed plan term by term. | Report missing credits separately from scheduling errors. AT-09 and AT-10. |
| UC06 | Request a sourced explanation through the optional conversational interface. | Ask for missing information or offer direct tools during an outage. AT-11 through AT-13. |
| UC12 | With the maintainer role, publish a reviewed package for a specific intake. | Reject an unauthorised write. Keep conflicting evidence visible to the reviewer. PB-02 and AT-11. |

### Alternative and consequence

A chat-only interface would make numerical tasks depend on the model. Direct forms also expose the values used by the calculator. The browser must therefore provide a second entry point to the same services. Sign-in is a precondition for personal actions. Optional editing shortcuts and exports remain outside the core workflow.

## V3. Component diagram

One FastAPI application separates student writes, academic calculations, rule retrieval and model access into modules. Arrows indicate calls or dependencies. The dashed frame marks the application process. The dashed amber path is the only route to the optional model. Component IDs retain the October numbering.

![FastAPI modules and their permitted dependencies](../../diagrams/pa2/exports/03_components.png)

### Responsibilities and implementation

| Component | Proposed module or boundary | Design rule |
| --- | --- | --- |
| C01, C02 | Browser and API routes | Authenticate, check owner or maintainer privileges and validate input before dispatch. |
| C04, C10 | Profile and rule publication | Separate student writes from maintainer writes. A saved scenario never changes a grade. |
| C03, C11 | Orchestrator and model gateway | Check the proposed tool name and arguments. Reject write requests and any supplied owner override. |
| C05, C06, C08 | Calculations, degree checks and source lookup | Direct and agent queries use identical operations. Each result identifies the rule version and its inputs. |
| C12, D01 | Repository layer and PostgreSQL | Apply owner filters and commit related changes together. Capture decision metadata at the service boundary. |

### Alternative and consequence

Independent services would isolate scaling and deployment. A single student would also need to maintain several releases and network contracts. The proposed modular backend keeps local calls simple. A shared process can still fail as a whole, so FR-13 covers model outages only when the application and database remain available.

## V4. Sequence for a combined request

The student asks for the current GPA and a check of the first term. The API binds revision r1 and rule set v1 once. The gateway returns two proposed calls. C03 validates both and supplies the server-selected context. Solid arrows show requests and dashed arrows show responses.

![Successful request with two tools sharing one authorised snapshot](../../diagrams/pa2/exports/04_sequence.png)

### A reproducible example for AT-12

Use a fictional record with four attempts. A contributes 5 × 4, two non-core courses contribute 10 × 3 and 10 × 2, and a fourth course contributes 5 × 0. Only A satisfies a core prerequisite. With 70 points over 30 credits, GPA is 2.33. Course E in term 1 fails because B is missing. Return both results with r1, v1 and the prerequisite source.

### Alternative paths

Reject a foreign record before routing. With missing credits, request the missing value and retain any independent plan result. A failed tool cannot support a claim. A model timeout offers direct forms. Re-reading the latest record for each call could mix revisions. Finish on r1 and flag a later edit, or ask for a fresh run.

## V5. Deployment and data boundaries

This is a proposed topology. The protected boundary groups the FastAPI host, PostgreSQL, diagnostics and backup copies. Their locations must be verified before a live pilot. The external route is conditional. The lower panel represents study records held separately from application accounts.

![Web client, proposed protected infrastructure, conditional model route and separate study records](../../diagrams/pa2/exports/05_deployment.png)

### Operating and failure conditions

| Boundary | Decision | Verification before use |
| --- | --- | --- |
| Browser and API | Serve the web client over HTTPS. Derive ownership from the session. Keep provider credentials on the server. | AT-01 and NT-02. Deny expired sessions and all twelve unauthorised operations. |
| API and database | Use a persistent private volume and restrict backup access. | NT-03. Restart both services and reopen two named alternatives. A restart test alone cannot establish backup recovery. |
| Gateway and model | Keep the provider replaceable. Until reviewed, send only fictional examples to external services. | NT-07, SC-02 and SC-03. Inspect requests, errors, logs, location and transfer decisions separately. |
| Student evaluation | Keep consent records apart from coded outcomes. Release reviewed aggregates only. | PB-17 and SC-05. Review participation data even when the grades are fictional. |

### Alternative and consequence

A local model reduces external transfers but depends on available hardware. A hosted model requires an approved route and a budget. Neither provider nor deployment location has been selected. If policy blocks the model path, calculations and plan checks remain available through the web forms.

## V6. Logical data model

The model separates academic history from hypothetical changes. PK denotes a primary key and FK denotes a foreign key. Each child has one parent along each line. A parent can have zero or many children. The diagram shows the core logical records rather than a complete database migration.

![Nine entities with ownership, revision, source and decision relationships](../../diagrams/pa2/exports/06_data_model.png)

### Data integrity and persistence

An account may have one editable draft. Within a revision, course, term and attempt number must be unique. Confirmation validates and freezes the draft in one transaction. The highest confirmed revision number is active. A scenario and an authorised academic decision reference a confirmed revision and a compatible rule set. A denied request creates no academic decision.

### Alternative and consequence

Overwriting one profile would erase the basis for a saved comparison. Under C17–C20, X remains 2.75 on the original record. After confirmation of the correction, a new copy of X gives 3.00. The design preserves both. Version history uses additional storage and remains subject to the retention review in SC-04.

## V7. Activity for plan validation

C06 checks every proposed term against the same rule version. It evaluates prerequisites, course availability, credit caps, elective groups and duplicate attempts. The loop collects all reasons before assigning a status. The three terminal boxes represent returned results.

![Term-by-term validation with an invalid, unresolved or valid outcome](../../diagrams/pa2/exports/07_plan_activity.png)

### Worked examples from AT-10

| Input | Decision | Reason returned to the student |
| --- | --- | --- |
| P08 then P02 | Invalid, then valid | Move B before E. Take B and C first, then D and E. A was already passed. |
| P09 and P25 | Invalid, then valid | Same-term B does not normally unlock E. Only the explicit concurrency rule changes this. |
| P27 | Unresolved | The offering calendar is missing. Ask for it before confirming availability. |
| P30 | Invalid | E lacks B. Also retain the uncertainty about whether E is offered. |

### Alternative and consequence

Stopping at the first error would hide other constraints. The checker keeps violations and unknowns separately. Only eligible earlier courses count conditionally on passing. A proposed course never becomes a completed transcript entry.

## Implementation evidence

The [diagram index](../../diagrams/pa2/README.md) contains editable SVGs and PNG exports. The [implementation map](architecture-map.md) connects all 23 requirements to components, views, tests and backlog items. See the [acceptance catalogue](acceptance-cases.md) for synthetic inputs and the [traceability matrix](traceability.md) for related YouTrack issues. The [AI log](../ai-log.md) records drafting and diagram assistance.
