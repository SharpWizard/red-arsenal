# Architecture

```mermaid
flowchart TB
    subgraph user_layer[" User "]
        User([Operator])
    end

    subgraph entry[" Entry points "]
        CLI[arsenal.py · TUI]
        Flag1[--list / --search / --doctor / --validate]
        Curl[install.sh / install.ps1]
    end

    subgraph core[" Core "]
        Catalog[(arsenal/data/tools.py<br/>23 categories · 200+ tools)]
        Installer[Installer Engine<br/>arsenal/installer.py]
        Doctor[Environment Doctor<br/>arsenal/doctor.py]
        Colors[arsenal/colors.py]
    end

    subgraph state[" State "]
        Installed[(~/.arsenal/installed.json)]
    end

    subgraph external[" External "]
        Pkg{{apt · pipx · go · cargo · npm · gem}}
        GitHub((github.com / repos))
        Browser([Browser])
    end

    User --> CLI
    User -.-> Flag1 -.-> CLI
    Curl --> CLI

    CLI --> Catalog
    CLI --> Installer
    CLI --> Doctor
    CLI --> Colors

    Installer --> Pkg
    Installer --> Installed
    Installer -.->|opens| Browser
    Doctor --> Pkg
    CLI -->|`open`| Browser
    Browser --> GitHub

    classDef red fill:#ef4444,stroke:#7f1d1d,color:#fff,stroke-width:2px;
    classDef orange fill:#f97316,stroke:#7c2d12,color:#fff;
    classDef gray fill:#1f2937,stroke:#111827,color:#fff;
    class CLI red
    class Installer,Doctor,Colors orange
    class Catalog,Installed,Pkg,GitHub,Browser gray
```

## Design notes

- **Single source of truth.** `arsenal/data/tools.py` defines every tool. All
  rendered output (TUI, README sections, docs) is derived from it.
- **Stdlib only.** The launcher has zero runtime dependencies. `requirements.txt`
  exists for optional richer UI (`rich`, `questionary`) but isn't needed.
- **No silent installs.** The installer prints the exact command and asks for
  confirmation before running anything.
- **State is local.** `~/.arsenal/installed.json` tracks what's been installed
  through the launcher; it never phones home.
- **No bundled exploits.** Red Arsenal catalogs upstream tools — it does not
  redistribute payloads, shellcode, or evasion logic.
