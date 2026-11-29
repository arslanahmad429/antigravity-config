# Autonomous Engineering Organization (`gstack` Manifesto)

Global always-on Antigravity plugin running **[garrytan/gstack](https://github.com/garrytan/gstack)** (`v1.105.0`) across **every project**, with dynamic tier-based subagent scaling and persistent per-project on/off controls.

## How It Works

- **Zero-Mention Default:** Antigravity acts as Managing Director, your prompt is the Customer Requirement, and all **9 gstack Manifesto principles** apply automatically without mentioning `gstack` or selecting skills.
- **Dynamic Subagent Scaling (Zero Over-Spawning):**
  - **Tier 0** (Q&A / typo / 1-line tweak): **0 subagents**
  - **Tier 1** (minor bug fix / 1–3 files): **0–1 subagent**
  - **Tier 2** (feature / UI / API / refactor): **2–4 targeted subagents** (only the roles actually touched)
  - **Tier 3** (greenfield / major multi-milestone build): **Full needed org** across 10 employees
- **Per-Project Persistent Toggle:**
  - `/deactivate-gstack` — persists this workspace in `~/.gstack/disabled-projects.json` so Antigravity runs in standard plain mode across all future conversations in this project (enforced automatically by a `SessionStart` hook; other projects stay active).
  - `/activate-gstack` — re-enables full gstack organization automation for this project.
- **5 Auto-Activating Department Skills** (41 on-demand playbooks inside `references/`) + **10 Native Employees** + **Enforced Windows Safety Hooks** (`careful`, `freeze`, `session-mode`).

## Syncing Upstream Updates

```powershell
python {{HOME_WIN}}\.gemini\config\plugins\gstack\scripts\sync-gstack.py --pull
```
