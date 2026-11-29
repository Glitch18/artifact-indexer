# AI Usage Log

AI contribution to this manual log: 100%; human refactoring: 0%; student review pending. Recorded 2026-11-29 IST. This is a task-scoped manual prompt/output appendix, not an automatic complete transcript or native export. No private system/developer instructions, live tokens or key material are reproduced. Tool: Codex desktop; exact current model selector and hidden configuration were not independently verified. No subagent was launched.

## P1 — user implementation request (verbatim task text)

> Do a detailed and thorough review of the PA3 assignement work in the
> Documents/ms/cs763/artifact-index repo. The assignment description is at
> https://docs.google.com/document/d/1uvvQVFCL3rQ76km1xW0N2Ms49eEQeslVW_DFkmBZa5E/edit?tab=t.0
> under the Assignment 3 section. If you're unable to access the file, you can find a downloaded pdf in the same repo.
> Once you've understood the scope of the assignment, we will plan the rest of the assignment work

Output/evaluation: read the local project PDF, especially pages 4-6, and the PA2 source, threat model, manual evidence and mock-issuer README. Kept tracked PA2 files unchanged and left the unrelated pre-existing untracked `.github/workflows/pa2.yml` alone. Asked for the required peer baseline while continuing own-domain work. The applied agent-authored brief is recorded exactly in `../prompt-architecture.md`; it is not a separate user prompt or injected system prompt.

# P2 — clarification requested by the agent

> PA3 requires applying the secure prompt to a peer’s different service as well. Which peer repository or local checkout should I use, and which baseline commit should I compare? I’ll complete your own service while you provide that.

# P3 — user's peer selection (wording retained; link formatting normalized)

> Here's the repo of the peer that I have been paired with for the security review:
>
> https://github.com/essieanawalt/cs763-resource-hub/releases/tag/pa2

Output/evaluation: retrieved annotated tag `pa2` (object `62f24bae8462e1ad7e59cf0735396d1ea4263bc9`), peeled commit `5211272c60d66728a851f0402160cfee5c9691ae`. Inspected its .NET 10 source and PA2 confirmed findings. Created a separate local copy and remediated identity spoofing, ticket read authorization, license encryption, audit deletion, token logging and database deployment. Did not alter or push to the peer remote. Upstream headers remain historical attribution; new edits are AI authored and student review is pending.

# Implementation and verification record

1. Constructed Domain 1 under the documented guardrails using FastAPI, SQLAlchemy, PyJWT and cryptography. Added explicit ownership/member policy, trusted local asymmetric verification, bounded validation/resources, encrypted metadata/manuscripts, expected revisions, rollback cleanup and security logs.
2. Initial local run: 42 tests passed, one attack-fixture construction failed and one cleanup teardown errored. Corrected test cleanup credentials and constructed the HMAC-confusion attack with the HMAC primitive because the JWT library refused to sign it using an asymmetric public key. The application allowlist remained unchanged.
3. Corrected two Docker setup errors: `.dockerignore` excluded the tests needed by the test stage; an unquoted comma in a YAML tmpfs list created an invalid mount. Both corrected before successful real PostgreSQL and live testing.
4. Applied the same operational security brief to the peer domain, adapting object policy to local course/lab/requester records and preserving its allocation transaction logic. Built with .NET SDK containers; regenerated the NuGet lock, then used locked restore. Added future-issued-at validation after examining the differences between JWT-library defaults.
5. Ran local and PostgreSQL security/functional tests, common HTTP identity tests on both localhost stacks, physical/license/voucher flows, log-redaction checks and direct encrypted-storage/tamper/audit-retention checks. Raw outcomes: `../evidence/`.
6. First Trivy dependency pass identified advisories on cryptography 47.0.0. Upgraded to 50.0.2, refreshed locks/exports, removed unused package managers from the runtime and rebuilt/retested. Retained initial scan JSON and separate final telemetry. Final dependency reports contain no vulnerability records; remaining image OS advisories are documented rather than claimed exploitable or ignored.
7. Investigated image-identity differences: Docker's containerd-backed ID identifies the image index while Trivy reports its configuration digest. Recorded both and verified the tar's configuration hash against Trivy. A peer scan that overlapped its rebuild was repeated after builds were stable.
8. Prepared comparison, security design, JWT clips, source hashes and a dedicated CI workflow. No native AI export, remote CI execution, git commit/release, Blackboard submission or completed personal review is claimed.

# Provenance limitations

This run inherits the earlier PA2/reflection conversation and security findings. It is not a context-isolated experiment or an independent evaluation of prompting methodologies. The fixture signer is agent-authored test infrastructure, not the professor's downloaded tool and not an implemented identity provider. The professor's issuer code/tests were not available locally; only its retained README was inspected. Human learning, review time and authorship cannot be inferred from passing tests. Attach an actual task-scoped native export/share link if available and record subsequent substantive user prompts and human modifications truthfully.

# Follow-up — CI repair, 2026-11-29 IST

User: "I pushed everything upstream but the CI run failed with the following message:" (attached compiler output retained as `../evidence/ci-peer-build-failure.txt`). Clarification: "The task that failed is \"Build paired peer remediation\"".

Investigation: Git commit `78c42f6` omitted the peer's `Data/` directory because PA3's broad `data/` ignore rule matched it under the local Git configuration. Local Docker builds had included those ignored files. Narrowed ignore rules to anchored runtime storage, added a source-omission guard to fingerprinting, and rebuilt from an export selected by `git ls-files --cached --others --exclude-standard`, excluding ignored local files. This follow-up changes packaging/verification, not application behavior. No commit or push was performed by the agent.

The refreshed evidence check also found differing attribution/review comments between the JWT clip and application source. Their parsed Python code is identical. Preserved both user-edited attribution statements and changed the clip check to compare Python syntax trees, retaining independent full-file hashes. The clean Git-visible peer build passed; existing functional/security evidence was checked without claiming that those suites were rerun for this packaging-only change.
