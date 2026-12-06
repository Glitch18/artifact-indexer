# CS763 PA4 — DAST, Exploit Validation, and Synthesis

> **AI Usage Log (first page)**
>
> - **Conceptual AI contribution:** 90% AI / 10% human. The human supplied the assignment, the grading feedback, and four scope decisions, then independently replayed the token matrix and the anonymous-create check; the agent designed the runtime, wrote every PA4 script, ran every test, and drafted the prose.
> - **Tool / model:** OpenCode `build` agent, `opencode/deepseek-v4.1-flash-free`, variant `high`.
> - **Session / native export:** `ses_db52e58fdffeZVxN3lMU94pWOJ` → [`.ai_logs/native-session.json`](.ai_logs/native-session.json).
> - **Design-aid prompts:** [`.ai_logs/prompt-history.md`](.ai_logs/prompt-history.md).
> - **AI interaction ledger:** [`code_AI_history.md`](code_AI_history.md).
> - **Build journal:** [`.ai_logs/dast_journal.md`](.ai_logs/dast_journal.md).
> - **No fabricated evidence:** every status code in the evidence files came from a live container. The student's independent review is a separate, human-owned step.

## What this directory contains

PA4 tests the two already-submitted variants without changing their application
logic:

- **Naive:** `assignment-2-v1.0.0` (`1a094d6`), `PA2/functional-codebase/`.
- **Secure:** `assignment-3-v1.0.0` (`fc4bfa0`), `PA3/secure-codebase/`.
- **Issuer:** the professor's mock token issuer, pinned at `8cd58be7` and
  vendored unmodified under `tools/mock-token-issuer/`.

| Deliverable | Path |
|---|---|
| Raw DAST telemetry | [`dast-scan-results/`](dast-scan-results/) |
| Exploit walkthroughs | [`exploit-validation-log.md`](exploit-validation-log.md) |
| Technical report (Markdown) | [`Final-report.md`](Final-report.md) |
| Technical report (PDF) | [`Final-report.pdf`](Final-report.pdf) |
| Live demo driver | [`scripts/demo.py`](scripts/demo.py), [`scripts/demo.sh`](scripts/demo.sh) |
| AI history / journal | [`code_AI_history.md`](code_AI_history.md), [`.ai_logs/`](.ai_logs/) |
| Machine-readable evidence | [`evidence/`](evidence/) |

## Quick start

Prerequisites: Docker Desktop, Python 3.13 (the PA3 virtualenv is reused), and
Google Chrome for the PDF build.

```bash
cd PA4
../PA3/secure-codebase/.venv/bin/python scripts/init_runtime.py
../PA3/secure-codebase/.venv/bin/python scripts/check_targets.py
docker compose --env-file .secrets/runtime.env up --build -d --wait
```

Endpoints (loopback only):

```text
naive   http://127.0.0.1:8012
secure  http://127.0.0.1:8013
issuer  http://127.0.0.1:9000
```

Run the checks:

```bash
../PA3/secure-codebase/.venv/bin/python scripts/attack_harness.py      # 38 token cases
../PA3/secure-codebase/.venv/bin/python scripts/exploit_validation.py  # 30 exploit checks
../PA3/secure-codebase/.venv/bin/python scripts/verify_storage.py      # plaintext vs ciphertext
../PA3/secure-codebase/.venv/bin/python scripts/run_dast.py            # ZAP baseline + API scan
```

Rebuild the PDF:

```bash
bash scripts/build_report.sh
```

Stop the stack:

```bash
bash scripts/stop_stack.sh            # keep volumes
bash scripts/stop_stack.sh --volumes  # reset local test data
```

## Isolation and secret handling

- `PA4/.secrets/` is git-ignored and mode `0700`. It holds a local PostgreSQL
  password, the secure app's 32-byte AES-GCM key, and the generated runtime env
  file.
- The issuer's private signing key lives only in the `issuer-keys` Docker
  volume. The secure API mounts only the public `jwks.json`.
- Naive and secure use separate PostgreSQL instances, volumes, and internal
  networks. ZAP joins only the shared ingress network.
- Published ports bind to `127.0.0.1`, not `0.0.0.0`.
- `scripts/sanitize_evidence.py` removes bearer/JWT values from committed
  reports; `scripts/check_evidence.py` is the pre-release gate for required
  files, placeholders, and accidental secrets.

## Safety

All active testing is local and bounded:

- bodies are capped at `5 MiB + 1 byte` and uploads at `4 MiB + 1 byte`;
- concurrency tests use 12 workers, not a flood;
- no external network target is touched;
- ZAP active scanning runs with a 10-minute budget per target.

## Live demo

```bash
bash scripts/demo.sh
```

The demo prints status codes only and never prints a bearer token. It walks
through: anonymous CRUD on naive, identity and row-level denial on secure, the
token attacks, `If-Match`, the upload limit, docs exposure, and the response
headers. Rehearse it once before presenting; the script is the presentation
backbone, not a substitute for the explanation.
