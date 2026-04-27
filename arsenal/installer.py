"""Tool installer.

Runs each tool's stated install command in a subshell. The user is shown the
command and asked to confirm — Red Arsenal never installs anything silently.
State is persisted to ~/.arsenal/installed.json so `--list-installed` works.
"""
from __future__ import annotations

import json
import os
import shlex
import subprocess
from pathlib import Path

from .colors import bold, cyan, dim, green, red, yellow


STATE_DIR = Path.home() / ".arsenal"
STATE_FILE = STATE_DIR / "installed.json"


def _load_state() -> dict:
    if not STATE_FILE.exists():
        return {}
    try:
        return json.loads(STATE_FILE.read_text())
    except Exception:
        return {}


def _save_state(state: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))


def install_tool(tool) -> None:
    if not tool.install:
        print(yellow(f"  {tool.name} has no scriptable install."))
        print(dim(f"  See: {tool.repo}"))
        return

    print()
    print(bold(red(f"  About to run:")))
    print(f"  $ {green(tool.install)}")
    print()
    if tool.install.startswith("sudo"):
        print(yellow("  ⚠ This command requires root."))
    print(dim("  Red Arsenal will run this in your shell. You can Ctrl-C to abort."))
    confirm = input(f"  Proceed? [{cyan('y')}/N] ").strip().lower()
    if confirm not in ("y", "yes"):
        print(dim("  cancelled."))
        return

    try:
        # Use shell=True deliberately — many install commands chain (`&&`, pipes).
        # User has explicitly confirmed; we display the exact command first.
        result = subprocess.run(tool.install, shell=True)
    except KeyboardInterrupt:
        print(red("\n  aborted."))
        return

    if result.returncode == 0:
        print(green(f"  ✓ {tool.name} install command finished."))
        mark_installed_known(tool)
    else:
        print(red(f"  ✗ install exited with code {result.returncode}"))
        print(dim("  This is often fine (tool already present, distro mismatch, etc)."))


def mark_installed_known(tool) -> None:
    state = _load_state()
    state[tool.name] = {"repo": tool.repo, "install": tool.install}
    _save_state(state)


def list_installed() -> list:
    return sorted(_load_state().keys())
