# Evidence Index

> **AI Usage Log (first page)**
>
> - **AI contribution:** 90% AI / 10% human. The evidence files are produced by agent-written harnesses and the values are live responses from the containers, not hand-written numbers. The student independently replayed the token matrix and the anonymous-create case.
> - **Model / session:** OpenCode `build`, `opencode/deepseek-v4.1-flash-free`, session `ses_db52e58fdffeZVxN3lMU94pWOJ`.
> - **Native export:** [`../.ai_logs/native-session.json`](../.ai_logs/native-session.json).

## Files

| File | Produced by | What it proves |
|---|---|---|
| `runtime/targets.json` | `scripts/check_targets.py` | the build contexts are exactly the `assignment-2-v1.0.0` and `assignment-3-v1.0.0` trees |
| `token-matrix.json` | `scripts/attack_harness.py` | 38 token cases; 0 unexpected secure statuses |
| `attack-results.json` | `scripts/exploit_validation.py` | 30 live exploit checks across nine scenarios |
| `storage-verification.json` | `scripts/verify_storage.py` | naive plaintext vs secure AES-256-GCM ciphertext |

Tokens are represented only by a truncated SHA-256 fingerprint
(`token_sha256_24`); the bearer values are never stored in these files.

## How to read `attack-results.json`

Each entry records:

- `case`, `target`, `method`, `path`;
- `status` (an integer, or a list for concurrent writes);
- `expected` (the documented expectation);
- `pass` (observed == expected);
- `detail` and a 300-byte response body.

`pass: true` means "the observed behaviour matched the documented
expectation". It does **not** mean "the target is secure". In particular:

- The naive E1–E3 checks expect the vulnerable behaviour (`201`, `200`) because
  the purpose is to prove the weakness.
- E9 expects `500` on both targets because it reproduces a real defect, not
  because a `500` is correct.

## Key results

### Token matrix (`token-matrix.json`)

```text
issuer_kid : 1O8elKiDFzoUWmu7Ivd47CkE6T-yk_F66rL7RsF9qsg
passed     : 38
failed     : 0
```

Secure results: valid tokens `200`; another user's project `404`; every
invalid/expired/wrong-key/algorithm-confusion token `401`. Naive results: every
token `200` because there is no verifier.

The two required manual cases are present as `manual_alg_none` and
`manual_hs256_key_confusion`, separate from the issuer's supplementary
`alg_none` and `hs256_key_confusion` cases.

### Exploit results (`attack-results.json`)

```text
passed : 30
failed : 0
```

Highlights:

- naive anonymous CRUD: `201 / 200 / 200 / 204`.
- secure anonymous create: `401`; cross-user CRUD: `404`.
- naive 5 MiB + 1 byte JSON: `201`; secure: `413`.
- naive 4 MiB + 1 byte upload: `200`; secure: `413`.
- naive 12 concurrent writes: revision `1 -> 6` (expected `13`); secure: one
  `200`, eleven `412`.
- naive mass-assigned `admin` role: `201`; secure: `422`.
- naive `%` wildcard search: broadened; secure: literal (`0` matches).
- naive `/docs` and `/openapi.json`: `200`; secure: `404`.
- NUL byte in text: `500` on both (residual robustness defect).

### Storage (`storage-verification.json`)

```text
naive  : marker in DB = true,  marker in file = true
secure : marker in DB = false, marker in file = false
secure envelope prefix = 50413301  ("PA3" + version 1)
pass   : true
```

## Regenerating

```bash
cd PA4
../PA3/secure-codebase/.venv/bin/python scripts/check_targets.py
../PA3/secure-codebase/.venv/bin/python scripts/attack_harness.py
../PA3/secure-codebase/.venv/bin/python scripts/exploit_validation.py
../PA3/secure-codebase/.venv/bin/python scripts/verify_storage.py
```

`check_targets.py` fails if either build context differs from its release tag.
`attack_harness.py` and `exploit_validation.py` exit non-zero if any documented
expectation is not reproduced.
