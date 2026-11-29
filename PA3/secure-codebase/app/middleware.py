# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
"""Bound request bodies before multipart parsing; do not trust Content-Length."""
import asyncio
import json
import logging
import time
from datetime import datetime, timezone
from fastapi import Request
from starlette.responses import JSONResponse

audit = logging.getLogger("pa3.audit")
audit.setLevel(logging.INFO)
if not audit.handlers:
    audit.addHandler(logging.StreamHandler())


class LimitsMiddleware:
    def __init__(self, app, settings):
        self.app, self.settings = app, settings
        self.active = 0

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        if self.active >= self.settings.max_concurrent_requests:
            return await JSONResponse({"detail": "Server busy"}, 429)(scope, receive, send)
        self.active += 1
        started = time.monotonic()
        status = 500
        async def wrapped_send(message):
            nonlocal status
            if message["type"] == "http.response.start":
                status = message["status"]
                message["headers"].extend([
                    (b"x-content-type-options", b"nosniff"),
                    (b"cache-control", b"no-store"),
                    (b"content-security-policy", b"default-src 'none'; frame-ancestors 'none'"),
                ])
            await send(message)
        try:
            # Fully buffer at most max_body_bytes per active request. This also
            # bounds the multipart parser's input, even for chunked requests.
            chunks, total = [], 0
            try:
                async with asyncio.timeout(15):
                    while True:
                        message = await receive()
                        if message["type"] == "http.disconnect":
                            return
                        data = message.get("body", b"")
                        total += len(data)
                        if total > self.settings.max_body_bytes:
                            return await JSONResponse({"detail": "Request body too large"}, 413)(scope, receive, wrapped_send)
                        chunks.append(data)
                        if not message.get("more_body", False):
                            break
            except TimeoutError:
                return await JSONResponse({"detail": "Request body timeout"}, 408)(scope, receive, wrapped_send)
            body = b"".join(chunks)
            delivered = False
            async def bounded_receive():
                nonlocal delivered
                if not delivered:
                    delivered = True
                    return {"type": "http.request", "body": body, "more_body": False}
                return await receive()
            await self.app(scope, bounded_receive, wrapped_send)
        finally:
            self.active -= 1
            request = Request(scope)
            route = scope.get("route")
            audit.info(json.dumps({
                "time": datetime.now(timezone.utc).isoformat(),
                "actor": scope.get("state", {}).get("actor"),
                "method": request.method,
                "route": getattr(route, "path", "unmatched"),
                "objects": {k: str(v)[:128] for k, v in scope.get("path_params", {}).items()},
                "status": status, "elapsed_ms": round((time.monotonic() - started) * 1000),
            }))
