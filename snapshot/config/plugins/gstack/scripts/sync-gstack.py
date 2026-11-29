#!/usr/bin/env python3
"""Sync and adapt garrytan/gstack into 5 Antigravity Department Skills + 2 toggles,
and dynamically index ALL installed Antigravity skills into department references/.

Creates under ~/.gemini/config/plugins/gstack/skills/:
  - 5 Department Skills (gstack-product, gstack-engineering, gstack-design,
    gstack-qa, gstack-release-ops) containing ALL 61 upstream gstack playbooks
    on demand under references/<playbook>/PLAYBOOK.md PLUS a live
    references/INSTALLED_SKILLS.md catalog mapping all installed Antigravity
    ecosystem skills (Vercel, Figma, Design Suite, CodeRabbit, Chrome DevTools,
    Postman, Auth0, GCP, Semrush, Graphify, etc.) to each department & employee.
  - 2 Per-Project Toggle Skills (deactivate-gstack, activate-gstack).

Usage:
  python sync-gstack.py         # Rebuild skills + refresh installed-skills index
  python sync-gstack.py --pull  # Pull latest garrytan/gstack main zip first, then rebuild
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import sys
import urllib.request
import zipfile

HOME = pathlib.Path.home()
DEFAULT_REPO = HOME / ".gemini" / "gstack"
DEFAULT_PLUGIN = HOME / ".gemini" / "config" / "plugins" / "gstack"

# Internal-only builtin skills that must never be invoked outside their special runtime mode
EXCLUDED_ECOSYSTEM_SKILLS = {
    "swarm",
    "swarm_monitor",
    "swarm_narrator",
    "swarm_pane",
}

# Mapping of installed ecosystem skills -> list of departments that can leverage them
# Any newly installed skill not listed here is automatically placed in gstack-engineering
# AND in every department's full reference appendix so nothing is ever missed.
ECOSYSTEM_SKILL_ROUTING: dict[str, tuple[list[str], str]] = {
    # Design & Creative
    "design-suite": (["gstack-design"], "gstack-design-lead"),
    "anti-slop-suite": (["gstack-design", "gstack-engineering"], "gstack-design-lead / gstack-staff-engineer"),
    "creative-portfolio-suite": (["gstack-design"], "gstack-design-lead"),
    "design-md-vault": (["gstack-design"], "gstack-design-lead"),
    "palettes-and-templates-vault": (["gstack-design"], "gstack-design-lead"),
    "motion-choreography-suite": (["gstack-design"], "gstack-design-lead"),
    "webgl-3d-suite": (["gstack-design"], "gstack-design-lead"),
    "figma-suite": (["gstack-design"], "gstack-design-lead"),
    "canva-suite": (["gstack-design"], "gstack-design-lead"),
    "mobbin-suite": (["gstack-design", "gstack-product"], "gstack-design-lead / gstack-ceo"),
    "higgsfield-product-photoshoot": (["gstack-design"], "gstack-design-lead"),
    "generative_ui": (["gstack-design", "gstack-product"], "gstack-design-lead"),
    "ui-plugin-navigation": (["gstack-design"], "gstack-design-lead"),
    # Frontend / Web / Mobile / API Engineering
    "modern-web-guidance": (["gstack-design", "gstack-engineering", "gstack-qa"], "gstack-builder / gstack-design-lead"),
    "chrome-extensions": (["gstack-engineering"], "gstack-builder"),
    "android-suite": (["gstack-engineering", "gstack-qa"], "gstack-builder / gstack-qa-lead"),
    "code-quality-suite": (["gstack-engineering", "gstack-release-ops"], "gstack-staff-engineer"),
    "coderabbit-suite": (["gstack-engineering", "gstack-qa", "gstack-release-ops"], "gstack-staff-engineer"),
    "graphify": (["gstack-engineering", "gstack-product", "gstack-release-ops"], "gstack-eng-manager / gstack-staff-engineer"),
    "postman-suite": (["gstack-engineering", "gstack-qa"], "gstack-devex-lead / gstack-qa-lead"),
    "auth0": (["gstack-engineering", "gstack-release-ops"], "gstack-security-warden / gstack-builder"),
    "data-agent-kit-suite": (["gstack-engineering"], "gstack-builder / gstack-eng-manager"),
    # Cloud, Deployment, SEO & Ops
    "vercel-suite": (["gstack-release-ops", "gstack-engineering"], "gstack-release-engineer / gstack-builder"),
    "netlify-suite": (["gstack-release-ops", "gstack-engineering"], "gstack-release-engineer"),
    "railway-suite": (["gstack-release-ops", "gstack-engineering"], "gstack-release-engineer"),
    "google-cloud-suite": (["gstack-release-ops", "gstack-engineering"], "gstack-release-engineer / gstack-eng-manager"),
    "gcloud": (["gstack-release-ops", "gstack-engineering"], "gstack-release-engineer"),
    "google-cloud-recipe-auth": (["gstack-release-ops", "gstack-engineering"], "gstack-security-warden"),
    "google-cloud-recipe-onboarding": (["gstack-release-ops", "gstack-engineering"], "gstack-release-engineer"),
    "finding-google-skills": (["gstack-product", "gstack-engineering"], "gstack-eng-manager"),
    "retrieving-developer-knowledge": (["gstack-product", "gstack-engineering"], "gstack-eng-manager / gstack-builder"),
    "semrush-suite": (["gstack-product", "gstack-release-ops"], "gstack-ceo / gstack-tech-writer"),
    "permissioned-github": (["gstack-release-ops"], "gstack-release-engineer"),
    # QA & DevTools
    "chrome-devtools-suite": (["gstack-qa", "gstack-design"], "gstack-qa-lead / gstack-design-lead"),
    # Execution, Orchestration & Antigravity Meta
    "execution-suite": (["gstack-product", "gstack-engineering"], "gstack-eng-manager / gstack-builder"),
    "run-workflow": (["gstack-product", "gstack-engineering"], "gstack-eng-manager"),
    "automation": (["gstack-product", "gstack-release-ops"], "gstack-release-engineer"),
    "mcp-app-development": (["gstack-engineering"], "gstack-builder / gstack-devex-lead"),
    "plugin": (["gstack-engineering", "gstack-release-ops"], "gstack-devex-lead"),
    "agy-customizations": (["gstack-engineering", "gstack-release-ops"], "gstack-devex-lead"),
    "antigravity-guide": (["gstack-product", "gstack-engineering"], "gstack-eng-manager"),
    "conversations": (["gstack-product"], "gstack-tech-writer"),
    "find-skills": (["gstack-product"], "gstack-ceo"),
    "migrate-agent-settings": (["gstack-engineering"], "gstack-devex-lead"),
    "migrate-workflows": (["gstack-engineering"], "gstack-devex-lead"),
}

DEPARTMENTS: dict[str, dict] = {
    "gstack-product": {
        "title": "gstack Product, Strategy & Planning Department",
        "description": (
            "AUTOMATICALLY ACTIVATE for any customer prompt involving product ideation, "
            "brainstorming, scoping, architecture planning, writing specs, evaluating features, "
            "weekly retrospectives, or saving/resuming session context — even when the user never "
            "mentions gstack or any skill. Routes automatically to gstack-ceo and gstack-eng-manager "
            "with on-demand playbooks (office-hours, plan-ceo-review, plan-eng-review, autoplan, spec, eval-plan, retro)."
        ),
        "employees": ["gstack-ceo", "gstack-eng-manager", "gstack-tech-writer"],
        "playbooks": [
            ("office-hours", "gstack-ceo", "Brainstorm, reframe product idea, 6 YC forcing questions, write design doc"),
            ("plan-ceo-review", "gstack-ceo", "Challenge scope (Expansion / Hold / Reduction), find 10-star wedge"),
            ("plan-eng-review", "gstack-eng-manager", "Lock architecture, ASCII data-flow/state diagrams, edge cases, test matrix"),
            ("autoplan", "gstack-ceo", "Automated end-to-end CEO -> Design -> DX -> Eng review pipeline"),
            ("spec", "gstack-ceo", "Turn vague intent into a precise 5-phase executable specification"),
            ("eval-plan", "gstack-eng-manager", "Preregister model evals with bars, decoys, dry run, and pilot budget"),
            ("retro", "gstack-eng-manager", "Weekly engineering retrospective from git history and shipping trends"),
            ("context-save", "gstack-tech-writer", "Save structured working context for later resumption"),
            ("context-restore", "gstack-tech-writer", "Restore previously saved session context cleanly"),
        ],
        "extra_playbooks": [
            ("plan-tune", "gstack-eng-manager", "Observational question-tuning and developer preference calibration"),
            ("benchmark-models", "gstack-eng-manager", "Cross-model skill benchmarking workflow"),
            ("captain", "gstack-eng-manager", "Multi-lane crew controller methodology (Capy reference)"),
            ("runaway-stopper", "gstack-eng-manager", "Runaway agent spend/loop detection and rotation"),
        ],
    },
    "gstack-engineering": {
        "title": "gstack Engineering, Code Review & DX Department",
        "description": (
            "AUTOMATICALLY ACTIVATE for any customer prompt involving implementing features, "
            "reviewing code or PR diffs, fixing build/lint/test failures, auditing test suites, "
            "extracting shared utilities, checking code health, rebasing stale PRs, or designing "
            "APIs/CLIs/SDKs — even when the user never mentions gstack or any skill. Routes to "
            "gstack-staff-engineer, gstack-builder, gstack-devex-lead, and gstack-eng-manager."
        ),
        "employees": ["gstack-staff-engineer", "gstack-builder", "gstack-devex-lead", "gstack-eng-manager"],
        "playbooks": [
            ("review", "gstack-staff-engineer", "Paranoid pre-merge diff review (races, N+1s, gate integrity, 10 specialists)"),
            ("build-check", "gstack-builder", "Run repo typecheck, lint, build, and tests in a loop until green"),
            ("deslop-shared-libs", "gstack-staff-engineer", "Find worthwhile shared-code extractions in recent changes"),
            ("test-audit", "gstack-staff-engineer", "Audit existing tests for low-value, duplicate, or assertion-free suites"),
            ("health", "gstack-eng-manager", "Code quality & technical debt dashboard"),
            ("modernize", "gstack-eng-manager", "Rebase and triage an aging PR: MODERNIZE, REWORK, or CLOSE"),
            ("plan-devex-review", "gstack-devex-lead", "API/CLI/SDK ergonomics review, onboarding TTHW, agent-ready errors"),
            ("devex-review", "gstack-devex-lead", "Live developer onboarding & CLI error experience audit"),
        ],
        "extra_playbooks": [
            ("codex", "gstack-staff-engineer", "Outside-voice code review/challenge via Codex CLI (if installed)"),
            ("claude-code", "gstack-staff-engineer", "Outside-voice code review/challenge via Claude Code CLI (if installed)"),
            ("ios-fix", "gstack-builder", "iOS SwiftUI bug-fix loop (macOS/Xcode reference)"),
            ("ios-clean", "gstack-builder", "Remove iOS DebugBridge SPM wiring"),
            ("ios-sync", "gstack-builder", "Resync iOS debug bridge templates"),
            ("ubicloud", "gstack-eng-manager", "Ephemeral 16-vCPU Ubicloud remote test runner"),
        ],
    },
    "gstack-design": {
        "title": "gstack Design & UI Craft Department",
        "description": (
            "AUTOMATICALLY ACTIVATE for any customer prompt involving UI/UX design, frontend craft, "
            "creating or auditing DESIGN.md systems, visual layout reviews, eliminating AI slop, "
            "live visual browser inspection, design variants, shippable HTML/CSS/React/Vue UI, or "
            "motion loops — even when the user never mentions gstack or any skill. Owned by gstack-design-lead."
        ),
        "employees": ["gstack-design-lead"],
        "playbooks": [
            ("plan-design-review", "gstack-design-lead", "Rate plan design dimensions 0-10, catch AI slop before coding"),
            ("design-consultation", "gstack-design-lead", "Create a complete DESIGN.md design system from scratch"),
            ("design-review", "gstack-design-lead", "Live visual design QA in browser + atomic fixes with before/after checks"),
            ("design-shotgun", "gstack-design-lead", "Generate and compare multiple visual design variants"),
            ("design-html", "gstack-design-lead", "Turn an approved design into production HTML/CSS/React/Vue/Svelte"),
            ("design-motion", "gstack-design-lead", "Animate an approved UI into a seamless showcase loop"),
        ],
        "extra_playbooks": [
            ("ios-design-review", "gstack-design-lead", "iOS SwiftUI HIG visual design audit"),
        ],
    },
    "gstack-qa": {
        "title": "gstack QA, Verification & Performance Department",
        "description": (
            "AUTOMATICALLY ACTIVATE for any customer prompt involving testing, verifying live web "
            "apps, APIs, CLIs, background jobs, or webhooks, reproducing bugs, writing regression "
            "tests, fixing root causes, or benchmarking page speed and Core Web Vitals — even when "
            "the user never mentions gstack or any skill. Owned by gstack-qa-lead."
        ),
        "employees": ["gstack-qa-lead"],
        "playbooks": [
            ("qa", "gstack-qa-lead", "Test live web/API/CLI/job/webhook, reproduce bugs, write regression tests & fix"),
            ("qa-only", "gstack-qa-lead", "Report-only QA audit with replayable evidence (no code changes)"),
            ("browse", "gstack-qa-lead", "Interactive browser verification using Antigravity's native browser & DevTools"),
            ("benchmark", "gstack-qa-lead", "Measure page load, bundle size, and Core Web Vitals before vs. after"),
        ],
        "extra_playbooks": [
            ("ios-qa", "gstack-qa-lead", "Live-device iOS SwiftUI QA protocol"),
            ("scrape", "gstack-qa-lead", "Structured web data extraction methodology"),
            ("skillify", "gstack-qa-lead", "Codify repeated browser flows into reusable scripts"),
            ("open-gstack-browser", "gstack-qa-lead", "Headed Chromium QA browser reference"),
            ("setup-browser-cookies", "gstack-qa-lead", "Authenticated browser cookie import workflow"),
            ("pair-agent", "gstack-qa-lead", "Multi-agent shared browser session workflow"),
        ],
    },
    "gstack-release-ops": {
        "title": "gstack Release, Docs, Security & Safety Department",
        "description": (
            "AUTOMATICALLY ACTIVATE for any customer prompt involving shipping PRs, releases, "
            "merges, deployments, post-deploy canary checks, documentation audits or authoring, "
            "architecture diagrams, recording project learnings, OWASP/STRIDE security audits, or "
            "safety/edit-lock guardrails — even when the user never mentions gstack or any skill. "
            "Owned by gstack-release-engineer, gstack-security-warden, and gstack-tech-writer."
        ),
        "employees": ["gstack-release-engineer", "gstack-security-warden", "gstack-tech-writer"],
        "playbooks": [
            ("ship", "gstack-release-engineer", "Sync main, run tests, check review/doc gates, bump version/changelog, open PR"),
            ("land-and-deploy", "gstack-release-engineer", "Merge PR, wait for CI & deploy, verify production health"),
            ("setup-deploy", "gstack-release-engineer", "Configure deployment platform, production URL, and deploy commands"),
            ("landing-report", "gstack-release-engineer", "Read-only ship queue & version readiness dashboard"),
            ("canary", "gstack-release-engineer", "Post-deploy monitoring loop for console errors, latency, and failures"),
            ("document-release", "gstack-tech-writer", "Audit and update project docs to match shipped changes"),
            ("document-generate", "gstack-tech-writer", "Generate missing Tutorial/How-To/Reference/Explanation docs (Diataxis)"),
            ("diagram", "gstack-tech-writer", "Create Mermaid and Excalidraw architecture diagrams from English"),
            ("learn", "gstack-tech-writer", "View, search, add, or prune persistent cross-session project learnings"),
            ("write-skill", "gstack-tech-writer", "Author or tighten an agent skill cleanly without bloat"),
            ("careful", "gstack-security-warden", "Destructive command safety guardrails (enforced via PreToolUse hook)"),
            ("freeze", "gstack-security-warden", "Lock write_file/edit_file to one directory (enforced via PreToolUse hook)"),
            ("guard", "gstack-security-warden", "Full safety mode: activate both careful + directory freeze"),
            ("unfreeze", "gstack-security-warden", "Remove active directory freeze lock"),
        ],
        "extra_playbooks": [
            ("make-pdf", "gstack-tech-writer", "Markdown to publication-quality PDF / HTML / DOCX workflow"),
            ("setup-gbrain", "gstack-tech-writer", "Optional GBrain persistent knowledge base onboarding"),
            ("sync-gbrain", "gstack-tech-writer", "Sync codebase into GBrain knowledge base"),
            ("gstack-upgrade", "gstack-release-engineer", "Upstream gstack upgrade reference (or run sync-gstack.py --pull)"),
        ],
    },
}

STRIP_H2_PREFIXES = (
    "## Shared preamble",
    "## Preamble (",
    "## Question Tuning",
    "## Telemetry (",
)

EXTRA_NOTES: dict[str, str] = {
    "careful": """
