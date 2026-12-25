# mihomo_configuration

**Language: English | [简体中文](README.zh-cn.md)**

Mihomo configuration files and modular fragments for this repository. Please report issues or suggestions in [Issues](https://github.com/Lolicandae/blacklist-rules/issues).

## Overview

- Routes known blocked IPs and domains through your selected proxy.
- Unlocks services that are unavailable in your current region.
- Speeds up services with slow or unstable direct connections from your ISP.
- Includes per-rule UDP leak protection for TCP-only proxies without blocking domestic UDP or QUIC when your node supports UDP.

## Files & Subscriptions

> **Note**: CDN links may lag due to caching. Use the `Raw` links if you need the latest files.

### Full Configurations

| File | Description | Links |
| :--- | :--- | :---: |
| [mihomo_configuration_full_no_providers.yaml](full/mihomo_configuration_full_no_providers.yaml) | Complete configuration without `proxy-providers`. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) |
| [mihomo_configuration_full_with_providers.yaml](full/mihomo_configuration_full_with_providers.yaml) | Complete configuration with placeholder `proxy-providers` entries. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) |

### Modular Fragments

| File | Description | Links |
| :--- | :--- | :---: |
| [mihomo_configuration_routing.yaml](routing/mihomo_configuration_routing.yaml) | Only `proxy-groups`, `rules`, and `rule-providers` with all top-level YAML anchors expanded, for custom imports without extra top-level keys. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) |
| [mihomo_configuration_dns.yaml](dns/mihomo_configuration_dns.yaml) | Anchor-free DNS fragment without the outer `dns:` key, for per-section YAML quick edit. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) |
| [mihomo_configuration_sniffer.yaml](sniffer/mihomo_configuration_sniffer.yaml) | Anchor-free sniffer fragment without the outer `sniffer:` key, for per-section YAML quick edit. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) |
| [mihomo_configuration_tun_route_exclude_address.txt](tun/mihomo_configuration_tun_route_exclude_address.txt) | One CIDR per line (private and Tailscale ranges) for batch-importing TUN route exclude addresses. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) |

## Proxy Groups

### Node Selection

| Group | Description |
| :--- | :--- |
| `Proxy` | Main switch. Pick a mode or region here first for most blocked IPs and domains. |
| `All Nodes` | Lists every node from your subscription(s); pick a single node directly or use a region group. |
| `HK/TW/JP/US/SG/UK Nodes` | Filters subscription nodes to the corresponding region (`HK`, `TW`, `JP`, `US`, `SG`, or `UK`). |
| `Minimum delay` | Automatically selects the lowest-latency node in `All Nodes`. |
| `Fallback` | Uses the first available node in `All Nodes` in order, switching automatically if it fails. |
| `Load Balancing (Hashing)` | Routes requests to the same target address through the same node in `All Nodes`. |
| `Load Balancing (Round Robin)` | Distributes requests across nodes in `All Nodes` in turn. |

### Core & Policy Groups

| Group | Default | Notes |
| :--- | :---: | :--- |
| `Domestic` | `DIRECT` | Chinese mainland domains and IPs. |
| `Others` | `DIRECT` | Catch-all for unmatched traffic. Switching it to a proxy routes all unlisted non-domestic services without affecting domestic connections. |
| `AdBlock` | `REJECT` | Blocks tracking connections and advertisements. |
| `Adobe Activation Service` | `REJECT` | Switch to `DIRECT` if you use licensed Adobe software. |
| `Safe Browse` | `Proxy` | Security-related domain and process rules. |
| `Game Boosting` | `DIRECT` | Accelerates games with unstable direct ISP connectivity. |
| `Game Unlocking` | `Proxy` | Unlocks region-restricted games. |
| `Google FCM` | `Proxy` | — |

### Service Groups

| Category | Group | Default | Notes |
| :--- | :--- | :---: | :--- |
| AI | `ChatGPT` | `Proxy` | — |
| AI | `Claude` | `Proxy` | — |
| AI | `Copilot` | `DIRECT` | Switching to a proxy also proxies `www.bing.com`, which may affect Bing Search. |
| AI | `Gemini` | `Proxy` | — |
| Contact | `Discord` | `Proxy` | Covers text, images, and game resources; excludes voice channels. |
| Contact | `Telegram` | `Proxy` | — |
| Media | `Bilibili` | `DIRECT` | — |
| Media | `Disney` | `Proxy` | — |
| Media | `DMM` | `Proxy` | — |
| Media | `Netflix` | `Proxy` | — |
| Media | `Niconico` | `Proxy` | — |
| Media | `Pixiv` | `Proxy` | — |
| Media | `Spotify` | `Proxy` | — |
| Media | `Twitch` | `Proxy` | — |
| Media | `Youtube` | `Proxy` | — |
| Media | `Z-Library` | `Proxy` | — |
| Social | `Bluesky` | `Proxy` | — |
| Social | `LINUX DO` | `Proxy` | — |
| Social | `Twitter` | `Proxy` | — |
| Cloud Storage | `iCloud` | `DIRECT` | — |
| Cloud Storage | `OneDrive` | `DIRECT` | — |
| Tech & Dev | `Aliyun` | `DIRECT` | — |
| Tech & Dev | `Cloudflare` | `Proxy` | — |
| Tech & Dev | `Docker` | `DIRECT` | — |
| Tech & Dev | `GitHub` | `Proxy` | — |
| Tech & Dev | `GitLab` | `Proxy` | — |
| Tech & Dev | `Homebrew` | `DIRECT` | — |
| Tech & Dev | `Python` | `DIRECT` | — |
| Platforms & Apps | `Apple` | `DIRECT` | — |
| Platforms & Apps | `Google` | `Proxy` | — |
| Platforms & Apps | `Microsoft` | `DIRECT` | — |
| Platforms & Apps | `Steam` | `DIRECT` | — |
| Platforms & Apps | `Canva` | `Proxy` | — |
