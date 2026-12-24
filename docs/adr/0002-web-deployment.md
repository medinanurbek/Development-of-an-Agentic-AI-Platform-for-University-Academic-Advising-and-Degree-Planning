# ADR-0002. One FastAPI application with separate modules

Status: Proposed | Date: 24 December 2026 | Owner: Medina Nurbek | Supervisor review: Pending

## Context

One developer has 150 hours for the web release. A student must still be able to calculate a grade or check a plan during a model outage. Separating the model path matters more at this stage than deploying each academic function independently.

## Decision

Deploy one FastAPI application with separate modules for records, calculations, degree checks, evidence and advising. Use one private PostgreSQL database. Both web forms and the agent call the same academic services. Only the advising path needs the model gateway.

## Alternatives and trade-offs

| Option | Advantage for PA2 | Cost or limitation |
| --- | --- | --- |
| One modular API | One release and one access policy. FastAPI supports grouping routes in separate modules [1]. | A process failure affects every module. A slow model call can consume shared capacity. |
| Separate services | The team could scale or restart the agent independently of the calculator. | Each boundary needs a versioned contract, identity propagation and failure handling. No measured load yet justifies these costs. |
| Browser-side tools | A cached rule package could support offline calculations. | The server would still need to enforce ownership and validate saved results. Client and server rules could diverge. |

The first row is the proposed choice. The comparison is a design assessment. Performance and user outcomes have not been measured.

## Consequences for implementation

C02 checks the session and owner before dispatch. The direct routes POST /calculations and POST /plans/check invoke C05 and C06 without C03 or C11. C10 accepts rule publication only from a maintainer. Bound gateway concurrency and waiting time so a delayed provider cannot occupy all request capacity.

## Worked scenario

During an outage, the chat reports that routing failed. The student can open a direct form and check the same proposal against the same rule version. This fallback depends on the API and database remaining available.

## Verification plan

AT-01 checks sign-in and sign-out. AT-13 must exercise tool failure and model failure separately. In the latter case, require working direct forms and an unchanged record. NT-02 must deny all 12 unauthorised operations. Preserve traces showing no model call on direct routes.

## When to reconsider

Consider a separate worker if repeatable tests show that model traffic stalls the direct forms despite bounded concurrency. NT-08 is an optional latency check. Its two-second target applies to direct calls only.

## Traceability

- Quality attributes: Maintainability and availability
- Requirements: FR-01 FR-13 NFR-02 NFR-08
- Views: V1 V3 V5
- Components: C01 C02 C03 C04 C05 C06 C08 C10 C11 C12 D01
- Acceptance tests: AT-01 AT-13 NT-02 NT-08
- Related backlog items: PB-04 PB-14 PB-21
- Related issues: [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14)

[Decision register](../pa2/architecture-decisions.md) · [Architecture](../pa2/architecture.md) · [Implementation map](../pa2/architecture-map.md) · [SRS](../pa2/requirements.md) · [Acceptance catalogue](../pa2/acceptance-cases.md) · [Pilot checks](../pa2/standards-evidence.md)

## Evidence

[1] FastAPI, “Bigger Applications – Multiple Files,” FastAPI documentation. [Online]. Available: [Publisher](https://fastapi.tiangolo.com/tutorial/bigger-applications/). Accessed Dec. 24, 2026.
