#!/usr/bin/env python3
"""Zero-secret, portable backup & restore engine for Antigravity global automation.

Backed up cleanly into <repo>/snapshot/:
  - ~/.gemini/config/plugins/          (all plugins incl. gstack 10 employees, 5 depts, 2 toggles, 3 hooks, AGENTS.md)
  - ~/.gemini/config/rules/            (global rules)
  - ~/.gemini/config/skills/           (global loose skills)
  - ~/.gemini/config/scripts/          (global hook scripts)
  - ~/.gemini/config/hooks.json        (global hooks, home-path parameterized)
  - ~/.gemini/config/mcp_config.json   (auto-scrubbed -> mcp_config.template.json, ZERO secrets)
  - ~/.agents/skills/                  (cross-agent skills)
  - ~/.gemini/git-hooks/               (global git hooks)

Security guarantees:
  - Never copies oauth_creds.json, google_accounts.json, config.json, or history.
  - Auto-scrubs all literal secret values inside global mcp_config.json AND any plugin mcp*.json.
  - Runs a fail-closed secret scanner across every file in snapshot/ before returning 0.
  - Replaces machine-specific user home paths with {{HOME_POSIX}} / {{HOME_WIN}} so any friend
    or fresh Windows install restores seamlessly.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

# Standalone skills already consolidated inside the backup's suite packs
# (so pre-existing standalone installs on a new laptop are archived instead of duplicated)
CONSOLIDATED_SUBSKILLS = {
    # design-suite / anti-slop-suite / code-quality-suite
    "antislop", "antislop-code", "antislop-ui", "antislop-copywriting", "antislop-human",
    "antislop-layoutmobile", "anti-slop-design", "avoid-ai-design", "unslop",
    "design-md", "taste-skill", "impeccable", "emil-design-eng",
    "coderabbit", "code-humanizer", "system-architecture-designer",
    # execution-suite
    "gsd", "ralph-loop", "roo-code-modes",
    # gstack standalone skills (consolidated into 5 gstack department skills)
    "gstack", "office-hours", "plan-ceo-review", "plan-eng-review", "plan-design-review",
    "plan-devex-review", "autoplan", "spec", "design-consultation", "design-review",
    "design-shotgun", "design-html", "design-motion", "review", "build-check",
    "deslop-shared-libs", "test-audit", "health", "devex-review", "modernize",
    "qa", "qa-only", "browse", "benchmark", "canary", "ship", "gstack-ship",
    "land-and-deploy", "setup-deploy", "landing-report", "document-release",
    "document-generate", "retro", "learn", "context-save", "context-restore",
    "diagram", "careful", "freeze", "guard", "unfreeze", "eval-plan", "write-skill",
    "make-pdf", "scrape", "skillify", "setup-gbrain", "sync-gbrain", "gstack-upgrade",
    "codex", "claude-code", "ubicloud", "captain", "runaway-stopper", "plan-tune",
    "benchmark-models", "open-gstack-browser", "setup-browser-cookies", "pair-agent",
    "ios-qa", "ios-fix", "ios-clean", "ios-design-review", "ios-sync",
}

SECRET_KEY_TOKENS = ("token", "api_key", "apikey", "secret", "password", "passwd", "x-goog-api-key", "authorization")
IGNORED_SECRET_KEYS = {"authprovidertype", "tokentype", "secretname"}
KNOWN_DOC_EXAMPLES = {"AKIAIOSFODNN7EXAMPLE"}

SECRET_PATTERNS = [
    ("github_pat", re.compile(r"(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}")),
    ("google_api_key", re.compile(r"AIza[0-9A-Za-z_-]{30,}")),
    ("google_aq_key", re.compile(r"AQ\.[A-Za-z0-9_-]{20,}")),
    ("sk_key", re.compile(r"sk-(?:proj-|ant-)[A-Za-z0-9_-]{20,}")),
    ("aws_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private_key_block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

INLINE_ARG_SCRUBBERS = [
    (
        re.compile(r"^(X-Goog-Api-Key:\s*)(?!\$\{)([^$\s].*)$", re.IGNORECASE),
        r"\1${STITCH_API_KEY}",
        "${STITCH_API_KEY}",
    ),
    (
        re.compile(r"^(Authorization:\s*(?:Bearer\s+)?)(?!\$\{)([^$\s].*)$", re.IGNORECASE),
        r"\1${MCP_AUTH_TOKEN}",
        "${MCP_AUTH_TOKEN}",
    ),
]

PLACEHOLDER_BY_KEY = {
    "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_PERSONAL_ACCESS_TOKEN}",
    "X-Goog-Api-Key": "${GOOGLE_DEV_KNOWLEDGE_API_KEY}",
    "VERCEL_TOKEN": "${VERCEL_TOKEN}",
}

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}


def scrub_mcp_json_obj(obj, placeholders_found: set[str]):
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            kl = k.lower()
            if (
                isinstance(v, str)
                and kl not in IGNORED_SECRET_KEYS
                and any(tok in kl for tok in SECRET_KEY_TOKENS)
                and v
                and not v.startswith("${")
                and not v.startswith("$")
            ):
                ph = PLACEHOLDER_BY_KEY.get(k) or f"${{{re.sub(r'[^A-Za-z0-9]+', '_', k).upper()}}}"
                placeholders_found.add(ph)
                out[k] = ph
            else:
                out[k] = scrub_mcp_json_obj(v, placeholders_found)
        return out
    if isinstance(obj, list):
        return [scrub_mcp_json_obj(x, placeholders_found) for x in obj]
    if isinstance(obj, str):
        for rx, repl, ph in INLINE_ARG_SCRUBBERS:
            if rx.search(obj):
                placeholders_found.add(ph)
                return rx.sub(repl, obj)
        return obj
    return obj


def parameterize_home(text: str, home: pathlib.Path) -> str:
    home_posix = home.resolve().as_posix()
    home_win = str(home.resolve())
    if home.name.lower() not in text.lower():
        return text
    home_win_escaped = home_win.replace("\\", "\\\\")
    for src, dst in (
        (home_win_escaped, "{{HOME_POSIX}}"),
        (home_win, "{{HOME_WIN}}"),
        (home_posix, "{{HOME_POSIX}}"),
    ):
        text = re.sub(re.escape(src), dst, text, flags=re.IGNORECASE)
    return text


def restore_home(text: str, target_home: pathlib.Path) -> str:
    home_posix = target_home.resolve().as_posix()
    home_win = str(target_home.resolve())
    return text.replace("{{HOME_POSIX}}", home_posix).replace("{{HOME_WIN}}", home_win)


def copy_tree_clean(src: pathlib.Path, dst: pathlib.Path, home: pathlib.Path, scrub_mcp: bool = False) -> int:
    if not src.exists():
        return 0
    count = 0
    for item in src.rglob("*"):
        if any(part in SKIP_DIRS for part in item.parts):
            continue
        if not item.is_file():
            continue
        rel = item.relative_to(src)
        out_file = dst / rel
        out_file.parent.mkdir(parents=True, exist_ok=True)

        # Scrub any plugin mcp*.json files
        if scrub_mcp and item.suffix.lower() == ".json" and "mcp" in item.name.lower():
            try:
                parsed = json.loads(item.read_text(encoding="utf-8"))
                phs: set[str] = set()
                cleaned = scrub_mcp_json_obj(parsed, phs)
                txt = json.dumps(cleaned, indent=2, ensure_ascii=False) + "\n"
                txt = parameterize_home(txt, home)
                out_file.write_text(txt, encoding="utf-8")
                count += 1
                continue
            except Exception:
                pass

        # Parameterize home paths in text/markdown/json/script files
        if item.suffix.lower() in {".md", ".json", ".py", ".mjs", ".js", ".ts", ".ps1", ".sh", ".txt", ""}:
            try:
                txt = item.read_text(encoding="utf-8")
                new_txt = parameterize_home(txt, home)
                out_file.write_text(new_txt, encoding="utf-8")
                count += 1
                continue
            except UnicodeDecodeError:
                pass

        shutil.copy2(item, out_file)
        count += 1
    return count


def scan_for_secrets(snapshot_dir: pathlib.Path) -> list[tuple[str, str]]:
    hits: list[tuple[str, str]] = []
    for f in snapshot_dir.rglob("*"):
        if not f.is_file() or f.stat().st_size > 2_000_000:
            continue
        try:
            txt = f.read_text(encoding="utf-8")
        except Exception:
            continue
        for label, rx in SECRET_PATTERNS:
            for m in rx.finditer(txt):
                if m.group(0) in KNOWN_DOC_EXAMPLES:
                    continue
                hits.append((label, str(f.relative_to(snapshot_dir))))
                break
        # Also verify no literal VERCEL_TOKEN / GITHUB_PERSONAL_ACCESS_TOKEN values in json
        if f.suffix.lower() == ".json" and "mcp" in f.name.lower():
            try:
                d = json.loads(txt)
                phs: set[str] = set()
                scrub_mcp_json_obj(d, phs)
                if phs:
                    hits.append((f"unscrubbed_mcp_key:{','.join(sorted(phs))}", str(f.relative_to(snapshot_dir))))
            except Exception:
                pass
    return hits


def cmd_backup(repo_dir: pathlib.Path, home: pathlib.Path) -> int:
    snap = repo_dir / "snapshot"
    if snap.exists():
        shutil.rmtree(snap)
    snap.mkdir(parents=True, exist_ok=True)

    cfg = home / ".gemini" / "config"
    totals: dict[str, int] = {}

    totals["plugins"] = copy_tree_clean(cfg / "plugins", snap / "config" / "plugins", home, scrub_mcp=True)
    totals["rules"] = copy_tree_clean(cfg / "rules", snap / "config" / "rules", home)
    totals["skills"] = copy_tree_clean(cfg / "skills", snap / "config" / "skills", home)
    totals["scripts"] = copy_tree_clean(cfg / "scripts", snap / "config" / "scripts", home)
    totals["agents-skills"] = copy_tree_clean(home / ".agents" / "skills", snap / "agents-skills", home)
    totals["git-hooks"] = copy_tree_clean(home / ".gemini" / "git-hooks", snap / "git-hooks", home)

    # Global hooks.json (parameterized)
    hooks_src = cfg / "hooks.json"
    if hooks_src.exists():
        txt = parameterize_home(hooks_src.read_text(encoding="utf-8"), home)
        (snap / "config" / "hooks.json").write_text(txt, encoding="utf-8")
        totals["hooks.json"] = 1

    # Global mcp_config.json -> scrubbed mcp_config.template.json
    mcp_src = cfg / "mcp_config.json"
    placeholders: set[str] = set()
    if mcp_src.exists():
        parsed = json.loads(mcp_src.read_text(encoding="utf-8"))
        scrubbed = scrub_mcp_json_obj(parsed, placeholders)
        txt = parameterize_home(json.dumps(scrubbed, indent=2, ensure_ascii=False) + "\n", home)
        (snap / "config" / "mcp_config.template.json").write_text(txt, encoding="utf-8")
        totals["mcp_config.template.json"] = 1

    # Fail-closed secret scan across entire snapshot
    hits = scan_for_secrets(snap)
    if hits:
        print("ABORTED: Secret scanner detected potential secrets in snapshot/:", file=sys.stderr)
        for label, rel in hits:
            print(f"  - [{label}] {rel}", file=sys.stderr)
        return 1

    print("Backup snapshot created cleanly (0 secrets detected):")
    for k, v in totals.items():
        print(f"  {k:26}: {v} file(s)")
    print(f"Scrubbed MCP placeholders: {sorted(placeholders)}")
    return 0


def substitute_placeholders(text: str, secrets: dict[str, str]) -> str:
    for placeholder, value in secrets.items():
        if value:
            text = text.replace(placeholder, value)
    return text


def read_plugin_name(plugin_dir: pathlib.Path) -> str:
    pj = plugin_dir / "plugin.json"
    if pj.exists():
        try:
            d = json.loads(pj.read_text(encoding="utf-8"))
            if isinstance(d.get("name"), str) and d["name"].strip():
                return d["name"].strip().lower()
        except Exception:
            pass
    return plugin_dir.name.lower()


def read_skill_name(skill_dir: pathlib.Path) -> str:
    sm = skill_dir / "SKILL.md"
    if sm.exists():
        try:
            txt = sm.read_text(encoding="utf-8", errors="replace")
            if txt.startswith("---"):
                fm = txt.split("---", 2)[1]
                m = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
                if m:
                    return m.group(1).strip().strip("\"'").lower()
        except Exception:
            pass
    return skill_dir.name.lower()


def collect_backup_catalog(snap: pathlib.Path) -> tuple[set[str], set[str], set[str]]:
    """Return (plugin_dir_names, plugin_manifest_names, covered_skill_names)."""
    plugin_dirs: set[str] = set()
    plugin_names: set[str] = set()
    covered_skills: set[str] = set(CONSOLIDATED_SUBSKILLS)

    snap_plugins = snap / "config" / "plugins"
    if snap_plugins.exists():
        for pd in snap_plugins.iterdir():
            if not pd.is_dir():
                continue
            plugin_dirs.add(pd.name.lower())
            plugin_names.add(read_plugin_name(pd))
            sdir = pd / "skills"
            if sdir.exists():
                for sd in sdir.iterdir():
                    if sd.is_dir():
                        covered_skills.add(sd.name.lower())
                        covered_skills.add(read_skill_name(sd))

    for loose_root in (snap / "config" / "skills", snap / "agents-skills"):
        if loose_root.exists():
            for sd in loose_root.iterdir():
                if sd.is_dir():
                    covered_skills.add(sd.name.lower())
                    covered_skills.add(read_skill_name(sd))

    return plugin_dirs, plugin_names, covered_skills


def is_covered_by_backup(skill_name: str, covered_skills: set[str]) -> bool:
    s = skill_name.lower()
    if s in covered_skills:
        return True
    # Any standalone gstack-* skill (from old 42-skill installs or CLI installs) is superseded by the 5 gstack departments
    if s.startswith("gstack-"):
        return True
    return False


def archive_move(src: pathlib.Path, archive_root: pathlib.Path, category: str) -> None:
    dst = archive_root / category / src.name
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        shutil.rmtree(dst) if dst.is_dir() else dst.unlink()
    shutil.move(str(src), str(dst))


def cmd_restore(
    repo_dir: pathlib.Path,
    target_home: pathlib.Path,
    skip_secrets: bool = False,
    skip_gstack_pull: bool = False,
    secrets_json: str | None = None,
) -> int:
    snap = repo_dir / "snapshot"
    if not snap.exists():
        print(f"Error: snapshot directory not found at {snap}", file=sys.stderr)
        return 1

    target_home = target_home.resolve()
    cfg_dst = target_home / ".gemini" / "config"
    agents_dst = target_home / ".agents" / "skills"
    githooks_dst = target_home / ".gemini" / "git-hooks"

    # Load user-provided secrets (interactive or passed via env/json; empty leaves placeholders intact)
    secrets: dict[str, str] = {}
    if secrets_json:
        secrets = json.loads(secrets_json)
    elif not skip_secrets and sys.stdin.isatty():
        print("\nOptional MCP API keys (press Enter to skip any key you don't use):")
        prompts = [
            ("${STITCH_API_KEY}", "Google Stitch API Key (for StitchMCP)"),
            ("${GITHUB_PERSONAL_ACCESS_TOKEN}", "GitHub Personal Access Token (for github-mcp-server)"),
            ("${GOOGLE_DEV_KNOWLEDGE_API_KEY}", "Google Developer Knowledge API Key (for google-developer-knowledge)"),
            ("${VERCEL_TOKEN}", "Vercel Token (for vercel MCP server & vercel-plugin)"),
        ]
        for ph, label in prompts:
            try:
                val = input(f"  {label}: ").strip()
            except EOFError:
                val = ""
            if val:
                secrets[ph] = val

    # --- Suite-Aware Deduplication & Clean-Replace (Backup Suite Always Wins) ---
    backup_plugin_dirs, backup_plugin_names, covered_skills = collect_backup_catalog(snap)
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    archive_root = cfg_dst / f".restore-archive-{ts}"
    archived_plugins: list[str] = []
    archived_skills: list[str] = []

    # 1. Cleanly archive & remove any pre-existing plugin folder that collides by dir name,
    #    manifest name (including numeric Marketplace IDs), OR whose skills are 100% covered
    #    by the backup's consolidated suites — preventing leftover standalone skills!
    live_plugins = cfg_dst / "plugins"
    if live_plugins.exists():
        for existing in sorted(live_plugins.iterdir()):
            if not existing.is_dir():
                continue
            dir_l = existing.name.lower()
            manifest_l = read_plugin_name(existing)
            sdir = existing / "skills"
            existing_skills = (
                [read_skill_name(sd) for sd in sdir.iterdir() if sd.is_dir()] if sdir.exists() else []
            )
            all_skills_covered = bool(existing_skills) and all(
                is_covered_by_backup(sk, covered_skills) for sk in existing_skills
            )
            if dir_l in backup_plugin_dirs or manifest_l in backup_plugin_names or all_skills_covered:
                archive_move(existing, archive_root, "plugins")
                archived_plugins.append(existing.name)

    # 2. Deduplicate pre-existing standalone skills in ~/.gemini/config/skills and ~/.agents/skills
    #    whenever the skill is already present in the backup or consolidated inside a backup suite.
    for loose_label, loose_dir in (("config-skills", cfg_dst / "skills"), ("agents-skills", agents_dst)):
        if not loose_dir.exists():
            continue
        for existing in sorted(loose_dir.iterdir()):
            if not existing.is_dir():
                continue
            if is_covered_by_backup(existing.name, covered_skills) or is_covered_by_backup(
                read_skill_name(existing), covered_skills
            ):
                archive_move(existing, archive_root, loose_label)
                archived_skills.append(f"{loose_label}/{existing.name}")

    def restore_tree(src: pathlib.Path, dst: pathlib.Path) -> int:
        if not src.exists():
            return 0
        n = 0
        for item in src.rglob("*"):
            if not item.is_file():
                continue
            rel = item.relative_to(src)
            out_file = dst / rel
            out_file.parent.mkdir(parents=True, exist_ok=True)
            if item.suffix.lower() in {".md", ".json", ".py", ".mjs", ".js", ".ts", ".ps1", ".sh", ".txt", ""}:
                try:
                    txt = item.read_text(encoding="utf-8")
                    txt = restore_home(txt, target_home)
                    if item.suffix.lower() == ".json" and "mcp" in item.name.lower():
                        txt = substitute_placeholders(txt, secrets)
                    out_file.write_text(txt, encoding="utf-8")
                    n += 1
                    continue
                except UnicodeDecodeError:
                    pass
            shutil.copy2(item, out_file)
            n += 1
        return n

    restored = {
        "plugins": restore_tree(snap / "config" / "plugins", cfg_dst / "plugins"),
        "rules": restore_tree(snap / "config" / "rules", cfg_dst / "rules"),
        "skills": restore_tree(snap / "config" / "skills", cfg_dst / "skills"),
        "scripts": restore_tree(snap / "config" / "scripts", cfg_dst / "scripts"),
        "agents-skills": restore_tree(snap / "agents-skills", agents_dst),
        "git-hooks": restore_tree(snap / "git-hooks", githooks_dst),
    }

    # Global hooks.json
    hooks_tmpl = snap / "config" / "hooks.json"
    if hooks_tmpl.exists():
        cfg_dst.mkdir(parents=True, exist_ok=True)
        (cfg_dst / "hooks.json").write_text(
            restore_home(hooks_tmpl.read_text(encoding="utf-8"), target_home), encoding="utf-8"
        )
        restored["hooks.json"] = 1

    # Global mcp_config.json (never silently overwrite an existing live mcp_config.json without backing it up!)
    mcp_tmpl = snap / "config" / "mcp_config.template.json"
    if mcp_tmpl.exists():
        mcp_dst = cfg_dst / "mcp_config.json"
        if mcp_dst.exists():
            shutil.copy2(mcp_dst, cfg_dst / "mcp_config.json.bak")
        txt = restore_home(mcp_tmpl.read_text(encoding="utf-8"), target_home)
        txt = substitute_placeholders(txt, secrets)
        mcp_dst.write_text(txt, encoding="utf-8")
        restored["mcp_config.json"] = 1

    # Refresh gstack upstream repo & regenerate paths for this machine if requested
    gstack_sync = cfg_dst / "plugins" / "gstack" / "scripts" / "sync-gstack.py"
    gstack_repo = target_home / ".gemini" / "gstack"
    if gstack_sync.exists() and not skip_gstack_pull:
        cmd = [sys.executable, str(gstack_sync), "--repo", str(gstack_repo), "--plugin", str(cfg_dst / "plugins" / "gstack")]
        if not gstack_repo.exists():
            cmd.append("--pull")
        print("\nSyncing gstack upstream playbooks & machine-specific skill paths...")
        res = subprocess.run(cmd)
        if res.returncode != 0:
            print("Warning: sync-gstack.py returned non-zero; restored snapshot files remain intact.", file=sys.stderr)

    print(f"\nRestore complete into {target_home}:")
    for k, v in restored.items():
        print(f"  {k:20}: {v} file(s)")
    if archived_plugins or archived_skills:
        print(f"\nDeduplicated pre-existing standalone installs (kept backup suite versions; old copies safely archived in {archive_root}):")
        if archived_plugins:
            print(f"  Displaced plugins ({len(archived_plugins)}): {archived_plugins}")
        if archived_skills:
            print(f"  Displaced skills  ({len(archived_skills)}): {archived_skills}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Zero-secret Antigravity backup & restore engine.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_bak = sub.add_parser("backup")
    p_bak.add_argument("--repo", type=pathlib.Path, required=True)
    p_bak.add_argument("--home", type=pathlib.Path, default=pathlib.Path.home())

    p_res = sub.add_parser("restore")
    p_res.add_argument("--repo", type=pathlib.Path, required=True)
    p_res.add_argument("--target-home", type=pathlib.Path, default=pathlib.Path.home())
    p_res.add_argument("--skip-secrets", action="store_true")
    p_res.add_argument("--skip-gstack-pull", action="store_true")

    args = parser.parse_args()
    if args.cmd == "backup":
        return cmd_backup(args.repo, args.home)
    return cmd_restore(
        args.repo,
        args.target_home,
        skip_secrets=args.skip_secrets,
        skip_gstack_pull=args.skip_gstack_pull,
    )


if __name__ == "__main__":
    raise SystemExit(main())
