# blacklist-rules

**Language: English | [简体中文](README.zh-cn.md)**

## Introduction

Rules for directing outbound packets.

**Update frequency**: *anytime*.

## Disclaimer

Use this repository only in legal and authorized scenarios. The rules are meant for network routing, filtering, research, and maintenance. They are not meant to support unlawful activity, violations of service terms, or violations of third-party rights.

You are responsible for how you use, share, or modify this repository. The maintainers are not responsible for misuse. This repository is provided as-is, without warranty; see the [GNU General Public License v3.0](LICENSE) for license terms.

## Repository Maintenance

Manual rule edits go in `rule_sources/*.rules`. Generated outputs live under `artifact/common/`, `artifact/individual/`, and `artifact/other/`.

To update this repository:

1. Edit the matching source file in `rule_sources/`.
2. Commit and push the source changes.
3. After the changes reach `main`, GitHub Actions validates them, then generates and commits the rule outputs.

On pull requests, GitHub Actions validates the source-generated candidates without writing output files; you do not need to commit generated outputs. Run `python workflow_scripts/build_rules.py --validate` locally before pushing. Use `--check` to compare existing outputs with the source files.

See [rule_sources/README.md](rule_sources/README.md) for the source format and maintenance rules.

Third-party providers are synchronized daily in Clash, Surge and sing-box formats. See [third_party/README.md](third_party/README.md) for links and maintenance, and [third_party/NOTICE.md](third_party/NOTICE.md) for their upstream licenses.

## Related Documents & Links

> **Note**: CDN links may lag due to caching. Use the `Raw` links if you need the latest files.

For client profiles, modular fragments, and override scripts, see [client_conf/README.md](client_conf/README.md).

### Clash

Domain rules are available as YAML and MRS. For Mihomo, use MRS with `format: mrs` and `behavior: domain`. Process rules use YAML with `behavior: classical`.

| Type | Rules | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [CustomRules Collection](artifact/common/clash/README.md) | Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.mrs) |
| [Common-Boost](artifact/individual/boost/clash/README.md) | No game & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) |
| [Common-Boost](artifact/individual/boost/clash/README.md) | Game Only & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) |
| [Common-Security](artifact/individual/security/clash/README.md) | Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) |
| [Common-Security](artifact/individual/security/clash/README.md) | Process Name Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) |
| [Common-Unlock](artifact/individual/unlock/clash/README.md) | No game & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) |
| [Common-Unlock](artifact/individual/unlock/clash/README.md) | Game Only & Domain Only | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) |

### sing-box

| Type | Rules | Links |
| :--- | :--- | :---: |
| [CustomRules Collection](artifact/common/sing-box/README.md) | Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/sing-box/blacklistrules_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/sing-box/blacklistrules_domainonly.json) |
| [Common-Boost](artifact/individual/boost/sing-box/README.md) | No game & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) |
| [Common-Boost](artifact/individual/boost/sing-box/README.md) | Game Only & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) |
| [Common-Security](artifact/individual/security/sing-box/README.md) | Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) |
| [Common-Security](artifact/individual/security/sing-box/README.md) | Process Name Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) |
| [Common-Unlock](artifact/individual/unlock/sing-box/README.md) | No game & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) |
| [Common-Unlock](artifact/individual/unlock/sing-box/README.md) | Game Only & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) |

### Surge

| Type | Rules | Links |
| :--- | :--- | :---: |
| [CustomRules Collection](artifact/common/surge/README.md) | Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/surge/blacklistrules_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list) |
| [Common-Boost](artifact/individual/boost/surge/README.md) | No game & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) |
| [Common-Boost](artifact/individual/boost/surge/README.md) | Game Only & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) |
| [Common-Security](artifact/individual/security/surge/README.md) | Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_domainonly.list) |
| [Common-Security](artifact/individual/security/surge/README.md) | Process Name Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_processnameonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_processnameonly.list) |
| [Common-Unlock](artifact/individual/unlock/surge/README.md) | No game & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) |
| [Common-Unlock](artifact/individual/unlock/surge/README.md) | Game Only & Domain Only | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockedgames_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockedgames_domainonly.list) |
