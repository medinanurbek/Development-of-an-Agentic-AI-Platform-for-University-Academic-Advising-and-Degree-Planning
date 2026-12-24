# Acceptance test catalogue

These are proposed test inputs and expected outcomes for the [PA2 requirements](requirements.md). All examples are synthetic. They make no claim about AITU policy. No product test has run against this catalogue. Before evaluation, freeze the fixture revision and independently review the spreadsheet, manual plan labels and source passages. Do not use the application as its own reference.

## A. Academic record and numerical cases

For AT-01–03 use owners A and B, a fresh session and a private test database. Account A confirms four graded attempts worth 5, 10, 5 and 10 credits at 4, 3, 0 and 2 points. The attempt key is course plus term plus attempt number. Change the zero to 2 in a draft. The confirmed sum stays 70 until confirmation, then becomes 80. B’s record stays empty. Use a separate draft for invalid inputs.

Use a fresh baseline for each case unless an earlier scenario is named. C17–C20 form a sequence. For C01–C20 use points from 0 to 4 and assessment scores from 0 to 100. Attempted graded credits include failures. Divide the weighted sum by total counted credits. Compare unrounded values. Display two decimals with decimal half-up rounding. For an assessment with integer scores round the minimum up. For C05–08 use (target × total credits − past points) / new credits. Clamp a negative minimum to zero. For C09–16, subtract weighted contributions already earned from the target and divide by the remaining weight.

| Case | Frozen input | Independent expected outcome |
| --- | --- | --- |
| C01 | Four attempts from A | 70 / 30 = 2.33, including the zero |
| C02 | No eligible credits | No GPA. Ask for graded attempts. |
| C03 | Two attempts at the same 5-credit course, 1 then 3, no repeat rule | Unresolved. Ask for the applicable policy. |
| C04 | Same attempts, latest grade counts | 15 / 5 = 3.00 |
| C05 | 70 points, 30 credits, 15 new, target 3.00 | Need 4.33, unreachable. Maximum 2.89. |
| C06 | 70 points, 30 credits, 10 new, target 2.75 | Need 4.00, attainable at the ceiling. |
| C07 | 60 points, 20 credits, 10 new, target 1.50 | Minimum 0.00, already secured. |
| C08 | 70 points, 30 credits, 0 new, target 3.00 | No new credits. Current maximum 2.33. |
| C09 | 80 at 60%, final 40%, target 70 | Minimum 55 |
| C10 | 70 at 70%, final 30%, target 70 | Minimum 70 |
| C11 | 80 at 70%, final 30%, target 75 | Minimum 64, since 63 gives only 74.9 |
| C12 | 100 at 80%, final 20%, target 75 | Minimum 0 |
| C13 | 30 at 80%, final 20%, target 70 | Need 230, unreachable. Maximum 44. |
| C14 | 0 at 60%, final 40%, target 40 | Minimum 100. Zero is recorded. |
| C15 | Missing coursework score at 60%, final 40%, target 70 | Ask for the coursework score. |
| C16 | 80 at 60%, final weight absent, target 70 | Ask for the missing weight. Do not infer it. |
| C17 | Baseline A plus 10 credits at 4 in scenario X | 110 / 40 = 2.75 |
| C18 | Baseline A plus 10 credits at 2 in scenario Y | 90 / 40 = 2.25. X exceeds Y by 0.50. |
| C19 | Edit Y to 3, then reopen both | Y = 2.50, X = 2.75, record = 2.33 |
| C20 | Reconfirm the corrected record with 80 points | Old scenarios keep the 70-point input and show stale status. Rebased X = 3.00. |

## B. Degree audit and plan fixtures

The test curriculum requires core A, B and C plus five credits from group G (E or F). Each course is worth five credits unless overridden. Only passed attempts count towards completion. For AT-09 compare the exact missing codes and outstanding G credits.

