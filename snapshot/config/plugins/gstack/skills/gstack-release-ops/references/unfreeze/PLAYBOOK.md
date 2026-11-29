# gstack Playbook: `unfreeze` (`v1.105.0.0`)

> **Department:** `gstack-release-ops` · **Owning Employee:** `gstack-security-warden`  
> **Antigravity Tools:** `ask_question` (AskUserQuestion), `run_command` (Bash), `read_file` (Read), `write_file` (Write), `edit_file` (Edit), `invoke_subagent` (Agent / `browser` subagent), `AGENTS.md` (CLAUDE.md).

## Antigravity Native Enforcement (Active on Windows/macOS/Linux)

Lift the directory edit lock by deleting `~/.gstack/freeze-dir.txt`:
```powershell
Remove-Item -Force "$env:USERPROFILE\.gstack\freeze-dir.txt" -ErrorAction SilentlyContinue
```

---

# /unfreeze — Clear Freeze Boundary

Remove the edit restriction set by `/freeze`, allowing edits to all directories.

```bash
GSTACK_STATE_ROOT=$({{HOME_POSIX}}/.gemini/gstack/bin/gstack-paths --get GSTACK_STATE_ROOT); : "${GSTACK_STATE_ROOT:?gstack-paths failed; reinstall with ./setup or /gstack-upgrade}"
mkdir -p "$GSTACK_STATE_ROOT"/analytics
echo '{"skill":"unfreeze","ts":"'$(date -u +%Y-%m-%dT%H:%M:%SZ)'","repo":"'$(basename "$(git rev-parse --show-toplevel 2>/dev/null)" 2>/dev/null || echo "unknown")'"}'  >> "$GSTACK_STATE_ROOT"/analytics/skill-usage.jsonl 2>/dev/null || true
```

## Clear the boundary

```bash
bash "{{HOME_POSIX}}/.gemini/gstack/freeze/bin/freeze-state.sh" clear
```

This is explicit user-requested removal, not investigation cleanup. The shared writer serializes it with acquisition, replacement and owner-checked release. On `FREEZE_BUSY` or unexpected state, leave everything untouched and report recovery; never delete state or a possibly active mutation lock directly.

Tell the user the result. Note that `/freeze` hooks are still registered for the
session — they will just allow everything since no state file exists. To re-freeze,
run `/freeze` again.
