# Proof of concept | PB-06 · ACP-10

Can a small local model request two academic checks on the same revision without supplying grades or inventing a result? This is a read-only experiment for parts of FR-12 and FR-13. It implements a slice of ADR-0004 and ADR-0005. It is separate from the earlier scripted browser prototype.

## Run on Windows x64

Use Python 3.14 (tested with 3.14.7), free ports 18783 and 18784 and a CPU compatible with the llama.cpp Windows build. From the repository root:

```powershell
cd services/backend/poc
py start.py
```

For the standalone ZIP, extract the entire folder and run the second line there. Use a fresh terminal outside other virtual environments. The first run creates .venv, installs requirements and downloads about 520 MB of runtime and model files into %LOCALAPPDATA%/AITU-PA2-PoC. The launcher checks both SHA-256 values before use. No paid API or login is required. Open http://127.0.0.1:18784/ if the browser does not start. Stop with Ctrl+C before running the evidence command. For cached, offline operation use .venv\Scripts\python.exe start.py after setup.

## Reproduce

```powershell
.venv\Scripts\python.exe -m unittest -v
.venv\Scripts\python.exe start.py --evidence
```

To run tests or direct tools without obtaining model weights, use the following from this folder. The server command runs until Ctrl+C.

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m unittest -v
.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 18784
```

The [captured run](measured.json) records actual model responses through the FastAPI test client. Each repeat writes latest.json. Compare routes, tool outputs and statuses. Request IDs, file line endings, timings and model predictions may vary. The assertions cover core scenarios. Inspect the separate match count even if all assertions pass.

## Demonstration and observations

| Selection | Observed behaviour |
| --- | --- |
| Default English combined question, P08 | BOTH, revision r1. A 5×4, X 10×3, Y 5×0 and Z 10×2 yield 70/30 = 2.33. E needs A and B. B is planned after E, so T1 E violates the rule. Completed means the check ran. |
| Plan question, P02 / P27 / P30 | Valid / unresolved offering / invalid with a separate unknown offering. See the demo rules in the UI. |
| English GPA, missing | Requests credits for X. No numeric GPA. |
| Combined, GPA failure | Partial. No GPA. The plan finding remains visible. |
| Combined, model failure | No calls. Run Direct GPA and Direct plan check to verify independent access. |
| Какой у меня средневзвешенный GPA? | OTHER. The keyword guard rejected the mismatch. The shorter Russian GPA question succeeded. |

20 offline test methods passed. The seven development prompts produced six expected labels, including one correct OTHER. Prompt examples and the guard were adjusted during development. These results do not measure performance on unseen questions. Timings cover the adviser function, excluding downloads, server startup and browser rendering.

## Boundaries

The UI sends example identifiers only. A local grammar constrains the label. A lexical veto can block a label but cannot choose a substitute. Python dispatches the calls, applies synthetic rules and returns structured results. The model never receives the record. GET /catalog exposes all fictional inputs. POST /advice accepts example, fixture and fault. POST /calculations and /plans/check take only fixture. See /docs on the running app.

Run locally only. No authentication, storage, real transcripts, official AITU policy, full degree audit, free-text dialogue or autonomous replanning. Missing credits are injected into a fixture. Persistence across outages is untested. Before integration, freeze a separate bilingual test set and compare with a simple deterministic router.

- [Qwen2.5-0.5B-Instruct GGUF, Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF)
- [llama.cpp Windows CPU build b13683](https://github.com/ggml-org/llama.cpp/releases/tag/b13683)

