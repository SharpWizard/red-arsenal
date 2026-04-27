# Red Arsenal — installer for Windows PowerShell.
# Usage:  irm https://raw.githubusercontent.com/SharpWizard/red-arsenal/main/install.ps1 | iex

$ErrorActionPreference = "Stop"

$Repo = "https://github.com/SharpWizard/red-arsenal.git"
$Dest = if ($env:RED_ARSENAL_DIR) { $env:RED_ARSENAL_DIR } else { "$env:LOCALAPPDATA\red-arsenal" }

@'

  ____           _      _                              _
 |  _ \ ___  __| |    / \   _ __ ___  ___ _ __   __ _| |
 | |_) / _ \/ _` |   / _ \ | '__/ __|/ _ \ '_ \ / _` | |
 |  _ <  __/ (_| |  / ___ \| |  \__ \  __/ | | | (_| | |
 |_| \_\___|\__,_| /_/   \_\_|  |___/\___|_| |_|\__,_|_|

  The 2026 Cybersecurity Arsenal — installer
'@ | Write-Host -ForegroundColor Red

function Need($cmd) {
  if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) {
    Write-Host "  X missing: $cmd" -ForegroundColor Red
    Write-Host "  Install it and re-run."
    exit 1
  }
}

Write-Host "`n  -> checking prerequisites" -ForegroundColor Green
Need git
Need python

if (Test-Path "$Dest\.git") {
  Write-Host "  ~ updating existing install at $Dest" -ForegroundColor Yellow
  git -C $Dest pull --ff-only
} else {
  Write-Host "  -> cloning into $Dest" -ForegroundColor Green
  New-Item -ItemType Directory -Force -Path (Split-Path $Dest) | Out-Null
  git clone --depth 1 $Repo $Dest
}

# Add a launcher shim
$BinDir = "$env:LOCALAPPDATA\Microsoft\WindowsApps"
$Shim   = "$env:USERPROFILE\arsenal.cmd"
"@echo off`r`npython `"$Dest\arsenal.py`" %*" | Set-Content -Encoding ascii $Shim
Write-Host "`n  + installed." -ForegroundColor Green
Write-Host "  Launcher: $Shim"
Write-Host "  Run:      arsenal   (or: python $Dest\arsenal.py)"
