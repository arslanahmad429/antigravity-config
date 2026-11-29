---
name: activate-gstack
description: "Re-activate gstack Autonomous Engineering Organization mode for the current project after it was deactivated with /deactivate-gstack. Use when the user runs /activate-gstack or asks to turn gstack back on for this project."
---

# Activate gstack Organization Mode (Current Project)

Re-enables gstack's automatic virtual engineering organization for the **current workspace** by removing it from `~/.gstack/disabled-projects.json`.

## Steps

1. Run the project-mode toggle script with the current workspace root path (if no workspace is active, pass the current working directory):
   ```powershell
   node "{{HOME_POSIX}}/.gemini/config/plugins/gstack/scripts/gstack-project-mode.mjs" activate "<WORKSPACE_ROOT>"
   ```
2. Confirm in one short line that gstack organization mode is **ACTIVE** again for this project (now and in future conversations).
3. Resume normal gstack Managing Director orchestration immediately for any task the user included in the same prompt.
