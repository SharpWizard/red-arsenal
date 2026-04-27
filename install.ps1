# HaxBox — installer for Windows PowerShell.
# Usage:  irm https://raw.githubusercontent.com/SharpWizard/haxbox/main/install.ps1 | iex

$ErrorActionPreference = "Stop"

$Repo = "https://github.com/SharpWizard/haxbox.git"
$Dest = if ($env:HAXBOX_DIR) { $env:HAXBOX_DIR } else { "$env:LOCALAPPDATA\haxbox" }

@'

  _   _    _    __  __  ____    ___   __  __
 | | | |  / \   \ \/ / | __ )  / _ \  \ \/ /
 | |_| | / _ \   \  /  |  _ \ | | | |  \  /
 |  _  |/ ___ \  /  \  | |_) || |_| |  /  \
 |_| |_/_/   \_\/_/\_\ |____/  \___/  /_/\_\

  The 2026 Cybersecurity Toolbox — installer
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
$Shim   = "$env:USERPROFILE\haxbox.cmd"
"@echo off`r`npython `"$Dest\haxbox.py`" %*" | Set-Content -Encoding ascii $Shim
Write-Host "`n  + installed." -ForegroundColor Green
Write-Host "  Launcher: $Shim"
Write-Host "  Run:      haxbox    (or: python $Dest\haxbox.py)"
