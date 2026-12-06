# PA4 DAST Journal

> **AI Usage Log (first page)**
>
> - **Conceptual AI contribution:** 95% AI / 5% human. The agent wrote this build journal from the live session; the student's independent review and reflection are recorded in the "Student review" section at the end.
> - **Model:** OpenCode `build`, `opencode/deepseek-v4.1-flash-free` (variant `high`), session `ses_db52e58fdffeZVxN3lMU94pWOJ`.
> - **Native export:** [`native-session.json`](native-session.json).
> - **Rule followed:** every claim below maps to a command or file that exists in this repository. No scanner output, human review, or token result was invented.

## Why this journal exists

PA2 and PA3 lost points because the journal was a scaffold rather than a record:
empty verification sections, leftover scaffolding markers, and no captured AI
mistakes. This journal is therefore written as a chronological record with
commands, observed output, and the defects that were actually found and fixed.
The last section is deliberately reserved for the student's own review; the
agent did not write it.

## Timeline (2026-12-06 → 2026-12-07 IST)

### 1. Scope and target selection

- Read the PA4 section of `CS763_ProjectDescription.pdf`.
- Confirmed the secure target must be the final PA3 release tag, not `pa3` or
  `pa3-measured`.
- `git tag -l` and `git ls-remote --tags` showed `assignment-3-v1.0.0` at
  `fc4bfa0`; the local `pa3` tag pointed at the older `78c42f6`, and
  `pa3-measured` did not exist.
- Confirmed PA2 final is `assignment-2-v1.0.0` at `1a094d6`.
- Decision: leave PA2/PA3 source untouched; PA4 reuses their build contexts.

### 2. Issuer provenance

- Located the professor's tool at
  `https://github.com/schin8/cs763-mock-token-issuer`.
- Cloned and pinned commit `8cd58be72a9c8966105a076140dbab8a39984bd3`.
- Copied the tool unmodified into `PA4/tools/mock-token-issuer/` and wrote
  `PROVENANCE.md`. The tool's own headers disclose its AI-assisted authorship;
  it is not relabelled as student work.
- Private signing keys are generated inside the `issuer-keys` Docker volume.
  Only `jwks.json` is mounted into the secure API.

### 3. Isolated runtime

- Wrote `PA4/docker-compose.yml` with two independent databases, two
  application networks, and a shared ingress network for ZAP.
- Published only loopback ports: naive `127.0.0.1:8012`, secure
  `127.0.0.1:8013`, issuer `127.0.0.1:9000`.
- Generated ignored fixture credentials with `scripts/init_runtime.py`.
- `docker compose up --build -d --wait` reached healthy for all five services.

### 4. Target provenance

`scripts/check_targets.py` ran:

```text
git diff --quiet assignment-2-v1.0.0 -- PA2/functional-codebase  -> 0
git diff --quiet assignment-3-v1.0.0 -- PA3/secure-codebase      -> 0
```

Result written to `evidence/runtime/targets.json`; both trees match their
release tags exactly.

### 5. Token matrix

`scripts/attack_harness.py` starts the issuer and both APIs, creates one project
per target, then replays the issuer's negative set plus two hand-built tokens
against the same project ID.

Hand-built tokens (requirement: algorithm confusion must be manual):

- `alg:none` JWS with an empty signature.
- `HS256` token signed with the RSA public key PEM as the HMAC secret.

First run failed:

```text
jwt.exceptions.DecodeError: Invalid header padding
```

Cause: the harness called `jwt.get_unverified_header()` on the issuer's
`malformed` token. Fix: `safe_header()` returns `null` on parse failure and the
matrix continues. Second run:

```text
{"issuer_kid": "1O8elKiDFzoUWmu7Ivd47CkE6T-yk_F66rL7RsF9qsg",
 "passed": 38, "failed": 0}
```

Observed split: every invalid token returned `401` from secure and `200` from
naive; `valid_other_user` returned `404` from secure (row-level denial) and
`200` from naive.

### 6. Exploit validation

`scripts/exploit_validation.py` executed 30 checks across nine scenarios. All 30
observed statuses matched the documented expectation, including the two checks
that reproduce the NUL-byte defect:

- E1 missing authentication / broken object authorization.
- E2 oversized JSON body (5 MiB + 1 byte).
- E3 oversized file upload (4 MiB + 1 byte).
- E4 lost update (12 concurrent writes) vs `If-Match` optimistic concurrency.
- E5 invalid repository URL metadata (`file:///etc/passwd`).
- E6 arbitrary member role (mass assignment).
- E7 SQL `LIKE` wildcard broadening.
- E8 docs/schema exposure and response headers.
- E9 NUL byte in a text field (500 on both targets; residual robustness issue).

### 7. Storage verification

`scripts/verify_storage.py` wrote the same marker through both APIs and then
read the datastores directly:

- naive: marker visible in `projects`/`artifacts` JSON and in the stored file.
- secure: `artifacts.encrypted_data` begins with the `PA3\x01` AES-GCM envelope
  (`50413301…`), and the marker is absent from both the ciphertext and the blob
  file.

First version of this script was wrong: it searched for the plaintext marker
inside a hex string. Fixed to compare `marker.encode().hex()`. This was a
test bug, not an application finding.

### 8. DAST

ZAP baseline and API scan were run against both targets:

