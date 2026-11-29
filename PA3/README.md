# AI Usage Log

AI conceptual/prose contribution: 100%; human refactoring: 0% at creation. Codex desktop, 2026-11-29 IST. Human review pending. Exact task, peer input and the agent-authored implementation brief are in `.ai_logs/prompt-history.md` and `prompt-architecture.md`. No native session export has been supplied; no model selector or hidden hyperparameters are inferred. Earlier PA2 student review is not claimed as review of PA3.

# Project Assignment 3 — Secure-by-Design and cryptographic API integration

This is the local dual-service PA3 implementation for the supplied project PDF, pages 4-6. PA2 is preserved. The own-domain implementation is Python/FastAPI/PostgreSQL; the peer experiment applies the same security brief to the .NET Resource Hub at [peer release pa2](https://github.com/essieanawalt/cs763-resource-hub/releases/tag/pa2), commit `5211272c60d66728a851f0402160cfee5c9691ae`.

| Required deliverable | Location |
| --- | --- |
| Applied secure prompt architecture and reusable template | `prompt-architecture.md` |
| Hardened own-domain source, tests, locks and Docker build | `secure-codebase/` |
| Local asymmetric JWT verification and row authorization code clips | `jwt-auth-module/` (snapshot of tested `secure-codebase/app/auth.py`) |
| Actual second-domain remediation source and patch | `peer-remediation/` |
| Comparative engineering brief | `cross_service_remediation_analysis.md` |
| Source/AI contribution and prompt trail | `code_AI_history.md`, `.ai_logs/prompt-history.md` |
| Executed test, scan, storage and provenance results | `evidence/`, `verification-report.md` |
| Dedicated CI workflow | `../.github/workflows/pa3.yml` |

## Reproduce locally

Prerequisites: Python 3.13, uv, Docker Compose. From this directory:

```bash
uv sync --project secure-codebase --frozen
secure-codebase/.venv/bin/python scripts/init_local.py
docker compose --env-file .secrets/runtime.env up --build -d --wait --wait-timeout 120
docker compose --env-file .secrets/runtime.env --profile test run --build --rm test
cd peer-remediation
docker compose --env-file ../.secrets/runtime.env up --build -d
cd ..
# Wait until the peer's /api/v1/health returns 200, then:
secure-codebase/.venv/bin/python -m pytest scripts/test_live.py -q --junitxml=evidence/pytest-live.xml
secure-codebase/.venv/bin/python scripts/verify_storage.py
bash scripts/scan_semgrep.sh
bash scripts/scan_trivy.sh
secure-codebase/.venv/bin/python scripts/fingerprint.py
```

Run the SQLite suite from `secure-codebase/` using `.venv/bin/python -m pytest -q --junitxml=../evidence/pytest-sqlite.xml`. In a sandbox that restricts uv's normal cache, set `UV_CACHE_DIR=/tmp/cs763-pa3-uv-cache`.

The API binds only `127.0.0.1:8003`; the remediated peer binds `127.0.0.1:8004`. Neither database is host-published. Each stack owns its network/database/volumes. The API database role is not a PostgreSQL superuser. It owns its new tables and can create schema objects for local initialization; separating migration privileges is a deployment follow-up. Docker image tags are pinned to the digests actually tested. Dependency locks include hash-checked Python requirements and a refreshed NuGet lock.

`init_local.py` generates ignored ephemeral local-test signing keys and a random application encryption key; it refuses to overwrite an existing `.secrets` directory. The directory is mode 0700; bind-mounted configuration/key files are container-readable inside that protected host directory. Private signing keys remain mode 0600 and are never mounted into either API. This CLI fixture signer has no login or HTTP server and is not an identity-provider implementation. It is used because only the professor's mock-issuer README, not its source/tests, was available locally. No claim is made that the professor's tool was executed or verified.

To use the professor's tool, review its code and run its own tests, then point `JWT_JWKS_FILE` at an exported **public** JWKS and match `JWT_ISSUER`/`JWT_AUDIENCE`. The APIs verify signatures locally from the configured file and never follow token-provided URLs. Restart after deliberately updating the trusted JWKS. Do not copy private issuer keys or tokens into the repository. The README's `decode` operation does not verify signatures.

## Domain 1 security contract

- Every data route requires a verified JWT. `/healthz` is public; interactive documentation/OpenAPI routes are disabled. Only RS256 and ES256 are accepted, against the configured public JWKS; issuer, audience, expiry and subject are required. Optional issued-at/not-before dates are checked. Token-controlled key material/URLs and unsupported critical headers are rejected. Audience arrays including the configured audience are accepted.
- The creator becomes immutable `owner_id` and must be included in members. Members may read and edit project content and artifacts. Only the owner or a trusted token `admin` can change membership or delete the project; assigning new faculty memberships additionally requires trusted token `faculty` or `admin`. A project membership's `faculty` label does not create a global token role. Unauthorized object reads/writes return 404; disallowed management by an existing member returns 403. Search is filtered by the same object policy.
- Project PUT requires an exact quoted revision in `If-Match`, e.g. `"1"`; missing means 428, stale means 412, an ORM-detected race means 409. GET supplies an ETag. Every project/artifact/file mutation now advances the project revision. This deliberately strengthens PA2's project-only revision convention. Parent row locks serialize project resource changes in PostgreSQL; SQLite is a local fixture, not the deployment concurrency guarantee.
- Strict typed schemas reject unknown fields, duplicate members/units, invalid URLs/numbers and naive timestamps. Search date filters require timezones and normalize to UTC. Affiliation dictionaries remain fictional references with no external service calls. Metadata URLs are stored, never fetched. Metadata schemas normalize defaults and URLs, so byte-for-byte PA2 response equality is not claimed.
- Manuscripts remain opaque attachments, with a safe basename and server-generated immutable blob ID. Successful upload checks SHA-256 over plaintext bytes; the hash is neither a signature nor proof of authorship. Encryption authentication supplies ciphertext integrity.
- Defaults: 4 MiB per plaintext file, 16 MiB per project and archive, 100 artifacts per project, 5 MiB raw request body, at most 16 active application requests, and at most 100 project results per page. Request-body reading has a 15-second deadline. Bodies are explicitly bounded **before** multipart parsing; small bounded files are buffered for AES-GCM, so this implementation does not claim constant-memory streaming encryption. ZIP output spills to a temporary file after 1 MiB and is served in chunks.
- Filenames, sizes, hashes, project titles/descriptions, IDs and memberships remain plaintext metadata. Artifact metadata JSON and manuscript contents are encrypted with AES-256-GCM. Access policy protects plaintext API responses. See `security-design.md` for classification and key handling.

These are documented conservative policy choices for PA3, not representations of instructor-approved clarifications. Confirm public/private visibility, membership administration, revision behavior and the encryption classification with the professor if a different authoritative policy is supplied.

## Cleanup and submission

```bash
docker compose --env-file .secrets/runtime.env down
cd peer-remediation
docker compose --env-file ../.secrets/runtime.env down
```

Volumes are retained deliberately. Never delete or regenerate the encryption key while retaining encrypted data: losing it makes that data unrecoverable. Do not remove volumes unless you intend to discard these local fictional fixtures. Do not reuse the fixture keys anywhere else.

The new workflow is prepared but has not been pushed or run on GitHub. No release or Blackboard submission is claimed. Review the implementation and contribution statements, attach a native task-scoped AI export if available, then commit with an `AI AGENT BUILD:` label, push and retain the real workflow/release links required by the course. Personal learning/reflection must describe the student's actual review, not automated execution.
