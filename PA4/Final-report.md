# CS763 PA4 — Advanced DAST Penetration Testing, Validation, and Synthesis

**Student:** Atharva  
**Course:** CS763 — Secure Software Engineering  
**Repository:** `artifact-indexer`  
**Branch / release:** `pa4` / `assignment-4-v1.0.0`  
**Date:** 2026-12-07

> ## AI Usage Log
>
> | Field | Value |
> |---|---|
> | Conceptual AI contribution | **90% AI / 10% human**. The human supplied the assignment, the PA2/PA3 grading feedback, and four scope decisions, then independently replayed the token matrix and the anonymous-create case and reviewed the raw ZAP reports. The agent designed the runtime, wrote every PA4 script, executed every test, and drafted this report. |
> | Tool / model | OpenCode `build` agent, `opencode/deepseek-v4.1-flash-free`, variant `high` |
> | Session | `ses_db52e58fdffeZVxN3lMU94pWOJ` |
> | Native export | `PA4/.ai_logs/native-session.json` (produced by `opencode session export`; no content edits) |
> | Design-aid prompts | `PA4/.ai_logs/prompt-history.md` |
> | AI interaction ledger | `PA4/code_AI_history.md` |
> | Build journal | `PA4/.ai_logs/dast_journal.md` |
> | Integrity statement | No scanner output, token result, screenshot, human review, or commit authorship was fabricated. Every number below is reproduced from a command that was run against the live containers. The student independently replayed the token matrix and the anonymous-create case and reviewed the raw ZAP reports before the `HUMAN MOD:` commit; the review is recorded in `PA4/.ai_logs/dast_journal.md`. |
>
> The human's exact prompts are reproduced in the prompt-history appendix. The
> agent declined the one request in the first prompt to "be ready to fabricate
> all required AI logs"; the native export already contains that sentence, and
> this report does not hide it.

<div class="pagebreak"></div>

## 1. Executive summary

PA4 asks whether the secure PA3 rewrite actually resists the attacks that the
naive PA2 baseline invites. I deployed both final releases side by side behind
an isolated Docker Compose project, connected them to the professor's mock token
issuer, ran OWASP ZAP against both, and then attacked both with a purpose-built
token/exploit harness.

The result is consistent and reproducible:

| Test family | Naive (`assignment-2-v1.0.0`) | Secure (`assignment-3-v1.0.0`) |
|---|---|---|
| Authentication boundary | none | JWT required on every `/api/v1` route |
| Token matrix (38 cases) | every token accepted (`200`) | valid `200`; all invalid `401`; other user `404` |
| Cross-user object access | allowed | blocked (`404`) |
| 5 MiB + 1 byte JSON body | accepted (`201`) | rejected (`413`) |
| 4 MiB + 1 byte upload | accepted (`200`) | rejected (`413`) |
| 12 concurrent writes | revision `1 → 6` (7 lost) | one `200`, eleven `412` |
| Mass-assigned `admin` role | accepted (`201`) | rejected (`422`) |
| `%` wildcard search | broadened | treated literally |
| `/docs`, `/openapi.json` | exposed (`200`) | disabled (`404`) |
| Metadata/file at rest | plaintext | AES-256-GCM envelope (`PA3\x01`) |
| ZAP High/Medium findings on the app | 3 Medium + 7 Low | 0 High/Medium; 1 Low |

The secure build is not perfect. A NUL byte in a project title reaches
PostgreSQL and produces an unhandled `500` on **both** targets. That is a real
robustness gap (CWE-20 / CWE-703), reported honestly rather than hidden. It does
not bypass authentication, authorization, or encryption, and the response body
does not leak a stack trace.

The remaining ZAP finding against the secure app is a missing
`Cross-Origin-Resource-Policy` header (Low). The three Medium findings against
naive are all consequences of the exposed Swagger UI (`/docs`): no CSP, no
anti-clickjacking header, and CDN scripts without subresource integrity.

## 2. Scope and provenance

### 2.1 Targets

| Role | Release tag | Commit | Build context | Local URL |
|---|---|---|---|---|
| Naive | `assignment-2-v1.0.0` | `1a094d6` | `PA2/functional-codebase` | `http://127.0.0.1:8012` |
| Secure | `assignment-3-v1.0.0` | `fc4bfa0` | `PA3/secure-codebase` | `http://127.0.0.1:8013` |
| Token issuer | professor's repo at `8cd58be7` | `8cd58be7` | `PA4/tools/mock-token-issuer` | `http://127.0.0.1:9000` |

