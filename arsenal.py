#!/usr/bin/env python3
"""Red Arsenal — entry point.

Run `python3 arsenal.py` to launch the TUI.
Stdlib only.
"""
from __future__ import annotations

import sys
from arsenal.cli import main

if __name__ == "__main__":
    sys.exit(main())
