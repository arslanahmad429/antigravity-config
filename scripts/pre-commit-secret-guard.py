#!/usr/bin/env python3
"""Fail-closed git pre-commit secret guard for antigravity-config.

Scans every staged file before git creates a commit. Hard-blocks commits if ANY
PAT, API key, private key, OAuth credential file, or unscrubbed MCP token is staged.
"""

from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys

BLOCKED_FILENAMES = {
    "oauth_creds.json",
    "google_accounts.json",
    "installation_id",
    "application_default_credentials.json",
    ".git-credentials",
    ".npmrc",
    ".pypirc",
    ".netrc",
    "_netrc",
    "id_rsa",
    "id_ed25519",
}

BLOCKED_PATHS = {
    "mcp_config.json",
    "snapshot/config/mcp_config.json",
    "config.json",
    "snapshot/config/config.json",
}

KNOWN_DOC_EXAMPLES = {"AKIAIOSFODNN7EXAMPLE"}

SECRET_PATTERNS = [
    ("GitHub PAT", re.compile(r"(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}")),
    ("Google API Key", re.compile(r"AIza[0-9A-Za-z_-]{30,}")),
    ("Google AQ / Stitch Key", re.compile(r"AQ\.[A-Za-z0-9_-]{20,}")),
    ("OpenAI / Anthropic Key", re.compile(r"sk-(?:proj-|ant-)[A-Za-z0-9_-]{20,}")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Slack Token", re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}")),
    ("Stripe Secret Key", re.compile(r"sk_(?:live|test)_[0-9A-Za-z]{20,}")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----")),
]

SECRET_JSON_KEYS = ("token", "api_key", "apikey", "secret", "password", "passwd", "x-goog-api-key", "authorization")
IGNORED_JSON_KEYS = {"authprovidertype", "tokentype", "secretname"}
INLINE_SECRET_ARG = re.compile(r"^(?:X-Goog-Api-Key|Authorization):\s*(?:Bearer\s+)?(?!\$\{)([^$\s]{8,})", re.IGNORECASE)


def check_mcp_json(obj, rel_path: str, hits: list[str]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            kl = k.lower()
            if (
                isinstance(v, str)
                and kl not in IGNORED_JSON_KEYS
                and any(tok in kl for tok in SECRET_JSON_KEYS)
                and v
                and not v.startswith("${")
                and not v.startswith("$")
            ):
                hits.append(f"[unscrubbed MCP key `{k}`] {rel_path}")
            else:
                check_mcp_json(v, rel_path, hits)
    elif isinstance(obj, list):
        for x in obj:
            check_mcp_json(x, rel_path, hits)
    elif isinstance(obj, str):
        if INLINE_SECRET_ARG.search(obj):
            hits.append(f"[unscrubbed inline MCP header secret] {rel_path}")


def main() -> int:
    repo = pathlib.Path(
        subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    )
    staged = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"], text=True
    ).splitlines()

    hits: list[str] = []
    for rel in staged:
        norm = rel.replace("\\", "/")
        fname = pathlib.PurePosixPath(norm).name.lower()
        if fname in BLOCKED_FILENAMES or norm in BLOCKED_PATHS or fname.startswith(".env") and fname != ".env.example":
            hits.append(f"[blocked sensitive filename] {norm}")
            continue

        fpath = repo / rel
        if not fpath.is_file() or fpath.stat().st_size > 2_000_000:
            continue
        try:
            txt = fpath.read_text(encoding="utf-8")
        except Exception:
            continue

        for label, rx in SECRET_PATTERNS:
            for m in rx.finditer(txt):
                if m.group(0) in KNOWN_DOC_EXAMPLES:
                    continue
                hits.append(f"[{label}] {norm}")
                break

        if fname.endswith(".json") and "mcp" in fname:
            try:
                check_mcp_json(json.loads(txt), norm, hits)
            except Exception:
                pass

    if hits:
        print("\n[BLOCKED BY PRE-COMMIT SECRET GUARD] Commit aborted — sensitive data detected:", file=sys.stderr)
        for h in hits:
            print(f"  - {h}", file=sys.stderr)
        print("Unstage/scrub these files before committing. Never push secrets to GitHub.\n", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