`PA4/scripts/check_targets.py` ran `git diff --quiet <tag> -- <path>` for both
trees and wrote the result to `evidence/runtime/targets.json`. Both returned
exit code `0`, so the containers were built from the exact released trees, not
from a working copy. This matters because the local `pa3` tag is older
(`78c42f6`) and would have tested the wrong build.

### 2.2 Issuer provenance

The issuer is a pinned, unmodified copy of
`https://github.com/schin8/cs763-mock-token-issuer` at commit
`8cd58be72a9c8966105a076140dbab8a39984bd3`. Its own headers disclose
AI-assisted authorship; it is not relabelled as student work. The private
signing key is generated inside the `issuer-keys` Docker volume. The secure API
mounts only the public `jwks.json`, so a compromise of the API container does
not yield a signing key.

### 2.3 Isolation

The Compose project (`cs763-pa4`) has:

- two PostgreSQL instances (`naive-db`, `secure-db`) with separate volumes;
- two internal application networks, so the databases are not reachable from
  the ingress network;
- one ingress network shared by the APIs, the issuer, and ZAP;
- loopback-only published ports (`127.0.0.1:8012`, `8013`, `9000`);
- a read-only secure container with `cap_drop: [ALL]`,
  `no-new-privileges`, memory/CPU/PID limits, and a `tmpfs` `/tmp`.

## 3. Architecture under test

### 3.1 Naive baseline

The PA2 service is a FastAPI/SQLAlchemy application with:

- no authentication or authorization dependency on any route;
- Pydantic models with permissive `list[dict]` members and units;
- direct storage of project metadata as PostgreSQL `JSON`/`Text`;
- client-supplied file names used as metadata, with server-generated UUID file
  names on disk;
- default FastAPI docs enabled at `/docs` and `/openapi.json`;
- an unbounded request body and upload path;
- unconditional `revision` increment on update.

### 3.2 Secure build

The PA3 service keeps the same API shape but adds:

- **Local JWT resource server** (`app/auth.py`): loads only public JWKS keys,
  requires a known `kid`, pins the algorithm per key (`RS256`/`ES256`), rejects
  `jku`/`jwk`/`x5u`/`x5c`/`crit`/`b64`, requires `exp`/`iss`/`aud`/`sub`, uses
  `leeway=0`, and validates the subject and roles.
- **Row-level authorization** (`app/main.py`): `owner_id`, membership, and role
  checks; unauthorized object access returns `404`, not `403`.
- **Optimistic concurrency**: `ETag` on reads; `If-Match` required on writes;
  stale writes return `412`.
- **Bounded input** (`app/middleware.py`, `app/config.py`): 5 MiB body limit
  counted from received bytes, 15 s body timeout, 16 concurrent requests,
  4 MiB file limit, 16 MiB project/archive limit, 100 artifacts per project.
- **Strict schemas** (`app/schemas.py`): `extra="forbid"`, closed `Literal`
  roles, `HttpUrl` for repository URLs, length bounds.
- **LIKE escaping**: `icontains(..., autoescape=True)`.
- **No docs at runtime**: `docs_url=None`, `redoc_url=None`,
  `openapi_url=None`.
- **Security headers**: `nosniff`, `no-store`, restrictive CSP.
- **AES-256-GCM at rest** (`app/crypto.py`): versioned `PA3\x01` envelope with a
  fresh 12-byte nonce and associated-data context per field.

## 4. Methodology

### 4.1 DAST

Two ZAP modes were used against each target:

1. **Baseline (passive)** — headers, cookies, information disclosure, mixed
   content, and JavaScript supply-chain issues.
2. **API scan (active)** — OpenAPI-driven requests, including injection and
   path probes, with a 10-minute budget.

For the secure target, `/openapi.json` is intentionally absent. I generated the
schema offline from the application object (`scripts/generate_openapi.py`),
served it from a throwaway `spec-server` container, and directed ZAP at the
real app with `-O http://secure-api:8000`. A ZAP replacer injected a real
issuer token for `alice`:

