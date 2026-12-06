# Provenance — CS763 mock token issuer

> **AI Usage Log:** this provenance note was drafted by the agent (OpenCode
> `build`, `opencode/deepseek-v4.1-flash-free`, session
> `ses_db52e58fdffeZVxN3lMU94pWOJ`). The vendored files themselves are untouched
> upstream source; their own headers govern their authorship.

This directory is a pinned, unmodified copy of the professor-supplied tool:

- Upstream: https://github.com/schin8/cs763-mock-token-issuer
- Commit: `8cd58be72a9c8966105a076140dbab8a39984bd3`
- Retrieved: 2026-12-06 / 2026-12-07 IST
- Files copied: `mock_issuer.py`, `Dockerfile`, `README.md`, `requirements*.txt`, `tests/`

The tool's own source headers disclose its AI-assisted authorship. Do not relabel it as
student-authored work. It is included so the PA4 runtime and live demo are reproducible.

Private signing keys are generated into an ignored Docker volume and are never committed.
The application under test receives only the public `jwks.json`.
