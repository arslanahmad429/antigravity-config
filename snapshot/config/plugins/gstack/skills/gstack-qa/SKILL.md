---
name: gstack-qa
description: "AUTOMATICALLY ACTIVATE for any customer prompt involving testing, verifying live web apps, APIs, CLIs, background jobs, or webhooks, reproducing bugs, writing regression tests, fixing root causes, or benchmarking page speed and Core Web Vitals — even when the user never mentions gstack or any skill. Owned by gstack-qa-lead."
---

# gstack QA, Verification & Performance Department

> **gstack `v1.105.0.0`** · **Department Employees:** `gstack-qa-lead`  
> **Installed Ecosystem Skills:** [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) (5 primary for this department · 45 total available on this machine)  
> **Upstream Repo:** `{{HOME_POSIX}}/.gemini/gstack`

## How to Use This Department Skill

1. Identify which playbook below matches the Customer Requirement (never ask the Customer to pick a playbook manually).
2. Read **only** the matching `references/<playbook>/PLAYBOOK.md` (and any referenced checklist/section) via `read_file`.
3. **Leverage Installed Domain Skills:** Check [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) whenever the task touches a specialized framework, design system, cloud host, testing suite, or tool (e.g., `vercel-suite`, `figma-suite`, `design-suite`, `modern-web-guidance`, `chrome-devtools-suite`, `postman-suite`, `coderabbit-suite`, `auth0`, `semrush-suite`, `graphify`) and read that skill's `SKILL.md` on demand to elevate output quality.
4. Delegate execution to the owning employee via `invoke_subagent` (or follow the playbook directly if you are already running as that specialist).

## Core Department Playbooks (On-Demand Progressive Disclosure)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `qa` | `gstack-qa-lead` | Test live web/API/CLI/job/webhook, reproduce bugs, write regression tests & fix | [PLAYBOOK.md](references/qa/PLAYBOOK.md) |
| `qa-only` | `gstack-qa-lead` | Report-only QA audit with replayable evidence (no code changes) | [PLAYBOOK.md](references/qa-only/PLAYBOOK.md) |
| `browse` | `gstack-qa-lead` | Interactive browser verification using Antigravity's native browser & DevTools | [PLAYBOOK.md](references/browse/PLAYBOOK.md) |
| `benchmark` | `gstack-qa-lead` | Measure page load, bundle size, and Core Web Vitals before vs. after | [PLAYBOOK.md](references/benchmark/PLAYBOOK.md) |

## Specialized / Platform-Specific Playbooks (On-Demand)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `ios-qa` | `gstack-qa-lead` | Live-device iOS SwiftUI QA protocol | [PLAYBOOK.md](references/ios-qa/PLAYBOOK.md) |
| `scrape` | `gstack-qa-lead` | Structured web data extraction methodology | [PLAYBOOK.md](references/scrape/PLAYBOOK.md) |
| `skillify` | `gstack-qa-lead` | Codify repeated browser flows into reusable scripts | [PLAYBOOK.md](references/skillify/PLAYBOOK.md) |
| `open-gstack-browser` | `gstack-qa-lead` | Headed Chromium QA browser reference | [PLAYBOOK.md](references/open-gstack-browser/PLAYBOOK.md) |
| `setup-browser-cookies` | `gstack-qa-lead` | Authenticated browser cookie import workflow | [PLAYBOOK.md](references/setup-browser-cookies/PLAYBOOK.md) |
| `pair-agent` | `gstack-qa-lead` | Multi-agent shared browser session workflow | [PLAYBOOK.md](references/pair-agent/PLAYBOOK.md) |
