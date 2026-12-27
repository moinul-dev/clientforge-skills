<#
.SYNOPSIS
  ClientForge installer for Windows — copies skills into your agent's
  skills folder. Existing skill folders are skipped unless -Force.
.EXAMPLE
  .\install.ps1 -Target claude
  .\install.ps1 -Target codex -Force
#>
param(
    [ValidateSet("claude", "codex")]
    [string]$Target = "claude",
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

$Dest = if ($Target -eq "claude") {
    Join-Path $HOME ".claude\skills"
} else {
    Join-Path $HOME ".codex\skills"
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null
$installed = 0
$skipped = 0

Get-ChildItem -Directory (Join-Path $ScriptDir "skills") | ForEach-Object {
    $targetPath = Join-Path $Dest $_.Name
    if ((Test-Path $targetPath) -and -not $Force) {
        Write-Host "skip    $($_.Name) (already exists in $Dest - use -Force to overwrite)"
        $skipped++
    } else {
        if (Test-Path $targetPath) { Remove-Item -Recurse -Force $targetPath }
        Copy-Item -Recurse $_.FullName $targetPath
        Write-Host "install $($_.Name)"
        $installed++
    }
}

Write-Host ""
Write-Host "Done: $installed installed, $skipped skipped -> $Dest"
Write-Host "Start a new $Target session and ask for help with your offer or outreach."
