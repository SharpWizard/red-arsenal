# Contributing to Red Arsenal

Thanks for thinking about it! The two highest-value contributions are:

1. **Adding a new tool** to the catalog
2. **Fixing a broken install command** (distros change, packages get renamed)

## Add a tool in 4 lines

Open `arsenal/data/tools.py` and append to the right `Category(...)` block:

```python
Tool(
    name="ToolName",
    repo="https://github.com/owner/tool",
    desc="One-line description (under ~90 chars, no trailing period)",
    install="pipx install tool",        # or "sudo apt install -y tool" / git clone / etc.
    tags=("recon", "web"),
),
```

Then validate locally:

```bash
python3 arsenal.py --validate
```

Open a PR — that's it.

## Tool inclusion criteria

A tool fits Red Arsenal if it:

- Is **publicly available** (open source preferred; commercial OK if marked).
- Is **actively maintained** (commits within the last ~24 months) **or** is the
  canonical reference implementation in its niche.
- Has a **legitimate authorized-use case**: pentesting, bug bounty, CTF,
  research, or defense.

A tool does **not** fit if it:

- Is purely a payload, dropper, stealer, ransomware, or evasion tool.
- Targets specific real-world victims or hard-codes attacks against specific
  unauthorized services.
- Is malware-as-a-service or designed primarily to enable unauthorized access.

When in doubt, open an issue first.

## Fixing install commands

Distros and ecosystems shift. Preferred order of install methods:

1. Distribution package: `sudo apt install -y …` (Debian/Ubuntu/Kali)
2. `pipx install …` (Python tools)
3. `go install …@latest` (Go tools)
4. `cargo install …` (Rust)
5. `npm install -g …` (Node)
6. `gem install …` (Ruby)
7. `git clone …` (last resort, when nothing packageable exists)

If a one-liner fails on Kali current, please open a PR with the working version.

## Code style

- Stdlib only in `arsenal/`.
- Type hints encouraged but not required.
- Keep `arsenal/cli.py` readable — this is what people will rip off for their
  own toolkits.

## Reporting bugs

Use the [bug template](.github/ISSUE_TEMPLATE/bug.yml). Include the output of:

```bash
python3 arsenal.py --doctor
```

## Code of Conduct

By contributing, you agree to abide by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
