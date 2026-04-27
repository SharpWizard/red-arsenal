# Installation

## Linux / macOS / WSL2 — one-liner

```bash
curl -fsSL https://raw.githubusercontent.com/SharpWizard/haxbox/main/install.sh | bash
```

This:
1. Clones the repo to `~/.local/share/haxbox/`
2. Symlinks `~/.local/bin/haxbox` → `haxbox.py`
3. Tells you if `~/.local/bin` isn't on your `PATH`

After install:

```bash
haxbox               # launch the TUI
haxbox --list       # dump every tool, one per line
haxbox --search llm # find tools by keyword
haxbox --doctor     # check your environment
```

## Windows — PowerShell one-liner

```powershell
irm https://raw.githubusercontent.com/SharpWizard/haxbox/main/install.ps1 | iex
```

This drops a `haxbox.cmd` shim in your home folder. Open a fresh shell and
type `haxbox`.

## Manual

```bash
git clone https://github.com/SharpWizard/haxbox.git
cd haxbox
python3 haxbox.py
```

The launcher uses **only the Python standard library** — no `pip install`
required.

## Optional richer TUI

If you want a fancier UI, install the optional extras:

```bash
pip install rich questionary
```

(They're declared as optional in `requirements.txt`. The launcher still
works without them.)

## Updating

```bash
haxbox --version       # check current
cd ~/.local/share/haxbox && git pull
```

Or just re-run the one-liner — it auto-updates.
