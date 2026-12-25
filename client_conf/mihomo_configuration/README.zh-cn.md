# mihomo_configuration

**语言选择：[English](README.md) | 简体中文**

本目录提供 Mihomo 完整配置与模块化片段。如果发现问题或有改进建议，请在 [Issues](https://github.com/Lolicandae/blacklist-rules/issues) 中反馈。

## 概述

- 代理受防火墙屏蔽的已知 IP 与域名；
- 解锁当前所在地区尚不可用的部分应用服务；
- 加速受当前 ISP 链路影响、加载缓慢或连接不稳的部分服务；
- 内置逐规则 UDP 防泄露拦截：纯 TCP 节点不会让 UDP 穿透到直连或其他策略组，且不影响国内直连 UDP 或支持 UDP 节点的 QUIC。

## 文件与订阅

> **提示**：CDN 镜像链接可能因为缓存而滞后。需要最新文件时，请优先使用 `Raw` 链接。

### 完整配置

| 文件 | 说明 | 链接 |
| :--- | :--- | :---: |
| [mihomo_configuration_full_no_providers.yaml](full/mihomo_configuration_full_no_providers.yaml) | 不含 `proxy-providers` 的完整配置。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) |
| [mihomo_configuration_full_with_providers.yaml](full/mihomo_configuration_full_with_providers.yaml) | 带 `proxy-providers` 占位示例的完整配置。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) |

### 模块化片段

| 文件 | 说明 | 链接 |
| :--- | :--- | :---: |
| [mihomo_configuration_routing.yaml](routing/mihomo_configuration_routing.yaml) | 仅保留 `proxy-groups`、`rules` 与 `rule-providers`（已展开所有顶层 YAML 锚点），适用于仅导入策略组与分流规则的自定义配置场景。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) |
| [mihomo_configuration_dns.yaml](dns/mihomo_configuration_dns.yaml) | 展开锚点且不含外层 `dns:` 键的纯片段，适用于客户端单段 YAML 快速编辑。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) |
| [mihomo_configuration_sniffer.yaml](sniffer/mihomo_configuration_sniffer.yaml) | 展开锚点且不含外层 `sniffer:` 键的纯片段，适用于客户端单段 YAML 快速编辑。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) |
| [mihomo_configuration_tun_route_exclude_address.txt](tun/mihomo_configuration_tun_route_exclude_address.txt) | 每行一个 CIDR（含本地私有网段及 Tailscale 网段），适用于 TUN 排除路由网段的批量导入。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) |

## 代理组

### 节点选择

| 代理组 | 说明 |
| :--- | :--- |
| `Proxy` | 主开关。请先选择一种模式或地区，以访问大多数受防火墙屏蔽的 IP 或域名。 |
| `All Nodes` | 显示订阅中的全部节点，可直接选择节点，也可选择其他地区组中的节点。 |
| `HK/TW/JP/US/SG/UK Nodes` | 仅筛选对应地区（`HK`、`TW`、`JP`、`US`、`SG`、`UK`）的订阅节点。 |
| `Minimum delay` | 自动选择 `All Nodes` 中延迟最低的节点。 |
| `Fallback` | 按节点顺序使用 `All Nodes` 中第一个可用节点；当前节点不可用时自动切换。 |
| `Load Balancing (Hashing)` | 将目标地址相同的请求分配到 `All Nodes` 中的同一代理节点。 |
| `Load Balancing (Round Robin)` | 将所有请求轮流分配到 `All Nodes` 中的不同代理节点。 |

### 核心与策略组

| 代理组 | 默认 | 说明 |
| :--- | :---: | :--- |
| `Domestic` | `DIRECT` | 中国大陆域名和 IP。 |
| `Others` | `DIRECT` | 未匹配规则的兜底流量。切换为代理后将代理未被上方策略组列出的海外服务，不会影响国内连接。 |
| `AdBlock` | `REJECT` | 阻止跟踪连接和广告。 |
| `Adobe Activation Service` | `REJECT` | 若使用正版 Adobe 软件，可切换为 `DIRECT`。 |
| `Safe Browse` | `Proxy` | 安全相关的域名和进程规则。 |
| `Game Boosting` | `DIRECT` | 加速部分无法通过当前 ISP 稳定联网的游戏。 |
| `Game Unlocking` | `Proxy` | 解锁部分未向某些地区提供服务的游戏。 |
| `Google FCM` | `Proxy` | — |

### 服务分组

| 分类 | 代理组 | 默认 | 说明 |
| :--- | :--- | :---: | :--- |
| AI | `ChatGPT` | `Proxy` | — |
| AI | `Claude` | `Proxy` | — |
| AI | `Copilot` | `DIRECT` | 切换为代理后 `www.bing.com` 也会走代理，可能影响 Bing 搜索体验。 |
| AI | `Gemini` | `Proxy` | — |
| 通讯 | `Discord` | `Proxy` | 包含文本、图片和游戏资源，不包含语音频道服务。 |
| 通讯 | `Telegram` | `Proxy` | — |
| 媒体 | `Bilibili` | `DIRECT` | — |
| 媒体 | `Disney` | `Proxy` | — |
| 媒体 | `DMM` | `Proxy` | — |
| 媒体 | `Netflix` | `Proxy` | — |
| 媒体 | `Niconico` | `Proxy` | — |
| 媒体 | `Pixiv` | `Proxy` | — |
| 媒体 | `Spotify` | `Proxy` | — |
| 媒体 | `Twitch` | `Proxy` | — |
| 媒体 | `Youtube` | `Proxy` | — |
| 媒体 | `Z-Library` | `Proxy` | — |
| 社交 | `Bluesky` | `Proxy` | — |
| 社交 | `LINUX DO` | `Proxy` | — |
| 社交 | `Twitter` | `Proxy` | — |
| 云存储 | `iCloud` | `DIRECT` | — |
| 云存储 | `OneDrive` | `DIRECT` | — |
| 技术服务 | `Aliyun` | `DIRECT` | — |
| 技术服务 | `Cloudflare` | `Proxy` | — |
| 技术服务 | `Docker` | `DIRECT` | — |
| 技术服务 | `GitHub` | `Proxy` | — |
| 技术服务 | `GitLab` | `Proxy` | — |
| 技术服务 | `Homebrew` | `DIRECT` | — |
| 技术服务 | `Python` | `DIRECT` | — |
| 平台与应用 | `Apple` | `DIRECT` | — |
| 平台与应用 | `Google` | `Proxy` | — |
| 平台与应用 | `Microsoft` | `DIRECT` | — |
| 平台与应用 | `Steam` | `DIRECT` | — |
| 平台与应用 | `Canva` | `Proxy` | — |
