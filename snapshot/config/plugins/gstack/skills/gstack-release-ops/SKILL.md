---
name: gstack-release-ops
description: "AUTOMATICALLY ACTIVATE for any customer prompt involving shipping PRs, releases, merges, deployments, post-deploy canary checks, documentation audits or authoring, architecture diagrams, recording project learnings, OWASP/STRIDE security audits, or safety/edit-lock guardrails — even when the user never mentions gstack or any skill. Owned by gstack-release-engineer, gstack-security-warden, and gstack-tech-writer."
---

# gstack Release, Docs, Security & Safety Department

> **gstack `v1.105.0.0`** · **Department Employees:** `gstack-release-engineer`, `gstack-security-warden`, `gstack-tech-writer`  
> **Installed Ecosystem Skills:** [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) (16 primary for this department · 45 total available on this machine)  
> **Upstream Repo:** `{{HOME_POSIX}}/.gemini/gstack`

## How to Use This Department Skill

1. Identify which playbook below matches the Customer Requirement (never ask the Customer to pick a playbook manually).
2. Read **only** the matching `references/<playbook>/PLAYBOOK.md` (and any referenced checklist/section) via `read_file`.
3. **Leverage Installed Domain Skills:** Check [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) whenever the task touches a specialized framework, design system, cloud host, testing suite, or tool (e.g., `vercel-suite`, `figma-suite`, `design-suite`, `modern-web-guidance`, `chrome-devtools-suite`, `postman-suite`, `coderabbit-suite`, `auth0`, `semrush-suite`, `graphify`) and read that skill's `SKILL.md` on demand to elevate output quality.
4. Delegate execution to the owning employee via `invoke_subagent` (or follow the playbook directly if you are already running as that specialist).

## Core Department Playbooks (On-Demand Progressive Disclosure)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `ship` | `gstack-release-engineer` | Sync main, run tests, check review/doc gates, bump version/changelog, open PR | [PLAYBOOK.md](references/ship/PLAYBOOK.md) |
| `land-and-deploy` | `gstack-release-engineer` | Merge PR, wait for CI & deploy, verify production health | [PLAYBOOK.md](references/land-and-deploy/PLAYBOOK.md) |
| `setup-deploy` | `gstack-release-engineer` | Configure deployment platform, production URL, and deploy commands | [PLAYBOOK.md](references/setup-deploy/PLAYBOOK.md) |
| `landing-report` | `gstack-release-engineer` | Read-only ship queue & version readiness dashboard | [PLAYBOOK.md](references/landing-report/PLAYBOOK.md) |
| `canary` | `gstack-release-engineer` | Post-deploy monitoring loop for console errors, latency, and failures | [PLAYBOOK.md](references/canary/PLAYBOOK.md) |
| `document-release` | `gstack-tech-writer` | Audit and update project docs to match shipped changes | [PLAYBOOK.md](references/document-release/PLAYBOOK.md) |
| `document-generate` | `gstack-tech-writer` | Generate missing Tutorial/How-To/Reference/Explanation docs (Diataxis) | [PLAYBOOK.md](references/document-generate/PLAYBOOK.md) |
| `diagram` | `gstack-tech-writer` | Create Mermaid and Excalidraw architecture diagrams from English | [PLAYBOOK.md](references/diagram/PLAYBOOK.md) |
| `learn` | `gstack-tech-writer` | View, search, add, or prune persistent cross-session project learnings | [PLAYBOOK.md](references/learn/PLAYBOOK.md) |
| `write-skill` | `gstack-tech-writer` | Author or tighten an agent skill cleanly without bloat | [PLAYBOOK.md](references/write-skill/PLAYBOOK.md) |
| `careful` | `gstack-security-warden` | Destructive command safety guardrails (enforced via PreToolUse hook) | [PLAYBOOK.md](references/careful/PLAYBOOK.md) |
| `freeze` | `gstack-security-warden` | Lock write_file/edit_file to one directory (enforced via PreToolUse hook) | [PLAYBOOK.md](references/freeze/PLAYBOOK.md) |
| `guard` | `gstack-security-warden` | Full safety mode: activate both careful + directory freeze | [PLAYBOOK.md](references/guard/PLAYBOOK.md) |
| `unfreeze` | `gstack-security-warden` | Remove active directory freeze lock | [PLAYBOOK.md](references/unfreeze/PLAYBOOK.md) |

## Specialized / Platform-Specific Playbooks (On-Demand)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `make-pdf` | `gstack-tech-writer` | Markdown to publication-quality PDF / HTML / DOCX workflow | [PLAYBOOK.md](references/make-pdf/PLAYBOOK.md) |
| `setup-gbrain` | `gstack-tech-writer` | Optional GBrain persistent knowledge base onboarding | [PLAYBOOK.md](references/setup-gbrain/PLAYBOOK.md) |
| `sync-gbrain` | `gstack-tech-writer` | Sync codebase into GBrain knowledge base | [PLAYBOOK.md](references/sync-gbrain/PLAYBOOK.md) |
| `gstack-upgrade` | `gstack-release-engineer` | Upstream gstack upgrade reference (or run sync-gstack.py --pull) | [PLAYBOOK.md](references/gstack-upgrade/PLAYBOOK.md) |

## Active Native Safety Hooks (`hooks.json`)

- **Destructive Command Guard (`careful`)**: Active by default on every `run_command` call (hard-denies root/drive wipes and force-pushes to `main`/`master`; prompts on destructive git/SQL/infra commands). Pause via `~/.gstack/careful-disabled`.
- **Directory Edit Lock (`freeze` / `guard` / `unfreeze`)**: Enforced live on `write_file` and `edit_file` via `~/.gstack/freeze-dir.txt`.
