# Forma · local student accounts

On Windows x64 with Python 3.14, double-click **Start Forma.cmd**. The first start requires internet for packages and the checksum-pinned PostgreSQL distribution. Keep the terminal open. Use [Forma](http://127.0.0.1:18785/) on this computer. The launcher uses the original [PA2 design](../../../apps/pa2-ux/index.html) as a template. Opening the prototype file directly runs the old simulation.

## Interface languages

Choose English, Русский or Қазақша from the globe menu on the sign-in page or in the workspace header. The choice is saved for this browser in `forma.language`. Switching languages keeps form inputs and numerical scores intact. New Advisor replies use the selected language. Saved conversations and official programme names retain their original wording.

The UTF-8 file `translations.tsv` contains English source labels, Russian and Kazakh in that order. Keep numbered placeholders in each language. Catalogue aliases provide course labels for display. Use `python -m unittest test_languages` to check catalogue coverage, numerical consistency and advisor responses.

## Demonstration

Open `%LOCALAPPDATA%\FormaPA2\demo-accounts.txt` privately. The two passwords are random, written once for the demo and kept outside Git. New registrations start with empty records. Use fictional data only.

1. Sign in as **amina**. The starting GPA is 70 / 30 = 2.33.
2. Open **Academic record**. Edit the third grade (Y, 5 credits) from 0 to 2. Save the draft and refresh. The confirmed GPA stays at 2.33.
3. Confirm the revision. The GPA becomes 80 / 30 = 2.67. Sign out.
4. Sign in as **daniyar**. The GPA is still 100 / 30 = 3.33. Sign out and return to Amina to verify persistence. Restore Y to 0 and confirm for the next rehearsal.

## Verification

While the app is running, open PowerShell in this directory and run

```powershell
& "$env:LOCALAPPDATA\FormaPA2\venv\Scripts\python.exe" -m unittest -v
```

Tests create and remove disposable users. FastAPI uses Argon2id password hashes and expiring, revocable HttpOnly sessions. PostgreSQL listens on loopback port 55438. Its data and credentials stay under the local Windows profile. Stop the API with Ctrl+C. PostgreSQL stays available for relaunch. To stop just the Forma database after the API exits, run

```powershell
& "$env:LOCALAPPDATA\FormaPA2\package\native\bin\pg_ctl.exe" -D "$env:LOCALAPPDATA\FormaPA2\data" -m fast stop
```

This local demonstration uses HTTP, one browser session per browser profile and no university identity verification. No LMS or external inference service is connected.

## Master’s preparation · ACP-10

1. Confirm an academic record and open **Master’s → Edit profile**. Select an interest, destination and optional funding categories. Leave unavailable test scores blank.
2. Open a programme under **Explore**. Compare its entry checks with your GPA, IELTS Academic or Kazakhstan CT results. Check the original university links. Save programmes and tick document tasks. Reopen **Saved** after signing in again.
3. Open **Deadlines** to distinguish an application deadline from a document deadline, annual test registration or an unannounced date. Choose **Ask about this programme** and follow the result back to its details.

The local 2027 catalogue in `masters.py` contains four AITU programmes, two NU SCAI programmes and one Aalto programme. A maintainer must recheck the linked admissions pages, update rules, dates, funding and snapshot together, and rerun the tests before each cycle. Keep programme identifiers and checklist indices stable across edits. No scheduled web refresh or application submission occurs.

The matcher uses completed AITU SE audit slots. Each relevant course adds 1 + grade points / 4, and a preferred field adds 3. Closed cycles and known score gaps rank lower. These weights are project assumptions. The matcher does not determine formal equivalence, predict admission, or estimate the probability of a grant. Missing scores remain unknown. Numeric checks cover standard routes only. Each profile, shortlist and checklist is stored per student in PostgreSQL. PUT /api/students/{uid}/masters uses the current workspace version for conflict detection.

## AI Advisor · ACP-10

The current computer already has the local model. On a fresh Windows machine, start Forma once to set up the virtual environment, then run this command in this directory.

```powershell
& "$env:LOCALAPPDATA\FormaPA2\venv\Scripts\python.exe" install_advisor.py
```

The installer retrieves a [Qwen2.5 1.5B Instruct Q4_K_M model](https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF) and [llama.cpp Windows CPU runtime](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) under the current user's local profile. Both downloads have pinned digests. Allow about 2.1 GB of temporary space. The model starts on demand. The inference process listens on a random loopback port with a per-process key. No API subscription is required.

Open **AI Advisor → Personal review** after importing a transcript and saving a planner scenario. Open **View details** to inspect the route, rule version, record revision and actual tool outcomes. Try a combined GPA and plan question, then ask whether GPA 3.50 is reachable over 45 credits. A follow-up such as “What if 3.30?” reuses that credit count for the same revision. Follow-up questions about documents or funding can refer to the programmes in the preceding advisor answer.

Qwen selects an intent and ranks available actions when multiple choices remain. Explicit requests and urgent conflicts take precedence. The server constructs bilingual answers from read-only tools, using the confirmed record, degree catalogue and the most recent matching planner snapshot. Unknown policies require a university check. A model outage falls back to direct checks for recognized questions. A tool failure suppresses its result. The planner still uses unverified assumptions.

Only the filtered question and limited summary fields go to the local model. Filtering cannot identify every possible personal detail. Do not type credentials. The database retains questions, answers and trace metadata until the account clears history. The UI shows the latest 30 exchanges. No raw transcript file or login cookie is sent to the model. The 45-credit calculation assumes all 45 are graded, with no replacement of previous attempts.

Run the integration suite with the app running as described below. The tests include cross-account access, stale versions, missing input, tool errors, private markers, offline fallback and a combined request. They do not certify arbitrary queries or institutional rules.

## Degree planner · ACP-7 / FR-10

Confirm a transcript, open **Degree audit → Degree planner** and select **Set up my plan** to supply custom rules or **Try example rules** to rehearse the demonstration. The example limits (20 credits and 25 in the last term), prerequisites and offerings are illustrative. Forma has no verified AITU calendar for the 2024 intake. A result cannot establish a graduation date. Unclassified credits and transfer equivalencies require review.

Each card represents one outstanding audit slot. Select the card to change its elective, offerings or prerequisites. Rules apply to the selected option. Confirm them again if switching options. Trimester numbers are absolute, with T1–T3 repeating every year. Blank prerequisites mean none, a comma means AND, a vertical bar means OR and a question mark means unknown. **Save & check** tests a manual placement. **Save & rebuild** reschedules all slots. The proposed plan assumes earlier scheduled courses pass.

The local solver maximizes scheduled credits in a window of 1–12 terms, then minimizes the last term and the sum of placement terms. It skips slots with missing information. A bounded search may return a labelled greedy fallback. Empty waiting terms remain visible. Versions are private PostgreSQL snapshots. Record or catalogue changes invalidate old schedules. Unconfirmed edits never count. The standalone PA2 prototype remains unchanged.

Run the tests below to replay P01–P30, rule changes, cyclic dependencies, wait terms, limited offerings and account isolation. Concurrent enrolment and closed-group fixtures exercise the validator only. The live UI uses strict earlier passes and one course per elective slot.

## Degree audit · ACP-7 / FR-09

Open **Degree audit** after confirming an AITU Software Engineering transcript. The API computes the audit from the signed-in student's confirmed PostgreSQL revision. Draft edits, previous conversations and planned courses cannot earn credit. The current implementation uses a single provisional programme for all accounts.

The local catalogue in [aitu_se.json](aitu_se.json) records course identifiers, titles, credits and alternative groups from the [AITU English programme page](https://astanait.edu.kz/Software-Engineering-bachelor), with [Russian](https://astanait.edu.kz/ru/Software-Engineering-bachelor) and [Kazakh](https://astanait.edu.kz/kz/Software-Engineering-bachelor) title variants. The [2019 development plan, page 1](https://astanait.edu.kz/wp-content/uploads/2020/05/en-software-engineering.pdf) supplies the 240-credit reference. Verify the working curriculum for the actual intake before relying on the result.

The catalogue repeats BD rows 12 and 13 as 14 and 15. Counting each identical requirement once yields 52 catalogue slots, 188 core and 44 elective credits. Row 14 of the supplied study plan adds an 8-credit final assessment under Core. The 53 slots now cover 240 credits. The alternative examination and diploma routes share one slot. Confirm route eligibility with the university. A full set of matched slots does not establish graduation eligibility.

Imported subjects match normalized titles and exact credits. Manual entries use catalogue codes. Each choice group accepts a single listed option. A grade of at least 1.00 with no F or FX is treated as a pass. Repeated titles can fill separate published requirements with distinct terms and matching credit values. Review unmatched transfers, grade exceptions and language equivalencies with an advisor. Run the test suite below for the D01–D04 references and catalogue checks.

## AITU transcript

Open **Academic record → Import transcript**. Select a text PDF, XLSX, UTF-8 CSV/TSV/TXT or paste a table. Use a de-identified copy. The local reader expects numbered rows in this order.

| No. | Subject name | Credits | Percent | Alphabetic | In points | Traditional |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Example subject | 5 | 90 | A- | 3.67 | Excellent |

End each block with `Trimester 1 GPA - 3.67` using the corresponding term and GPA. The optional final line is `Average performance GPA - 3.67`. The reader takes the first language of a multilingual name and assigns internal row IDs. Scans, password-protected documents and arbitrary layouts are unsupported. Limits are 5 MB, 20 PDF pages and 300 subjects. Review all rows, repeated courses, term boundaries and reported totals. Each confirmed graded entry counts, including zero. No retake policy is inferred.

Preview runs locally without database writes. Confirmation replaces the active record, updates the scenario baseline and saves the new revision with a PostgreSQL transaction. The previous revision stays in the database. The original file is never saved by Forma. The API recomputes sums using decimal arithmetic, dividing total credit-weighted points by graded credits before rounding to two places. The browser previews the same calculation.

To run all format and API tests while Forma is running, use `& "$env:LOCALAPPDATA\FormaPA2\venv\Scripts\python.exe" -m unittest -v` in PowerShell here.
