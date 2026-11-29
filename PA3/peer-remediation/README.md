# AI Usage Log

New PA3 source changes and prose: 100% AI generated / 0% human refactored; human review pending. Codex desktop, 2026-11-29 IST. Upstream PA2 files retain their original Claude/student attribution comments; those historical review/test statements do **not** describe this remediation. Prompts: `../.ai_logs/prompt-history.md`, `../prompt-architecture.md`.

# Paired Domain 2 remediation

Source: [essieanawalt/cs763-resource-hub release pa2](https://github.com/essieanawalt/cs763-resource-hub/releases/tag/pa2). Annotated tag object `62f24bae8462e1ad7e59cf0735396d1ea4263bc9`, peeled commit `5211272c60d66728a851f0402160cfee5c9691ae`. Retrieved read-only; no peer remote was modified. `secure-codebase/src/ResourceHub.Api` is a local copy of that baseline source with the changes in `changes.patch`. The original checkout stayed unchanged outside this submission tree. Re-fetch the pinned commit to reconstruct the full baseline.

## Changes applied under the shared security brief

| Peer PA2 issue | PA3 implementation | Verification |
| --- | --- | --- |
| V1 spoofable `X-User-Id` | ASP.NET JWT bearer verification using configured public JWKS; `Actors.RequireAsync` uses verified GUID `sub`, ignores caller identity headers, and resolves local DB roles | RS256/ES256 valid; missing/forged/expired/wrong-key/wrong-issuer/audience tokens rejected; forged header and signed admin role on an instructor do not grant admin access |
| V2 open ticket list/detail | `TicketPolicy.VisibleTo` filters owner/group/admin/director before list pagination and detail response | Other-course instructor cannot read the ticket or see it in list; cross-group allocation read denied |
| V3 plaintext license keys | Row/asset-bound AES-256-GCM and keyed fingerprint uniqueness index; no raw key column in the new schema | Allocation still returns correct key to authorized caller; stored column is encrypted; tampered tag gives a generic 500 without key disclosure |
| V4 audit history deleted | Soft-delete ticket and append `Deleted` event; global query filter hides deleted tickets | DELETE returns 204, later GET returns 404, database retains ticket and two events |
| V5 device token in logs | Return log records asset/actor/result, excludes token | Source patch removes token placeholder and argument; physical return exercised by the supplemental peer regression |
| V6 network/superuser/default-password exposure | Dedicated private network, no published DB port, random ignored credentials, non-superuser application role | DB role flags checked directly; Compose configuration retained |

Additional controls: 1 MiB request-body limit, global concurrency limiter (16, no queue), strict JSON unknown-field rejection, bounded page number, non-root/read-only container and pinned build/runtime/database images. Existing per-field validation, stock locks, lifecycle transitions and local reference data remain in place.

## Build and run

Initialize fixtures from the parent directory first; then:

```bash
docker compose --env-file ../.secrets/runtime.env up --build -d
```

Wait for `http://127.0.0.1:8004/api/v1/health` to return 200. Run the common tests from `PA3/` using `secure-codebase/.venv/bin/python -m pytest scripts/test_live.py -q`, then `secure-codebase/.venv/bin/python scripts/verify_storage.py`.

Use a **fresh dedicated database**. The peer source's old migrations are retained for baseline provenance, but this experiment initializes its changed schema using `EnsureCreated`. It is not an in-place migration for PA2 data. The new encrypted license columns, HMAC uniqueness and soft-delete flag require that fresh schema. Runtime startup errors are not proof of a valid schema; health and live lifecycle checks must pass.

The upstream xUnit tests assume the insecure header identity and public reads. They are not copied into this revised runnable test suite or represented as passing after the contract change. Current validation is the common Python HTTP suite against the real .NET/PostgreSQL stack plus explicit storage checks. Upstream's 123-test result is historical evidence only. Extending the complete upstream functional suite to signed fixtures is future coverage, not a completed check here.

No cross-student running service is contacted. This local remediation uses its own database and static mock data. No fork, push, PR or message to the peer was performed. License responses are authorized operational disclosures; ciphertext at rest does not remove the need for HTTPS beyond localhost. See `../security-design.md` for remaining limitations.