## Antigravity Native Enforcement (Active on Windows/macOS/Linux)

This plugin's `hooks.json` enforces destructive command protection on every `run_command` call via `scripts/gstack-careful-hook.mjs`:
- **Active by default.** Catastrophic operations (`rm -rf /`, `rm -rf ~`, `Remove-Item -Recurse -Force C:\\`, `git push --force` to `main`/`master`) are **hard-denied**.
- Medium-risk destructive commands (`git push --force`, `git reset --hard`, `git clean -fd`, `DROP TABLE`, `TRUNCATE`, `kubectl delete`, `terraform destroy`, recursive deletes outside build/cache folders) **always prompt for confirmation**.
- Pause temporarily by creating `~/.gstack/careful-disabled`; delete it to re-enable.
""".strip(),
    "freeze": """
## Antigravity Native Enforcement (Active on Windows/macOS/Linux)

This plugin's `hooks.json` enforces directory edit locking on every `write_file` and `edit_file` call via `scripts/gstack-freeze-hook.mjs`.
- **Activate lock:** write the resolved absolute target directory path (UTF-8, single line) to `~/.gstack/freeze-dir.txt`:
  ```powershell
  New-Item -ItemType Directory -Force "$env:USERPROFILE\\.gstack" | Out-Null
  [System.IO.File]::WriteAllText("$env:USERPROFILE\\.gstack\\freeze-dir.txt", (Resolve-Path "<TARGET_DIR>").Path)
  ```
