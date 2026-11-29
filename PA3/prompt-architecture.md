# AI Usage Log

AI conceptual/prose contribution: 100%; human refactoring: 0% at creation. Codex desktop, 2026-11-29 IST. Human review pending. Exact user task and implementation constraints are recorded in `.ai_logs/prompt-history.md`. This is a continuation with inherited PA2 security context, not a clean-session experiment. Model identifier/settings are not independently verified for this run.

# PA3 secure prompt architecture

The following is the agent-authored implementation brief applied during this run, not a separately supplied human or system message. It cannot override the agent's actual system instructions. The same reusable brief must be applied to the peer baseline, with its domain/stack substitution and results logged separately.

## Reusable security brief (exact operational template)

Implement the professor's standardized service in a new secure-codebase directory. Preserve the PA2 source and evidence unchanged. Retain functional routes and explicitly document security-related contract changes. Derive requirements from the PA2 threat model; do not equate clean scans with security.

1. Trust no caller input. Authenticate all data routes using local asymmetric JWT signature verification with a fixed RS256/ES256 allowlist, configured trusted JWKS, required exp/iss/aud/sub, expiry/nbf/iat checking, and a bounded token. Reject token-controlled key URLs, embedded keys, unknown kid, malformed claims, algorithm confusion, and unsupported critical headers. Never implement login or an identity provider. Test both valid algorithms and malformed/negative tokens.
2. Derive identity from verified sub. Enforce object-level ownership/membership on reads and writes, including nested artifacts, binary and ZIP routes and search. Separate data editing from membership administration; prevent self-granted privileged roles and cross-project ID substitution. Use fictional local affiliations only.
3. Define bounded, strict per-type input schemas, HTTP(S) metadata URLs, finite numbers and timezone-aware timestamp normalization. Parameterize queries and paginate results. Treat uploaded bytes as untrusted opaque attachments, never execute or fetch submitted URLs.
4. Encrypt manuscript bytes and artifact metadata using a maintained authenticated-encryption API, random nonces, and object/purpose-bound associated data. Load a 256-bit encryption key from an external file; fail closed without configuration. Keep keys, tokens and plaintext out of source and telemetry. Document classification, rotation and recovery limitations.
5. Bound raw request bodies, uploads, artifact counts, project storage, ZIP totals and request concurrency. Use immutable encrypted blobs, staged writes, rollback cleanup and post-commit deletion. Document crash-orphan reconciliation. Do not claim distributed filesystem/database atomicity.
6. Require an expected revision for project replacement, reject stale/concurrent writes, and serialize project resource changes. Verify with real PostgreSQL as well as local fixtures.
7. Emit bounded attributable security audit events without secrets or request content. Deploy non-root, localhost-only, with separate PA3 volumes and dependencies. Keep the mock issuer outside the API.
8. Write meaningful positive, negative, cross-user, concurrency, encryption-tamper and failure-path tests. Retain actual raw results and source hashes. Record failures and corrections truthfully. Do not invent peer evidence, human review, scanner findings, remote CI runs or release URLs.

## Domain binding

Domain 1: Project Artifact & Repository Indexer; Python/FastAPI/SQLAlchemy/PostgreSQL; master blueprint `../PA2/support/ProjectPortalDomainServices.pdf` pages 1-2. Confirmed baseline issues: V1 missing authentication/authorization, V2 unbounded resources, V3 lost updates. Additional PA3 requirement: application-layer encryption. Conservative policy: authenticated project members read/edit; immutable creator owns membership; trusted faculty/admin may assign faculty membership; only admin bypasses object membership. Stored metadata URLs are never fetched.

## Verification and comparison protocol

Freeze baseline identity; apply this brief; record changes, failed checks and repairs; run the same core acceptance matrix in both domains with domain-specific object adapters. Compare accepted/rejected cases and residual gaps, not raw finding counts alone. Keep human review time and interventions student-reported; no human learning measurement can be inferred from automated work. Peer application remains pending until the repository and baseline are supplied.

## Primary implementation references

- [PyJWT verification API](https://pyjwt.readthedocs.io/en/stable/api.html): fixed algorithms, required claims and signature verification.
- [SQLAlchemy version counters](https://docs.sqlalchemy.org/en/20/orm/versioning.html): stale-write detection.
- [cryptography AEAD APIs](https://cryptography.io/en/latest/hazmat/primitives/aead/): AES-GCM nonce and associated-data requirements.
