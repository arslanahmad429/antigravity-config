---
name: gstack-product
description: "AUTOMATICALLY ACTIVATE for any customer prompt involving product ideation, brainstorming, scoping, architecture planning, writing specs, evaluating features, weekly retrospectives, or saving/resuming session context — even when the user never mentions gstack or any skill. Routes automatically to gstack-ceo and gstack-eng-manager with on-demand playbooks (office-hours, plan-ceo-review, plan-eng-review, autoplan, spec, eval-plan, retro)."
---

# gstack Product, Strategy & Planning Department

> **gstack `v1.105.0.0`** · **Department Employees:** `gstack-ceo`, `gstack-eng-manager`, `gstack-tech-writer`  
> **Installed Ecosystem Skills:** [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) (12 primary for this department · 45 total available on this machine)  
> **Upstream Repo:** `{{HOME_POSIX}}/.gemini/gstack`

## How to Use This Department Skill

1. Identify which playbook below matches the Customer Requirement (never ask the Customer to pick a playbook manually).
2. Read **only** the matching `references/<playbook>/PLAYBOOK.md` (and any referenced checklist/section) via `read_file`.
3. **Leverage Installed Domain Skills:** Check [INSTALLED_SKILLS.md](references/INSTALLED_SKILLS.md) whenever the task touches a specialized framework, design system, cloud host, testing suite, or tool (e.g., `vercel-suite`, `figma-suite`, `design-suite`, `modern-web-guidance`, `chrome-devtools-suite`, `postman-suite`, `coderabbit-suite`, `auth0`, `semrush-suite`, `graphify`) and read that skill's `SKILL.md` on demand to elevate output quality.
4. Delegate execution to the owning employee via `invoke_subagent` (or follow the playbook directly if you are already running as that specialist).

## Core Department Playbooks (On-Demand Progressive Disclosure)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `office-hours` | `gstack-ceo` | Brainstorm, reframe product idea, 6 YC forcing questions, write design doc | [PLAYBOOK.md](references/office-hours/PLAYBOOK.md) |
| `plan-ceo-review` | `gstack-ceo` | Challenge scope (Expansion / Hold / Reduction), find 10-star wedge | [PLAYBOOK.md](references/plan-ceo-review/PLAYBOOK.md) |
| `plan-eng-review` | `gstack-eng-manager` | Lock architecture, ASCII data-flow/state diagrams, edge cases, test matrix | [PLAYBOOK.md](references/plan-eng-review/PLAYBOOK.md) |
| `autoplan` | `gstack-ceo` | Automated end-to-end CEO -> Design -> DX -> Eng review pipeline | [PLAYBOOK.md](references/autoplan/PLAYBOOK.md) |
| `spec` | `gstack-ceo` | Turn vague intent into a precise 5-phase executable specification | [PLAYBOOK.md](references/spec/PLAYBOOK.md) |
| `eval-plan` | `gstack-eng-manager` | Preregister model evals with bars, decoys, dry run, and pilot budget | [PLAYBOOK.md](references/eval-plan/PLAYBOOK.md) |
| `retro` | `gstack-eng-manager` | Weekly engineering retrospective from git history and shipping trends | [PLAYBOOK.md](references/retro/PLAYBOOK.md) |
| `context-save` | `gstack-tech-writer` | Save structured working context for later resumption | [PLAYBOOK.md](references/context-save/PLAYBOOK.md) |
| `context-restore` | `gstack-tech-writer` | Restore previously saved session context cleanly | [PLAYBOOK.md](references/context-restore/PLAYBOOK.md) |

## Specialized / Platform-Specific Playbooks (On-Demand)

| Workflow | Owning Employee | When to Use | Playbook |
| :--- | :--- | :--- | :--- |
| `plan-tune` | `gstack-eng-manager` | Observational question-tuning and developer preference calibration | [PLAYBOOK.md](references/plan-tune/PLAYBOOK.md) |
| `benchmark-models` | `gstack-eng-manager` | Cross-model skill benchmarking workflow | [PLAYBOOK.md](references/benchmark-models/PLAYBOOK.md) |
| `captain` | `gstack-eng-manager` | Multi-lane crew controller methodology (Capy reference) | [PLAYBOOK.md](references/captain/PLAYBOOK.md) |
| `runaway-stopper` | `gstack-eng-manager` | Runaway agent spend/loop detection and rotation | [PLAYBOOK.md](references/runaway-stopper/PLAYBOOK.md) |