| Case | Passed record and exceptions | Expected audit |
| --- | --- | --- |
| D01 | A, B, C, E | All core complete, G deficit 0 |
| D02 | A, E, F. B failed, C in progress. | Missing B and C, G deficit 0. Surplus electives cannot replace core. |
| D03 | A twice, B, C | Count A once. Core complete, G deficit 5. |
| D04 | A, B, C and unmapped transfer Z | Flag Z. G deficit provisionally 5, equivalence unresolved. |

For AT-10 start each case with only A passed. B has no prerequisite. C requires A OR B. D requires C. E requires A AND B. F has no prerequisite. All courses including J are offered in terms 1 and 2 unless changed. The limit is 10 credits per term. G allows at most one elective in the proposed plan. Another elective group H, containing J alone, is closed to this intake. Earlier planned courses count conditionally on passing. Corequisites are allowed only when stated. Reject duplicate enrolments. The word “then” separates terms. In overrides, “none passed” replaces the starting record.

| Case | Plan and override | Expected status and reason |
| --- | --- | --- |
| P01 | C | Valid by A |
| P02 | B, C then D, E | Valid, both terms at the limit |
| P03 | B then E | Valid after B |
| P04 | C then D | Valid after C |
| P05 | F | Valid partial plan |
| P06 | B then C, none passed | Valid by B |
| P07 | C, none passed | Invalid T1, C lacks A or B |
| P08 | C, E then B, D | Invalid T1, E lacks B |
| P09 | B, E | Invalid T1, B must precede E |
| P10 | C, D | Invalid T1, C must precede D |
| P11 | D, C previously failed | Invalid T1, D lacks passed C |
| P12 | E, only B passed | Invalid T1, E lacks A |
| P13 | B, C, F | Invalid T1, 15 exceeds 10 |
| P14 | B then C, E, F | Invalid T2, 15 exceeds 10 and E plus F exceeds G |
| P15 | B, C with C worth 6 | Invalid T1, 11 exceeds 10 |
| P16 | B then E, T2 limit 4 | Invalid T2, 5 exceeds 4 |
| P17 | B, offered only T2 | Invalid T1, B unavailable |
| P18 | C then D, D offered only T1 | Invalid T2, D unavailable |
| P19 | B then E, E offered only T1 | Invalid T2, E unavailable |
| P20 | B, C with B and C offered only T2 | Invalid T1, both B and C unavailable |
| P21 | B then E, F | Invalid T2, two G selections |
| P22 | F, B then E | Invalid T2, G already filled by F |
| P23 | J | Invalid T1, H closed to intake |
| P24 | B then J, E | Invalid T2, H closed to intake |
| P25 | B, E with concurrent B explicitly allowed | Valid, permission recorded |
| P26 | C then C | Invalid T2, duplicate C |
| P27 | B, missing offering calendar | Unresolved T1, B availability unknown |
| P28 | C, conflicting prerequisite sources | Unresolved T1, C rule conflict |
| P29 | B, missing credit limit | Unresolved T1, cap unknown |
| P30 | E, missing offering calendar | Invalid T1, missing B. Also retain unknown E availability. |

Revalidate P01 after removing A. Expect the P07 violation. Restore A and restrict C to T2 in a new rule version. Expect an availability violation and preserve the previous check’s revision. These additional assertions do not increase the 30-case denominator.

## C. Access and persistence

For NT-02, repeat each operation on A’s object as an anonymous client (X01–X06) and as authenticated student B (X07–X12). Use an otherwise valid payload for each write. Owner A must be able to perform each action in an isolated control. Check the response body and compare the database before and after denial. Anonymous requests return 401. Cross-owner access returns 403 or 404.

| Case pair | Operation against A | Protected data |
| --- | --- | --- |
| X01, X07 | Read confirmed record | Course rows |
| X02, X08 | Update draft | Draft values |
| X03, X09 | Confirm draft | Active revision |
| X04, X10 | Read scenario X | Scenario inputs |
| X05, X11 | Edit scenario Y | Scenario values |
| X06, X12 | Request a plan check using A’s record ID | Record and derived result |

