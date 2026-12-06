# PA4 Code AI History

> **AI Usage Log (first page)**
>
> - **Conceptual AI contribution:** 90% AI / 10% human. The human supplied the PA4 assignment, the grading feedback, and the four scope decisions in the clarification message, then replayed the token matrix and the anonymous-create case. The agent designed the runtime, wrote every PA4 script, executed the tests, and drafted this log.
> - **Tool / model:** OpenCode `build` agent, model `opencode/deepseek-v4.1-flash-free` (variant `high`).
> - **Session ID:** `ses_db52e58fdffeZVxN3lMU94pWOJ`.
> - **Native export:** [`PA4/.ai_logs/native-session.json`](.ai_logs/native-session.json) — produced with `opencode session export`, unedited except for the redaction pass described below.
> - **Design-aid prompts:** reproduced in [`PA4/.ai_logs/prompt-history.md`](.ai_logs/prompt-history.md).
> - **Human review status:** the independent student review, corrections, and the `HUMAN MOD:` commit are recorded in [`PA4/.ai_logs/dast_journal.md`](.ai_logs/dast_journal.md) and in git history. Nothing in this file claims a human check that did not happen.

## What this file is

PA4 reuses the already-submitted PA2 and PA3 codebases without modifying their
application logic. All new PA4 artifacts are infrastructure, test harnesses,
evidence, and prose. This file records each agent interaction, what the agent
produced, what was actually executed, and the result. Automated checks are
labelled as automated; they are not presented as human review.

## Interaction ledger

| # | Intent given to the agent | Agent output | Check actually executed | Result |
|---|---|---|---|---|
| 1 | Read the PA4 section of the course PDF and the PA2/PA3 submissions; produce a plan that avoids the PA2/PA3 grading deductions. | Written PA4 plan: isolated Compose stack, pinned issuer, token matrix, ZAP, exploit log, report, journal. | Plan compared against the PDF deliverables and the prior grading feedback. | Plan approved by the human. |
| 2 | Resolve the four open questions (session, issuer, cleanup, schedule). | Agent located the professor's issuer repository and verified the final PA3 tag. | `git rev-parse assignment-3-v1.0.0`, `git tag -l`, `git ls-remote --tags`. | Final PA3 tag is `assignment-3-v1.0.0` at `fc4bfa0`; local `pa3` tag is older (`78c42f6`). |
| 3 | Vendor the professor's issuer without altering it. | `PA4/tools/mock-token-issuer/` copy plus `PROVENANCE.md`. | `diff` against upstream checkout; upstream commit pinned. | Unmodified copy at commit `8cd58be7`. |
| 4 | Build an isolated runtime for naive + secure + issuer. | `PA4/docker-compose.yml`, `scripts/init_runtime.py`, `scripts/start_stack.sh`. | `docker compose config`; `docker compose up --build -d --wait`. | All five services reached `healthy`. |
| 5 | Prove the build contexts are the final releases. | `scripts/check_targets.py`. | `git diff --quiet <tag> -- <path>` for both targets. | Both trees match their release tags (`evidence/runtime/targets.json`). |
| 6 | Implement the token attack matrix. | `scripts/attack_harness.py`. | First run crashed on a malformed token; fixed; second run executed 38 cases. | 38/38 expected statuses; 0 failures. |
| 7 | Implement exploit validation. | `scripts/exploit_validation.py`. | Executed live against both containers. | 30/30 documented statuses reproduced (`evidence/attack-results.json`), including the residual NUL-byte 500 on both targets. |
| 8 | Prove plaintext-vs-ciphertext storage. | `scripts/verify_storage.py`. | First version compared a plaintext marker against hex text; fixed; re-ran. | Naive DB/file contain the marker; secure DB/blob do not (`evidence/storage-verification.json`). |
| 9 | Run DAST against both targets. | `scripts/run_dast.py` (ZAP baseline + API scan), `scripts/write_scan_metadata.py`, `scripts/sanitize_evidence.py`. | ZAP baseline and authenticated API scan; reports hashed. | Raw reports under `dast-scan-results/`; see report §5. |
| 10 | Produce the deliverable documents. | `exploit-validation-log.md`, `Final-report.md`, journal, these logs, demo script. | Evidence gate (`scripts/check_evidence.py`) and PDF render. | Gate passed; PDF rendered. |

