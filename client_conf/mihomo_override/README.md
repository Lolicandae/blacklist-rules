[Repository Home](../../README.md) / [Client Configurations](../README.md) / **mihomo_override**

<h1 align="center">Mihomo Override Scripts</h1>

<p align="center">JavaScript override scripts for <strong>Mihomo (Clash Meta)</strong> applying proxy groups, routing rules, per-rule UDP leak protection, TUN, sniffer, and optional DNS settings on top of an existing subscription</p>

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

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [mihomo_override.js](mihomo_override.js) | Full override script (DNS, TUN, sniffer, proxy groups, and routing rules). | [JS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override.js) | [JS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override.js) |
| [mihomo_override_no_dns.js](mihomo_override_no_dns.js) | Same override script while preserving the existing `dns` configuration. | [JS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override_no_dns.js) | [JS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override_no_dns.js) |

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
