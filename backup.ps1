#Requires -Version 5.1
<#
.SYNOPSIS
    Back up your entire Antigravity global configuration (38 plugins, gstack organization,
    rules, skills, hooks, scripts, and zero-secret MCP templates) to this git repository.
.EXAMPLE
    .\backup.ps1                  # Refresh local snapshot only
    .\backup.ps1 -Push            # Refresh snapshot, commit changes, and push to origin
    .\backup.ps1 -Push -Message "Added new plugin"
#>
param(
    [switch]$Push,
    [string]$Message = "chore: sync Antigravity global automation snapshot"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$repoDir = $PSScriptRoot
$pyScript = Join-Path $repoDir "scripts\sync-backup.py"

# Ensure this backup repo always uses its local fail-closed pre-commit secret guard
if (Test-Path (Join-Path $repoDir ".git")) {
    git -C $repoDir config --local core.hooksPath .githooks
}

Write-Host "=== Backing up Antigravity global config (zero-secret mode) ===" -ForegroundColor Cyan
python $pyScript backup --repo $repoDir
if ($LASTEXITCODE -ne 0) {
    Write-Error "Backup aborted (exit $LASTEXITCODE). Nothing was committed or pushed."
    exit $LASTEXITCODE
}

if ($Push) {
    Push-Location $repoDir
    try {
        git add -A
        $status = git status --porcelain
        if (-not $status) {
            Write-Host "No changes since last backup." -ForegroundColor Green
            exit 0
        }
        git commit -m $Message
        git push -u origin main
        Write-Host "Backup committed and pushed cleanly to GitHub!" -ForegroundColor Green
    } finally {
        Pop-Location
    }
}
