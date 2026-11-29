# gstack Playbook: `guard` (`v1.105.0.0`)

> **Department:** `gstack-release-ops` · **Owning Employee:** `gstack-security-warden`  
> **Antigravity Tools:** `ask_question` (AskUserQuestion), `run_command` (Bash), `read_file` (Read), `write_file` (Write), `edit_file` (Edit), `invoke_subagent` (Agent / `browser` subagent), `AGENTS.md` (CLAUDE.md).

## Antigravity Native Enforcement (Active on Windows/macOS/Linux)

Activates **both** native Antigravity `PreToolUse` safety hooks simultaneously:
1. Ensures destructive command guardrails are active (deletes `~/.gstack/careful-disabled` if present).
2. Locks `write_file` / `edit_file` to the chosen directory by writing its resolved absolute path to `~/.gstack/freeze-dir.txt`.

---

# /guard — Full Safety Mode

Activates both destructive command warnings and directory-scoped edit restrictions.
This is the combination of `/careful` + `/freeze` in a single command.

**Dependency note:** This skill references hook scripts from the sibling `/careful`
and `/freeze` skill directories. Both must be installed (they are installed together
by the gstack setup script).

```bash
GSTACK_STATE_ROOT=$({{HOME_POSIX}}/.gemini/gstack/bin/gstack-paths --get GSTACK_STATE_ROOT); : "${GSTACK_STATE_ROOT:?gstack-paths failed; reinstall with ./setup or /gstack-upgrade}"
mkdir -p "$GSTACK_STATE_ROOT"/analytics
echo '{"skill":"guard","ts":"'$(date -u +%Y-%m-%dT%H:%M:%SZ)'","repo":"'$(basename "$(git rev-parse --show-toplevel 2>/dev/null)" 2>/dev/null || echo "unknown")'"}'  >> "$GSTACK_STATE_ROOT"/analytics/skill-usage.jsonl 2>/dev/null || true
```

## Setup

Ask the user which directory to restrict edits to. Use ask_question:

- Question: "Guard mode: which directory should edits be restricted to? Destructive command warnings are always on. Files outside the chosen path will be blocked from editing."
- Text input (not multiple choice) — the user types a path.

Once the user provides a directory path:

Set the user-selected boundary with the shared writer, which resolves a physical absolute path and serializes replacement with investigation cleanup:
```bash
bash "{{HOME_POSIX}}/.gemini/gstack/freeze/bin/freeze-state.sh" set "<user-provided-path>"
```

On helper failure, do not claim the boundary is active. Preserve the state and report recovery; never bypass the shared writer with a direct write or deletion.

Tell the user:
- "**Guard mode active.** Two protections are now running:"
- "1. **Destructive command guard** — rm -rf, DROP TABLE, force-push, etc. warn before executing (overridable); catastrophic shapes (recursive delete of /, ~ or a system folder, force-push to main or the default branch, wiping a disk) are hard-denied"
- "2. **Edit boundary** — file edits restricted to `<path>/`. Edits outside this directory are blocked."
- "To remove the persistent edit boundary, run `/unfreeze`. Ending the session stops its hooks but does not delete that boundary."

## What's protected

See `/careful` for the full list of destructive command patterns and safe exceptions.
See `/freeze` for how edit boundary enforcement works.
