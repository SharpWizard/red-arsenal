# Installation

## Linux / macOS / WSL2 — one-liner

```bash
curl -fsSL https://raw.githubusercontent.com/SharpWizard/red-arsenal/main/install.sh | bash
```

This:
1. Clones the repo to `~/.local/share/red-arsenal/`
2. Symlinks `~/.local/bin/arsenal` → `arsenal.py`
3. Tells you if `~/.local/bin` isn't on your `PATH`

After install:

```bash
arsenal              # launch the TUI
arsenal --list       # dump every tool, one per line
arsenal --search llm # find tools by keyword
arsenal --doctor     # check your environment
```

## Windows — PowerShell one-liner

```powershell
irm https://raw.githubusercontent.com/SharpWizard/red-arsenal/main/install.ps1 | iex
```

This drops a `arsenal.cmd` shim in your home folder. Open a fresh shell and
type `arsenal`.

## Manual

```bash
git clone https://github.com/SharpWizard/red-arsenal.git
cd red-arsenal
python3 arsenal.py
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
arsenal --version       # check current
cd ~/.local/share/red-arsenal && git pull
```

Or just re-run the one-liner — it auto-updates.