- baseline: passive scan for headers, cookies, information disclosure.
- API scan: OpenAPI-driven active scan with `-O` host override.
- secure scan: the app disables `/docs` and `/openapi.json`, so the schema was
  generated offline and served by a throwaway `spec-server`; a ZAP replacer
  injected a real issuer token (`Authorization: Bearer …`) for `alice`.
- Verified authentication worked by checking the secure app log:
  `GET /api/v1/projects` returned `200` with `"actor": "alice"`.

Raw reports and hashes are in `dast-scan-results/` and
`dast-scan-results/scan-metadata.json`.

Results, deduplicated across baseline and API scan:

- naive: 3 Medium, 7 Low, 4 Info. The Medium findings are the missing CSP,
  missing anti-clickjacking header, and Swagger UI CDN scripts without SRI.
  The API scan also triggered the NUL-byte `500`.
- secure: 0 High, 0 Medium, 1 Low (`Cross-Origin-Resource-Policy` missing),
  2 Info. The `spec-server` rows in the API report belong to the throwaway
  schema host, not the PA3 app, and are excluded from this count.

Full tables and interpretation are in `Final-report.md` §5.

## Verification trail

| Control | Where | How it was checked | Observed result |
|---|---|---|---|
| JWT algorithm pinning | `PA3/secure-codebase/app/auth.py` | `alg:none` and `HS256` confusion tokens sent to secure | both `401` |
| JWKS key selection | `auth.py` (`kid` lookup) | `unknown_kid`, `wrong_key`, `jku` tokens | all `401` |
| Claim validation | `auth.py` (`iss`, `aud`, `exp`, `nbf`) | issuer negative set + `expired_2min` | all `401` |
| Row-level authorization | `app/main.py` (`get_project`, `authorize`) | Bob token on Alice's project | `404`, not `403` (no existence oracle) |
| Optimistic concurrency | `app/main.py` (`If-Match`) | missing header, stale header, 12 concurrent writes | `428`, `412`, one `200` |
| Request-body bound | `app/middleware.py` | 5 MiB + 1 byte JSON | `413` |
| File-size bound | `app/main.py` | 4 MiB + 1 byte upload | `413` |
| Strict schemas | `app/schemas.py` | extra member role, `file://` URL | `422` |
| LIKE escaping | `app/main.py` (`icontains(..., autoescape=True)`) | `keyword=%` | literal match, no broadening |
| Docs exposure | `app/main.py` (`docs_url=None`) | `/docs`, `/openapi.json` | `404` |
| Response headers | `app/middleware.py` | `GET /healthz` | `nosniff`, `no-store`, CSP present |
| Encryption at rest | `app/crypto.py` | direct DB/blob read | `PA3\x01` envelope, marker absent |
| NUL-byte handling | `app/schemas.py`, `app/models.py` | project title/description with `\x00` | `500` on both targets; residual CWE-20/CWE-703 |

## AI mistakes caught

| # | Mistake | Who caught it | Fix |
|---|---|---|---|
| 1 | `get_unverified_header()` aborted the matrix on the malformed token | agent self-review during first run | `safe_header()` |
| 2 | Storage test compared plaintext to hex text (false negative) | agent self-review | compare hex-to-hex |
| 3 | ZAP API scan could not reach the offline schema | agent during smoke test | start `spec-server`, add `-O` |
| 4 | Replacer split `Bearer <token>` at the space | agent during smoke test | quote the replacement |
| 5 | Report hashes computed before redaction | agent during script review | sanitize, then hash |
| 6 | Python driver named `run_dast.sh` | agent during review | rename to `.py` + wrapper |
| 7 | Baseline spider hit `/` and reported a 404 | agent during smoke test | target `/docs` and `/healthz` |
| 8 | Sanitizer rewrote the prose "Bearer tokens" to "Bearer `<REDACTED-JWT>`" | agent after the first scan | regex requires a credential-shaped value; prose restored |
| 9 | DAST runner printed the bearer token in the logged command | agent during review | redact `Bearer …` before printing |

These are the defects the student should independently confirm. The student
should not simply trust this table; each row is reproducible from the commands
in `code_AI_history.md`.

## Open design questions for the student

These are recorded as questions, not answers, because the answers are the
student's contribution:

1. The secure API returns `404` for another user's project instead of `403`.
   Is that the right trade-off between usability and existence hiding for this
   service?
2. ZAP's secure scan authenticates only as `alice`. What classes of bug would a
   second identity (`bob`) have found that a single-identity active scan cannot?
3. The secure scan uses an offline OpenAPI document because the app disables
   `/openapi.json`. Does that weaken the DAST evidence, and how would you
   compensate?
4. The naive target is intentionally unauthenticated, so "anonymous create" is
   expected. Which of the eight findings is the most damaging in a real
   deployment, and why?

## Student review

> **This section is reserved for the student.** The agent will not invent a
> student review. Before the `HUMAN MOD:` commit, replace this paragraph with
> the student's own answers to the four questions above plus at least one
> control they traced by hand and one agent suggestion they changed or rejected.

## Reproduction

See `code_AI_history.md` and `README.md`. The short version:

```bash
cd PA4
docker compose --env-file .secrets/runtime.env up --build -d --wait
../PA3/secure-codebase/.venv/bin/python scripts/attack_harness.py
../PA3/secure-codebase/.venv/bin/python scripts/exploit_validation.py
../PA3/secure-codebase/.venv/bin/python scripts/verify_storage.py
../PA3/secure-codebase/.venv/bin/python scripts/run_dast.py
```
