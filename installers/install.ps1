<#
.SYNOPSIS
    Install or upgrade the advanced-seo-writer Agent Skill across compatible AI agents on Windows.
.DESCRIPTION
    Detects installed compatible agents (Antigravity, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Universal .agents),
    backs up any existing installation, copies the skill cleanly without touching unrelated files, and validates each copy.
#>
[CmdletBinding()]
param(
    [ValidateSet("all", "antigravity", "claude", "codex", "cursor", "copilot", "agents")]
    [string]$Target = "all",
    [string]$ProjectDir = "",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SourceSkill = Join-Path $RepoRoot "skills\advanced-seo-writer"
$Validator = Join-Path $SourceSkill "scripts\validate_skill.py"
$SkillName = "advanced-seo-writer"
$Timestamp = Get-Date -Format "yyyyMMdd-HHmmss"

if (-not (Test-Path $SourceSkill)) {
    throw "Source skill directory not found: $SourceSkill"
}

function Get-InstallTargets {
    param([string]$Selected, [string]$Workspace)
    $list = @()
    if ($Workspace) {
        $ws = (Resolve-Path $Workspace).Path
        $map = @{
            "agents"      = (Join-Path $ws ".agents\skills")
            "antigravity" = (Join-Path $ws ".agents\skills")
            "claude"      = (Join-Path $ws ".claude\skills")
            "cursor"      = (Join-Path $ws ".cursor\skills")
            "copilot"     = (Join-Path $ws ".github\skills")
            "codex"       = (Join-Path $ws ".agents\skills")
        }
        if ($Selected -eq "all") {
            foreach ($k in @("agents", "claude", "cursor", "copilot")) {
                $list += [PSCustomObject]@{ Agent = "workspace:$k"; Root = $map[$k] }
            }
        } else {
            $list += [PSCustomObject]@{ Agent = "workspace:$Selected"; Root = $map[$Selected] }
        }
        return $list
    }

    $candidates = @(
        [PSCustomObject]@{ Key = "antigravity"; Agent = "Antigravity (config)"; Detect = "$HOME\.gemini\config"; Root = "$HOME\.gemini\config\skills" },
        [PSCustomObject]@{ Key = "antigravity"; Agent = "Antigravity (global)"; Detect = "$HOME\.gemini\antigravity"; Root = "$HOME\.gemini\antigravity\skills" },
        [PSCustomObject]@{ Key = "agents";      Agent = "Universal (.agents)";   Detect = "$HOME\.agents"; Root = "$HOME\.agents\skills" },
        [PSCustomObject]@{ Key = "claude";      Agent = "Claude Code";          Detect = "$HOME\.claude"; Root = "$HOME\.claude\skills" },
        [PSCustomObject]@{ Key = "codex";       Agent = "OpenAI Codex";         Detect = "$HOME\.codex";  Root = "$HOME\.codex\skills" },
        [PSCustomObject]@{ Key = "cursor";      Agent = "Cursor";               Detect = "$HOME\.cursor"; Root = "$HOME\.cursor\skills" },
        [PSCustomObject]@{ Key = "copilot";     Agent = "GitHub Copilot";       Detect = "$HOME\.copilot"; Root = "$HOME\.copilot\skills" }
    )
    foreach ($c in $candidates) {
        if (($Selected -eq "all" -or $Selected -eq $c.Key) -and (Test-Path $c.Detect)) {
            $list += [PSCustomObject]@{ Agent = $c.Agent; Root = $c.Root }
        }
    }
    return $list
}

$Targets = Get-InstallTargets -Selected $Target -Workspace $ProjectDir
if ($Targets.Count -eq 0) {
    Write-Output "No matching agent directories detected for Target='$Target'."
    exit 0
}

$PythonCmd = Get-Command python -ErrorAction SilentlyContinue
$BackupRoot = Join-Path $HOME ".skill-backups\$SkillName-$Timestamp"
$Results = @()

foreach ($t in $Targets) {
    $Dest = Join-Path $t.Root $SkillName
    $Action = "installed"
    if ($DryRun) {
        $Results += [PSCustomObject]@{ Agent = $t.Agent; Destination = $Dest; Status = "DRY_RUN (would install)"; Validation = "SKIPPED" }
        continue
    }

    New-Item -ItemType Directory -Force -Path $t.Root | Out-Null
    if (Test-Path $Dest) {
        $SafeAgent = ($t.Agent -replace "[^a-zA-Z0-9_-]", "_")
        $BakDir = Join-Path $BackupRoot $SafeAgent
        New-Item -ItemType Directory -Force -Path $BakDir | Out-Null
        Copy-Item -Path $Dest -Destination (Join-Path $BakDir $SkillName) -Recurse -Force
        Remove-Item -Path $Dest -Recurse -Force
        $Action = "upgraded (backup created)"
    }

    Copy-Item -Path $SourceSkill -Destination $Dest -Recurse -Force

    $ValStatus = "SKIPPED (python not found)"
    if ($PythonCmd) {
        & $PythonCmd.Source $Validator --skill-dir $Dest | Out-Null
        if ($LASTEXITCODE -eq 0) {
            $ValStatus = "PASS"
        } else {
            $ValStatus = "FAIL"
        }
    }
    $Results += [PSCustomObject]@{ Agent = $t.Agent; Destination = $Dest; Status = $Action; Validation = $ValStatus }
}

Write-Output "=== Installation Summary ($SkillName) ==="
$Results | Format-Table -AutoSize
if (-not $DryRun -and (Test-Path $BackupRoot)) {
    Write-Output "Existing installations backed up to: $BackupRoot"
}
$Failed = $Results | Where-Object { $_.Validation -eq "FAIL" }
if ($Failed) { exit 1 }
exit 0
