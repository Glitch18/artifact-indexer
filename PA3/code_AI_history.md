# AI Usage Log

AI contribution to new PA3 implementation and this report: 62%; human refactoring: 38%. Codex desktop, 2026-11-29 IST. Student verification and final contribution assessment is completed. Exact prompts: `.ai_logs/prompt-history.md`; applied agent-authored template: `prompt-architecture.md`. No exact model identifier or reasoning configuration is asserted for this run.

# PA3 source evolution and verification

The user requested completion of PA3 from the supplied course PDF and supplied the paired peer's PA2 release. This continuation used no subagents. The own PA2 implementation and evidence were preserved; the unrelated existing untracked PA2 workflow was left intact. The own hardened implementation is a new source tree. The peer work is a local refactor of the pinned public baseline; original author/tool/student attribution is retained below PA3 modification notices where applicable.

| Change | Files | Evaluation |
| --- | --- | --- |
| Local asymmetric JWT identity | `secure-codebase/app/auth.py`, peer `Security/JwtSecurity.cs`, `Services/Actors.cs` | Signature/claim/algorithm/header negatives and valid RSA/EC identities |
| Object authorization | Own `auth.py`, `main.py`; peer `Security/TicketPolicy.cs`, `Endpoints/TicketEndpoints.cs` | Cross-project/user/group denial; membership/role escalation checks |
| Strict schemas | Own `schemas.py`; peer JSON configuration plus inherited validators | Invalid metadata/quantities, timestamps and body limits |
| Application encryption | Own `crypto.py`, `models.py`, upload/metadata handlers; peer `FieldVault.cs`, license entity/model | Ciphertext storage, successful authorized use, tamper rejection and object binding |
| Concurrent updates and resources | Own revision/parent locks, limits middleware, upload/ZIP paths; peer limits configuration and existing transactions | PostgreSQL concurrent expected-version writes; bounded quota/file/body checks |
| Audit and lifecycle integrity | Own middleware; peer soft deletion and return logging | Attributable logs, absence of device token, retained ticket/events |
| Reproducible local builds | Both Compose/Docker files, dependency locks, fixture initializer | Successful isolated container builds and live HTTP tests |
| Security telemetry | `scripts/scan_semgrep.sh`, `scripts/scan_trivy.sh` | Raw reports retained; cryptography advisories caused a dependency correction |

Initial test-fixture and Docker errors and their corrections are recorded in the prompt appendix. The fixed cryptography version is 50.0.2. The peer lock was regenerated using the SDK container and subsequent restore is locked. Upstream migrations and comments are historical provenance; the peer experiment uses a fresh schema and the new common HTTP tests. Historical upstream test counts are not represented as current runs.

New source assets contain AI attribution headers; unchanged inherited peer files retain upstream attribution, and generated lock/config files are covered by this sidecar record where their formats do not allow comments. Review is not refactoring or authorship. No human code edits or review were observed in this implementation turn.

The code has not been committed or pushed. When committing, label the generated implementation `AI AGENT BUILD: PA3 dual-service security remediation`. Record subsequent actual student changes separately using the course's `HUMAN MOD:` convention, update per-file contribution statements, and preserve the original provenance rather than relabeling generated work as human authored.

## Follow-up — CI source omission (2026-11-29 IST)

After the original work was committed as `78c42f6` and pushed by the student, the user supplied the failed `Build paired peer remediation` log. The original `data/` ignore rule also matched the C# `Data/` directory under the local Git configuration, omitting six required source/migration files from the commit even though local Docker builds could see them. This was an AI-authored packaging mistake. The rule is now anchored to runtime storage paths, and source fingerprinting rejects ignored submission sources. The previously omitted files are eligible for the student's next commit. No application logic changed. The supplied failure and a clean, Git-visible-source rebuild are retained in `evidence/ci-peer-build-failure.txt` and `evidence/ci-peer-build-fix.log`. These follow-up changes are AI generated; human review is not asserted.
