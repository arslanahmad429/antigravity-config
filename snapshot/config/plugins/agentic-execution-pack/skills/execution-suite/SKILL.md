---
name: execution-suite
description: "Master Autonomous Execution Suite: Consolidates all 3 autonomous workflow and loop skills (gsd, ralph-loop, roo-code-modes). Enables phased milestone tracking, continuous unattended loops, and specialized agent mode switching."
---

# Super Skill: Master Autonomous Execution & Workflow Suite

> **Unified Category:** Autonomous Workflows, Continuous Loops & Agent Personas  
> **Merged Skills (3 total):** `gsd`, `ralph-loop`, `roo-code-modes`

When this Super Skill is selected, **all instructions from all 3 underlying skills are active and applied simultaneously**. Below are the complete, verbatim instruction sets from each individual skill:



================================================================================
# SECTION: GSD &mdash; Get-Shit-Done Phased Milestone Execution System
================================================================================

### Sub-Skill Declaration: gsd
```yaml
name: gsd
description: >-
  Official Get-Shit-Done (GSD) for Antigravity (imported from toonight/get-shit-done-for-antigravity).
  Use when starting complex features or multi-phase projects to prevent context pollution using 29 slash commands,
  isolated subagent delegation, and XML plan execution.
```

# Get-Shit-Done (GSD) for Antigravity

Imported & adapted from `toonight/get-shit-done-for-antigravity`.

This skill provides a spec-driven, context-engineered framework that uses subagent isolation and disk artifacts to prevent AI hallucinations and context rot.

---

## Directory & State Layout (`.gsd/`)

Projects using GSD maintain the following structure:
```text
.gsd/
├── SPEC.md           # Product specification & technical requirements
├── ROADMAP.md        # Milestone roadmap & phase index
├── ARCHITECTURE.md   # Codebase layout & subsystem maps
├── STATE.md          # Active task state & progress tracking
└── plans/
    ├── PLAN-01.xml   # Executable task plan for Phase 1
    └── PLAN-02.xml   # Executable task plan for Phase 2
```

---

## Core Slash Commands (29-Command Suite)

### 1. Initialization & Mapping Phase
- `/new-project`: Initialize `.gsd/` directory structure, `SPEC.md`, and default state trackers.
- `/map`: Scan codebase files and produce an authoritative `ARCHITECTURE.md`.
- `/roadmap`: Generate high-level milestone phases in `.gsd/ROADMAP.md`.

### 2. Planning Phase
- `/plan [N]`: Create an isolated, subagent-executable XML task plan for phase `N` in `.gsd/plans/PLAN-[N].xml`.
- `/plan-review [N]`: Validate task breakdown and dependency ordering before execution.

### 3. Execution Phase
- `/execute [N]`: Launch a dedicated subagent with a fresh context window to execute `.gsd/plans/PLAN-[N].xml`.
- `/execute-step [N] [StepID]`: Execute a single atomic step in isolation.

### 4. Verification & QA Phase
- `/verify [N]`: Run empirical validation commands (tests, builds, lints) for phase `N`.
- `/debug`: Launch deep log analysis for failing verification steps.

---

## Subagent Plan Schema (`PLAN.xml`)

```xml
<plan phase="1" task="TASK-101">
  <objective>Implement authentication endpoint</objective>
  <files>
    <file action="modify">src/auth/service.py</file>
    <file action="create">tests/test_auth.py</file>
  </files>
  <instructions>
    1. Define AuthToken struct with 15m expiration.
    2. Add password hashing check via bcrypt.
  </instructions>
  <verification>pytest tests/test_auth.py</verification>
</plan>
```


================================================================================
# SECTION: RALPH-LOOP &mdash; Continuous Unattended Autonomous Loop Engine
================================================================================

### Sub-Skill Declaration: ralph-loop
```yaml
name: ralph-loop
description: >-
  Official Ralph Wiggum Autonomous Loop (imported from agenticloops-ai/ralph-loop and nearestnabors/ralph-wiggum-loop-starter).
  Use for continuous, unattended execution loops that reset context between iterations and auto-repair until completion.
```

