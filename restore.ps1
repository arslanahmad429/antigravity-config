#Requires -Version 5.1
<#
.SYNOPSIS
    One-command restore for Antigravity global automation on a fresh Windows PC
    (or a friend's laptop): restores all plugins, gstack Autonomous Engineering Organization
    (10 employees, 5 departments, /deactivate-gstack & /activate-gstack, 3 Windows hooks,
    9-principle Manifesto), global rules, skills, hooks, scripts, and MCP templates.
.EXAMPLE
    .\restore.ps1
    .\restore.ps1 -SkipSecrets -SkipGstackPull -TargetHome "C:\Temp\SandboxHome"
#>
param(
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$SkipSecrets,
    [switch]$SkipGstackPull,
    [switch]$ConfigureGitHooks
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

foreach ($tool in @('python', 'node')) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        Write-Warning "'$tool' was not found on PATH. Install Python 3 and Node.js LTS so hooks and sync scripts work."
    }
}

$repoDir = $PSScriptRoot
$pyScript = Join-Path $repoDir "scripts\sync-backup.py"

$pyArgs = @($pyScript, "restore", "--repo", $repoDir, "--target-home", $TargetHome)
if ($SkipSecrets) { $pyArgs += "--skip-secrets" }
if ($SkipGstackPull) { $pyArgs += "--skip-gstack-pull" }

Write-Host "=== Restoring Antigravity global automation into $TargetHome ===" -ForegroundColor Cyan
python @pyArgs
if ($LASTEXITCODE -ne 0) {
    Write-Error "Restore failed (exit $LASTEXITCODE)."
    exit $LASTEXITCODE
}

if ($ConfigureGitHooks) {
    $hooksPath = (Join-Path $TargetHome ".gemini\git-hooks") -replace '\\', '/'
    git config --global core.hookspath $hooksPath
    Write-Host "Configured global git core.hookspath -> $hooksPath" -ForegroundColor Green
}

$agy = Get-Command agy -ErrorAction SilentlyContinue
$gstackPlugin = Join-Path $TargetHome ".gemini\config\plugins\gstack"
if ($agy -and (Test-Path $gstackPlugin)) {
    Write-Host "`nValidating restored gstack plugin with agy CLI..." -ForegroundColor Cyan
    & $agy.Source plugin validate $gstackPlugin --strict
}

Write-Host "`n=== Next Steps on a New Machine ===" -ForegroundColor Yellow
Write-Host "1. Open Antigravity and sign in to your Google account."
Write-Host "2. If you skipped any MCP keys during restore, add them in: $TargetHome\.gemini\config\mcp_config.json"
Write-Host "3. Re-sign in (1 click) to any OAuth plugins you use (Canva, Figma, Mobbin, Netlify, Postman, Railway, Semrush)."
Write-Host "4. Done! Your gstack Autonomous Engineering Organization + all plugins are active across every project."
