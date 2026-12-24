<#
.SYNOPSIS
    Uninstall the advanced-seo-writer Agent Skill cleanly from compatible AI agents on Windows.
.DESCRIPTION
    Removes only the advanced-seo-writer directory after optionally creating a timestamped backup.
    Never modifies unrelated skills or configuration files.
#>
[CmdletBinding()]
param(
    [ValidateSet("all", "antigravity", "claude", "codex", "cursor", "copilot", "agents")]
    [string]$Target = "all",
    [string]$ProjectDir = "",
    [switch]$NoBackup,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$SkillName = "advanced-seo-writer"
$Timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$BackupRoot = Join-Path $HOME ".skill-backups\uninstall-$SkillName-$Timestamp"

if ($ProjectDir) {
    $ws = (Resolve-Path $ProjectDir).Path
    $candidates = @(
        [PSCustomObject]@{ Key = "agents";  Agent = "workspace:.agents"; Dest = "$ws\.agents\skills\$SkillName" },
        [PSCustomObject]@{ Key = "claude";  Agent = "workspace:.claude"; Dest = "$ws\.claude\skills\$SkillName" },
        [PSCustomObject]@{ Key = "cursor";  Agent = "workspace:.cursor"; Dest = "$ws\.cursor\skills\$SkillName" },
        [PSCustomObject]@{ Key = "copilot"; Agent = "workspace:.github"; Dest = "$ws\.github\skills\$SkillName" }
    )
} else {
    $candidates = @(
        [PSCustomObject]@{ Key = "antigravity"; Agent = "Antigravity (config)"; Dest = "$HOME\.gemini\config\skills\$SkillName" },
        [PSCustomObject]@{ Key = "antigravity"; Agent = "Antigravity (global)"; Dest = "$HOME\.gemini\antigravity\skills\$SkillName" },
        [PSCustomObject]@{ Key = "agents";      Agent = "Universal (.agents)";   Dest = "$HOME\.agents\skills\$SkillName" },
        [PSCustomObject]@{ Key = "claude";      Agent = "Claude Code";          Dest = "$HOME\.claude\skills\$SkillName" },
        [PSCustomObject]@{ Key = "codex";       Agent = "OpenAI Codex";         Dest = "$HOME\.codex\skills\$SkillName" },
        [PSCustomObject]@{ Key = "cursor";      Agent = "Cursor";               Dest = "$HOME\.cursor\skills\$SkillName" },
        [PSCustomObject]@{ Key = "copilot";     Agent = "GitHub Copilot";       Dest = "$HOME\.copilot\skills\$SkillName" }
    )
}

$Results = @()
foreach ($c in $candidates) {
    if ($Target -ne "all" -and $Target -ne $c.Key) { continue }
    if (-not (Test-Path $c.Dest)) { continue }
    if ($DryRun) {
        $Results += [PSCustomObject]@{ Agent = $c.Agent; Path = $c.Dest; Status = "DRY_RUN (would remove)" }
        continue
    }
    if (-not $NoBackup) {
        $SafeAgent = ($c.Agent -replace "[^a-zA-Z0-9_-]", "_")
        $BakDir = Join-Path $BackupRoot $SafeAgent
        New-Item -ItemType Directory -Force -Path $BakDir | Out-Null
        Copy-Item -Path $c.Dest -Destination (Join-Path $BakDir $SkillName) -Recurse -Force
    }
    Remove-Item -Path $c.Dest -Recurse -Force
    $Results += [PSCustomObject]@{ Agent = $c.Agent; Path = $c.Dest; Status = "removed" }
}

if ($Results.Count -eq 0) {
    Write-Output "No installed copies of $SkillName found for Target='$Target'."
} else {
    Write-Output "=== Uninstall Summary ($SkillName) ==="
    $Results | Format-Table -AutoSize
    if (-not $DryRun -and -not $NoBackup -and (Test-Path $BackupRoot)) {
        Write-Output "Backups saved to: $BackupRoot"
    }
}
exit 0
