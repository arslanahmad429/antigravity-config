# Autonomous Engineering Organization (`gstack` Manifesto — Quota-Safe Edition)

Global always-on Antigravity plugin running **[garrytan/gstack](https://github.com/garrytan/gstack)** (`v1.105.0`) across **every project**, engineered to protect your AI Pro quota while keeping full specialist rigor.

## Key Safeguards

- **Mandatory 1-Click Tier Picker (Ask First, Show Recommended):** Before starting any coding/feature/bug-fix task, Antigravity presents a 1-click tier choice with `(Recommended)` highlighted:
  - **Tier 0 — Direct Fast** (`0` subagents · ~5–10% quota)
  - **Tier 1 — Lean Single-Context Org** (`0` subagents · ~10–15% quota — wears gstack hats inside ONE shared context window)
  - **Tier 2 — Targeted Specialists** (`1–2` subagents max · ~20–30% quota — fed a compact Shared Context Brief)
  - **Tier 3 — Full Organization Sprint** (`3–5+` subagents · ~45–60%+ quota — reserved for greenfield/major builds)
- **Shared Context Brief Protocol:** Subagents NEVER re-scan the whole repository from scratch — Tier 0/1 runs inside Antigravity's single shared context window, and Tier 2/3 subagents read ONLY the Managing Director's Shared Context Brief + exact named files/diffs.
- **No Unrequested Unit Test Scaffolding:** Agents NEVER scaffold new test frameworks or write new unit test files unless you explicitly ask for tests.
- **On-Demand Department Playbooks:** The 5 department skills (`gstack-product`, `gstack-engineering`, `gstack-design`, `gstack-qa`, `gstack-release-ops` with 61 playbooks + 45 installed-skill catalogs) stay out of routine Tier 0/1 turns to prevent 60–85 KB playbook bloat.
- **Per-Project Persistent Toggles:** `/deactivate-gstack` and `/activate-gstack` backed by a native `SessionStart` hook (`~/.gstack/disabled-projects.json`).
- **Enforced Windows Safety Hooks:** `gstack-careful` (destructive command guard) + `gstack-freeze` (directory edit lock).

## Syncing Upstream Updates

```powershell
python {{HOME_WIN}}\.gemini\config\plugins\gstack\scripts\sync-gstack.py --pull
```
