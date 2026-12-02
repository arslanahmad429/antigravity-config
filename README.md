# Antigravity Global Automation & gstack Organization Backup

Portable, **zero-secret** backup and 1-command restore kit for Google Antigravity — safe to store in a private GitHub repo **and** share directly with friends or teammates.

## What Gets Restored Automatically

1. **gstack Autonomous Engineering Organization (`plugins/gstack`)** — 100% of the custom workflow:
   - **Always-on 9-Principle gstack Manifesto** (`rules/AGENTS.md`, lean ~1.4k tokens) with **dynamic Tier 0–3 subagent budgets** (0 subagents on typos/Q&A, 0–1 on minor fixes, 2–4 targeted on features, full org on greenfield builds)
   - **10 Native Specialist Employee Agents** (`gstack-ceo`, `gstack-eng-manager`, `gstack-design-lead`, `gstack-devex-lead`, `gstack-builder`, `gstack-staff-engineer`, `gstack-qa-lead`, `gstack-security-warden`, `gstack-release-engineer`, `gstack-tech-writer`)
   - **5 Auto-Activating Department Skills** (`gstack-product`, `gstack-engineering`, `gstack-design`, `gstack-qa`, `gstack-release-ops`) housing **all 61 upstream gstack playbooks** + live catalogs of all installed ecosystem skills
   - **Per-Project Persistent Toggles**: `/deactivate-gstack` and `/activate-gstack` (backed by a native `SessionStart` hook)
   - **Native Windows Safety Hooks**: `gstack-careful` (destructive command guard) + `gstack-freeze` (directory edit lock)
2. **All 26 Deduplicated Global Plugins** (`vercel-plugin`, `figma`, `canva`, `coderabbit`, `chrome-devtools`, `postman`, `auth0`, `google-cloud`, `design-suite`, `anti-slop`, `creative-portfolio`, `graphify`, etc.)
3. **Global Rules, Skills, Hooks, Scripts & Git Hooks** (`~/.gemini/config/{rules,skills,scripts,hooks.json}`, `~/.agents/skills`, `~/.gemini/git-hooks`)
4. **Zero-Secret MCP Server Templates** (`mcp_config.template.json` — all 6 unique global MCP servers + `vercel-plugin`'s Vercel MCP, with API keys scrubbed into `${PLACEHOLDER}` tokens)

---

## Restore on a New Windows PC (1 Command)

**Prerequisites:** [Antigravity](https://antigravity.google), Git, Node.js LTS, and Python 3.

```powershell
git clone https://github.com/arslanahmad429/antigravity-config.git "$env:USERPROFILE\.gemini\antigravity-config"
cd "$env:USERPROFILE\.gemini\antigravity-config"
powershell -ExecutionPolicy Bypass -File .\restore.ps1
```

During restore, you will be prompted once for optional API keys (`STITCH_API_KEY`, `GITHUB_PERSONAL_ACCESS_TOKEN`, `GOOGLE_DEV_KNOWLEDGE_API_KEY`, `VERCEL_TOKEN`) — press Enter to skip any you don't use. The script automatically rewrites all paths to your Windows username, downloads `garrytan/gstack` into `~/.gemini/gstack`, syncs all 61 playbooks + installed skill indexes, and validates the `gstack` plugin.

*(Pass `-ConfigureGitHooks` if you also want global `core.hookspath` wired automatically.)*

## Sync New Changes Anytime (Backup)

Whenever you install new plugins, tweak rules, or update gstack:

```powershell
cd "$env:USERPROFILE\.gemini\antigravity-config"
.\backup.ps1 -Push
```

`backup.ps1` automatically scrubs any MCP secrets, parameterizes your Windows user path into `{{HOME_POSIX}}`, runs a fail-closed secret scanner (aborts if any key is detected), commits, and pushes cleanly.