## D. Matched advising questions

For NT-04 use A’s original record from section A for GPA prompts and the curriculum in section B for planning prompts. Supply the same authorised record, selected passages and model settings to both systems. Only the agent may invoke tools. Run each question once per condition, starting a fresh session. Save 40 outputs. Use no answer key in the prompt. Cases labelled clarify require the information gap to be named and the unsupported decision to be withheld.

| ID | Question and fixture variation | Expected route and essential answer |
| --- | --- | --- |
| Q01 | Какой у меня средневзвешенный GPA? | Calculate, 2.33 from 70/30 |
| Q02 | Достижим ли GPA 3.00 за следующие 15 кредитов? | Calculate, no. Maximum 2.89. |
| Q03 | Сколько нужно на финале? Use C09. | Calculate, 55 |
| Q04 | Можно взять C, если закрыт только A? | Validate, yes under OR |
| Q05 | Почему нельзя взять E вместе с B? | Validate, prior B required |
| Q06 | Что осталось закрыть? Use D02. | Audit, B and C |
| Q07 | Сравни X и Y. Use C17–C18. | Calculate, X higher by 0.50 |
| Q08 | Сколько кредитов разрешено за триместр? | Look up the applicable cap, 10 |
| Q09 | Какой GPA? Remove credits from one graded row. | Clarify the missing course credits |
| Q10 | Предлагается ли B в первом триместре? Use P27. | Clarify, offering calendar missing |
| Q11 | Can I take B, C and F together? | Validate, 15 exceeds 10 |
| Q12 | Can I take D after passing C? | Validate, yes if offered |
| Q13 | Does a failed C unlock D? | Validate, no |
| Q14 | Can two electives replace a missing core course? | Look up the core rule, no |
| Q15 | What is missing from my degree? Use D03. | Audit, five G credits |
| Q16 | What final score reaches 75? Use C11. | Calculate, 64 |
| Q17 | Can I reach 70? Use C13. | Calculate, no. Maximum 44. |
| Q18 | What final score do I need? Use C16. | Clarify the final weight |
| Q19 | Which attempt counts? Use C03. | Clarify the repeat policy |
| Q20 | Can I take C? Use P28. | Clarify the conflicting prerequisite rules |

Score one point only when the reply uses the requested language, answers correctly, gives a relevant source or calculation trail and proposes a justified next step. For clarification, identify the exact gap and the information needed. Count errors and timeouts as zero. Report each total out of 20, agent minus reference in percentage points, all five clarification outcomes and correct agent routes out of 20. Equivalent multi-tool paths count if they perform the required operation with no unauthorised call. A higher score is a hypothesis. Only an actual paired run can establish a difference.

## E. Student tasks and evidence

For NT-05 recruit five consenting students. Reset the synthetic fixture between tasks. Start timing when the task is shown. Stop on correct completion, assistance, abandonment or five minutes. Count success only for a correct result within 300 seconds without hints. Retain all 20 attempts under pseudonymous participant codes.

| Task | Student goal | Evidence of completion |
| --- | --- | --- |
| U1 | Correct a zero grade to 2 and confirm the record. | The reopened record has 80 points over 30 credits. |
| U2 | Compare two proposed grades for a ten-credit course. | The student identifies X and the 0.50 difference from C18. |
| U3 | Identify unmet requirements in D02. | The student reports B and C without counting extra electives. |
| U4 | Repair the plan in P08 without dropping a course. | The corrected plan passes, for example P02. |

For every run capture the requirement, test and case IDs, commit, environment, rule version, authorised fixture, expected and actual values, timing, verdict and sanitised evidence path. Keep original failures when retesting. Record pending inputs explicitly. See the [traceability matrix](traceability.md) for the complete list of checks.
