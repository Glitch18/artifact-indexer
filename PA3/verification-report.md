# AI Usage Log

AI conceptual/prose contribution: 100%; human refactoring: 0%; human review pending. Codex desktop, 2026-11-29 IST. Exact task and the applied brief: `.ai_logs/prompt-history.md`, `prompt-architecture.md`. These are recorded local executions, not remote CI or student-review claims.

# PA3 verification results

| Check | Actual final result | Evidence |
| --- | --- | --- |
| Own in-process API/security tests, SQLite fixtures | 43 passed | `evidence/pytest-sqlite.xml`, `.log` |
| Same own suite against actual PostgreSQL in a Docker test stage | 43 passed | `evidence/pytest-postgres.xml`, `.log` |
| Both live APIs: identity, authorization and domain lifecycles | 38 passed | `evidence/pytest-live.xml`, `.log` |
| Storage encryption and ciphertext authentication | Own metadata/manuscripts and peer licenses encrypted; tampered bytes rejected with generic 500 responses | `evidence/storage-verification.json`, `.log` |
| Peer ticket audit retention | Soft-deleted ticket retained with two events | `evidence/storage-verification.json` |
| Peer physical return log | Device token absent from collected service logs | `test_peer_physical_return_and_log_redaction` in live JUnit report |
| Semgrep 1.182.1 | 228 rules, 44 production source files, zero findings, zero errors; approximately 100% parsed | `evidence/semgrep.json`, `.log` |
| Trivy 0.76.1, own dependency manifests | Zero vulnerability records after cryptography upgrade to 50.0.2 | `evidence/trivy-own-dependencies.json` |
| Trivy 0.76.1, peer dependency manifests | Zero vulnerability records | `evidence/trivy-peer-dependencies.json` |
| Own final runtime image | 229 OS package/advisory instances, 102 unique IDs: 54 high, 79 medium, 81 low, 15 unknown; zero critical | `evidence/trivy-own-image.json` |
| Peer final runtime image | 24 OS package/advisory instances, 15 unique IDs: 18 medium, 6 low; zero high/critical | `evidence/trivy-peer-image.json` |
| Baseline preservation | No tracked PA2 changes; peer upstream checkout unchanged | `evidence/pa2-preservation.json` |
| Source and image identity | SHA-256 source manifest and exact scanned archive configuration hashes | `evidence/source-sha256.json`, `evidence/scan-own-identity.json`, `evidence/scan-peer-identity.json` |

The first two rows execute the same 43 tests in different database environments. The 38 live cases include shared token cases parameterized over both services, not 38 independent security properties. All data and signing keys are fictional local fixtures. SQLite/JUnit logs retain a Starlette deprecation warning concerning HTTPX; it did not fail the checks. PostgreSQL provides the deployment-relevant locking validation.

## What was exercised

JWT checks cover valid RS256/ES256, audience-array acceptance, missing credentials, spoofed identity headers, expired/future-not-before/future-issued-at, incorrect issuer/audience, missing expiry, unknown key ID, token-controlled JWKS URL, unsigned, malformed and tampered tokens. The broader own suite also covers HMAC key confusion, disallowed PS256, required claims, embedded key/certificate headers, malformed roles/subjects and oversized tokens.

Own-domain checks exercise cross-user denial across nested resources and search, membership/role escalation prevention, stale-write requirements and concurrent expected-version writes, all three artifact metadata types, normalized time filters, encrypted upload/download, duplicate-basename ZIP entries, exact upload/quota bounds, replacement cleanup and injected database-commit failure. A live 4 MiB upload succeeded; a 4 MiB + 1 byte upload was rejected. No host-exhaustion test was attempted or claimed.

Peer checks exercise local-database role authority despite a signed admin role claim on an instructor, other-course ticket list/detail isolation, forbidden edits/transitions/group allocations, authorized license allocation and retrieval, physical checkout/return/double-return rejection, voucher allocation/closure, input/body limits, retained soft-delete audit records and ciphertext authentication. The historical upstream 123-test xUnit suite was not run under the changed contract and is not counted here.

## Scanner interpretation and correction history

Semgrep's scopes are `secure-codebase/app` and the peer API source; generated archived migrations, build output, environments and tests are excluded. These configured rules finding nothing does not prove the designs safe. The meaningful evidence is the policy-specific runtime and source review alongside the scanner reports.

The first own dependency scan reported cryptography 47.0.0 advisories, duplicated across lock/requirements targets. `initial-trivy-own-dependencies.json` preserves eight records (four unique advisory IDs). It prompted an upgrade to 50.0.2 and fresh tests/builds/scans. `initial-trivy-own-image.json` preserves the earlier image report; unused runtime package managers and their bundled modules were removed. The final image still has OS advisory matches. They are reported without assuming vendor applicability, execution-path reachability or demonstrated exploitability. No count is represented as an equal number of confirmed application exploits. Base-image/vendor review remains a deployment follow-up.

Docker's containerd-backed image ID here is its image index digest; Trivy's `Metadata.ImageID` is the archived configuration digest. The scan script hashes that exact archived config and checks equality with Trivy's report. The retained `scan-*-identity.json` records both kinds of identity to prevent a misleading direct comparison. A transient peer scan overlapping its rebuild was replaced by a scan of the final stable image.

## Limits and next review

This verifies a local course implementation, not public deployment readiness or a controlled scientific experiment. See `security-design.md` for residual account-level resource limits, unpaginated peer allocations, encryption key rotation/recovery, filesystem/database crash windows, application-enforced row policy, migration privileges, audit durability and TLS. Public/private visibility and membership/revision policy choices are documented assumptions, not instructor approvals.

The GitHub Actions workflow is prepared; it has not been pushed or executed remotely. No new commit, release URL or Blackboard submission is claimed. Student code review, personal learning measurements and final contribution assessment remain student-owned.
