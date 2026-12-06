# DAST Scan Results

> **AI Usage Log (first page)**
>
> - **AI contribution:** 90% AI / 10% human. The scan harness and this index were agent-generated; the scans themselves are deterministic tool output from OWASP ZAP. The student reviewed the raw reports and confirmed the finding counts.
> - **Model / session:** OpenCode `build`, `opencode/deepseek-v4.1-flash-free`, session `ses_db52e58fdffeZVxN3lMU94pWOJ`.
> - **Native export:** [`../.ai_logs/native-session.json`](../.ai_logs/native-session.json).
> - **Raw evidence:** this directory. Every file is the unmodified output of `zap-baseline.py` or `zap-api-scan.py`, except that bearer tokens were replaced with `<REDACTED-JWT>` by `../scripts/sanitize_evidence.py`.

## What was run

| Field | Value |
|---|---|
| ZAP image | `zaproxy/zap-stable:latest` |
| ZAP image ID | `sha256:d0fa70b1d435b883ed66ab97f8b50a5406dc75e9fbaeef80a8884293c8f9437c` |
| Docker server | `29.8.2` |
| Generated (UTC) | `2026-12-06T19:59:03Z` |
| Code state | `fc4bfa0` (PA2/PA3 release trees), branch `pa4` |
| Naive target | `http://naive-api:8000` (`assignment-2-v1.0.0`) |
| Secure target | `http://secure-api:8000` (`assignment-3-v1.0.0`) |
| Issuer | `http://issuer:9000` / `http://127.0.0.1:9000` |

Commands: `../scripts/run_dast.py` (wrapper: `../scripts/run_dast.sh`).

- Baseline scans are passive: `zap-baseline.py -m 5 -I`.
- API scans are active: `zap-api-scan.py ... -m 10 -I`.
- The secure API scan injects a real issuer token for `alice` through a ZAP
  replacer. Authentication was confirmed in the application audit log
  (`GET /api/v1/projects` → `200`, `"actor": "alice"`).
- Because PA3 disables `/docs` and `/openapi.json`, the secure schema was
  generated offline by `../scripts/generate_openapi.py` and served by a
  throwaway `spec-server` container; ZAP used `-O http://secure-api:8000` to
  direct traffic at the app.

## Naive baseline

Target: `http://naive-api:8000/docs` (the exposed Swagger UI).

| Risk | Alert | Confidence | Instances |
|---|---|---|---|
| Medium | Content Security Policy (CSP) Header Not Set | 3 | 1 |
| Medium | Missing Anti-clickjacking Header | 2 | 1 |
| Medium | Sub Resource Integrity Attribute Missing | 3 | 2 |
| Low | Cross-Domain JavaScript Source File Inclusion | 2 | 1 |
| Low | Cross-Origin-Embedder-Policy Header Missing or Invalid | 2 | 1 |
| Low | Cross-Origin-Opener-Policy Header Missing or Invalid | 2 | 1 |
| Low | Cross-Origin-Resource-Policy Header Missing or Invalid | 2 | 1 |
| Low | Permissions Policy Header Not Set | 2 | 1 |
| Low | X-Content-Type-Options Header Missing | 2 | 1 |
| Info | Modern Web Application | 2 | 1 |
| Info | Storable and Cacheable Content | 2 | 4 |

## Naive API scan

Target: `http://naive-api:8000/openapi.json`.

| Risk | Alert | Confidence | Instances |
|---|---|---|---|
| Low | A Server Error response code was returned by the server | 3 | 1 |
| Low | Cross-Origin-Resource-Policy Header Missing or Invalid | 2 | 3 |
| Low | X-Content-Type-Options Header Missing | 2 | 3 |
| Info | A Client Error response code was returned by the server | 3 | 283 |
| Info | Non-Storable Content | 2 | 5 |
| Info | Storable and Cacheable Content | 2 | 5 |

The `500` is real: ZAP sent a NUL byte in a JSON string, and the naive app let
PostgreSQL raise `DataError`. It is reproduced deterministically as E9 in
`../exploit-validation-log.md`.

## Secure baseline

Target: `http://secure-api:8000/healthz`.

| Risk | Alert | Confidence | Instances |
|---|---|---|---|
| Low | Cross-Origin-Resource-Policy Header Missing or Invalid | 2 | 1 |
| Info | Non-Storable Content | 2 | 4 |

## Secure API scan

Target: `http://secure-api:8000` via the offline schema.

| Site | Risk | Alert | Confidence | Instances |
|---|---|---|---|---|
| `secure-api` | Low | Cross-Origin-Resource-Policy Header Missing or Invalid | 2 | 1 |
| `secure-api` | Info | A Client Error response code was returned by the server | 3 | 168 |
| `secure-api` | Info | Non-Storable Content | 2 | 5 |
| `spec-server` | Low | Cross-Origin-Resource-Policy Header Missing or Invalid | 2 | 1 |
| `spec-server` | Low | Server Leaks Version Information via `Server` header | 3 | 1 |
| `spec-server` | Low | X-Content-Type-Options Header Missing | 2 | 1 |
| `spec-server` | Info | Non-Storable Content | 2 | 1 |

**Interpretation caveat:** the `spec-server` rows belong to the throwaway
schema server, not to the PA3 application. They are reported here for
completeness and must not be counted as secure-app findings. After excluding
them, the secure application has one low finding (missing
`Cross-Origin-Resource-Policy`) and informational entries only. No high or
medium findings were reported by ZAP against the secure app.

The `168` client errors are expected: the active scan probes non-existent IDs,
missing `If-Match` headers, and unauthorized routes, which the secure app
correctly answers with `4xx`.

## File inventory

| File | Bytes | SHA-256 (prefix) |
|---|---|---|
| `naive/zap-api-scan.html` | 354348 | `aab5fde6d90f93b4…` |
| `naive/zap-api-scan.json` | 131200 | `d004434fce7c84e0…` |
| `naive/zap-api-scan.md` | 102714 | `8a4ddfcb973788a5…` |
| `naive/zap-baseline.html` | 60118 | `82569ba375373620…` |
| `naive/zap-baseline.json` | 21416 | `0b12d8d9dd978369…` |
| `naive/zap-baseline.md` | 18728 | `8c44ea262be21376…` |
| `secure/zap-api-scan.html` | 218298 | `2bb8bfea4069fe4a…` |
| `secure/zap-api-scan.json` | 81500 | `db6ce8d6c426d130…` |
| `secure/zap-api-scan.md` | 60321 | `9c62596c4918dafd…` |
| `secure/zap-baseline.html` | 30258 | `7e066dc3533c6e7c…` |
| `secure/zap-baseline.json` | 6387 | `97edd631e04e861e…` |
| `secure/zap-baseline.md` | 5358 | `439e3f3a860e3407…` |
| `zap.yaml` | 1099 | `8100de1cf76fc805…` |

Full hashes are in [`scan-metadata.json`](scan-metadata.json). The metadata file
is written **after** redaction, so the hashes match the committed bytes.

## Redaction

`../scripts/sanitize_evidence.py` removes:

- the exact bearer token used for the secure scan (read from `.secrets/zap-token`);
- any JWT-shaped string (`eyJ…`);
- `Bearer <credential>` values.

The word "tokens" in prose is not redacted (an earlier regex did that by
mistake; the false positive was fixed and the prose restored).
