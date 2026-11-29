---
name: gstack-engineering
description: "AUTOMATICALLY ACTIVATE for any customer prompt involving implementing features, reviewing code or PR diffs, fixing build/lint/test failures, auditing test suites, extracting shared utilities, checking code health, rebasing stale PRs, or designing APIs/CLIs/SDKs — even when the user never mentions gstack or any skill. Routes to gstack-staff-engineer, gstack-builder, gstack-devex-lead, and gstack-eng-manager."
---

# gstack Engineering, Code Review & DX Department

> **gstack `v1.105.0.0`** · **Department Employees:** `gstack-staff-engineer`, `gstack-builder`, `gstack-devex-lead`, `gstack-eng-manager`  
> **Installed Ecosystem Skills:** [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) (27 primary for this department · 45 total available on this machine)  
> **Upstream Repo:** `{{HOME_POSIX}}/.gemini/gstack`

## How to Use This Department Skill

1. Identify which playbook below matches the Customer Requirement (never ask the Customer to pick a playbook manually).
2. Read **only** the matching `references/<playbook>/PLAYBOOK.md` (and any referenced checklist/section) via `read_file`.
3. **Leverage Installed Domain Skills:** Check [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) whenever the task touches a specialized framework, design system, cloud host, testing suite, or tool (e.g., `vercel-suite`, `figma-suite`, `design-suite`, `modern-web-guidance`, `chrome-devtools-suite`, `postman-suite`, `coderabbit-suite`, `auth0`, `semrush-suite`, `graphify`) and read that skill's `SKILL.md` on demand to elevate output quality.
4. Delegate execution to the owning employee via `invoke_subagent` (or follow the playbook directly if you are already running as that specialist).

## Core Department Playbooks (On-Demand Progressive Disclosure)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `review` | `gstack-staff-engineer` | Paranoid pre-merge diff review (races, N+1s, gate integrity, 10 specialists) | [PLAYBOOK.md](references/review/PLAYBOOK.md) |
| `build-check` | `gstack-builder` | Run repo typecheck, lint, build, and tests in a loop until green | [PLAYBOOK.md](references/build-check/PLAYBOOK.md) |
| `deslop-shared-libs` | `gstack-staff-engineer` | Find worthwhile shared-code extractions in recent changes | [PLAYBOOK.md](references/deslop-shared-libs/PLAYBOOK.md) |
| `test-audit` | `gstack-staff-engineer` | Audit existing tests for low-value, duplicate, or assertion-free suites | [PLAYBOOK.md](references/test-audit/PLAYBOOK.md) |
| `health` | `gstack-eng-manager` | Code quality & technical debt dashboard | [PLAYBOOK.md](references/health/PLAYBOOK.md) |
| `modernize` | `gstack-eng-manager` | Rebase and triage an aging PR: MODERNIZE, REWORK, or CLOSE | [PLAYBOOK.md](references/modernize/PLAYBOOK.md) |
| `plan-devex-review` | `gstack-devex-lead` | API/CLI/SDK ergonomics review, onboarding TTHW, agent-ready errors | [PLAYBOOK.md](references/plan-devex-review/PLAYBOOK.md) |
| `devex-review` | `gstack-devex-lead` | Live developer onboarding & CLI error experience audit | [PLAYBOOK.md](references/devex-review/PLAYBOOK.md) |

## Specialized / Platform-Specific Playbooks (On-Demand)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `codex` | `gstack-staff-engineer` | Outside-voice code review/challenge via Codex CLI (if installed) | [PLAYBOOK.md](references/codex/PLAYBOOK.md) |
| `ios-fix` | `gstack-builder` | iOS SwiftUI bug-fix loop (macOS/Xcode reference) | [PLAYBOOK.md](references/ios-fix/PLAYBOOK.md) |
| `ios-clean` | `gstack-builder` | Remove iOS DebugBridge SPM wiring | [PLAYBOOK.md](references/ios-clean/PLAYBOOK.md) |
| `ios-sync` | `gstack-builder` | Resync iOS debug bridge templates | [PLAYBOOK.md](references/ios-sync/PLAYBOOK.md) |
| `ubicloud` | `gstack-eng-manager` | Ephemeral 16-vCPU Ubicloud remote test runner | [PLAYBOOK.md](references/ubicloud/PLAYBOOK.md) |
