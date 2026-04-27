"""Red Arsenal — interactive launcher (TUI).

Stdlib only. Run: `python3 arsenal.py`
"""
from __future__ import annotations

import argparse
import sys
import webbrowser

from . import __version__
from .colors import bold, cyan, dim, gradient, gray, green, orange, red, yellow
from .data.tools import CATEGORIES, find, total_tools
from .doctor import run_doctor
from .installer import install_tool, mark_installed_known


BANNER = r"""
  ____           _      _                              _
 |  _ \ ___  __| |    / \   _ __ ___  ___ _ __   __ _| |
 | |_) / _ \/ _` |   / _ \ | '__/ __|/ _ \ '_ \ / _` | |
 |  _ <  __/ (_| |  / ___ \| |  \__ \  __/ | | | (_| | |
 |_| \_\___|\__,_| /_/   \_\_|  |___/\___|_| |_|\__,_|_|
"""


def render_banner() -> None:
    for line in BANNER.strip("\n").splitlines():
        print(gradient(line))
    tagline = f"  The 2026 Cybersecurity Arsenal · v{__version__} · MIT"
    print(dim(tagline))
    print()
    print(
        f"  {bold(str(len(CATEGORIES)))} categories · "
        f"{bold(str(total_tools()))} tools · "
        f"{green('install')} / {cyan('open')} / {yellow('search')}"
    )
    print()


def render_categories() -> None:
    for i, cat in enumerate(CATEGORIES, 1):
        marker = orange(" ⭐") if cat.new else "   "
        line = f"  [{i:>2}] {cat.title:<40} ({len(cat.tools):>3} tools){marker}"
        print(line)
    print()
    print(f"  [{cyan('s')}] Search   "
          f"[{cyan('d')}] Doctor   "
          f"[{cyan('a')}] All tools   "
          f"[{cyan('q')}] Quit")
    print()


def render_category(idx: int) -> None:
    if idx < 1 or idx > len(CATEGORIES):
        print(red(f"  Unknown category #{idx}"))
        return
    cat = CATEGORIES[idx - 1]
    print()
    print(bold(red(f"  ── {cat.title} ──")))
    print(dim(f"  {cat.blurb}"))
    print()
    for j, tool in enumerate(cat.tools, 1):
        note = f"  {dim('(' + tool.note + ')')}" if tool.note else ""
        print(f"  [{j:>2}] {bold(tool.name):<28} {tool.desc}{note}")
    print()
    print(
        f"  Pick a tool number to act on it, "
        f"or [{cyan('b')}] back, [{cyan('q')}] quit."
    )
    print()
    while True:
        choice = input("  > ").strip().lower()
        if choice in ("b", "back", ""):
            return
        if choice in ("q", "quit"):
            sys.exit(0)
        try:
            n = int(choice)
        except ValueError:
            print(red("  Enter a number, 'b', or 'q'."))
            continue
        if 1 <= n <= len(cat.tools):
            tool_menu(cat.tools[n - 1])
        else:
            print(red(f"  No tool #{n} in this category."))


def tool_menu(tool) -> None:
    print()
    print(bold(red(f"  ── {tool.name} ──")))
    print(f"  {tool.desc}")
    print(f"  {dim('repo:')} {cyan(tool.repo)}")
    if tool.install:
        print(f"  {dim('install:')} {green(tool.install)}")
    else:
        print(f"  {dim('install:')} {yellow('(no scriptable install — see repo)')}")
    if tool.tags:
        print(f"  {dim('tags:')} {', '.join(tool.tags)}")
    if tool.note:
        print(f"  {dim('note:')} {yellow(tool.note)}")
    print()
    print(
        f"  [{cyan('i')}] install   "
        f"[{cyan('o')}] open repo   "
        f"[{cyan('m')}] mark installed   "
        f"[{cyan('b')}] back"
    )
    while True:
        choice = input("  > ").strip().lower()
        if choice in ("b", "", "back"):
            return
        if choice in ("q", "quit"):
            sys.exit(0)
        if choice in ("i", "install"):
            install_tool(tool)
            return
        if choice in ("o", "open"):
            print(dim(f"  opening {tool.repo} ..."))
            try:
                webbrowser.open(tool.repo)
            except Exception as e:
                print(red(f"  could not open browser: {e}"))
            return
        if choice in ("m", "mark"):
            mark_installed_known(tool)
            print(green(f"  marked {tool.name} as installed."))
            return
        print(red("  Unknown option — i / o / m / b."))


