<p align="center">
  <img src="assets/blacklist-rules-icon.svg" width="112" height="112" alt="blacklist-rules">
</p>

<h1 align="center">blacklist-rules</h1>

<p align="center">Outbound routing rule sets (<strong>YAML / MRS</strong>, <strong>JSON rule-set v3</strong>, <strong>LIST</strong>), daily synchronized third-party rules, modular client profiles, and JavaScript override scripts with per-rule UDP leak protection for <strong>Clash / Mihomo</strong>, <strong>sing-box</strong>, and <strong>Surge</strong></p>

<p align="center">
  <a href="https://github.com/Lolicandae/blacklist-rules/actions/workflows/build-rules.yml"><img src="https://img.shields.io/github/actions/workflow/status/Lolicandae/blacklist-rules/build-rules.yml?branch=main&style=flat-square&label=build-rules" alt="Build Rules status"></a>
  <a href="https://github.com/Lolicandae/blacklist-rules/actions/workflows/sync-third-party-rules.yml"><img src="https://img.shields.io/github/actions/workflow/status/Lolicandae/blacklist-rules/sync-third-party-rules.yml?branch=main&style=flat-square&label=sync-third-party" alt="Sync Third-Party Rules status"></a>
  <a href="https://github.com/Lolicandae/blacklist-rules/actions/workflows/validate-client-configs.yml"><img src="https://img.shields.io/github/actions/workflow/status/Lolicandae/blacklist-rules/validate-client-configs.yml?branch=main&style=flat-square&label=client-configs" alt="Client Configs validation status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-4C3B78?style=flat-square" alt="GPL-3.0 License"></a>
</p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#key-features">Key Features</a> ·
  <a href="#rule-subscriptions">Rule Subscriptions</a> ·
  <a href="#maintenance">Maintenance</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="#disclaimer-and-license">Disclaimer and License</a>
</p>

## Overview

| Section | Scope | Update Frequency | Document |
| :--- | :--- | :---: | :--- |
| Client Configurations | Full profiles, modular fragments, and JavaScript override scripts. | On demand | [Client Configurations](client_conf/README.md) |
| Custom Rule Sets | Outbound routing rules maintained in this repository. | On demand | [Rule Subscriptions](#rule-subscriptions) |
| Third-Party Rule Sets | Upstream rule sets (CN, GFW, AI, Media, Dev Tools, etc.). | Daily (03:23 UTC+8) | [Third-Party Rules](third_party/README.md) |
| Maintenance Guide | Source rule format, build workflow, and verification. | — | [Maintenance Guide](rule_sources/README.md) |

## Key Features

- **Multi-Client Rule Artifacts**: Compiles unified source rules into Clash / Mihomo (`YAML` and binary `MRS`), sing-box (`JSON` rule-set format v3), and Surge (`LIST`).
- **Daily Synchronized Upstream Rules**: Automatically syncs curated rule sets from MetaCubeX, Loyalsoldier, Cats-Team, peiyingyao, blackmatrix7, and coderbean via GitHub Actions.
- **Ready-to-Use Client Configurations**: Provides standalone Mihomo profiles, anchor-free modular fragments (`routing`, `dns`, `sniffer`, `tun`), JavaScript override scripts (with or without replacing `dns`), and a Surge profile.
- **Per-Rule UDP Leak Protection**: Mihomo profiles and override scripts prevent UDP leaks on TCP-only proxies without blocking domestic UDP or QUIC traffic on UDP-capable nodes.
- **Automated CI Validation**: Pull requests and `main` builds verify source syntax, MRS compilation, client configuration parity, and Mihomo core syntax automatically.

## Rule Subscriptions

> [!NOTE]
> CDN links may lag due to caching. Prefer the Raw links when you need the latest files.

### Clash

Domain rules are provided in YAML and MRS formats. For Mihomo, use MRS with `format: mrs` and `behavior: domain`. Process rules use YAML with `behavior: classical`.

| Rule Set | Scope | Raw YAML | Raw MRS | CDN YAML | CDN MRS |
| :--- | :--- | :---: | :---: | :---: | :---: |
| [CustomRules Collection](artifact/common/clash/README.md) | Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.mrs) |
| [Common-Boost](artifact/individual/boost/clash/README.md) | Non-Game & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) |
| [Common-Boost](artifact/individual/boost/clash/README.md) | Game Only & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) |
| [Common-Security](artifact/individual/security/clash/README.md) | Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) |
| [Common-Security](artifact/individual/security/clash/README.md) | Process Name Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — |
| [Common-Unlock](artifact/individual/unlock/clash/README.md) | Non-Game & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) |
| [Common-Unlock](artifact/individual/unlock/clash/README.md) | Game Only & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) |

### sing-box

