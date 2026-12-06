# AI Contribution Weight: 100% AI Generated / 0% Human Refactored at creation.
# Human verification: run the scans and inspect the raw ZAP reports.
"""Run OWASP ZAP baseline and API active scans against both PA4 targets."""
from __future__ import annotations

import json
import os
import re
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZAP_IMAGE = os.getenv("ZAP_IMAGE", "zaproxy/zap-stable:latest")
NETWORK = "cs763-pa4-ingress"
OUT = ROOT / "dast-scan-results"
ENV_FILE = ".secrets/runtime.env"


def shell(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    printable = re.sub(
        r"Bearer [A-Za-z0-9._~+/=-]+", "Bearer <REDACTED>", " ".join(args)
    )
    print("+", printable, flush=True)
    return subprocess.run(args, cwd=ROOT, text=True, check=check)


def wait(url: str) -> None:
    for _ in range(120):
        try:
            if urllib.request.urlopen(url, timeout=2).status == 200:
                return
        except Exception:
            time.sleep(1)
    raise SystemExit(f"Timed out waiting for {url}")


def zap(*args: str) -> None:
    shell(
        "docker", "run", "--rm", "--network", NETWORK,
        "-v", f"{OUT}:/zap/wrk:rw",
        ZAP_IMAGE,
        *args,
    )


def main() -> None:
    for target in ("naive", "secure"):
        path = OUT / target
        path.mkdir(parents=True, exist_ok=True)
        path.chmod(0o777)

    wait("http://127.0.0.1:8012/healthz")
    wait("http://127.0.0.1:8013/healthz")
    wait("http://127.0.0.1:9000/health")

    shell("../PA3/secure-codebase/.venv/bin/python", "scripts/generate_openapi.py")
    shell("docker", "compose", "--env-file", ENV_FILE, "--profile", "scan", "up", "-d", "spec-server")

    token = subprocess.check_output(
        ["curl", "-s", "-X", "POST", "-d", "sub=alice&roles=user", "http://127.0.0.1:9000/token"],
        text=True,
    )
    token_value = json.loads(token)["access_token"]
    (ROOT / ".secrets" / "zap-token").write_text(token_value)
    (ROOT / ".secrets" / "zap-token").chmod(0o600)

    # Passive baseline on both live services.
    zap("zap-baseline.py", "-t", "http://naive-api:8000/docs", "-r", "naive/zap-baseline.html",
        "-J", "naive/zap-baseline.json", "-w", "naive/zap-baseline.md", "-m", "5", "-I")
    zap("zap-baseline.py", "-t", "http://secure-api:8000/healthz", "-r", "secure/zap-baseline.html",
        "-J", "secure/zap-baseline.json", "-w", "secure/zap-baseline.md", "-m", "5", "-I")

    # Naive: import the live OpenAPI document.
    zap("zap-api-scan.py", "-t", "http://naive-api:8000/openapi.json", "-f", "openapi",
        "-O", "http://naive-api:8000",
        "-r", "naive/zap-api-scan.html", "-J", "naive/zap-api-scan.json",
        "-w", "naive/zap-api-scan.md", "-m", "10", "-I")

    # Secure: docs are disabled, so serve the generated schema and attach a valid token.
    # shlex.split() inside ZAP sees the quoted replacement as a single argument.
    zap_options = (
        "-config replacer.full_list(0).description=pa4-auth "
        "-config replacer.full_list(0).enabled=true "
        "-config replacer.full_list(0).matchtype=REQ_HEADER "
        "-config replacer.full_list(0).matchstr=Authorization "
        f'-config "replacer.full_list(0).replacement=Bearer {token_value}"'
    )
    zap("zap-api-scan.py", "-t", "http://spec-server:8000/openapi-secure.json", "-f", "openapi",
        "-O", "http://secure-api:8000",
        "-r", "secure/zap-api-scan.html", "-J", "secure/zap-api-scan.json",
        "-w", "secure/zap-api-scan.md", "-m", "10", "-I", "-z", zap_options)

    shell("docker", "compose", "--env-file", ENV_FILE, "--profile", "scan", "stop", "spec-server")
    shell("../PA3/secure-codebase/.venv/bin/python", "scripts/sanitize_evidence.py")
    shell("../PA3/secure-codebase/.venv/bin/python", "scripts/write_scan_metadata.py")


if __name__ == "__main__":
    main()
