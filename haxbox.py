#!/usr/bin/env python3
"""HaxBox — entry point.

Run `python3 haxbox.py` to launch the TUI.
Stdlib only.
"""
from __future__ import annotations

import sys
from haxbox.cli import main

if __name__ == "__main__":
    sys.exit(main())
