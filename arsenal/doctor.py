"""Environment doctor.

Checks for common dependencies the catalog assumes (git, python3, go, pipx, etc.)
and reports which Red Arsenal tools are already on PATH.
"""
from __future__ import annotations

import platform
import shutil
import sys

from .colors import bold, cyan, dim, green, red, yellow
from .data.tools import CATEGORIES


CORE_DEPS = ["git", "python3", "pipx", "go", "cargo", "npm", "ruby", "docker", "curl", "wget"]


def _check(cmd: str) -> bool:
    return shutil.which(cmd) is not None


def run_doctor() -> None:
    print()
    print(bold(red("  ── Environment Doctor ──")))
    print()
    print(f"  {dim('OS:')}        {platform.platform()}")
    print(f"  {dim('Python:')}    {sys.version.split()[0]} ({sys.executable})")
    print()
    print(bold("  Core dependencies"))
    for dep in CORE_DEPS:
        ok = _check(dep)
        sym = green("✓") if ok else red("✗")
        path = shutil.which(dep) or dim("(not found)")
        print(f"    {sym}  {dep:<10} {path}")
    print()

    # Probe a curated set of tool binaries
    probe = {
        "nuclei": "nuclei", "httpx": "httpx", "subfinder": "subfinder",
        "ffuf": "ffuf", "gobuster": "gobuster", "sqlmap": "sqlmap",
        "nmap": "nmap", "hashcat": "hashcat", "john": "john",
        "trivy": "trivy", "syft": "syft", "grype": "grype",
        "frida": "frida", "garak": "garak", "prowler": "prowler",
        "kubescape": "kubescape", "kube-hunter": "kube-hunter",
    }
    found = sum(1 for c in probe.values() if _check(c))
    print(bold(f"  Tool presence  ({found}/{len(probe)} on PATH)"))
    cols = []
    for label, cmd in probe.items():
        ok = _check(cmd)
        sym = green("✓") if ok else dim("·")
        cols.append(f"    {sym}  {label}")
    # 2-column print
    half = (len(cols) + 1) // 2
    for left, right in zip(cols[:half], cols[half:] + [""]):
        print(f"{left:<32}{right}")
    print()
    print(dim(f"  {sum(len(c.tools) for c in CATEGORIES)} tools cataloged across "
              f"{len(CATEGORIES)} categories."))
    print()
