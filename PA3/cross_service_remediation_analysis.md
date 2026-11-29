# AI Usage Log

AI conceptual/prose contribution: 100%; human refactoring: 0%; student review and personal learning assessment pending. Codex desktop, 2026-11-29 IST. Exact user inputs and agent-authored implementation brief: `.ai_logs/prompt-history.md`, `prompt-architecture.md`. This is an observed engineering comparison, not a fabricated account of student learning or a controlled model benchmark.

# Cross-service remediation analysis

The same secure-by-design brief was applied to Domain 1's Project Artifact & Repository Indexer and the paired Domain 2 Resource Allocation & Help Desk Hub. The own service was a fresh hardened implementation retaining its standardized routes; the peer service was a local refactor of [release pa2](https://github.com/essieanawalt/cs763-resource-hub/releases/tag/pa2), peeled commit `5211272c60d66728a851f0402160cfee5c9691ae`. The distinction matters: differences in starting structure and change size confound any claim that one prompting outcome was inherently better.

## Shared guardrails and domain adaptations

| Concern | Own familiar Domain 1: Python/FastAPI | Peer Domain 2: C#/ASP.NET Core |
| --- | --- | --- |
| Identity boundary | Add PyJWT verification and a FastAPI principal dependency | Replace header-based actor identity with JwtBearer; preserve local user lookup |
| Object permission | Immutable owner and members; authorize all nested artifact/file/ZIP paths and search | Ticket requester/course/lab scope before pagination/count/detail; preserve role-specific transitions and group allocation policy |
| Privilege handling | Trusted token admin/faculty roles for management; body membership cannot grant global privilege | Local DB role is authoritative after verified GUID subject; even a signed token role does not override it |
| Application encryption | Encrypt metadata and manuscript bytes with object/purpose-bound AAD | Encrypt confidential license keys with row/asset AAD and a separate keyed equality fingerprint |
| State integrity | Expected ETag plus row locks and optimistic revision predicate | Keep existing allocation/stock locking and constraints; soft-delete to retain audit history |
| Resource control | Bound multipart body, file/project/archive sizes, artifact count and concurrency | Preserve field/quantity/page limits; add raw-body and concurrency admission limits |
| Validation evidence | Local and real PostgreSQL regressions plus live API checks | Containerized .NET build, common live API matrix and direct PostgreSQL storage checks |

The reusable prompt successfully made the agent examine both the cryptographic identity boundary and the deeper data-access boundary. Adding JWT middleware alone would have left the peer's open ticket queries and Domain 1's nested resources insufficiently protected. Likewise, a generic instruction to encrypt data would not have identified different targets: manuscripts/metadata in Domain 1 versus license inventory in Domain 2. The prompt's explicit requirement for a classification and misuse tests made those decisions inspectable.

## Observed agent behavior and corrections

The initial Domain 1 implementation passed most checks, but two test-fixture defects needed correction: fixture cleanup retained a test's removed authorization header, and the patched JWT library refused to create an asymmetric-public-key HMAC token. The attack fixture was generated with the standard HMAC primitive instead; application verification was not weakened. Docker setup also required quoting the tmpfs string in YAML and allowing the test directory into its test-stage context.

The peer's existing actor helper made identity replacement relatively localized. Its ticket list/detail and confidential license lifecycle required separate inspection; they could not be fixed by replacing `X-User-Id` alone. Adapting encryption required preserving uniqueness with a keyed fingerprint because randomized ciphertext is unsuitable as a plaintext-equality index. A later review also added explicit future-`iat` rejection because JWT lifetime validation does not establish that every library checks that optional claim identically.

Dependency telemetry produced a substantive correction: the first own-domain lock selected cryptography 47.0.0, and Trivy reported advisories with fixed versions up to 50.0.0. The dependency was upgraded to 50.0.2 and the lock, container and tests refreshed. Unused runtime pip/setuptools/wheel tooling was removed after image findings identified vulnerable bundled package tooling. Initial reports are retained under `evidence/initial-trivy-own-*.json`; final results are separate. No exploitability of those advisory matches was assumed.

## What the measurements support

Executed results and exact counts are in `verification-report.md` and raw evidence. Both services are exercised with valid RSA/EC identities, invalid tokens and cross-user/group requests. Domain 1 checks include expected-revision races, bounded upload rejection, encryption authentication and rollback cleanup. Peer checks include role escalation rejection, requester/group isolation, licensed allocation continuity, encrypted storage and retained events. These are observed control outcomes, not counts of new scanner alerts.

The own-domain test suite is broader than the new peer suite. The peer's full historical xUnit suite was not adapted to the changed identity contract; its historical 123 passing tests must not be counted as current evidence. No complete regression-equivalence claim is made. Residual deployment, key-rotation, audit durability and resource concerns are recorded in `security-design.md`.

## Limits on the research and human-learning comparison

Both tracks ran in one continuing AI session with inherited security findings and the same user direction. The brief was agent-authored and applied as an operational checklist, not installed as a new system prompt or executed by an independent clean-session agent. There is no randomization, independent model comparison, blinded audit, or controlled exposure to the other domain. The peer has an existing role and lifecycle architecture while the own baseline had no principal boundary. Therefore differences in repair effort cannot be attributed solely to prompt quality, language, domain familiarity or a student's learning curve.

No student review duration, independently discovered defect, manual code change, or learning gain was observed during this automated implementation. The student should add actual review evidence before making those claims: which unfamiliar Domain 2 authorization/lifecycle rules they traced, which AI proposal they challenged, how they decided whether it was correct, and the time/interventions spent on each domain. The current evidence establishes that the reusable security brief was concretely applied and locally verified across two different functional environments.
