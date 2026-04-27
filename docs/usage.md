# Usage

HaxBox is a *menu* over a hand-curated security-tool catalog. It does
not run offensive operations for you — it points you at the right tool and
helps you install it.

## Interactive mode

```bash
haxbox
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
haxbox --version          # print version and exit
haxbox --list             # dump every tool: <category>\t<name>\t<repo>
haxbox --search nuclei    # search by name / desc / tag
haxbox --doctor           # print env summary + which tools are on PATH
haxbox --validate         # CI-friendly catalog sanity check
```

`--list` plays nicely with shell tools:

```bash
haxbox --list | awk -F'\t' '{print $2}' | sort | uniq | wc -l
haxbox --search cloud | awk -F'\t' '{print $3}' | xargs -n1 echo
```

## State file

Tools you install via `haxbox` are recorded in `~/.haxbox/installed.json`.
You can edit, delete, or back this up at will. HaxBox never reads it
besides for the `installed` view.

## Shell aliases people end up wanting

```bash
alias rec="haxbox --search recon"
alias web="haxbox --search web"
alias cloud="haxbox --search cloud"
```