```text
-config replacer.full_list(0).matchtype=REQ_HEADER
-config replacer.full_list(0).matchstr=Authorization
-config "replacer.full_list(0).replacement=Bearer <token>"
```

I confirmed the injection worked by checking the secure audit log:
`GET /api/v1/projects` returned `200` with `"actor": "alice"` (78 such
authenticated `200` responses during the scan).

### 4.2 Manual token attacks

`scripts/attack_harness.py` creates one project in each target and replays every
token against that same project ID. It uses the issuer for the negative set and
builds two tokens by hand, as the PA4 clarification requires:

- **`alg:none`** — a JWS with `"alg":"none"` and an empty signature.
- **HS256 key confusion** — HMAC-SHA256 over the signing input using the
  issuer's **public RSA key PEM** as the HMAC secret.

### 4.3 Live exploit validation

`scripts/exploit_validation.py` executes nine scenarios (30 checks) against both
containers. Every check records the method, path, observed status, expected
status, a short body, and a pass/fail flag. "Pass" means the observed status
matched the documented expectation, which for vulnerable paths is the vulnerable
status.

### 4.4 Storage validation

`scripts/verify_storage.py` writes the same marker through both APIs, then reads
the databases and blob files directly with `psql` and in-container Python. It
checks for the marker as plaintext in naive and as hex-encoded bytes in secure,
and verifies the `PA3\x01` envelope prefix.

### 4.5 Safety

All tests are local and bounded: 5 MiB + 1 byte bodies, 4 MiB + 1 byte uploads,
12 concurrent workers, and a 10-minute ZAP budget. No external host is targeted.

## 5. DAST results

Raw reports are in `PA4/dast-scan-results/`; exact hashes are in
`scan-metadata.json`. ZAP image:
`zaproxy/zap-stable:latest`, ID
`sha256:d0fa70b1…f9437c`, Docker `29.8.2`.

### 5.1 Naive

Baseline (`/docs`):

| Risk | Alert | Instances |
|---|---|---|
| Medium | Content Security Policy (CSP) Header Not Set | 1 |
| Medium | Missing Anti-clickjacking Header | 1 |
| Medium | Sub Resource Integrity Attribute Missing | 2 |
| Low | Cross-Domain JavaScript Source File Inclusion | 1 |
| Low | Cross-Origin-Embedder-Policy Header Missing/Invalid | 1 |
| Low | Cross-Origin-Opener-Policy Header Missing/Invalid | 1 |
| Low | Cross-Origin-Resource-Policy Header Missing/Invalid | 1 |
| Low | Permissions Policy Header Not Set | 1 |
| Low | X-Content-Type-Options Header Missing | 1 |

API scan (`/openapi.json`):

| Risk | Alert | Instances |
|---|---|---|
| Low | A Server Error response code was returned by the server | 1 |
| Low | Cross-Origin-Resource-Policy Header Missing/Invalid | 3 |
| Low | X-Content-Type-Options Header Missing | 3 |
| Info | A Client Error response code was returned by the server | 283 |
| Info | Non-Storable / Storable Content | 10 |

The `500` is a genuine finding, not scanner noise: ZAP sent a NUL byte inside a
JSON string and the app let PostgreSQL raise `DataError`. It is reproduced as
E9.

### 5.2 Secure

Baseline (`/healthz`):

| Risk | Alert | Instances |
|---|---|---|
| Low | Cross-Origin-Resource-Policy Header Missing/Invalid | 1 |
| Info | Non-Storable Content | 4 |

API scan (authenticated):

| Site | Risk | Alert | Instances |
|---|---|---|---|
| `secure-api` | Low | Cross-Origin-Resource-Policy Header Missing/Invalid | 1 |
| `secure-api` | Info | Client Error response code | 168 |
| `secure-api` | Info | Non-Storable Content | 5 |
| `spec-server` | Low | CORP missing / Server version leak / `nosniff` missing | 3 |
| `spec-server` | Info | Non-Storable Content | 1 |

The `spec-server` rows belong to the throwaway schema host, not the PA3
application. Excluding them, the secure app has **no High or Medium ZAP
findings** and one Low (CORP). The 168 client errors are expected: the active
scan probes missing IDs, missing `If-Match`, and unauthorized routes, and the
app correctly returns `4xx`.

### 5.3 Comparison