def search_loop() -> None:
    print()
    q = input("  Search: ").strip()
    if not q:
        return
    hits = find(q)
    if not hits:
        print(red(f"  No matches for '{q}'."))
        return
    print()
    print(bold(red(f"  {len(hits)} match(es) for '{q}':")))
    for cat, tool in hits[:30]:
        print(f"    {gray(cat.title):<30} · {bold(tool.name):<24} {tool.desc}")
    if len(hits) > 30:
        print(dim(f"    … and {len(hits) - 30} more. Refine query."))
    print()


def all_tools() -> None:
    print()
    for cat in CATEGORIES:
        print(bold(red(f"  ── {cat.title} ──")))
        for tool in cat.tools:
            print(f"    · {bold(tool.name):<24} {tool.desc}")
        print()


def main_loop() -> None:
    while True:
        render_banner()
        render_categories()
        try:
            choice = input("  > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if choice in ("q", "quit", "exit"):
            print(dim("  bye."))
            return
        if choice in ("s", "search"):
            search_loop()
            input(dim("  press <enter> to continue ..."))
            continue
        if choice in ("d", "doctor"):
            run_doctor()
            input(dim("  press <enter> to continue ..."))
            continue
        if choice in ("a", "all"):
            all_tools()
            input(dim("  press <enter> to continue ..."))
            continue
        try:
            n = int(choice)
        except ValueError:
            print(red("  Enter a category number, 's', 'd', 'a', or 'q'."))
            continue
        render_category(n)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="arsenal",
        description="Red Arsenal — the 2026 cybersecurity arsenal.",
    )
    parser.add_argument("--version", action="store_true", help="print version and exit")
    parser.add_argument("--list", action="store_true",
                        help="print all tools (one per line) and exit")
    parser.add_argument("--search", metavar="QUERY",
                        help="search tools and exit")
    parser.add_argument("--validate", action="store_true",
                        help="validate the catalog (used by CI)")
    parser.add_argument("--doctor", action="store_true",
                        help="check environment and tool presence")
    args = parser.parse_args(argv)

    if args.version:
        print(f"Red Arsenal v{__version__}")
        return 0
    if args.list:
        for cat in CATEGORIES:
            for tool in cat.tools:
                print(f"{cat.key}\t{tool.name}\t{tool.repo}")
        return 0
    if args.search:
        for cat, tool in find(args.search):
            print(f"{cat.title}\t{tool.name}\t{tool.repo}")
        return 0
    if args.validate:
        return validate_catalog()
    if args.doctor:
        run_doctor()
        return 0

    try:
        main_loop()
    except KeyboardInterrupt:
        print()
    return 0


def validate_catalog() -> int:
    """Sanity-check the catalog. Returns 0 on success, 1 on error."""
    errors = []
    seen = set()
    for cat in CATEGORIES:
        if not cat.title or not cat.key:
            errors.append(f"category missing key/title: {cat!r}")
        if cat.key in seen:
            errors.append(f"duplicate category key: {cat.key}")
        seen.add(cat.key)
        for tool in cat.tools:
            if not tool.name or not tool.repo or not tool.desc:
                errors.append(f"[{cat.key}] tool incomplete: {tool!r}")
            if not tool.repo.startswith(("http://", "https://")):
                errors.append(f"[{cat.key}] {tool.name}: bad URL {tool.repo!r}")
            if len(tool.desc) > 110:
                errors.append(f"[{cat.key}] {tool.name}: desc too long ({len(tool.desc)})")
    if errors:
        print(red(f"FAIL — {len(errors)} issue(s):"))
        for e in errors:
            print(f"  · {e}")
        return 1
    print(green(f"OK — {len(CATEGORIES)} categories, {total_tools()} tools."))
    return 0
