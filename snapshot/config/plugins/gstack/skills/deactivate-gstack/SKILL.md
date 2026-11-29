---
name: deactivate-gstack
description: "Deactivate gstack organization automation and automatic multi-agent delegation for the current project persistently until /activate-gstack is called. Use when the user runs /deactivate-gstack or asks to ignore/pause gstack in this project."
---

# Deactivate gstack Organization Mode (Current Project Only)

Deactivates gstack's automatic multi-agent organization workflow for the **current workspace only** and persists that setting across future sessions in `~/.gstack/disabled-projects.json` (other projects stay unaffected).

## Steps

1. Run the project-mode toggle script with the current workspace root path (if no workspace is active, pass the current working directory):
   ```powershell
   node "{{HOME_POSIX}}/.gemini/config/plugins/gstack/scripts/gstack-project-mode.mjs" deactivate "<WORKSPACE_ROOT>"
   ```
2. Confirm in one short line that gstack organization mode is **DEACTIVATED** for this project and will remain off in all future conversations here until the user runs `/activate-gstack` (calling any `/gstack-*` skill manually later will run as a one-shot skill only and will NOT re-enable org mode).
3. Immediately operate as standard Antigravity (no automatic `gstack-*` subagent spawning or department auto-routing) for the rest of this conversation and any follow-up task the user included in the same prompt.
