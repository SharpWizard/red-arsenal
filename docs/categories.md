# Catalog Index

This file is a flat reference. The same data is rendered in the
[README](../README.md#-categories) with collapsible sections, and is the
source-of-truth in [`arsenal/data/tools.py`](../arsenal/data/tools.py).

To regenerate this file from the catalog:

```bash
python3 arsenal.py --list | column -t -s $'\t'
```

## Categories

1. **Anonymity & Privacy** — Tor, ProxyChains-NG, Mullvad VPN, Whonix, Tails, AnonSurf
2. **OSINT & Information Gathering** — Maltego, Sherlock, Maigret, Spiderfoot, GHunt, Holehe, theHarvester, Recon-ng, Photon, PhoneInfoga, Mosint, Toutatis, WhatsMyName, Snoop
3. **Modern Recon (ProjectDiscovery)** ★ — nuclei, httpx, subfinder, naabu, katana, dnsx, chaos-client, interactsh, notify, tlsx, gowitness
4. **Web Application Testing** — Burp, ZAP, sqlmap, ffuf, gobuster, feroxbuster, dalfox, wpscan, Nikto, Wapiti, XSStrike, Commix, nuclei-templates, Arjun, ParamSpider, SecLists, tplmap, SSRFmap
5. **API & GraphQL** ★ — Kiterunner, InQL, graphql-cop, GraphQL Voyager, Akto, Postman, Insomnia, Hetty, Caido
6. **Cloud Security** ★ — Prowler, ScoutSuite, CloudFox, Pacu, CloudSploit, Cartography, enumerate-iam, aws-recon, PMapper, Stormspotter, PurplePanda, CloudBrute
7. **Container & Kubernetes** ★ — Trivy, Grype, kube-hunter, kubescape, kube-bench, Peirates, Dockle, Falco, Hadolint, Checkov
8. **Mobile Application Testing** — MobSF, Frida, Objection, jadx, apktool, Drozer, House, Quark-Engine, androguard, r2frida, iLEAPP
9. **Wireless & SDR** — Aircrack-ng, Wifite2, Bettercap, Kismet, Hcxdumptool, Reaver, Fluxion, Airgeddon, GNU Radio
10. **Forensics & DFIR** ★ — Velociraptor, Volatility 3, Autopsy, Sleuthkit, plaso, MISP, TheHive, Cortex, YARA, DFIR-IRIS, Hayabusa, Chainsaw
11. **Reverse Engineering** — Ghidra, Cutter, Radare2, x64dbg, Binary Ninja Free, IDA Free, angr, pwndbg, GEF, BinDiff
12. **Exploitation Frameworks** — Metasploit, Sliver, Mythic, Havoc, Empire, Villain, Caldera
13. **Password & Hash Attacks** — hashcat, John, hydra, kerbrute, CeWL, crunch, Hashes.com, Cupp, Mentalist
14. **Phishing & Social Engineering** — GoPhish, evilginx2, SET, Modlishka, Zphisher, King-Phisher
15. **Hardware & IoT** — binwalk, firmwalker, EMBA, Routersploit, FACT, firmware-mod-kit, HardSploit, CHIPSEC
16. **Steganography** — steghide, zsteg, stegseek, exiftool, OpenStego, foremost
17. **AI / LLM Red Team** ★★ — Garak, PyRIT, promptfoo, llm-guard, vigil-llm, Rebuff, Counterfit, HouYi, GPTFuzzer
18. **Supply Chain Security** ★★ — Syft, Grype, OSV-Scanner, Trivy, cosign, dep-scan, Snyk CLI, npm-audit-resolver
19. **Blue Team & Detection** ★★ — Wazuh, Sigma, Atomic Red Team, Caldera, Suricata, Zeek, OSSEC, Velociraptor, TheHive, MISP, DetectionLab
20. **CTF Helpers** — CyberChef, RsaCtfTool, pwntools, gef, pwndbg, angr, stegsolve, aperisolve, dCode
21. **Reporting & Notes** ★ — SysReptor, PwnDoc, Dradis CE, Obsidian, CherryTree, Trilium
22. **Learning Resources** — HackTheBox, TryHackMe, PortSwigger Academy, OWASP, PentesterLab, VulnHub, PicoCTF, OverTheWire, HackerOne CTF, PayloadsAllTheThings, HackTricks
23. **Automation & Workflows** — reNgine, Axiom, BBRF, Sn1per, Osmedeus, n8n, Trickest

★ = category not present in legacy `hackingtool`-style repos.
★★ = category that did not meaningfully exist when those repos were written.
