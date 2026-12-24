# Requirements traceability matrix

Each row links a primary story to one acceptance check. All checks are planned. DB means database, UI means browser interface and API means service interface. See the [SRS](requirements.md), [backlog](product-backlog.md) and [test catalogue](acceptance-cases.md).

| Requirement | Priority | Story | Issue | Test | Method | Fixture | Initial status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FR-01 | Must | PB-04 | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) | AT-01 | API | Session | NOT RUN |
| FR-02 | Must | PB-05 | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) | AT-02 | UI + API | Draft edits | NOT RUN |
| FR-03 | Must | PB-05 | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) | AT-03 | DB + API | Revision 1 → 2 | NOT RUN |
| FR-04 | Must | PB-08 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | AT-04 | Unit | Weight errors | NOT RUN |
| FR-05 | Must | PB-08 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | AT-05 | Unit | C01–C04 | NOT RUN |
| FR-06 | Must | PB-08 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | AT-06 | Unit | C05–C08 | NOT RUN |
| FR-07 | Must | PB-08 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | AT-07 | Unit | C09–C16 | NOT RUN |
| FR-08 | Must | PB-09 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | AT-08 | UI + DB | C17–C20 | NOT RUN |
| FR-09 | Must | PB-10 | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) | AT-09 | Unit | D01–D04 | NOT RUN |
| FR-10 | Must | PB-11 | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) | AT-10 | Unit | P01–P30 | NOT RUN |
| FR-11 | Must | PB-12 | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) | AT-11 | Review | Source variants | NOT RUN |
| FR-12 | Must | PB-13 | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) | AT-12 | Integration | Two calls + gap | NOT RUN |
| FR-13 | Must | PB-14 | [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14) | AT-13 | Fault injection | Two outages | NOT RUN |
| FR-14 | Should | PB-20 | [ACP-7](https://medina-academic-planner.youtrack.cloud/issue/ACP-7) | AT-14 | UI | P08 correction | NOT RUN |
| FR-15 | Could | PB-22 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | AT-15 | Inspection | Export X and Y | NOT RUN |
| NFR-01 | Must | PB-08 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | NT-01 | Reference | C01–C20 | NOT RUN |
| NFR-02 | Must | PB-04 | [ACP-4](https://medina-academic-planner.youtrack.cloud/issue/ACP-4) | NT-02 | API | X01–X12 | NOT RUN |
| NFR-03 | Must | PB-09 | [ACP-6](https://medina-academic-planner.youtrack.cloud/issue/ACP-6) | NT-03 | DB | Restart X and Y | NOT RUN |
| NFR-04 | Must | PB-15 | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) | NT-04 | Scored pairs | Q01–Q20, paired | NOT RUN |
| NFR-05 | Must | PB-17 | [ACP-15](https://medina-academic-planner.youtrack.cloud/issue/ACP-15) | NT-05 | Observation | U1–U4 × 5 | NOT RUN |
| NFR-06 | Must | PB-13 | [ACP-10](https://medina-academic-planner.youtrack.cloud/issue/ACP-10) | NT-06 | Replay | 20 agent traces | NOT RUN |
| NFR-07 | Must | PB-14 | [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14) | NT-07 | Inspection | Privacy markers | NOT RUN |
| NFR-08 | Should | PB-21 | [ACP-14](https://medina-academic-planner.youtrack.cloud/issue/ACP-14) | NT-08 | Load | 100 requests | NOT RUN |