| Rule Set | Scope | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [CustomRules Collection](artifact/common/sing-box/README.md) | Domain Only | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/sing-box/blacklistrules_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/sing-box/blacklistrules_domainonly.json) |
| [Common-Boost](artifact/individual/boost/sing-box/README.md) | Non-Game & Domain Only | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) |
| [Common-Boost](artifact/individual/boost/sing-box/README.md) | Game Only & Domain Only | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) |
| [Common-Security](artifact/individual/security/sing-box/README.md) | Domain Only | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) |
| [Common-Security](artifact/individual/security/sing-box/README.md) | Process Name Only | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) |
| [Common-Unlock](artifact/individual/unlock/sing-box/README.md) | Non-Game & Domain Only | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) |
| [Common-Unlock](artifact/individual/unlock/sing-box/README.md) | Game Only & Domain Only | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) |

### Surge

| Rule Set | Scope | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [CustomRules Collection](artifact/common/surge/README.md) | Domain Only | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/surge/blacklistrules_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list) |
| [Common-Boost](artifact/individual/boost/surge/README.md) | Non-Game & Domain Only | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) |
| [Common-Boost](artifact/individual/boost/surge/README.md) | Game Only & Domain Only | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) |
| [Common-Security](artifact/individual/security/surge/README.md) | Domain Only | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_domainonly.list) |
| [Common-Security](artifact/individual/security/surge/README.md) | Process Name Only | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_processnameonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_processnameonly.list) |
| [Common-Unlock](artifact/individual/unlock/surge/README.md) | Non-Game & Domain Only | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) |
| [Common-Unlock](artifact/individual/unlock/surge/README.md) | Game Only & Domain Only | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockedgames_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockedgames_domainonly.list) |

## Maintenance

1. Modify the corresponding source file in `rule_sources/*.rules` (never edit generated outputs under `artifact/` directly).
2. Commit and push the source changes.
3. Once merged into `main`, GitHub Actions validates the sources, builds the Clash, Surge, and sing-box outputs, and commits them automatically.

<details>
<summary>Local verification and reference links</summary>

For pull requests, GitHub Actions validates source-generated candidates without modifying published outputs. To verify locally before pushing, run:

```powershell
python workflow_scripts/build_rules.py --validate
python workflow_scripts/build_rules.py --check
```

- Source format specifications and maintenance rules: [rule_sources/README.md](rule_sources/README.md)
- Third-party rule synchronization and subscription links: [third_party/README.md](third_party/README.md)
- Third-party upstream licenses: [third_party/NOTICE.md](third_party/NOTICE.md)

</details>

## FAQ

<details>
<summary>Should Mihomo use <code>.mrs</code> or <code>.yaml</code> rule sets?</summary>

For domain and IP rules, prefer `.mrs` with `format: mrs` and `behavior: domain` (or `ipcidr`) on Mihomo for smaller file size, faster loading, and lower memory usage. Process-name rules do not support MRS and remain YAML with `behavior: classical`.

</details>

<details>
<summary>What is the difference between Raw and CDN links?</summary>

Raw links (`raw.githubusercontent.com`) always serve the latest committed files immediately. CDN links (`fastly.jsdelivr.net`) offer accelerated access in some networks but may lag behind `main` due to edge caching.

</details>

<details>
<summary>When should I choose full Mihomo profiles, modular fragments, or JS override scripts?</summary>

- **Full Mihomo profiles** (`client_conf/mihomo_configuration/full/`): Import directly as a standalone profile.
- **Modular fragments** (`client_conf/mihomo_configuration/`): Import `routing`, `dns`, `sniffer`, or `tun` sections independently into an existing custom profile.
- **JavaScript override scripts** (`client_conf/mihomo_override/`): Apply proxy groups, routing rules, TUN, sniffer, and optional DNS settings on top of an existing subscription.

See [Client Configurations](client_conf/README.md) for a side-by-side comparison.

</details>

<details>
<summary>How do Mihomo configs prevent UDP leaks without breaking domestic UDP or QUIC?</summary>

Each policy-group rule (every rule except the two literal `DIRECT` rules `private_ip` and `private_domain`) is paired immediately with an explicit UDP guard (`AND,((NETWORK,UDP),(RULE-SET,<name>)),REJECT` or `AND,((NETWORK,UDP),(GEOIP,CN,no-resolve)),REJECT`), followed by a tail fallback (`NETWORK, UDP, Others` then `NETWORK, UDP, REJECT`). When the selected target is `DIRECT` or a UDP-capable proxy, traffic (including QUIC) matches the primary rule normally; when a proxy is TCP-only, Mihomo skips the primary rule for UDP and the adjacent guard rejects the packet immediately instead of allowing it to fall through to `DIRECT` or another policy group.

</details>

<details>
<summary>How do I reference sing-box rule sets?</summary>

All sing-box rule sets in this repository follow JSON rule-set format version 3. Reference them in `route.rule_set` with `"type": "remote"` and `"format": "source"` (see the `sing-box/README.md` files under `artifact/` for ready-to-use examples).

</details>

## Disclaimer and License

Use this repository only in legal and authorized scenarios. The rules are intended for network routing, filtering, research, and maintenance, and must not be used to support unlawful activity, violations of service terms, or violations of third-party rights.

You are responsible for how you use, share, or modify this repository. The maintainers assume no liability for misuse. This repository is provided as-is, without warranty; see the [GNU General Public License v3.0](LICENSE) for license terms.
