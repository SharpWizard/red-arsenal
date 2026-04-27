# FAQ

### Is this just another `awesome-*` list?

It's a catalog *plus* an installer *plus* a CI-validated source of truth.
The categories `hackingtool` forgot — cloud, k8s, mobile, API, AI/LLM,
supply-chain, blue team, modern recon — are the point.

### Why is the launcher stdlib-only?

Because every dependency you add is a reason a tool won't run on a stripped
Kali container. The catalog should *just work* the moment Python is present.

### Is this Kali-specific?

Tested on Kali 2024+, Ubuntu 22.04+, Debian 12, macOS 14, and WSL2 Debian.
Many install commands assume `apt`, but each tool's repo is also linked so
you can install however your distro prefers.

### Why no Docker mode?

It's on the [roadmap](../README.md#-roadmap) (`v1.2 — ephemeral toolbox`).
PRs welcome.

### Will you add my tool?

Yes, if it meets the [inclusion criteria](../CONTRIBUTING.md#tool-inclusion-criteria).
Open a [tool request issue](https://github.com/SharpWizard/red-arsenal/issues/new?template=tool-request.yml).

### Does this collect telemetry?

No. Red Arsenal makes zero network calls except when *you* tell it to open a
repo URL or run an install command (which obviously hits the relevant
package mirror).

### How is this different from BlackArch / Kali / Parrot?

Those are full distros. Red Arsenal is a tool you run **on top of** any
modern Linux/macOS/WSL2 environment — useful when you don't want to nuke
your daily-driver OS or use a heavy distro.

### Is using these tools legal?

Tools themselves are legal. Using them against systems you don't own or
aren't authorized to test is not. Read [SECURITY.md](../SECURITY.md).

### Can I sponsor this?

Edit `.github/FUNDING.yml` and uncomment what works for you. PRs welcome
on the docs side too.
