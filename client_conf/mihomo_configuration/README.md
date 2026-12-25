[Repository Home](../../README.md) / [Client Configurations](../README.md) / **mihomo_configuration**

<h1 align="center">Mihomo Configuration Profiles &amp; Fragments</h1>

<p align="center">Complete <strong>Mihomo (Clash Meta)</strong> YAML profiles and anchor-free modular fragments (routing, DNS, sniffer, TUN) with per-rule UDP leak protection</p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#subscriptions">Subscriptions</a> ·
  <a href="#proxy-groups">Proxy Groups</a>
</p>

## Overview

- Routes known blocked IPs and domains through the selected proxy outbound.
- Provides access to services restricted in the current region.
- Optimizes routing for services with slow or unstable direct ISP connectivity.
- Implements per-rule UDP leak protection for TCP-only proxies without blocking domestic UDP or QUIC traffic on UDP-capable nodes.

Please submit issues or suggestions in [Issues](https://github.com/Lolicandae/blacklist-rules/issues).

## Subscriptions

> [!NOTE]
> CDN links may lag due to caching. Prefer the Raw links when you need the latest files.

- Use **Full Configurations** when importing a standalone profile directly.
- Use **Modular Fragments** when importing routing, DNS, sniffer, or TUN sections separately into a custom profile.

### Full Configurations

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [mihomo_configuration_full_no_providers.yaml](full/mihomo_configuration_full_no_providers.yaml) | Complete configuration without `proxy-providers`. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) |
| [mihomo_configuration_full_with_providers.yaml](full/mihomo_configuration_full_with_providers.yaml) | Complete configuration with placeholder `proxy-providers` entries. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) |

### Modular Fragments

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [mihomo_configuration_routing.yaml](routing/mihomo_configuration_routing.yaml) | Contains only `proxy-groups`, `rules`, and `rule-providers` with all top-level YAML anchors expanded. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) |
| [mihomo_configuration_dns.yaml](dns/mihomo_configuration_dns.yaml) | Anchor-free DNS fragment without the outer `dns:` key. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) |
| [mihomo_configuration_sniffer.yaml](sniffer/mihomo_configuration_sniffer.yaml) | Anchor-free sniffer fragment without the outer `sniffer:` key. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) |
| [mihomo_configuration_tun_route_exclude_address.txt](tun/mihomo_configuration_tun_route_exclude_address.txt) | One CIDR per line (private and Tailscale ranges) for batch-importing TUN route exclude addresses. | [TXT](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) | [TXT](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) |

## Proxy Groups

### Node Selection

| Group | Description |
| :--- | :--- |
| `Proxy` | Primary proxy policy group. Select a mode or region here for most blocked IPs and domains. |
| `All Nodes` | Lists all nodes from configured subscription(s) for direct selection or use by regional groups. |
| `HK/TW/JP/US/SG/UK Nodes` | Filters subscription nodes by region (`HK`, `TW`, `JP`, `US`, `SG`, or `UK`). |
| `Minimum delay` | Automatically selects the node with the lowest latency in `All Nodes`. |
| `Fallback` | Uses the first available node in `All Nodes` in order and switches automatically upon failure. |
| `Load Balancing (Hashing)` | Assigns requests sharing the same target address to the same node in `All Nodes`. |
| `Load Balancing (Round Robin)` | Distributes requests sequentially across nodes in `All Nodes`. |

### Core Policy Groups

| Group | Default | Notes |
| :--- | :---: | :--- |
| `Domestic` | `DIRECT` | Chinese mainland domains and IP ranges. |
| `Others` | `DIRECT` | Default fallback for unmatched traffic. When set to a proxy, routes unmatched non-domestic traffic through that proxy without affecting domestic connections. |
| `AdBlock` | `REJECT` | Blocks tracking connections and advertisements. |
| `Adobe Activation Service` | `REJECT` | Set to `DIRECT` when using licensed Adobe software. |
| `Safe Browse` | `Proxy` | Security-related domain and process rules. |
| `Game Boosting` | `DIRECT` | Accelerates games with unstable direct ISP connectivity. |
| `Game Unlocking` | `Proxy` | Enables access to region-restricted games. |
| `Google FCM` | `Proxy` | — |

<details>
<summary>View all 33 service groups</summary>

| Category | Group | Default | Notes |
| :--- | :--- | :---: | :--- |
| AI | `ChatGPT` | `Proxy` | — |
| AI | `Claude` | `Proxy` | — |
| AI | `Copilot` | `DIRECT` | When set to a proxy, `www.bing.com` is also proxied, which may affect Bing Search. |
| AI | `Gemini` | `Proxy` | — |
| Communication | `Discord` | `Proxy` | Covers text, media, and game resources; excludes voice channels. |
| Communication | `Telegram` | `Proxy` | — |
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
| Infrastructure & Dev | `Aliyun` | `DIRECT` | — |
| Infrastructure & Dev | `Cloudflare` | `Proxy` | — |
| Infrastructure & Dev | `Docker` | `DIRECT` | — |
| Infrastructure & Dev | `GitHub` | `Proxy` | — |
| Infrastructure & Dev | `GitLab` | `Proxy` | — |
| Infrastructure & Dev | `Homebrew` | `DIRECT` | — |
| Infrastructure & Dev | `Python` | `DIRECT` | — |
| Platforms & Apps | `Apple` | `DIRECT` | — |
| Platforms & Apps | `Google` | `Proxy` | — |
| Platforms & Apps | `Microsoft` | `DIRECT` | — |
| Platforms & Apps | `Steam` | `DIRECT` | — |
| Platforms & Apps | `Canva` | `Proxy` | — |

</details>