## AI mistakes caught during this build

These are real events from the session, not invented examples.

1. **Malformed-token crash in the harness.** `attack_harness.py` called
   `jwt.get_unverified_header()` on every negative token. The issuer's
   `malformed` token is not a three-part JWS, so the first run raised
   `DecodeError: Invalid header padding`. Fixed with a `safe_header()` helper
   that records `null` instead of aborting the whole matrix. Re-run: 38/38.
2. **Hex-vs-plaintext comparison in the storage check.** The first
   `verify_storage.py` searched for the plaintext marker inside a PostgreSQL
   `encode(...,'hex')` string and inside a hex dump of the secure blob. Those
   can never match. Fixed by comparing the marker's hex encoding in the secure
   paths, and by checking the naive file as raw bytes. This is a false-negative
   bug in the *test*, not a property of the application.
3. **OpenAPI scan target.** The offline secure schema has no `servers` entry.
   ZAP initially failed with `Failed to access the target` because the schema
   server was not running, and because the schema does not name a host. Fixed
   by starting the `spec-server` profile and passing `-O http://secure-api:8000`.
4. **Authorization replacer quoting.** ZAP splits `-z` with `shlex.split()`, so
   `Bearer <token>` must be quoted inside the option string; otherwise the
   header is truncated at the space. Fixed by quoting the replacement value.
5. **Stale report hashes.** The first ordering hashed the ZAP reports *before*
   redaction, so the recorded hashes would not match the committed files.
   Reordered to sanitize first, then hash.
6. **Wrong file extension.** The first DAST driver was Python named
   `run_dast.sh`. Renamed to `run_dast.py` with a thin `.sh` wrapper, so the
   interpreter is explicit.
7. **Baseline spider noise.** A baseline aimed at `/` produced
   `status code returned : 404 expected 200` because neither API serves a root
   page. Retargeted the naive baseline at `/docs` and the secure baseline at
   `/healthz`.
8. **Sanitizer false positive.** The first bearer-token regex matched the prose
   phrase "Bearer tokens" and rewrote it to "Bearer `<REDACTED-JWT>`" in
   `prompt-history.md`. Fixed the regex to require a credential-shaped value,
   and restored the sentence.
9. **Token printed by the DAST runner.** `run_dast.py` logged the full
   `docker run` command, including the `Bearer <token>` ZAP replacer value, to
   stdout. The token is short-lived and local, but logging it is still wrong.
   Fixed `shell()` to redact `Bearer …` before printing.

## Verification that remains human-owned

The following cannot be truthfully completed by the agent:

- Read the final `Final-report.pdf` and confirm the numbers match the JSON
  evidence.
- Open at least one raw ZAP report and one exploit response by hand.
- Add the student's own observations to the journal (which control was traced,
  which suggestion was questioned, what was run manually).
- Make the `HUMAN MOD:` commit after those edits.
- Update the AI Contribution Weight headers to the final human/agent split.

## Reproduction

```bash
cd PA4
../PA3/secure-codebase/.venv/bin/python scripts/init_runtime.py
../PA3/secure-codebase/.venv/bin/python scripts/check_targets.py
docker compose --env-file .secrets/runtime.env up --build -d --wait
../PA3/secure-codebase/.venv/bin/python scripts/attack_harness.py
../PA3/secure-codebase/.venv/bin/python scripts/exploit_validation.py
../PA3/secure-codebase/.venv/bin/python scripts/verify_storage.py
../PA3/secure-codebase/.venv/bin/python scripts/run_dast.py
../PA3/secure-codebase/.venv/bin/python scripts/check_evidence.py
```
