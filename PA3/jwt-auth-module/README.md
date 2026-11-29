# AI Usage Log

AI conceptual/prose contribution: 89%; human refactoring: 11%; review completed. Codex desktop, 2026-11-29 IST. Prompts: `../.ai_logs/prompt-history.md` and `../prompt-architecture.md`.

# JWT verification and row authorization clips

`verification.py` contains the same Python code as `../secure-codebase/app/auth.py`, not a separate authentication implementation. Tests exercise the application module; `scripts/fingerprint.py` compares parsed Python syntax so attribution/review comments may differ without hiding a code change. Both files are independently hashed.

The `Verifier` constructor imports public RSA/EC keys from the configured JWKS and binds allowed algorithm to key ID. `verify` rejects untrusted key headers, verifies the asymmetric signature using PyJWT, requires issuer/audience/expiry/subject and creates a `Principal` only after verification. FastAPI's `principal` dependency returns 401 for missing/invalid credentials. Tokens are not decoded without verification for authorization decisions.

`can_access` and `authorize` enforce owner/member/admin object policy and restrict membership administration. `get_project` in `../secure-codebase/app/main.py` calls them before nested artifact lookup. `get_artifact` additionally checks project/artifact/type nesting. Search, downloads and ZIPs apply the same policy.

The peer equivalents are `../peer-remediation/secure-codebase/src/ResourceHub.Api/Security/JwtSecurity.cs`, `Security/TicketPolicy.cs` and `Services/Actors.cs`. ASP.NET verifies the token; `Actors.RequireAsync` uses only verified `sub`, then reads local user role/affiliation. `TicketPolicy.VisibleTo` is applied in list/detail queries before returning data.

The APIs contain only public verification keys and an independently supplied application-encryption key. Test signing lives outside both applications. The professor's mock issuer supplies local identities/negative tokens as a testing aid; implementing an identity provider is outside the task.
