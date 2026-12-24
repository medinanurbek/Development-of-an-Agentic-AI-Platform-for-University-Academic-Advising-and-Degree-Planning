# AI Use Log (PA1 & PA2)

- **Date:** 19 December 2026 (PA1) / 24 December 2026 (PA2)
- **Tool:** OpenAI ChatGPT (including Codex for light repository checks)
- **Assignment:** Problem Definition and Related Work (PA1) & System Design / PoC (PA2)

## Overview of AI Usage

The project concept, requirements, architectural decisions, implementation, diagrams, survey data, and written documentation were authored primarily by the student. OpenAI ChatGPT (Codex) was used strictly as a minor supporting tool for light phrasing edits, formatting checks, cross-reference verification, and rubric alignment reviews.

## PA1: Problem Definition and Related Work

I supplied the PA1 assignment brief, my October pre-defence report, and my supervisor's feedback. Representative requests focused on review and editing:

- *"Check the draft length and flag sections that can be tightened to fit the 10-page limit."*
- *"Review my English phrasing for clarity and academic tone."*
- *"Verify whether the web-version MVP scope aligns with the supervisor's comments and PA1 criteria."*
- *"Check repository structure for any missing required files (project charter, AI log, Git tag `pa1`)."*

| Part of the work | Student's Core Work | Minor AI Assistance |
| --- | --- | --- |
| Report, sections 1–2 | Authored the problem definition, prototype summary, and survey analysis (distinguishing 50 submissions from 30 core responses). | Light grammar edits and formatting suggestions. |
| Report, sections 3–5 | Selected publications, built comparison tables, and evaluated technical alternatives. | Reference formatting checks and proofreading. |
| Report, section 6 | Defined the ten-week web MVP scope, work estimates, baseline, and test targets. | Sanity-check against the rubric and clarity edits. |
| Report preparation | Compiled the final Word/PDF report. | Page-limit check and verification against PA1 brief criteria. |
| Repository | Authored the project documentation, code, and Git tags. | Structural checklist review for [project charter](project-charter.md) and this log. |

### Evidence and Limitations

Survey counts, Peer Advisor examples, and browser prototype checks originate from my prior project work. The proposed backend, agent, and usability checks represent future work. AI assistance was not used to fabricate interviews, client approvals, or test results. During reference verification, citation [3] (Khamechian and Petering, [DOI](https://doi.org/10.1016/j.cie.2021.107855)) was corrected to accurately reflect two planning problems and three mathematical models.

---

## PA2: Sections 1–10 Summary

Throughout PA2, OpenAI ChatGPT (Codex) played only a minor editorial and verification role. All technical decisions, modeling, code, and estimates remained author-led.

- **Requirements Specification and Product Backlog:** Authored requirements, user stories, acceptance thresholds, test cases, and the traceability matrix based on the PA1 charter. *AI assistance:* light phrasing edits, formatting the traceability table, and checking coverage against the assignment brief.
- **Standards Check:** Selected and mapped relevant regulations (including Law No. 94-V referenced by the supervisor) to SRS entries and views. *AI assistance:* cross-checking clause outlines, verifying internal references, and proofreading English text.
- **Architecture and Diagrams:** Designed the application boundary, use cases, component relationships, call sequence, deployment proposal, data model, and term validation logic. *AI assistance:* checking consistency between diagram labels and SRS requirements, plus layout suggestions.
- **Architecture Decision Records (ADR-0002 – ADR-0005):** Evaluated alternatives (FastAPI, PostgreSQL, OWASP guidelines) and authored the ADRs. *AI assistance:* copy-editing and cross-reference checks.
- **Proof of Concept (PoC):** Implemented the PoC, ran local tests with Qwen2.5 on synthetic requests (noting that 1 of 7 development questions was misclassified and preserved in the trace), and executed browser checks. *AI assistance:* minor prompt-wording review and report proofreading.
- **Project Plan (Section 8):** Built the schedule, dependencies, and planned effort estimates from the PA2 backlog. *AI assistance:* formatting tables and verifying arithmetic totals.
- **Risk Register (Section 9):** Identified project risks, assigned illustrative probabilities/cost assumptions, and ran impact calculations. *AI assistance:* formatting and proofreading.
- **Project Management Evidence (Section 10):** Developed the Forma browser prototype, ran browser tests, drafted the evaluation protocol, and captured board/Git history snapshots. *AI assistance:* grammar check on the evidence summary.
- **Consolidated Submission Draft:** Combined Sections 1–10 into the final 10-page Word document (Times New Roman). *AI assistance:* pagination check, reference formatting, and final checklist review against the PA2 rubric.

## Scope & Integrity Statement

All estimates, schedules, ADRs, and fixtures represent project proposals pending supervisor review and do not imply institutional approval or production deployment. Qwen2.5 classified synthetic requests in Section 5, and the HTML advisor uses scripted responses. Key edits and boundaries of AI assistance are documented in this log.
