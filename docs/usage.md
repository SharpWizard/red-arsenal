# Usage

Red Arsenal is a *menu* over a hand-curated security-tool catalog. It does
not run offensive operations for you — it points you at the right tool and
helps you install it.

## Interactive mode

```bash
arsenal
```

You get a menu of 23 categories. Pick one, then pick a tool. For each tool
you can:

| key | action                                                        |
|-----|---------------------------------------------------------------|
| `i` | run the install command (with confirmation)                   |
| `o` | open the tool's repo in your browser                          |
| `m` | mark the tool as "installed" without running anything         |
| `b` | back to category                                              |

## Non-interactive flags

```bash
arsenal --version          # print version and exit
arsenal --list             # dump every tool: <category>\t<name>\t<repo>
arsenal --search nuclei    # search by name / desc / tag
arsenal --doctor           # print env summary + which tools are on PATH
arsenal --validate         # CI-friendly catalog sanity check
```

`--list` plays nicely with shell tools:

```bash
arsenal --list | awk -F'\t' '{print $2}' | sort | uniq | wc -l
arsenal --search cloud | awk -F'\t' '{print $3}' | xargs -n1 echo
```

## State file

Tools you install via `arsenal` are recorded in `~/.arsenal/installed.json`.
You can edit, delete, or back this up at will. Red Arsenal never reads it
besides for the `installed` view.

## Shell aliases people end up wanting

```bash
alias rec="arsenal --search recon"
alias web="arsenal --search web"
alias cloud="arsenal --search cloud"
```
