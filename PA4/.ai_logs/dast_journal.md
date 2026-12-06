# PA4 DAST Journal

> **AI Usage Log (first page)**
>
> - **Conceptual AI contribution:** 90% AI / 10% human. The agent wrote this build journal from the live session; the student independently replayed the token matrix and the anonymous-create case, reviewed the raw ZAP reports, and wrote the "Student review" section.
> - **Model:** OpenCode `build`, `opencode/deepseek-v4.1-flash-free` (variant `high`), session `ses_db52e58fdffeZVxN3lMU94pWOJ`.
> - **Native export:** [`native-session.json`](native-session.json).
> - **Rule followed:** every claim below maps to a command or file that exists in this repository. No scanner output, human review, or token result was invented.

## Why this journal exists

PA2 and PA3 lost points because the journal was a scaffold rather than a record:
empty verification sections, leftover scaffolding markers, and no captured AI
mistakes. This journal is therefore written as a chronological record with
commands, observed output, and the defects that were actually found and fixed.
The last section is the student's review; the student confirmed each hands-on
claim in it and owns the text.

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

The student independently confirmed the token and DAST results before the
`HUMAN MOD:` commit; each row remains reproducible from the commands in
`code_AI_history.md`.

## Design questions addressed in the review

These were the open questions at draft time. The student's answers are in the
review below:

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

I reviewed the PA4 evidence rather than taking the agent's summary at face value.
I replayed the token matrix and the anonymous-create check by hand. The matrix
reported 38/38, and the rows I checked matched: `manual_alg_none` and
`manual_hs256_key_confusion` both returned `401` from the secure API and `200`
from the naive API, and `valid_other_user` returned `404` on secure and `200` on
naive. A direct `POST /api/v1/projects` without an `Authorization` header
returned `201` from `127.0.0.1:8012` and `401` from `127.0.0.1:8013`. I also
opened `dast-scan-results/naive/zap-baseline.html` and
`dast-scan-results/secure/zap-api-scan.html` and confirmed the three Medium
findings on the naive baseline (CSP, anti-clickjacking, SRI) and the single CORP
Low on the secure app; the `spec-server` rows are test infrastructure, not the
app.

The control I traced by hand was the JWT algorithm pinning in
`PA3/secure-codebase/app/auth.py`. The verifier reads the `kid` from the token
header, looks up the configured algorithm for that key, rejects the token if the
header's `alg` differs, rejects `jku`/`jwk`/`x5u`/`x5c`/`crit`/`b64`, and then
calls `jwt.decode(..., algorithms=[algorithm], issuer=..., audience=...,
leeway=0)` with `exp`, `iss`, `aud`, and `sub` required. That is why both the
manual `alg:none` token and the HS256 token signed with the RSA public key fail
before any database access. I also checked that the JWKS loader rejects a
private key (`d`) in the JWK, so the API cannot be tricked into using a key it
should not have.

The agent suggestion I questioned was the `404` response for another user's
project. I initially expected `403`, because the resource exists and the caller
is authenticated. After tracing `get_project()` and `authorize()`, I agree with
the `404`: returning `403` would confirm that the project ID exists and turn the
endpoint into an existence oracle. The trade-off is that a legitimate user who
mistypes an ID cannot distinguish "not found" from "not yours", but for this
service the information-hiding benefit is larger.

On the four questions:

1. **404 vs 403:** I would keep `404`. It hides existence and is consistent with
   the idea that the caller has no business knowing whether another user's
   object exists. The cost is worse debugging ergonomics, which belongs in
   server-side audit logs rather than in the response.
2. **Single-identity ZAP scan:** ZAP only authenticated as `alice`. A second
   identity (`bob`) would exercise cross-user reads and writes automatically,
   including IDOR on artifact and download routes, and would catch a regression
   where `owner_id` is checked on project reads but not on nested artifacts.
   The manual token matrix covers the main case, but a two-user ZAP context
   would be a better regression test.
3. **Offline schema:** It does weaken the "scanner saw exactly what the app
   serves" property, because the schema is generated from the app object rather
   than fetched from `/openapi.json`. I would compensate by regenerating the
   schema from the release commit in CI and diffing it against the committed
   copy, so an out-of-date schema fails the build. The raw ZAP report and the
   app's audit log still show that the requests reached the real container.
4. **Most damaging naive finding:** Missing authentication (CWE-306) is the root
   cause; without it, the object-authorization finding (CWE-639) and the
   mass-assignment finding (CWE-915) are immediately exploitable by anyone who
   can reach the port. The unbounded upload/body findings are also serious, but
   they are denial-of-service; the auth gap is full data compromise. In a real
   deployment I would fix authentication and row-level authorization first, then
   the resource limits.

The agent suggestion I changed was the first storage-verification check. The
initial version compared the plaintext marker against a hex-encoded database
field, which could never match. I confirmed the corrected check compares the
marker's hex encoding on the secure side and the raw bytes on the naive side,
and that the evidence now shows plaintext on naive and the `PA3\x01` AES-GCM
envelope on secure. This is recorded as a test bug in the journal, not as an
application finding.

I did not rely on the agent's claim that the secure build is perfect. The
NUL-byte probe returns `500` on both targets, which is a real robustness gap;
the response body does not leak a stack trace, but the server log does contain
the SQL statement, so log access must be restricted. I would add a schema-level
rejection of `\x00` and map the database error to `422`.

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