| Metric | Naive | Secure |
|---|---|---|
| High | 0 | 0 |
| Medium | 3 | 0 |
| Low | 7 | 1 |
| Info | 4 | 2 |
| Server errors triggered | 1 (NUL → 500) | 1 (NUL → 500) |

Counts are distinct alert names across both baseline and API scans, so a header
reported by both scans is counted once. The `spec-server` rows are excluded from
the secure column.

DAST alone would have under-reported the most important difference. ZAP cannot
see "anonymous create" as a vulnerability because it does not know the intended
authorization model, and it cannot forge a valid JWT by itself. The manual
harness is what proves the authentication and row-level controls. This is the
central methodological lesson of PA4: **DAST finds surface defects; adversarial
identity testing finds authorization defects.**

## 6. Manual exploitation results

### 6.1 Token matrix

38 cases, 0 unexpected results.

| Case family | Secure | Naive |
|---|---|---|
| Valid token, valid audience | `200` | `200` |
| Valid token, other user's object | `404` | `200` |
| Expired / not-yet-valid / missing `exp` | `401` | `200` |
| Wrong issuer / wrong audience | `401` | `200` |
| Bad signature / tampered payload | `401` | `200` |
| Unknown `kid` / `jku` injection | `401` | `200` |
| `alg:none` (issuer + manual) | `401` | `200` |
| HS256 confusion (issuer + manual) | `401` | `200` |
| Malformed token | `401` | `200` |

The secure target's `401` is produced by `auth.py` before any database access.
The naive target never inspects the header, so every token is equivalent to no
token.

### 6.2 Exploit scenarios

| ID | Scenario | Naive | Secure | CWE |
|---|---|---|---|---|
| E1 | Anonymous CRUD | `201/200/200/204` | `401` | CWE-306 |
| E1 | Cross-user object access | allowed | `404` | CWE-639 / CWE-862 |
| E2 | 5 MiB + 1 byte JSON | `201` | `413` | CWE-770 / CWE-400 |
| E3 | 4 MiB + 1 byte upload | `200` | `413` | CWE-770 / CWE-434 |
| E4 | 12 concurrent writes | 7 lost updates | one `200`, eleven `412` | CWE-362 |
| E5 | `file:///etc/passwd` metadata | `201` | `422` | CWE-20 (latent CWE-918) |
| E6 | Member role `admin` | `201` | `422` | CWE-915 / CWE-269 |
| E7 | `keyword=%` | broadened | literal | CWE-20 |
| E8 | `/docs`, `/openapi.json` | `200` | `404` | CWE-200 |
| E8 | Security headers | absent | present | CWE-693 |
| E9 | NUL byte in text | `500` | `500` | CWE-20 / CWE-703 |

The full request/response walkthroughs, including the manual JWT construction,
are in `PA4/exploit-validation-log.md`.

## 7. Storage: plaintext vs AES-256-GCM

The same marker (`PA4-PLAINTEXT-MARKER-7f3c`) was written through both APIs.

Naive:

```text
artifacts.data = {"title": "PA4-PLAINTEXT-MARKER-7f3c"}
file bytes     = b'PA4-PLAINTEXT-MARKER-7f3c'
```

Secure:

```text
artifacts.encrypted_data (hex) = 50413301d4918f4a…
                                  ^^^^^^^^ "PA3" + version 1
marker in DB   = false
marker in blob = false
```

This is not only "encryption on": the envelope is versioned, uses a fresh nonce
per write, and binds associated data per field (`metadata` vs `file`), so a
ciphertext cannot be transplanted between contexts. The blob name is a
server-generated UUID, which also removes the client filename from the storage
path.

## 8. Findings and CWE mapping

### 8.1 Naive findings

| # | Finding | CWE | Evidence |
|---|---|---|---|
| 1 | No authentication on any route | CWE-306 | E1 |
| 2 | No object-level authorization | CWE-639, CWE-862 | E1 |
| 3 | Unbounded request body | CWE-770, CWE-400 | E2 |
| 4 | Unbounded file upload | CWE-770, CWE-434 | E3 |
| 5 | Lost update / TOCTOU | CWE-362 | E4 |
| 6 | Unvalidated URL scheme (latent SSRF/LFI) | CWE-20, CWE-918 | E5 |
| 7 | Mass assignment of privileged role | CWE-915, CWE-269 | E6 |
| 8 | LIKE wildcard broadening | CWE-20 | E7 |
| 9 | Docs/schema exposure | CWE-200 | E8 |
| 10 | Missing security headers | CWE-693, CWE-1021, CWE-353, CWE-829 | ZAP baseline |
| 11 | Plaintext metadata and files | CWE-312 | storage check |
| 12 | Unhandled NUL-byte DB error | CWE-20, CWE-703 | E9, ZAP |

