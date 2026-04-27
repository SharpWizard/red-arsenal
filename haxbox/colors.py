"""ANSI color helpers — stdlib only, auto-disables when stdout is not a TTY."""
from __future__ import annotations

import os
import sys


def _supported() -> bool:
    if os.environ.get("NO_COLOR"):
        return False
    if not hasattr(sys.stdout, "isatty") or not sys.stdout.isatty():
        return False
    if os.name == "nt":
        # Modern Windows 10+ supports VT sequences; enable if available.
        try:
            import ctypes

            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
        except Exception:
            return False
    return True


_ON = _supported()


def _wrap(code: str):
    def f(s: str) -> str:
        return f"\033[{code}m{s}\033[0m" if _ON else s

    return f


bold = _wrap("1")
dim = _wrap("2")
red = _wrap("38;5;196")
orange = _wrap("38;5;208")
yellow = _wrap("38;5;220")
green = _wrap("38;5;46")
cyan = _wrap("38;5;51")
gray = _wrap("38;5;245")
white = _wrap("97")


def gradient(text: str) -> str:
    """Red→orange gradient on a single line of text."""
    if not _ON:
        return text
    palette = [196, 202, 208, 214, 220]
    out = []
    for i, ch in enumerate(text):
        c = palette[i % len(palette)]
        out.append(f"\033[38;5;{c}m{ch}")
    out.append("\033[0m")
    return "".join(out)