- Any edit outside that directory is **immediately denied** until `~/.gstack/freeze-dir.txt` is removed.
""".strip(),
    "guard": """
## Antigravity Native Enforcement (Active on Windows/macOS/Linux)

Activates **both** native Antigravity `PreToolUse` safety hooks simultaneously:
1. Ensures destructive command guardrails are active (deletes `~/.gstack/careful-disabled` if present).
2. Locks `write_file` / `edit_file` to the chosen directory by writing its resolved absolute path to `~/.gstack/freeze-dir.txt`.
""".strip(),
    "unfreeze": """
## Antigravity Native Enforcement (Active on Windows/macOS/Linux)

Lift the directory edit lock by deleting `~/.gstack/freeze-dir.txt`:
```powershell
Remove-Item -Force "$env:USERPROFILE\\.gstack\\freeze-dir.txt" -ErrorAction SilentlyContinue
```
""".strip(),
    "browse": """
## Antigravity Native Browser Engine (Preferred on Windows)

Drive real browser sessions directly through Antigravity's built-in tooling instead of macOS-only Aside or compiled Bun binaries:
1. **Interactive visual flows, clicks, forms, screenshots:** delegate to Antigravity's native `browser` subagent (`invoke_subagent` with `TypeName: "browser"`, `Model: "flash"`).
2. **DOM snapshots, console errors, network logs, Lighthouse & CWV traces:** use `chrome-devtools-mcp` tools.
""".strip(),
}


def parse_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        return "", text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return "", text
    return parts[1], parts[2].lstrip("\r\n")


def extract_description(fm: str, fallback: str = "") -> str:
    m = re.search(
        r'^description:\s*(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'|[>|]-?\r?\n((?:[ \t]+.+\r?\n?)+)|([^\r\n]+))',
        fm,
        re.MULTILINE,
    )
    if not m:
        return fallback
    raw = next(g for g in m.groups() if g is not None)
    return re.sub(r"\s+", " ", raw).strip().replace('\\"', '"') or fallback


def discover_installed_ecosystem_skills() -> dict[str, dict]:
    """Scan all Antigravity global plugins, global skills, ~/.agents/skills, and builtin skills."""
    roots = [
        ("plugin", HOME / ".gemini" / "config" / "plugins"),
        ("global", HOME / ".gemini" / "config" / "skills"),
        ("agents", HOME / ".agents" / "skills"),
        ("builtin", HOME / ".gemini" / "antigravity" / "builtin" / "skills"),
    ]
    found: dict[str, dict] = {}
    for kind, root in roots:
        if not root.exists():
            continue
        pattern = "*/skills/*/SKILL.md" if kind == "plugin" else "*/SKILL.md"
        for sk in sorted(root.glob(pattern)):
            if kind == "plugin" and sk.parts[-4] == "gstack":
                continue
            txt = sk.read_text(encoding="utf-8", errors="replace")
            fm, _ = parse_frontmatter(txt)
            m_name = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
            name = m_name.group(1).strip().strip("\"'") if m_name else sk.parent.name
            if name in EXCLUDED_ECOSYSTEM_SKILLS or name in found:
                continue
            desc = extract_description(fm, f"{name} skill")
            source_label = sk.parts[-4] if kind == "plugin" else kind
            found[name] = {
                "name": name,
                "kind": kind,
                "source": source_label,
                "path": sk.resolve().as_posix(),
                "description": desc,
            }
    return found


def strip_claude_preamble_sections(body: str) -> str:
    lines = body.splitlines()
    out: list[str] = []
    skipping = False
    for line in lines:
        if line.startswith("<!-- AUTO-GENERATED from SKILL.md.tmpl") or line.startswith(
            "<!-- Regenerate: bun run gen:skill-docs"
        ):
            continue
        if re.match(r"^!\`.*gstack-skill-load.*\`$", line.strip()):
            continue
        if line.startswith("## "):
            if any(line.startswith(prefix) for prefix in STRIP_H2_PREFIXES):
                skipping = True
                continue
            skipping = False
        elif line.startswith("# "):
            skipping = False
        if not skipping:
            out.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def rewrite_content(text: str, src_name: str, repo_posix: str) -> str:
    for prefix in (
        f"~/.claude/skills/gstack/{src_name}/",
        f"$HOME/.claude/skills/gstack/{src_name}/",
        f".claude/skills/gstack/{src_name}/",
    ):
        text = text.replace(prefix, "./")

    review_rel = "./" if src_name == "review" else "../../gstack-engineering/references/review/"
    for prefix in (
        "~/.claude/skills/gstack/review/",
        "$HOME/.claude/skills/gstack/review/",
        ".claude/skills/gstack/review/",
        ".claude/skills/review/",
    ):
        text = text.replace(prefix, review_rel)

    text = text.replace("~/.claude/skills/gstack", repo_posix)
    text = text.replace("$HOME/.claude/skills/gstack", repo_posix)
    text = text.replace(".claude/skills/gstack", ".agents/skills/gstack")
    text = text.replace(".claude/skills", ".agents/skills")
    text = text.replace("CLAUDE.md", "AGENTS.md")

    replacements = [
        ("AskUserQuestion", "ask_question"),
        ("use the Bash tool", "use `run_command`"),
        ("the Bash tool", "`run_command`"),
        ("use the Read tool", "use `read_file`"),
        ("the Read tool", "`read_file`"),
        ("use the Write tool", "use `write_file`"),
        ("the Write tool", "`write_file`"),
        ("use the Edit tool", "use `edit_file`"),
        ("the Edit tool", "`edit_file`"),
        ("Claude Code's Agent tool", "Antigravity's `invoke_subagent` tool"),
        ("the Agent tool", "`invoke_subagent`"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)

    return text


def render_playbook(
    repo_dir: pathlib.Path,
    refs_root: pathlib.Path,
    dept_name: str,
    src_name: str,
    owner_agent: str,
    version: str,
    repo_posix: str,
) -> bool:
    src_dir = repo_dir / src_name
    src_skill = src_dir / "SKILL.md"
    if not src_skill.exists():
        return False

    pb_dir = refs_root / src_name
    pb_dir.mkdir(parents=True, exist_ok=True)

    raw = src_skill.read_text(encoding="utf-8", errors="replace")
    _, body = parse_frontmatter(raw)
    cleaned = strip_claude_preamble_sections(body)
    cleaned = rewrite_content(cleaned, src_name, repo_posix)

    extra_block = f"\n\n{EXTRA_NOTES[src_name]}" if src_name in EXTRA_NOTES else ""
    header = (
        f"# gstack Playbook: `{src_name}` (`v{version}`)\n\n"
        f"> **Department:** `{dept_name}` · **Owning Employee:** `{owner_agent}`  \n"
        f"> **Antigravity Tools:** `ask_question` (AskUserQuestion), `run_command` (Bash), "
        f"`read_file` (Read), `write_file` (Write), `edit_file` (Edit), "
        f"`invoke_subagent` (Agent / `browser` subagent), `AGENTS.md` (CLAUDE.md)."
        f"{extra_block}\n\n---\n\n"
    )
    (pb_dir / "PLAYBOOK.md").write_text(header + cleaned + "\n", encoding="utf-8")

    for md_file in sorted(src_dir.rglob("*.md")):
        if md_file.name == "SKILL.md":
            continue
        rel = md_file.relative_to(src_dir)
        dest_path = pb_dir / rel
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        ref_txt = md_file.read_text(encoding="utf-8", errors="replace")
        ref_txt = rewrite_content(ref_txt, src_name, repo_posix)
        dest_path.write_text(ref_txt, encoding="utf-8")

    if src_name == "review" and (repo_dir / "ETHOS.md").exists():
        shutil.copyfile(repo_dir / "ETHOS.md", pb_dir / "ETHOS.md")

    return True


def write_department_installed_skills(
    dept_name: str,
    refs_root: pathlib.Path,
    all_ecosystem: dict[str, dict],
) -> tuple[int, int]:
    primary_rows: list[str] = []
    other_rows: list[str] = []

    for sk_name in sorted(all_ecosystem):
        info = all_ecosystem[sk_name]
        depts, owners = ECOSYSTEM_SKILL_ROUTING.get(sk_name, (["gstack-engineering"], "gstack-builder / gstack-eng-manager"))
        short_desc = info["description"][:180].replace("|", "/")
        if len(info["description"]) > 180:
            short_desc += "..."
        row = f"| `{sk_name}` | `{owners}` | {short_desc} | `{info['path']}` |"
        if dept_name in depts:
            primary_rows.append(row)
        else:
            other_rows.append(row)

    md = f"""# Installed Antigravity Skills Catalog — `{dept_name}`

