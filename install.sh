#!/usr/bin/env bash
# HaxBox — one-line installer for Linux / macOS / WSL2.
# Usage:  curl -fsSL https://raw.githubusercontent.com/SharpWizard/haxbox/main/install.sh | bash
set -euo pipefail

REPO="https://github.com/SharpWizard/haxbox.git"
DEST="${HAXBOX_DIR:-$HOME/.local/share/haxbox}"

red()   { printf "\033[38;5;196m%s\033[0m" "$*"; }
amber() { printf "\033[38;5;208m%s\033[0m" "$*"; }
green() { printf "\033[38;5;46m%s\033[0m"  "$*"; }
dim()   { printf "\033[2m%s\033[0m" "$*"; }

cat <<'BANNER'

   _   _    _    __  __  ____    ___   __  __
  | | | |  / \   \ \/ / | __ )  / _ \  \ \/ /
  | |_| | / _ \   \  /  |  _ \ | | | |  \  /
  |  _  |/ ___ \  /  \  | |_) || |_| |  /    |_| |_/_/   \_\/_/\_\ |____/  \___/  /_/\_\

  The 2026 Cybersecurity Toolbox — installer
BANNER
echo

need() {
  command -v "$1" >/dev/null 2>&1 || {
    red "  ✗ missing: $1"; echo
    echo "  Install it and re-run."
    exit 1
  }
}

green "  → checking prerequisites"; echo
need git
need python3

if [ -d "$DEST/.git" ]; then
  amber "  ↻ updating existing install at $DEST"; echo
  git -C "$DEST" pull --ff-only
else
  green "  → cloning into $DEST"; echo
  mkdir -p "$(dirname "$DEST")"
  git clone --depth 1 "$REPO" "$DEST"
fi

# Symlink launcher
BIN_DIR="${HOME}/.local/bin"
mkdir -p "$BIN_DIR"
ln -sf "$DEST/haxbox.py" "$BIN_DIR/haxbox"
chmod +x "$DEST/haxbox.py"

echo
green "  ✓ installed."; echo
case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *)
    amber "  ⚠ $BIN_DIR is not on PATH."; echo
    dim   "    Add this to your shell rc:"; echo
    echo  "    export PATH=\"\$HOME/.local/bin:\$PATH\""
    ;;
esac
echo
echo "  Run:  haxbox"
echo