### 8.2 Secure residual findings

| # | Finding | Severity | CWE | Status |
|---|---|---|---|---|
| 1 | `Cross-Origin-Resource-Policy` header absent | Low | CWE-693 | open; easy header addition |
| 2 | NUL byte in title/description → `500` | Low/Medium robustness | CWE-20, CWE-703 | open; reject C0 controls at schema boundary |
| 3 | ZAP `spec-server` header findings | Informational | CWE-693 | test infrastructure, not the app |

No authentication bypass, authorization bypass, algorithm-confusion acceptance,
plaintext-at-rest, unbounded-body, or lost-update finding survived against the
secure build.

## 9. Defenses that mattered

1. **Algorithm pinning per `kid`.** The verifier does not trust the token's
   `alg` header; it looks up the algorithm configured for the key. This defeats
   both `alg:none` and HS256 public-key confusion in one check.
2. **Public-only JWKS.** Rejecting `d` in the JWK and refusing remote-key
   headers removes the key-injection surface.
3. **Strict claim validation.** `iss`, `aud`, `exp`, `nbf`, and `sub` are
   required, with `leeway=0`.
4. **Row-level authorization with `404`.** The API does not confirm the
   existence of another user's object.
5. **Conditional writes.** `If-Match` turns a race into a deterministic
   conflict.
6. **Byte-counted body limits.** The middleware counts received bytes, so a
   lying `Content-Length` or a chunked body cannot bypass the cap.
7. **Schema closure.** `extra="forbid"` and closed literals stop mass
   assignment.
8. **LIKE escaping.** `autoescape=True` turns `%` and `_` into literals.
9. **Docs disabled.** Removing `/docs` and `/openapi.json` removes a large
   reconnaissance surface (and the CDN supply-chain findings that come with
   Swagger UI).
10. **AES-GCM with context binding.** Metadata and files cannot be swapped, and
    the version byte allows envelope evolution.

## 10. Negative results and limitations

### 10.1 Attacks that did not succeed

- **SQL injection** in `keyword`: no injection. SQLAlchemy parameter binding
  plus `autoescape=True`.
- **Reflected XSS**: not demonstrable. The API returns JSON; there is no HTML
  sink and the SPA is out of scope.
- **Path traversal** in upload names: no traversal. Storage names are
  server-generated UUIDs; the client filename is metadata only.
- **ZIP slip** in archive download: no traversal. Archive members are built
  from UUID blob paths.
- **Stale write**: rejected by `If-Match`.
- **Algorithm confusion**: rejected by per-`kid` pinning.

These are evidence of defense, not evidence that the tests were weak: each was
exercised against the live container.

### 10.2 Limitations

1. **Single-identity active scan.** ZAP authenticated only as `alice`. A second
   identity (`bob`) is covered by the manual token/authorization harness, but a
   multi-identity ZAP context would exercise more combinations automatically.
2. **Offline schema for secure.** Because `/openapi.json` is disabled, ZAP used
   a generated schema. The schema reflects the app object, but it is not served
   by the app; an out-of-date schema could miss a route.
3. **No browser execution.** ZAP did not run a real browser, so DOM XSS and
   client-side flows were not exercised. The API-only scope makes this less
   relevant.
4. **Time-boxed active scan.** Ten minutes per target is enough to reproduce
   the known classes but not an exhaustive fuzz.
5. **NUL byte is a robustness finding, not a auth bypass.** It produces a
   `500`; it does not expose data in the response body. The server logs do
   contain the SQL statement, so log access must be restricted.
6. **Local-only runtime.** Results describe the Compose stack on this host, not
   a production deployment with TLS, a real IdP, or a WAF.

## 11. Recommendations

For the naive baseline (if it were ever deployed):

1. Add authentication and object-level authorization before any other fix.
2. Bound request bodies and uploads at the edge and in the app.
3. Use conditional writes or row locks.
4. Close the Pydantic models and validate URL schemes.
5. Escape `LIKE` metacharacters.
6. Disable docs or protect them.
7. Encrypt metadata and files at rest.

