# PA1 project charter

**Development of an Agentic AI Platform for University Academic Advising and Degree Planning**

| Item | Details |
| --- | --- |
| Course | Capstone Project 2026, Software Engineering (6B06102), Astana IT University |
| Student and sole developer | Medina Nurbek, SE-2409 |
| Supervisor | Kydyrbekova Aigerim Balgabayevna |
| Time budget | 10 weeks, 150 hours |
| Milestone | PA1, Problem Definition and Related Work |
| Scope status | My supervisor recommended prioritising a working web application. I propose limiting the first release to one Software Engineering intake. The exact intake and curriculum still need confirmation. |

## Problem and purpose

Can I reach a GPA of 3.00 next trimester, and can I actually take the courses in my plan? Answering both questions requires grades, attempted credits, prerequisites and course availability. A small change in one input can change the answer. I want students to see which inputs and rules led to the result and to compare alternatives without changing their confirmed record.

My October survey contained 50 submissions, of which 30 answered the core questions. Of those 30, 17 reported calculating GPA, 17 reported choosing electives and 19 wanted to compare grade scenarios. This voluntary sample guides the first release. The three to five user discussions or client agreement required for PA1 remain to be documented.

## People and responsibilities

- **Students** in one AITU Software Engineering intake will review their records, compare scenarios and check proposed plans. I plan to invite five students to test these tasks.
- **I own** requirements, implementation, test design, evaluation, documentation and maintenance of the [YouTrack board](https://medina-academic-planner.youtrack.cloud/issues/ACP).
- **My supervisor** provides academic guidance and reviews scope. I will ask academic advisors or university representatives to verify ambiguous curriculum rules before using them for real advice.

## Starting point

The October baseline includes a browser prototype with synthetic records, architecture diagrams and nine passing browser checks. The prototype uses scripted replies. These checks cover the demonstration only. Authentication, persistent storage, live tool calls and independent checks of the integrated application are the next steps.

## Ten-week web MVP

I will deliver a working web application, a FastAPI backend, a PostgreSQL database, a versioned curriculum for the selected intake and reproducible test results.

1. Sign in, enter course grades and credits manually, correct them and confirm the record.
2. Calculate weighted GPA, the required assessment score and the highest attainable result. Save and reopen two alternatives without overwriting confirmed grades.
3. Show unmet degree requirements and check a student-entered plan against prerequisites, term availability, elective groups and credit limits. Mark missing or conflicting rules as unresolved.
4. Let the agent choose between looking up a rule, calling the calculator, checking a plan and asking for clarification. Record the chosen tool and its result. Link explanations to the applicable rule.

**Deferred diploma work.** Automatic transcript import, automatic scheduling, other programmes and universities, Android and iOS applications and master's application support are outside this ten-week release. The wider [proposal](proposal.md) describes the longer-term project. The MVP cannot register students or change official university records.

## Delivery plan

| Weeks | Hours | Evidence I will produce |
| --- | ---: | --- |
| 1–2 | 30 | Confirm the intake, collect rules, document user feedback and prepare independent reference cases. |
| 3–4 | 30 | Connect sign-in and profile editing to the database. Test persistence and ownership with two accounts. |
| 5–6 | 30 | Implement calculations, scenarios, degree checks and plan validation. Compare outputs with independent answers. |
| 7–8 | 30 | Connect the agent to academic tools. Record tool choices and run a controlled comparison. |
| 9–10 | 30 | Test complete workflows with students, fix defects, rerun failed tests and link evidence to the tested commit. |
| **Total** | **150** | **10 weeks at 15 hours per week** |

## How I will measure success

| Area | Target and independent check |
| --- | --- |
| Calculations | All 20 cases match a separately prepared spreadsheet, including missing inputs and unreachable targets. |
| Plan validation | All 30 cases match manually checked outcomes and reasons. Report valid, invalid and unresolved plans separately. |
| Persistence and access | Two saved scenarios survive sign-out and reopening. All 12 unauthorised access attempts fail. |
| Agent | At least 18 of 20 responses have the correct answer, evidence and next action, including all five cases that require clarification. Report correct tool choices separately. |
| Usability | Five students each confirm a record, compare grades, find an unmet requirement and correct a plan. At least 16 of 20 attempts must succeed without help within five minutes each. |

**Research question.** Does access to calculation and plan-checking tools increase the proportion of fully correct answers? I will run the same 10 Russian and 10 English questions once with each system. Both receive the same model, records and retrieved text. Only the agent can call academic tools. I will compare the two scores out of 20 and report failures alongside successful cases.

**Risks and limits.** If official rules are unavailable, I will label sample data as synthetic and leave institutional validation open. If the AI service fails, students can still use the calculation and plan-checking functions directly. I will keep private transcripts, raw survey responses and credentials out of Git.

## Related evidence

[Survey analysis](evidence-of-relevance.md) · [Literature review](literature-review.md) · [System comparison](existing-system-comparison.md) · [Technology comparison](technology-comparison.md) · [AI use log](ai-log.md)
