<div align="center">

<img src="assets/banner.svg" alt="Red Arsenal — The 2026 Cybersecurity Toolkit" width="100%" />

# Red Arsenal

### The 2026 Cybersecurity Arsenal — 200+ Tools, 23 Categories, One Installer.

> The categories `hackingtool` forgot: **Cloud · Container · Mobile · API · AI/LLM Red-Team · Supply-Chain · OSINT 2026 · Blue-Team · Modern Recon**.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg?style=for-the-badge)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-red.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20WSL-orange?style=for-the-badge)](#-installation)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=for-the-badge)](CONTRIBUTING.md)
[![Maintained](https://img.shields.io/badge/maintained-2026-success?style=for-the-badge)](#-roadmap)

[![Stars](https://img.shields.io/github/stars/SharpWizard/red-arsenal?style=social)](https://github.com/SharpWizard/red-arsenal/stargazers)
[![Forks](https://img.shields.io/github/forks/SharpWizard/red-arsenal?style=social)](https://github.com/SharpWizard/red-arsenal/network/members)
[![Watchers](https://img.shields.io/github/watchers/SharpWizard/red-arsenal?style=social)](https://github.com/SharpWizard/red-arsenal/watchers)

[**Quick Install**](#-installation) · [**Categories**](#-categories) · [**Why Red Arsenal**](#-why-red-arsenal) · [**Architecture**](#-architecture) · [**Roadmap**](#-roadmap) · [**Contribute**](CONTRIBUTING.md)

</div>

---

## Why Red Arsenal?

Most "all-in-one hacking" repos stopped curating around 2020. Modern offensive and defensive work happens in places those lists don't cover — **cloud control planes, Kubernetes, mobile runtimes, GraphQL APIs, LLM prompt surfaces, and software supply chains**. Red Arsenal is the curated, opinionated, *current* answer.

| | Old `hackingtool` style repos | **Red Arsenal** |
|---|---|---|
| Last meaningful update | 2020–2021 | **2026** |
| Cloud security (AWS / Azure / GCP) | ❌ | ✅ Prowler, ScoutSuite, CloudFox, Pacu |
| Container & Kubernetes | ❌ | ✅ Trivy, kube-hunter, Peirates, kubescape |
| Mobile (Android/iOS) | ⚠️ basic | ✅ MobSF, Frida, Objection, jadx, Drozer |
| API & GraphQL testing | ❌ | ✅ Kiterunner, InQL, graphql-cop, Akto |
| AI / LLM red-teaming | ❌ | ✅ Garak, PyRIT, promptfoo, llm-guard |
| Supply-chain security | ❌ | ✅ Syft, Grype, OSV-Scanner, cosign |
| Blue-team & DFIR | ❌ | ✅ Velociraptor, Wazuh, Sigma, Atomic Red Team |
| Modern recon (ProjectDiscovery) | ❌ | ✅ nuclei, httpx, katana, naabu, dnsx |
| Reporting & note-taking | ❌ | ✅ SysReptor, PwnDoc, Obsidian recipes |
| One-line installer | ⚠️ broken on modern distros | ✅ tested on Kali 2024+, Ubuntu 22.04+, WSL2 |
| Architecture diagram | ❌ | ✅ See [Architecture](#-architecture) |
| Issue/PR templates, CoC, SECURITY.md | ❌ | ✅ Full GitHub community files |

---

## Demo

```text
╔══════════════════════════════════════════════════════════════╗
║   ____           _      _                              _    ║
║  |  _ \ ___  __| |    / \   _ __ ___  ___ _ __   __ _| |   ║
║  | |_) / _ \/ _` |   / _ \ | '__/ __|/ _ \ '_ \ / _` | |   ║
║  |  _ <  __/ (_| |  / ___ \| |  \__ \  __/ | | | (_| | |   ║
║  |_| \_\___|\__,_| /_/   \_\_|  |___/\___|_| |_|\__,_|_|   ║
║                                                              ║
║      The 2026 Cybersecurity Arsenal · v1.0 · MIT             ║
╚══════════════════════════════════════════════════════════════╝

  [ 1] Anonymity & Privacy            (  6 tools )
  [ 2] OSINT & Information Gathering  ( 14 tools )
  [ 3] Modern Recon (ProjectDiscovery)( 11 tools )
  [ 4] Web Application Testing        ( 18 tools )
  [ 5] API & GraphQL                  (  9 tools )
  [ 6] Cloud Security                 ( 12 tools )
  [ 7] Container & Kubernetes         ( 10 tools )
  [ 8] Mobile Application Testing     ( 11 tools )
  [ 9] Wireless & SDR                 (  9 tools )
  [10] Forensics & DFIR               ( 12 tools )
  [11] Reverse Engineering            ( 10 tools )
  [12] Exploitation Frameworks        (  7 tools )
  [13] Password & Hash Attacks        (  9 tools )
  [14] Phishing & Social Engineering  (  6 tools )
  [15] Hardware & IoT                 (  8 tools )
  [16] Steganography                  (  6 tools )
  [17] AI / LLM Red Team              (  9 tools )  ⭐ NEW
  [18] Supply Chain Security          (  8 tools )  ⭐ NEW
  [19] Blue Team & Detection          ( 11 tools )  ⭐ NEW
  [20] CTF Helpers                    (  9 tools )
  [21] Reporting & Notes              (  6 tools )
  [22] Automation & Workflows         (  7 tools )
  [23] Learning Resources             (  links )

  [s] Search   [u] Update Catalog   [d] Doctor   [q] Quit
  >
```

---

## Quick Install

> ⚠️ **Authorized testing only.** Use Red Arsenal exclusively on systems you own or have **written permission** to assess. See [SECURITY.md](SECURITY.md) and the [responsible-use notice](#responsible-use).

### One-line (Linux / macOS / WSL2)

```bash
curl -fsSL https://raw.githubusercontent.com/SharpWizard/red-arsenal/main/install.sh | bash
```

### Manual

```bash
git clone https://github.com/SharpWizard/red-arsenal.git
cd red-arsenal
python3 arsenal.py
```

### Windows (PowerShell)

```powershell
git clone https://github.com/SharpWizard/red-arsenal.git
cd red-arsenal
python arsenal.py
```

The launcher uses **Python standard library only** — no `pip install` required.

---

## Categories

<details>
<summary><b>1 · Anonymity & Privacy</b> — Tor, ProxyChains, Mullvad, Whonix, Tails, AnonSurf</summary>

Stay invisible during recon and engagements you have authorization for.
- [Tor](https://www.torproject.org/) · [ProxyChains-NG](https://github.com/rofl0r/proxychains-ng) · [Mullvad](https://mullvad.net/) · [Whonix](https://www.whonix.org/) · [Tails](https://tails.net/) · [AnonSurf](https://github.com/Und3rf10w/kali-anonsurf)

</details>

<details>
<summary><b>2 · OSINT & Information Gathering</b> — Maltego, Sherlock, Spiderfoot, GHunt, Holehe, theHarvester, +8 more</summary>

Modern OSINT stack as of 2026 — username, email, phone, social-graph, breach data.
- [Maltego CE](https://www.maltego.com/) · [Sherlock](https://github.com/sherlock-project/sherlock) · [Spiderfoot](https://github.com/smicallef/spiderfoot) · [GHunt](https://github.com/mxrch/GHunt) · [Holehe](https://github.com/megadose/holehe) · [theHarvester](https://github.com/laramies/theHarvester) · [Recon-ng](https://github.com/lanmaster53/recon-ng) · [Photon](https://github.com/s0md3v/Photon) · [PhoneInfoga](https://github.com/sundowndev/phoneinfoga) · [Maigret](https://github.com/soxoj/maigret) · [Snoop](https://github.com/snooppr/snoop) · [Mosint](https://github.com/alpkeskin/mosint) · [Toutatis](https://github.com/megadose/toutatis) · [WhatsMyName](https://github.com/WebBreacher/WhatsMyName)

</details>

<details>
<summary><b>3 · Modern Recon (ProjectDiscovery)</b> ⭐ — nuclei, httpx, katana, subfinder, naabu, dnsx, +5 more</summary>

The ProjectDiscovery suite — every bug bounty hunter's daily driver, missing from older toolkits.
- [nuclei](https://github.com/projectdiscovery/nuclei) · [httpx](https://github.com/projectdiscovery/httpx) · [subfinder](https://github.com/projectdiscovery/subfinder) · [naabu](https://github.com/projectdiscovery/naabu) · [katana](https://github.com/projectdiscovery/katana) · [dnsx](https://github.com/projectdiscovery/dnsx) · [chaos-client](https://github.com/projectdiscovery/chaos-client) · [interactsh](https://github.com/projectdiscovery/interactsh) · [notify](https://github.com/projectdiscovery/notify) · [tlsx](https://github.com/projectdiscovery/tlsx) · [gowitness](https://github.com/sensepost/gowitness)

</details>

<details>
<summary><b>4 · Web Application Testing</b> — Burp, ZAP, sqlmap, ffuf, gobuster, dalfox, wpscan, +11 more</summary>

- [Burp Suite Community](https://portswigger.net/burp/communitydownload) · [OWASP ZAP](https://www.zaproxy.org/) · [sqlmap](https://github.com/sqlmapproject/sqlmap) · [ffuf](https://github.com/ffuf/ffuf) · [gobuster](https://github.com/OJ/gobuster) · [feroxbuster](https://github.com/epi052/feroxbuster) · [dalfox](https://github.com/hahwul/dalfox) · [wpscan](https://github.com/wpscanteam/wpscan) · [Nikto](https://github.com/sullo/nikto) · [Wapiti](https://github.com/wapiti-scanner/wapiti) · [XSStrike](https://github.com/s0md3v/XSStrike) · [Commix](https://github.com/commixproject/commix) · [Nuclei templates](https://github.com/projectdiscovery/nuclei-templates) · [Arjun](https://github.com/s0md3v/Arjun) · [paramspider](https://github.com/devanshbatham/ParamSpider) · [SecLists](https://github.com/danielmiessler/SecLists) · [tplmap](https://github.com/epinna/tplmap) · [SSRFmap](https://github.com/swisskyrepo/SSRFmap)

</details>

<details>
<summary><b>5 · API & GraphQL</b> ⭐ — Kiterunner, InQL, graphql-cop, Akto, Postman, +4 more</summary>

REST and GraphQL API testing — almost completely absent from older toolkits despite APIs being where modern bugs live.
- [Kiterunner](https://github.com/assetnote/kiterunner) · [InQL](https://github.com/doyensec/inql) · [graphql-cop](https://github.com/dolevf/graphql-cop) · [GraphQL Voyager](https://github.com/IvanGoncharov/graphql-voyager) · [Akto](https://github.com/akto-api-security/akto) · [Postman](https://www.postman.com/) · [Insomnia](https://github.com/Kong/insomnia) · [Hetty](https://github.com/dstotijn/hetty) · [Caido](https://caido.io/)

</details>

<details>
<summary><b>6 · Cloud Security</b> ⭐ — Prowler, ScoutSuite, CloudFox, Pacu, +8 more</summary>

AWS, Azure, GCP — the auditing and exploitation tooling for cloud control planes.
- [Prowler](https://github.com/prowler-cloud/prowler) · [ScoutSuite](https://github.com/nccgroup/ScoutSuite) · [CloudFox](https://github.com/BishopFox/cloudfox) · [Pacu](https://github.com/RhinoSecurityLabs/pacu) · [CloudSploit](https://github.com/aquasecurity/cloudsploit) · [Cartography](https://github.com/cartography-cncf/cartography) · [enumerate-iam](https://github.com/andresriancho/enumerate-iam) · [aws-recon](https://github.com/darkbitio/aws-recon) · [PMapper](https://github.com/nccgroup/PMapper) · [Stormspotter](https://github.com/Azure/Stormspotter) · [PurplePanda](https://github.com/carlospolop/PurplePanda) · [Cloudbrute](https://github.com/0xsha/CloudBrute)

</details>

<details>
<summary><b>7 · Container & Kubernetes</b> ⭐ — Trivy, kube-hunter, kubescape, Peirates, +6 more</summary>

The container/k8s attack surface that didn't exist when older toolkits were built.
- [Trivy](https://github.com/aquasecurity/trivy) · [kube-hunter](https://github.com/aquasecurity/kube-hunter) · [kubescape](https://github.com/kubescape/kubescape) · [kube-bench](https://github.com/aquasecurity/kube-bench) · [Peirates](https://github.com/inguardians/peirates) · [Dockle](https://github.com/goodwithtech/dockle) · [Falco](https://github.com/falcosecurity/falco) · [Hadolint](https://github.com/hadolint/hadolint) · [Checkov](https://github.com/bridgecrewio/checkov) · [krane](https://github.com/appvia/krane)

</details>

<details>
<summary><b>8 · Mobile Application Testing</b> — MobSF, Frida, Objection, jadx, apktool, Drozer, +5 more</summary>

- [MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF) · [Frida](https://github.com/frida/frida) · [Objection](https://github.com/sensepost/objection) · [jadx](https://github.com/skylot/jadx) · [apktool](https://github.com/iBotPeaches/Apktool) · [Drozer](https://github.com/WithSecureLabs/drozer) · [House](https://github.com/nccgroup/house) · [Quark-Engine](https://github.com/quark-engine/quark-engine) · [androguard](https://github.com/androguard/androguard) · [r2frida](https://github.com/nowsecure/r2frida) · [iLEAPP](https://github.com/abrignoni/iLEAPP)

</details>

<details>
<summary><b>9 · Wireless & SDR</b> — Aircrack-ng, Wifite, Bettercap, Kismet, Hcxdumptool, +4 more</summary>

- [Aircrack-ng](https://github.com/aircrack-ng/aircrack-ng) · [Wifite2](https://github.com/derv82/wifite2) · [Bettercap](https://github.com/bettercap/bettercap) · [Kismet](https://github.com/kismetwireless/kismet) · [Hcxdumptool](https://github.com/ZerBea/hcxdumptool) · [Reaver](https://github.com/t6x/reaver-wps-fork-t6x) · [Fluxion](https://github.com/FluxionNetwork/fluxion) · [Airgeddon](https://github.com/v1s1t0r1sh3r3/airgeddon) · [GNU Radio](https://github.com/gnuradio/gnuradio)

</details>

<details>
<summary><b>10 · Forensics & DFIR</b> ⭐ — Velociraptor, Volatility, Autopsy, Sleuthkit, plaso, +7 more</summary>

- [Velociraptor](https://github.com/Velocidex/velociraptor) · [Volatility 3](https://github.com/volatilityfoundation/volatility3) · [Autopsy](https://github.com/sleuthkit/autopsy) · [Sleuthkit](https://github.com/sleuthkit/sleuthkit) · [plaso/log2timeline](https://github.com/log2timeline/plaso) · [MISP](https://github.com/MISP/MISP) · [TheHive](https://github.com/TheHive-Project/TheHive) · [Cortex](https://github.com/TheHive-Project/Cortex) · [YARA](https://github.com/VirusTotal/yara) · [DFIR-IRIS](https://github.com/dfir-iris/iris-web) · [Hayabusa](https://github.com/Yamato-Security/hayabusa) · [Chainsaw](https://github.com/WithSecureLabs/chainsaw)

</details>

<details>
<summary><b>11 · Reverse Engineering</b> — Ghidra, Cutter/Radare2, x64dbg, Binary Ninja, IDA Free, +5 more</summary>

- [Ghidra](https://github.com/NationalSecurityAgency/ghidra) · [Cutter](https://github.com/rizinorg/cutter) · [Radare2](https://github.com/radareorg/radare2) · [x64dbg](https://github.com/x64dbg/x64dbg) · [Binary Ninja Free](https://binary.ninja/free/) · [IDA Free](https://hex-rays.com/ida-free/) · [angr](https://github.com/angr/angr) · [pwndbg](https://github.com/pwndbg/pwndbg) · [GEF](https://github.com/hugsy/gef) · [BinDiff](https://github.com/google/bindiff)

</details>

<details>
<summary><b>12 · Exploitation Frameworks</b> — Metasploit, Sliver, Mythic, Havoc, Empire, +2 more</summary>

Open-source C2 / framework references for **authorized red-team operations**.
- [Metasploit Framework](https://github.com/rapid7/metasploit-framework) · [Sliver](https://github.com/BishopFox/sliver) · [Mythic](https://github.com/its-a-feature/Mythic) · [Havoc](https://github.com/HavocFramework/Havoc) · [Empire (BC-Security)](https://github.com/BC-SECURITY/Empire) · [Villain](https://github.com/t3l3machus/Villain) · [Caldera](https://github.com/mitre/caldera)

</details>

<details>
<summary><b>13 · Password & Hash Attacks</b> — hashcat, John, hydra, kerbrute, CeWL, +4 more</summary>

- [hashcat](https://github.com/hashcat/hashcat) · [John the Ripper](https://github.com/openwall/john) · [hydra](https://github.com/vanhauser-thc/thc-hydra) · [kerbrute](https://github.com/ropnop/kerbrute) · [CeWL](https://github.com/digininja/CeWL) · [crunch](https://github.com/crunchsec/crunch) · [Hashes.com lookups](https://hashes.com/) · [Cupp](https://github.com/Mebus/cupp) · [Mentalist](https://github.com/sc0tfree/mentalist)

</details>

<details>
<summary><b>14 · Phishing & Social Engineering</b> — GoPhish, evilginx2, SET, Modlishka, Zphisher, King-Phisher</summary>

For **authorized awareness exercises** only.
- [GoPhish](https://github.com/gophish/gophish) · [evilginx2](https://github.com/kgretzky/evilginx2) · [SET (Social-Engineer Toolkit)](https://github.com/trustedsec/social-engineer-toolkit) · [Modlishka](https://github.com/drk1wi/Modlishka) · [Zphisher](https://github.com/htr-tech/zphisher) · [King-Phisher](https://github.com/rsmusllp/king-phisher)

</details>

<details>
<summary><b>15 · Hardware & IoT</b> — binwalk, firmwalker, EMBA, Routersploit, FACT, +3 more</summary>

- [binwalk](https://github.com/ReFirmLabs/binwalk) · [firmwalker](https://github.com/craigz28/firmwalker) · [EMBA](https://github.com/e-m-b-a/emba) · [Routersploit](https://github.com/threat9/routersploit) · [FACT](https://github.com/fkie-cad/FACT_core) · [firmware-mod-kit](https://github.com/rampageX/firmware-mod-kit) · [HardSploit](https://github.com/opale91/hardsploit) · [chipsec](https://github.com/chipsec/chipsec)

</details>

<details>
<summary><b>16 · Steganography</b> — steghide, zsteg, stegseek, exiftool, OpenStego, foremost</summary>

- [steghide](http://steghide.sourceforge.net/) · [zsteg](https://github.com/zed-0xff/zsteg) · [stegseek](https://github.com/RickdeJager/stegseek) · [exiftool](https://github.com/exiftool/exiftool) · [OpenStego](https://github.com/syvaidya/openstego) · [foremost](https://foremost.sourceforge.net/)

</details>

<details>
<summary><b>17 · AI / LLM Red Team</b> ⭐⭐ NEW — Garak, PyRIT, promptfoo, llm-guard, vigil-llm, +4 more</summary>

The category that did not exist when older toolkits were written. As LLMs become production critical, prompt-injection / jailbreak / data-exfil testing is the new frontier.
- [Garak](https://github.com/leondz/garak) — LLM vulnerability scanner
- [PyRIT (Microsoft)](https://github.com/Azure/PyRIT) — Python Risk Identification Toolkit
- [promptfoo](https://github.com/promptfoo/promptfoo) — LLM eval & red-team
- [llm-guard](https://github.com/protectai/llm-guard) — input/output guardrails
- [vigil-llm](https://github.com/deadbits/vigil-llm) — prompt injection detection
- [Rebuff](https://github.com/protectai/rebuff) — self-hardening LLM firewall
- [Counterfit (Microsoft)](https://github.com/Azure/counterfit) — adversarial ML
- [HouYi](https://github.com/LLMSecurity/HouYi) — prompt injection research
- [GPTFuzzer](https://github.com/sherdencooper/GPTFuzzer)

</details>

<details>
<summary><b>18 · Supply Chain Security</b> ⭐⭐ NEW — Syft, Grype, OSV-Scanner, cosign, dep-scan, +3 more</summary>

SBOMs, dependency CVEs, signing/attestation — the post-SolarWinds toolkit.
- [Syft](https://github.com/anchore/syft) — SBOM generator
- [Grype](https://github.com/anchore/grype) — vulnerability scanner
- [OSV-Scanner (Google)](https://github.com/google/osv-scanner)
- [Trivy](https://github.com/aquasecurity/trivy)
- [cosign (sigstore)](https://github.com/sigstore/cosign)
- [dep-scan](https://github.com/owasp-dep-scan/dep-scan)
- [Snyk CLI](https://github.com/snyk/cli)
- [npm-audit-resolver](https://github.com/naugtur/npm-audit-resolver)

</details>

<details>
<summary><b>19 · Blue Team & Detection</b> ⭐⭐ NEW — Wazuh, Sigma, Atomic Red Team, Suricata, Zeek, +6 more</summary>

Purple-team detection engineering. The defender's toolkit, often missing from offense-only repos.
- [Wazuh](https://github.com/wazuh/wazuh) · [Sigma rules](https://github.com/SigmaHQ/sigma) · [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) · [Caldera (MITRE)](https://github.com/mitre/caldera) · [Suricata](https://github.com/OISF/suricata) · [Zeek](https://github.com/zeek/zeek) · [OSSEC](https://github.com/ossec/ossec-hids) · [Velociraptor](https://github.com/Velocidex/velociraptor) · [TheHive](https://github.com/TheHive-Project/TheHive) · [MISP](https://github.com/MISP/MISP) · [Wazuh Detection Lab](https://github.com/clong/DetectionLab)

</details>

<details>
<summary><b>20 · CTF Helpers</b> — CyberChef, RsaCtfTool, pwntools, gef, pwndbg, +4 more</summary>

- [CyberChef](https://github.com/gchq/CyberChef) · [RsaCtfTool](https://github.com/RsaCtfTool/RsaCtfTool) · [pwntools](https://github.com/Gallopsled/pwntools) · [gef](https://github.com/hugsy/gef) · [pwndbg](https://github.com/pwndbg/pwndbg) · [angr](https://github.com/angr/angr) · [stegsolve](http://www.caesum.com/handbook/Stegsolve.jar) · [aperisolve](https://www.aperisolve.com/) · [Decoder.fr](https://www.dcode.fr/)

</details>

<details>
<summary><b>21 · Reporting & Notes</b> ⭐ — SysReptor, PwnDoc, Dradis, Obsidian, CherryTree, Trilium</summary>

Pentest report generation and structured note-taking — the unsexy stuff that wins clients.
- [SysReptor](https://github.com/Syslifters/sysreptor) · [PwnDoc](https://github.com/pwndoc/pwndoc) · [Dradis CE](https://github.com/dradis/dradis-ce) · [Obsidian](https://obsidian.md/) · [CherryTree](https://github.com/giuspen/cherrytree) · [Trilium](https://github.com/zadam/trilium)

</details>

<details>
<summary><b>22 · Automation & Workflows</b> — n8n, reNgine, Axiom, Project Discovery workflows, BBRF, +2 more</summary>

- [reNgine](https://github.com/yogeshojha/rengine) · [Axiom](https://github.com/pry0cc/axiom) · [BBRF (Bug Bounty Reconnaissance Framework)](https://github.com/honoki/bbrf-server) · [Sn1per](https://github.com/1N3/Sn1per) · [Osmedeus](https://github.com/j3ssie/osmedeus) · [n8n](https://github.com/n8n-io/n8n) · [Trickest workflows](https://trickest.com/)

</details>

<details>
<summary><b>23 · Learning Resources</b> — HackTheBox, TryHackMe, PortSwigger Academy, OWASP, +many</summary>

Free and paid platforms to actually learn this stuff.
- [HackTheBox](https://www.hackthebox.com/) · [TryHackMe](https://tryhackme.com/) · [PortSwigger Web Academy](https://portswigger.net/web-security) · [OWASP Top 10](https://owasp.org/www-project-top-ten/) · [PentesterLab](https://pentesterlab.com/) · [VulnHub](https://www.vulnhub.com/) · [PicoCTF](https://picoctf.org/) · [OverTheWire](https://overthewire.org/) · [HackerOne CTF](https://ctf.hacker101.com/) · [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) · [HackTricks](https://book.hacktricks.xyz/)

</details>

> See [`docs/categories.md`](docs/categories.md) for the full machine-readable catalog.

---

## Architecture

```mermaid
flowchart LR
    User([User]) -->|menu / search| CLI[arsenal.py · TUI]
    CLI --> Catalog[(tools catalog<br/>arsenal/data/tools.py)]
    CLI --> Installer[Installer Engine]
    CLI --> Doctor[Environment Doctor]
    Installer -->|apt / pipx / git| System[(Local System)]
    Installer -->|writes| State[(installed.json)]
    Doctor -->|verifies| System
    CLI -->|opens repo / docs| Browser([Browser])

    classDef red fill:#ef4444,stroke:#7f1d1d,color:#fff,stroke-width:2px;
    classDef orange fill:#f97316,stroke:#7c2d12,color:#fff;
    classDef gray fill:#1f2937,stroke:#111827,color:#fff;
    class CLI red
    class Installer,Doctor orange
    class Catalog,State,System,Browser gray
```

The launcher is **stdlib-only Python**. The tools catalog is a single source of truth (`arsenal/data/tools.py`) — every category, README section, and docs page is derived from it. Adding a tool is a one-line PR.

---

## Roadmap

- [x] **v1.0** — Core launcher, 23 categories, 200+ tools, Linux/macOS/WSL2 install
- [ ] **v1.1** — Native Windows tool detection (winget integration)
- [ ] **v1.2** — Docker-based "ephemeral toolbox" mode (`arsenal box <category>`)
- [ ] **v1.3** — Plugin system: `~/.arsenal/plugins/*.py`
- [ ] **v1.4** — Catalog auto-update from GitHub releases (`arsenal update`)
- [ ] **v2.0** — Web UI (FastAPI) with category drilldown + per-tool docs

Vote on what comes next in [Discussions](https://github.com/SharpWizard/red-arsenal/discussions).

---

## Contributing

PRs that **add a tool**, **fix an install command**, or **add a category** are the most valuable. See [CONTRIBUTING.md](CONTRIBUTING.md). All contributors are credited in releases.

```bash
# Add a tool in 4 lines
# 1. Edit arsenal/data/tools.py
# 2. Add: Tool(name="...", repo="...", install="apt install ...", category="recon")
# 3. Run python arsenal.py --validate
# 4. PR
```

---

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=SharpWizard/red-arsenal&type=Date)](https://star-history.com/#SharpWizard/red-arsenal&Date)

---

## Responsible Use

Red Arsenal **catalogs and installs publicly available security tools**. It does **not** include exploits, payloads, or evasion code. You are responsible for what you do with the tools it installs.

- ✅ Authorized penetration tests with written scope
- ✅ Bug bounty programs (within their rules)
- ✅ CTF and HackTheBox / TryHackMe labs
- ✅ Your own systems, networks, and accounts
- ✅ Defensive engineering (blue team, detection)
- ❌ Anything you don't have explicit permission to test

Unauthorized access to computer systems is illegal in virtually every jurisdiction. **The maintainers accept no liability for misuse.**

---

## License

[MIT](LICENSE) © 2026 [SharpWizard](https://github.com/SharpWizard).

Tools cataloged here remain under their respective licenses — Red Arsenal does not redistribute them.

---

<div align="center">

**If this saves you time, drop a ⭐ — it's the only way the project gets discovered.**

<sub>Made with 🖤 by red-teamers, blue-teamers, and people who refuse to maintain a 200-line `apt install` script in a Notion page.</sub>

</div>