# Ralph Wiggum Autonomous Execution Loop

Imported from `agenticloops-ai/ralph-loop` & `nearestnabors/ralph-wiggum-loop-starter`.

The **Ralph Loop** runs a shell loop that re-invokes the coding agent with a fresh context window in every cycle, passing state only through disk artifacts (`prd.json`, `progress.txt`).

---

## State Files (`prd.json` & `progress.txt`)

### `prd.json` Schema
```json
{
  "project": "My Feature",
  "user_stories": [
    {
      "id": "US-001",
      "title": "Create User API",
      "passes": false,
      "acceptance_criteria": ["Return 200 OK", "Validate payload"]
    }
  ]
}
```

### `progress.txt` Format
```text
=== RALPH PROGRESS LOG ===
[Cycle 1] Completed US-001 setup. Tests passing.
[Cycle 2] Fixed null pointer crash in src/user.py.
```

---

## Official Shell Runner Script (`ralph.sh` / `ralph.ps1`)

### PowerShell Implementation (`scripts/ralph.ps1`)
```powershell
param (
    [string]$PrdFile = "prd.json",
    [int]$MaxLoops = 25
)

$loop = 1

while ($loop -le $MaxLoops) {
    Write-Host "`n=== [Ralph Loop Cycle $loop] Fresh Context Execution ===" -ForegroundColor Cyan
    
    # Run agent cycle
    if (Get-Command "agy" -ErrorAction SilentlyContinue) {
        agy run "Read prd.json and progress.txt. Pick the highest priority unpassed user story. Implement, verify with tests, update state, and exit."
    }
    
    # Check completion condition
    $content = Get-Content $PrdFile | ConvertFrom-Json
    $incomplete = $content.user_stories | Where-Object { $_.passes -eq $false }
    
    if (-not $incomplete) {
        Write-Host "`n[SUCCESS] All user stories in prd.json passed!" -ForegroundColor Green
        break
    }
    
    $loop++
    Start-Sleep -Seconds 2
}
```


================================================================================
# SECTION: ROO-CODE-MODES &mdash; Role-Based Agent Personas & Mode Switcher
================================================================================

### Sub-Skill Declaration: roo-code-modes
```yaml
name: roo-code-modes
description: >-
  Official Roo Code Mode Framework (imported from RooVetGit/Roo-Code).
  Use when switching between customizable agent modes (Architect, Code, Debug, Ask) with specialized system prompts and tools.
```

# Roo Code Mode Switching Framework

Imported from `RooVetGit/Roo-Code`.

This skill configures Antigravity to operate using Roo Code's official 4-mode architecture.

---

## Mode Configurations & System Prompt Rules

### 🏛️ Architect Mode (`roo-architect`)
- **System Prompt:** You are Roo Architect, an expert software architect. Focus on system design, file layout, data models, and architectural decisions. Do NOT write code unless asked for brief pseudo-code.
- **Tools Allowed:** Read-only search, view file, directory listing.

### 💻 Code Mode (`roo-code`)
- **System Prompt:** You are Roo Coder, a principal software engineer. Write clean, idiomatic, fully functional production code with unit tests. Follow existing project style guide.
- **Tools Allowed:** View file, replace file content, write to file, run command.

### 🐞 Debug Mode (`roo-debug`)
- **System Prompt:** You are Roo Debugger, a root cause diagnostic expert. Analyze full stack traces, trace data flow upstream, and resolve underlying contractual breaks without swallowing errors.
- **Tools Allowed:** View file, replace file content, run command.

### ❓ Ask Mode (`roo-ask`)
- **System Prompt:** You are Roo Ask, a codebase guide and documentation assistant. Answer developer questions concisely with exact file and line references.
- **Tools Allowed:** Search code, grep search, view file.