> Auto-discovered from your live Antigravity environment (`~/.gemini/config/plugins`, `~/.gemini/config/skills`, `~/.agents/skills`, and built-in skills).  
> **Zero startup token cost:** Employees in `{dept_name}` consult this catalog on demand and read the exact target `SKILL.md` via `read_file` whenever a Customer Requirement touches that domain.  
> Refresh anytime after installing new plugins by running `python {{HOME_POSIX}}/.gemini/config/plugins/gstack/scripts/sync-gstack.py`.

## Primary Skills for `{dept_name}` ({len(primary_rows)})

| Skill | Recommended Employee(s) | Purpose | Absolute `SKILL.md` Path |
| :--- | :--- | :--- | :--- |
{chr(10).join(primary_rows)}

## Other Available Skills Across Your Organization ({len(other_rows)})

If a task crosses into another domain, employees may also read any of these installed skills on demand:

| Skill | Recommended Employee(s) | Purpose | Absolute `SKILL.md` Path |
| :--- | :--- | :--- | :--- |
{chr(10).join(other_rows)}
"""
    (refs_root / "INSTALLED_SKILLS.md").write_text(md, encoding="utf-8")
    return len(primary_rows), len(all_ecosystem)


def sync_department_skills(repo_dir: pathlib.Path, plugin_dir: pathlib.Path) -> tuple[int, int, int]:
    version = (
        (repo_dir / "VERSION").read_text(encoding="utf-8").strip()
        if (repo_dir / "VERSION").exists()
        else "1.105.0"
    )
    repo_posix = repo_dir.resolve().as_posix()
    skills_out = plugin_dir / "skills"
    if skills_out.exists():
        shutil.rmtree(skills_out)
    skills_out.mkdir(parents=True, exist_ok=True)

    ecosystem_skills = discover_installed_ecosystem_skills()

    # Track every upstream skill directory so none are accidentally missed
    assigned_upstream: set[str] = set()
    for cfg in DEPARTMENTS.values():
        for src_name, _, _ in cfg["playbooks"] + cfg.get("extra_playbooks", []):
            assigned_upstream.add(src_name)

    unassigned = [
        p.parent.name
        for p in sorted(repo_dir.glob("*/SKILL.md"))
        if p.parent.name not in assigned_upstream
    ]

    dept_count = 0
    playbook_count = 0

    for dept_name, cfg in DEPARTMENTS.items():
        dept_dir = skills_out / dept_name
        refs_root = dept_dir / "references"
        refs_root.mkdir(parents=True, exist_ok=True)

        core_rows: list[str] = []
        extra_rows: list[str] = []

        for src_name, owner_agent, when_to_use in cfg["playbooks"]:
            if render_playbook(repo_dir, refs_root, dept_name, src_name, owner_agent, version, repo_posix):
                core_rows.append(
                    f"| `{src_name}` | `{owner_agent}` | {when_to_use} | [PLAYBOOK.md](references/{src_name}/PLAYBOOK.md) |"
                )
                playbook_count += 1

        extras = list(cfg.get("extra_playbooks", []))
        if dept_name == "gstack-engineering":
            for extra_name in unassigned:
                extras.append((extra_name, "gstack-eng-manager", f"Additional upstream gstack `{extra_name}` workflow"))

        for src_name, owner_agent, when_to_use in extras:
            if render_playbook(repo_dir, refs_root, dept_name, src_name, owner_agent, version, repo_posix):
                extra_rows.append(
                    f"| `{src_name}` | `{owner_agent}` | {when_to_use} | [PLAYBOOK.md](references/{src_name}/PLAYBOOK.md) |"
                )
                playbook_count += 1

        primary_eco_n, total_eco_n = write_department_installed_skills(dept_name, refs_root, ecosystem_skills)

        employees_md = ", ".join(f"`{e}`" for e in cfg["employees"])
        desc_yaml = json.dumps(cfg["description"], ensure_ascii=False)
        extra_section = ""
        if extra_rows:
            extra_section = (
                "\n## Specialized / Platform-Specific Playbooks (On-Demand)\n\n"
                "| Workflow | Owning Employee | When to Use | Playbook |\n"
                "| :--- | :--- | :--- | :--- |\n"
                + "\n".join(extra_rows)
                + "\n"
            )

        extra_dept_note = ""
        if dept_name == "gstack-release-ops":
            extra_dept_note = (
                "\n## Active Native Safety Hooks (`hooks.json`)\n\n"
                "- **Destructive Command Guard (`careful`)**: Active by default on every `run_command` call "
                "(hard-denies root/drive wipes and force-pushes to `main`/`master`; prompts on destructive git/SQL/infra commands). "
                "Pause via `~/.gstack/careful-disabled`.\n"
                "- **Directory Edit Lock (`freeze` / `guard` / `unfreeze`)**: Enforced live on `write_file` and `edit_file` "
                "via `~/.gstack/freeze-dir.txt`.\n"
            )

        dept_skill_md = f"""---