For the secure build:

1. Add `Cross-Origin-Resource-Policy: same-origin`.
2. Reject `\x00` and other C0 controls in `Name`/description fields (or map the
   database `DataError` to `422`).
3. Consider a multi-identity ZAP context for regression testing.
4. Keep the private issuer key outside every application container (already
   true).

## 12. Reproduction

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
bash scripts/build_report.sh
```

Expected: `38/38` token cases, `30/30` exploit checks, storage `pass: true`,
ZAP reports present, evidence gate passed.

## 13. Live demonstration plan (10 minutes)

| Minute | Segment | Command / point |
|---|---|---|
| 0–1 | Framing | Two releases, same API, different threat model. Show `check_targets.py` output. |
| 1–3 | Naive is open | Demo script: anonymous create/read/update/delete. |
| 3–5 | Secure identity boundary | No token `401`; Alice `201`; Bob `404`; expired `401`. |
| 5–7 | Crypto attacks | `alg:none` and HS256 confusion both `401`; explain per-`kid` pinning. |
| 7–8 | Integrity and limits | Missing `If-Match` `428`; stale `412`; 4 MiB + 1 byte `413`. |
| 8–9 | Storage | Show naive plaintext vs secure `PA3\x01` ciphertext. |
| 9–10 | Honesty | Show the NUL-byte `500` residual finding and the CORP header gap. |

## Appendix A — Token matrix (selected)

| Case | Secure | Naive |
|---|---|---|
| `valid` | `200` | `200` |
| `valid_other_user` | `404` | `200` |
| `expired` | `401` | `200` |
| `expired_2min` | `401` | `200` |
| `not_yet_valid` | `401` | `200` |
| `missing_exp` | `401` | `200` |
| `wrong_issuer` | `401` | `200` |
| `wrong_audience` | `401` | `200` |
| `bad_signature` | `401` | `200` |
| `tampered_payload` | `401` | `200` |
| `unknown_kid` | `401` | `200` |
| `jku_injection` | `401` | `200` |
| `alg_none` (issuer) | `401` | `200` |
| `hs256_key_confusion` (issuer) | `401` | `200` |
| **`manual_alg_none`** | `401` | `200` |
| **`manual_hs256_key_confusion`** | `401` | `200` |

## Appendix B — Evidence map

| Claim | File |
|---|---|
| Exact release trees | `PA4/evidence/runtime/targets.json` |
| Token statuses | `PA4/evidence/token-matrix.json` |
| Exploit statuses and bodies | `PA4/evidence/attack-results.json` |
| Plaintext vs ciphertext | `PA4/evidence/storage-verification.json` |
| ZAP raw telemetry | `PA4/dast-scan-results/naive/`, `secure/` |
| ZAP image/time/hashes | `PA4/dast-scan-results/scan-metadata.json` |
| Native AI transcript | `PA4/.ai_logs/native-session.json` |
| Human-readable prompts | `PA4/.ai_logs/prompt-history.md` |
| Build journal and mistakes | `PA4/.ai_logs/dast_journal.md` |
| Step-by-step PoCs | `PA4/exploit-validation-log.md` |

## Appendix C — AI usage and human verification

The AI Usage Log is on page 1. The interaction ledger is
`PA4/code_AI_history.md`; it records nine real agent mistakes that were caught
and fixed during this build (malformed-token crash, hex/plaintext comparison
bug, offline-schema target, replacer quoting, stale report hashes, wrong file
extension, baseline target, sanitizer false positive, and token logging). The
journal records the verification trail and reserves its final section for the
student's own review.

The student completed the human review before the `HUMAN MOD:` commit:

1. Replayed the token matrix (38/38) and confirmed the `manual_alg_none`,
   `manual_hs256_key_confusion`, and `valid_other_user` rows.
2. Replayed the anonymous-create check by hand: `201` on naive, `401` on
   secure.
3. Opened the raw ZAP HTML reports and confirmed the naive Medium findings and
   the single secure CORP Low.
4. Traced the `alg` pinning in `PA3/secure-codebase/app/auth.py` and wrote the
   answers and reflection in `PA4/.ai_logs/dast_journal.md` §Student review.

The remaining human step is the live demonstration.
