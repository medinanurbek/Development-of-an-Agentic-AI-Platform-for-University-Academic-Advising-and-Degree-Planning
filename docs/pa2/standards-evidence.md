# Architecture evidence and pilot review actions

The [architecture chapter](architecture.md) refines the five review models below and adds logical data and plan validation views. The [diagram index](../../diagrams/pa2/README.md) links to editable sources and readable exports.

Review with the [standards check](standards-check.md) and [SRS](requirements.md). The diagrams below are editable review models for the PA2 scope. The [October architecture](../architecture.md) retains the original diploma boundaries. Components use the October C identifiers. A numerical test such as C05 belongs to the separate [test catalogue](acceptance-cases.md).

## V1. Context

The student needs to know where grades go. Each arrow describes a permitted exchange. Relative to the [earlier context](../../diagrams/src/01_system_context.svg), this view removes the LMS link R6 and limits R1 to web use. The reviewer receives sanitised evidence only.

```mermaid
flowchart LR
  S[Student] -->|Manual grades and plans| W[Web advising application]
  W -->|Calculations and advice| S
  O[Maintainer] -->|Reviewed rules for one intake| W
  W -->|Sanitised test evidence| R[Academic reviewer]
  W -->|Permitted context only| M[Selected model runtime]
  M -->|Tool request or explanation| W
```

## V2. User goals

The student signs in before accessing owned records. This goal map narrows the [earlier use cases](../../diagrams/src/02_use_cases.svg). UC03 now confirms manual edits. UC08 stands alone. Generation in UC07, file import in UC02 and postgraduate support in UC10 are deferred. UC11 does not establish a working erasure process.

```mermaid
flowchart LR
  S[Student] --> A([Confirm manual record])
  S --> B([Compare grade scenarios])
  S --> C([Check remaining credits])
  S --> D([Validate a proposed plan])
  S --> E([Ask for a sourced explanation])
  O[Maintainer] --> F([Publish reviewed rule version])
```

## V3. Component responsibilities

The developer can follow the dependency arrows from each entry point to an authorised service. This projection of the [earlier components](../../diagrams/src/03_components_draft.svg) excludes C07, C09, C13 and C14. C04 accepts manual entries. Direct tools and agent calls pass the same ownership and input checks. Administrative writes require a separate role. The gateway has no database credentials.

```mermaid
flowchart LR
  UI[C01 Browser] --> A[C02 API and authorisation]
  A --> P[C04 Profile]
  A --> O[C03 Orchestrator]
  A --> T[Scoped tool interface]
  O --> T
  O --> G[C11 Gateway]
  G --> M[Model runtime]
  T --> C[C05 Calculations]
  T --> V[C06 Audit and validator]
  T --> R[C08 Source lookup]
  A -->|Maintainer only| Q[C10 Rule publication]
  P --> D[C12 Repositories]
  C --> D
  V --> D
  R --> D
  Q --> D
  D --> DB[(D01 PostgreSQL)]
```

## V4. Reviewing a combined question

The reviewer checks that AT-12 uses one snapshot. AT-13 exercises the failure path. The account key stays on the server. A denied request must end before the tools run.

```mermaid
sequenceDiagram
  actor S as Student
  participant A as API
  participant O as Orchestrator
  participant G as Model gateway
  participant T as Scoped services
  S->>A: Check GPA and proposed courses
  A->>A: Authenticate and verify ownership
  alt Access denied
    A-->>S: Deny without returning a record
  else Access allowed
    A->>O: Bind authorised revision and rule version
    O->>G: Route permitted question
    alt Model unavailable
      O-->>A: Report failure and preserve direct tools
      A-->>S: Offer calculation and validation forms
    else Model requests allowed tools
      O->>T: Calculate GPA on bound revision
      T-->>O: Value or missing field
      O->>T: Validate plan on same revision
      T-->>O: Status, reasons and sources
      O-->>A: Return supported results and identify gaps
      A-->>S: Present advice without changing the record
    end
  end
```

## V5. Storage and disclosure

The operator verifies each physical location and recipient before any real-data pilot. The dashed path is conditional. Use fictional records with the external model during technical testing. Participant codes can still be personal data. Separating a key from a dataset does not by itself establish anonymisation.

```mermaid
flowchart LR
  UI[Web form] --> A[Owner-checked API]
  subgraph Protected[Proposed protected environment in Kazakhstan]
    A --> DB[(Revisions and scenarios)]
    DB --> B[(Restricted backup)]
    A --> L[(Minimal diagnostics)]
    A --> G[Approved fields and routing check]
  end
  G -.->|Synthetic examples pending review| M[External model]
  P[Study coordinator] --> S[(Separate consent evidence)]
  P --> U[(Restricted task results)]
  U -->|Reviewed aggregates| R[Report]
```

## Additional checks before a pilot

The SC identifiers are proposed evidence checks. They do not renumber the 23 PA2 tests or expand the committed hours. Medina prepares each record. The operator and institutional contacts must determine which duties apply. Keep identifying evidence outside Git. Record the date, reviewer, scope, finding, decision and evidence location before changing any open status.

| Check | Related work | Procedure and closure condition | Status |
| --- | --- | --- | --- |
| SC-01 | PB-04, PB-17 · K1 | Identify operator and basis. Record the notification decision under art. 10-1. For consent-based collection, decline and verify no study record is created. Accept on a fresh fictional account and retrieve the versioned proof. | Open |
| SC-02 | PB-14 · K2 | Seed fictional personal identifiers in a chat question, draft and exception. Force a failure and inspect the outgoing body and diagnostics. Require no identifiers. Verify denied access is detected without recording the private text. | Proposed |
| SC-03 | PB-14 · K3 | Document locations for the primary database, replicas, backups, logs and provider retention. Simulate an unapproved destination. Require zero personal payloads and a usable direct form. Record a separate assessment for any transfer. | Open |
| SC-04 | PB-09 · K4 | Simulate consent withdrawal and data expiry separately. Verify the response deadline and any documented retention exception. Restore a test backup and confirm an expired record cannot reappear in the active profile. | Proposed |
| SC-05 | PB-17 · K5 | Review the participant notice and access list before recruitment. Check for linkable combinations in a sample research export. Exclude participant keys, raw responses, account details and distinctive free text from public evidence. | Open |
| SC-06 | PB-13 · K6 | Explain input, effect and objection route. File a fictional objection. Retain a dated review and result notice. Verify no enrolment, grade change or official degree decision occurs. | Proposed |
| SC-07 | PB-02, PB-11 · [4] | Obtain intake and effective rules. Compare grade equivalents, repeat treatment, prerequisite edges and offerings with the source sections. Missing evidence must keep a demo label or an unresolved decision. | Open |
| SC-08 | PB-14, PB-16 · [5] | Show AI notice and terms before the first prompt. Decline AI with the provider available. Verify zero model calls and working direct tools. Document the risk owner, risk review date and control evidence. | Proposed |

An open decision needs a responsible reviewer. A proposed check has a procedure and awaits execution. Neither status denotes a passed test. If live operation requires further implementation, estimate it and review the backlog before committing a date.