name: {dept_name}
description: {desc_yaml}
---

# {cfg["title"]}

> **gstack `v{version}`** · **Department Employees:** {employees_md}  
> **Installed Ecosystem Skills:** [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) ({primary_eco_n} primary for this department · {total_eco_n} total available on this machine)  
> **Upstream Repo:** `{repo_posix}`

## How to Use This Department Skill

1. Identify which playbook below matches the Customer Requirement (never ask the Customer to pick a playbook manually).
2. Read **only** the matching `references/<playbook>/PLAYBOOK.md` (and any referenced checklist/section) via `read_file`.
3. **Leverage Installed Domain Skills:** Check [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) whenever the task touches a specialized framework, design system, cloud host, testing suite, or tool (e.g., `vercel-suite`, `figma-suite`, `design-suite`, `modern-web-guidance`, `chrome-devtools-suite`, `postman-suite`, `coderabbit-suite`, `auth0`, `semrush-suite`, `graphify`) and read that skill's `SKILL.md` on demand to elevate output quality.
4. Delegate execution to the owning employee via `invoke_subagent` (or follow the playbook directly if you are already running as that specialist).

## Core Department Playbooks (On-Demand Progressive Disclosure)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
{chr(10).join(core_rows)}
{extra_section}{extra_dept_note}"""
        (dept_dir / "SKILL.md").write_text(dept_skill_md, encoding="utf-8")
        dept_count += 1

    # Per-project persistent toggle slash commands: /deactivate-gstack and /activate-gstack
    script_posix = (plugin_dir / "scripts" / "gstack-project-mode.mjs").resolve().as_posix()

    deactivate_dir = skills_out / "deactivate-gstack"
    deactivate_dir.mkdir(parents=True, exist_ok=True)
    (deactivate_dir / "SKILL.md").write_text(
        f"""---
