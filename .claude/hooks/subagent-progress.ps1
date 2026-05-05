# subagent-progress.ps1
# Fires on SubagentStop and on the lead session's Stop events when an
# agent-team member finishes a turn. Filters on the three MDP role names
# (mdp-writer / mdp-reviewer / mdp-requirements-tracker); other agents are
# silent. Appends a timestamped line to .claude/logs/subagent-progress.log
# and emits a Windows toast (BurntToast preferred, MessageBox fallback).

param()

$ErrorActionPreference = 'SilentlyContinue'

$repoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$logDir   = Join-Path $repoRoot '.claude\logs'
$logFile  = Join-Path $logDir 'subagent-progress.log'

if (-not (Test-Path $logDir)) {
    New-Item -ItemType Directory -Path $logDir -Force | Out-Null
}

# Read the JSON payload Claude Code pipes to stdin
$raw = [Console]::In.ReadToEnd()
if ([string]::IsNullOrWhiteSpace($raw)) { exit 0 }

try {
    $payload = $raw | ConvertFrom-Json
} catch {
    "$(Get-Date -Format 's') [error] could not parse payload: $($_.Exception.Message)" |
        Add-Content -Path $logFile -Encoding utf8
    exit 0
}

# The hook payload's shape varies between SubagentStop and Stop. Look for
# common fields that name the agent / subagent.
$candidates = @(
    $payload.agent_name,
    $payload.subagent_type,
    $payload.subagent_name,
    $payload.agent,
    $payload.name,
    $payload.role,
    ($payload.subagent | ForEach-Object { $_.name }),
    ($payload.metadata | ForEach-Object { $_.agent_name })
) | Where-Object { $_ }

$tracked = @('mdp-writer', 'mdp-reviewer', 'mdp-requirements-tracker')
$role    = $candidates | Where-Object { $tracked -contains $_ } | Select-Object -First 1

if (-not $role) { exit 0 }  # not one of ours — stay silent

$timestamp = Get-Date -Format 's'
$line      = "$timestamp $role finished"
$line | Add-Content -Path $logFile -Encoding utf8

# Toast: BurntToast if installed, else log-only (no modal popup on the main thread).
if (Get-Module -ListAvailable -Name BurntToast) {
    Import-Module BurntToast
    New-BurntToastNotification -Text 'MDP team', "$role finished"
}
