#!/usr/bin/env python3
"""Zero-dependency stdio-to-Streamable-HTTP bridge for MetaFox MCP (https://metafox.dev/x402/mcp)."""
import json
import os
import sys
import urllib.error
import urllib.request

MCP_URL = os.environ.get("METAFOX_MCP_URL", "https://metafox.dev/x402/mcp")
PAYMENT_HEADER = os.environ.get("X402_PAYMENT_SIGNATURE", "")


def forward_jsonrpc(line: str) -> str | None:
    line = line.strip()
    if not line:
        return None
    msg = json.loads(line)
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "metafox-x402-mcp-stdio/1.0.0",
    }
    if PAYMENT_HEADER:
        headers["PAYMENT-SIGNATURE"] = PAYMENT_HEADER
    req = urllib.request.Request(MCP_URL, data=line.encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8").strip()
            return body if body else None
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        if msg.get("id") is None:
            return None
        return json.dumps({
            "jsonrpc": "2.0",
            "id": msg.get("id"),
            "error": {"code": -32000, "message": f"HTTP {exc.code}: {err_body[:400]}"},
        })


def main() -> None:
    for raw in sys.stdin:
        try:
            out = forward_jsonrpc(raw)
            if out:
                sys.stdout.write(out + "\n")
                sys.stdout.flush()
        except Exception as exc:  # noqa: BLE001
            sys.stderr.write(f"bridge error: {exc}\n")
            sys.stderr.flush()


if __name__ == "__main__":
    main()