name: deactivate-gstack
description: "Deactivate gstack organization automation and automatic multi-agent delegation for the current project persistently until /activate-gstack is called. Use when the user runs /deactivate-gstack or asks to ignore/pause gstack in this project."
---

# Deactivate gstack Organization Mode (Current Project Only)

Deactivates gstack's automatic multi-agent organization workflow for the **current workspace only** and persists that setting across future sessions in `~/.gstack/disabled-projects.json` (other projects stay unaffected).

## Steps

1. Run the project-mode toggle script with the current workspace root path (if no workspace is active, pass the current working directory):
   ```powershell
   node "{script_posix}" deactivate "<WORKSPACE_ROOT>"
   ```
2. Confirm in one short line that gstack organization mode is **DEACTIVATED** for this project and will remain off in all future conversations here until the user runs `/activate-gstack` (calling any `/gstack-*` skill manually later will run as a one-shot skill only and will NOT re-enable org mode).
3. Immediately operate as standard Antigravity (no automatic `gstack-*` subagent spawning or department auto-routing) for the rest of this conversation and any follow-up task the user included in the same prompt.
""",
        encoding="utf-8",
    )

    activate_dir = skills_out / "activate-gstack"
    activate_dir.mkdir(parents=True, exist_ok=True)
    (activate_dir / "SKILL.md").write_text(
        f"""---
