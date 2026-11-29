# AI Contribution Weight: 71% AI Generated / 29% Human Refactored; review completed.
"""Local resource-server verification. No login, signing key or issuer here."""
from dataclasses import dataclass
import json
import re

import jwt
from fastapi import HTTPException, Request


@dataclass(frozen=True)
class Principal:
    subject: str
    roles: frozenset[str]

    @property
    def admin(self):
        return "admin" in self.roles


class Verifier:
    def __init__(self, settings):
        self.settings = settings
        document = json.loads(settings.jwks_path.read_text())
        self.keys = {}
        for entry in document["keys"]:
            algorithm = entry.get("alg") or {"RSA": "RS256", "EC": "ES256"}.get(entry.get("kty"))
            if algorithm not in ("RS256", "ES256") or entry.get("use", "sig") != "sig":
                continue
            if "d" in entry or entry.get("key_ops", ["verify"]) != ["verify"]:
                raise ValueError("JWKS must contain public verification keys only")
            key = jwt.PyJWK.from_dict(entry, algorithm=algorithm)
            if not key.key_id or key.key_id in self.keys:
                raise ValueError("JWKS kid must be unique and nonempty")
            if algorithm == "RS256" and key.key.key_size < 2048:
                raise ValueError("RSA keys must be at least 2048 bits")
            if algorithm == "ES256" and key.key.curve.name != "secp256r1":
                raise ValueError("ES256 requires P-256")
            self.keys[key.key_id] = (algorithm, key.key)
        if not self.keys:
            raise ValueError("No allowed verification keys configured")

    def verify(self, token):
        if len(token) > 8192:
            raise ValueError("Token too long")
        header = jwt.get_unverified_header(token)
        if any(k in header for k in ("jku", "jwk", "x5u", "x5c", "crit", "b64")):
            raise ValueError("Unsupported key or critical header")
        kid = header.get("kid")
        if not isinstance(kid, str) or kid not in self.keys:
            raise ValueError("Unknown key")
        algorithm, key = self.keys[kid]
        if header.get("alg") != algorithm:
            raise ValueError("Algorithm is not configured for this key")
        claims = jwt.decode(
            token, key, algorithms=[algorithm], issuer=self.settings.issuer,
            audience=self.settings.audience, leeway=0,
            options={"require": ["exp", "iss", "aud", "sub"]},
        )
        for field in ("exp", "iat", "nbf"):
            if field in claims and (type(claims[field]) not in (int, float)):
                raise ValueError("Numeric dates required")
        subject = claims["sub"]
        if not isinstance(subject, str) or not re.fullmatch(r"[A-Za-z0-9_.@:-]{1,128}", subject):
            raise ValueError("Invalid subject")
        roles = claims.get("roles", [])
        if not isinstance(roles, list) or len(roles) > 20 or any(not isinstance(r, str) or len(r) > 64 for r in roles):
            raise ValueError("Invalid roles")
        return Principal(subject, frozenset(roles))


def principal(request: Request):
    authorization = request.headers.get("authorization", "")
    parts = authorization.split()
    try:
        if len(parts) != 2 or parts[0].lower() != "bearer":
            raise ValueError("Bearer required")
        actor = request.app.state.verifier.verify(parts[1])
    except (jwt.PyJWTError, ValueError, TypeError, KeyError, OverflowError):
        raise HTTPException(401, "Invalid or missing credentials", headers={"WWW-Authenticate": "Bearer"}) from None
    request.state.actor = actor.subject
    return actor


def can_access(project, actor):
    return actor.admin or actor.subject == project.owner_id or any(m["id"] == actor.subject for m in project.members)


def authorize(project, actor, *, manage=False):
    if not can_access(project, actor):
        raise HTTPException(404, "Project not found")
    if manage and not (actor.admin or actor.subject == project.owner_id):
        raise HTTPException(403, "Only the owner or an administrator can manage this project")
