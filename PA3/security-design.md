# AI Usage Log

AI conceptual/prose contribution: 100%; human refactoring: 0% at creation; human review pending. Codex desktop, 2026-11-29 IST. Exact user prompts and agent-authored constraints: `.ai_logs/prompt-history.md`, `prompt-architecture.md`.

# Security decisions and residual boundaries

## Authentication and authorization

Untrusted HTTP input becomes an identity only after local asymmetric signature and claim verification. Trusted keys come from a configured read-only public JWKS file, never a token header. There is no per-request issuer network dependency, login flow, password store, or token issuance endpoint in either application. Key rollover is explicit: install a JWKS containing old/new public keys, restart, allow old short-lived tokens to expire, then retire the old key. Immediate revocation and dynamic key refresh are not implemented.

The second trust boundary is identity-to-object permission. Domain 1 uses immutable ownership plus project membership, checked before all nested lookups, files, ZIPs and list results. Domain 2 resolves the verified GUID `sub` to its local fictional users and uses the **database** role/course/lab as authoritative. Signed token role names cannot override that local role. Ticket listing/counting/detail are filtered before pagination by administrator/director access, requester identity, or the instructor/advisor's own course/lab. Existing allocation group authorization, requester-only edits and role-specific approval/allocation transitions remain in place.

Authorization predicates are application-enforced, not PostgreSQL RLS. A compromised API process still holds its database permissions. Neither unguessable IDs nor encrypted storage substitute for access checks.

## Data classification and encryption

| Data | Protection | Remaining exposure |
| --- | --- | --- |
| Domain 1 manuscript contents | AES-256-GCM envelope, random 96-bit nonce, project/artifact/file AAD | Plaintext in bounded process buffers and authorized download; size/hash/name remain plaintext |
| Domain 1 artifact metadata | AES-256-GCM JSON envelope, independent nonce, project/artifact/metadata AAD | Authorized API responses; project-level search fields remain plaintext |
| Domain 2 license keys | AES-256-GCM, independent random nonce, license-row/asset/version AAD | Returned only through role/group-authorized allocation routes |
| Domain 2 key uniqueness | Purpose-derived HMAC-SHA256 fingerprint and unique asset/fingerprint index | Equality leakage within the local dataset; encryption uses random nonces |
| Project/ticket identity and affiliations, audit events | Authentication, object policy, isolated database | Not application-encrypted; classification choice requires review |
| Issuer signing keys and encryption key | Ignored local secret directory; public JWKS only in APIs, separate encryption-key mount | Local fixture administrator and API can access their authorized material |

Application encryption protects selected fields/files in copied database/filesystem contents. It does not protect an API compromised with the encryption key or replace HTTPS. Nonces come from the OS CSPRNG; no caller supplies a nonce. Wrong-object substitution or altered ciphertext fails authentication. The own-domain metadata and file envelope have version `PA3\x01`; peer licenses have version `v1:`. Keys are never hardcoded. Local test stacks share fixture key material for reproducibility; real services require independently managed keys.

This version uses one active encryption key and a versioned envelope, without an automated rotation utility or key identifier/keyring. A production rotation requires an offline backup, decrypt/re-encrypt migration under authenticated old/new keys, consistency verification and rollback testing before retiring the old key. Keep backups of ciphertext and its corresponding protected key separately. There is no recovery without the key. Do not rotate by rerunning the fixture initializer.

## Concurrent writes and file consistency

Domain 1 locks a parent project during mutations and checks optimistic versions as a second defense. Project PUT's expected ETag prevents silent stale replacement; artifact/file operations serialize and advance the parent revision but do not yet require their own client ETag. Domain 2 retains the peer's transactional row locking and nonnegative stock/balance constraints rather than replacing its domain allocation algorithm.

Uploads write an encrypted staged file with restrictive permissions, fsync it, and rename it to a new immutable blob ID. The database is committed before deleting the old blob. An ordinary database-commit failure rolls back and removes the newly staged/blob file, keeping the old file reference intact; this path is tested. Deleting metadata commits before deleting ciphertext. Filesystem and database writes are **not one atomic transaction**. A process crash, storage-unlink failure or lost commit acknowledgement can leave an orphan or require reconciliation. This local implementation does not claim crash consistency under all I/O failures.

For reconciliation, stop writers, back up data, enumerate live `Artifact.blob_id` values, compare with UUID-named files in the manuscript directory, quarantine only unreferenced UUID files and stale `.upload-*` files, and verify downloads before deleting quarantined files. Never clean up concurrently with uploads or infer live references from filenames alone. Persisted data upgrades and PA2 plaintext migration are not implemented; both PA3 services use fresh dedicated schemas/volumes. The peer uses `EnsureCreated` for this new experiment rather than applying the archived PA2 migrations to an existing database.

## Resource, logging and deployment limits

Domain 1 has bounded request parsing, file/project/archive quotas, artifact counts, output pages, a body-read deadline and per-process request concurrency. Its search uses batched rows but may scan many unauthorized projects; its authorization filter is not yet an indexed relational membership query. There is no per-account project quota or distributed rate limiter. Domain 2 preserves validated quantities and pagination, adds a 1 MiB Kestrel body limit, strict unmapped-JSON rejection, a maximum page number and global concurrency admission of 16. Its active-allocation listing is still unpaginated. These are residual resource concerns; bounded tests do not establish a host-exhaustion threshold.

Own-domain audit records contain UTC time, verified actor, route template, method, object IDs, status and elapsed time, excluding tokens, query text and contents. They are process logs, not a durable tamper-proof audit service, and do not yet carry every post-write revision. Peer soft deletion preserves existing ticket events and appends a deletion event. The device-return log no longer emits the device token. The peer still stores ticket notes and device tokens in plaintext according to the current classification.

Compose publishes only localhost API ports; databases stay on separate private networks. Containers run non-root, with read-only root filesystems, bounded temporary space/memory, dropped capabilities and no-new-privileges. Application database roles are non-superuser, non-createdb, non-createrole; local initialization still requires schema DDL privileges. Public deployment needs TLS termination, independently managed service keys, separate migration credentials, durable audit retention, abuse controls and deployment-specific validation. Neither local HTTP stack is presented as a production deployment.

## Primary API references

- [PyJWT](https://pyjwt.readthedocs.io/en/stable/api.html): fixed allowed algorithms, trusted verification keys, required claims.
- [cryptography AES-GCM](https://cryptography.io/en/latest/hazmat/primitives/aead/): random nonce and AAD semantics.
- [SQLAlchemy versioning](https://docs.sqlalchemy.org/en/20/orm/versioning.html): version predicates for stale updates.
- [ASP.NET JWT bearer authentication](https://learn.microsoft.com/aspnet/core/security/authentication/configure-jwt-bearer-authentication?view=aspnetcore-10.0): local validation parameters and unmapped claims.