name: activate-gstack
description: "Re-activate gstack Autonomous Engineering Organization mode for the current project after it was deactivated with /deactivate-gstack. Use when the user runs /activate-gstack or asks to turn gstack back on for this project."
---

# Activate gstack Organization Mode (Current Project)

Re-enables gstack's automatic virtual engineering organization for the **current workspace** by removing it from `~/.gstack/disabled-projects.json`.

## Steps

1. Run the project-mode toggle script with the current workspace root path (if no workspace is active, pass the current working directory):
   ```powershell
   node "{script_posix}" activate "<WORKSPACE_ROOT>"
   ```
2. Confirm in one short line that gstack organization mode is **ACTIVE** again for this project (now and in future conversations).
3. Resume normal gstack Managing Director orchestration immediately for any task the user included in the same prompt.
""",
        encoding="utf-8",
    )
    dept_count += 2

    return dept_count, playbook_count, len(ecosystem_skills)


def pull_latest_repo(repo_dir: pathlib.Path) -> None:
    zip_url = "https://github.com/garrytan/gstack/archive/refs/heads/main.zip"
    tmp_zip = repo_dir.parent / "_gstack_update.zip"
    tmp_extract = repo_dir.parent / "_gstack_update_extract"
    print(f"Downloading {zip_url} ...")
    urllib.request.urlretrieve(zip_url, tmp_zip)
    shutil.rmtree(tmp_extract, ignore_errors=True)
    with zipfile.ZipFile(tmp_zip, "r") as zf:
        zf.extractall(tmp_extract)
    extracted_root = tmp_extract / "gstack-main"
    if not extracted_root.exists():
        raise RuntimeError("Unexpected archive structure from GitHub.")
    git_dir = repo_dir / ".git"
    tmp_git = repo_dir.parent / "_gstack_git_backup"
    if git_dir.exists():
        shutil.rmtree(tmp_git, ignore_errors=True)
        shutil.move(str(git_dir), str(tmp_git))
    shutil.rmtree(repo_dir, ignore_errors=True)
    shutil.move(str(extracted_root), str(repo_dir))
    if tmp_git.exists():
        shutil.move(str(tmp_git), str(repo_dir / ".git"))
    tmp_zip.unlink(missing_ok=True)
    shutil.rmtree(tmp_extract, ignore_errors=True)
    print(f"Updated {repo_dir} to version {(repo_dir / 'VERSION').read_text().strip()}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync all garrytan/gstack playbooks + installed Antigravity skills into 5 Department Skills."
    )
    parser.add_argument("--repo", type=pathlib.Path, default=DEFAULT_REPO)
    parser.add_argument("--plugin", type=pathlib.Path, default=DEFAULT_PLUGIN)
    parser.add_argument("--pull", action="store_true", help="Download latest main archive from GitHub before syncing.")
    args = parser.parse_args()

    if args.pull:
        pull_latest_repo(args.repo)
    if not args.repo.exists():
        print(f"Error: gstack repo not found at {args.repo}", file=sys.stderr)
        return 1

    skills_n, playbooks_n, eco_n = sync_department_skills(args.repo, args.plugin)
    print(
        f"Synced {skills_n} top-level skills (5 departments + 2 toggles), "
        f"{playbooks_n} upstream gstack playbooks, and {eco_n} installed Antigravity ecosystem skills "
        f"into {args.plugin / 'skills'}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
