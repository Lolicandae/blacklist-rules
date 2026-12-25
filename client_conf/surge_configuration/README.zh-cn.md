[仓库首页](../../README.zh-cn.md) / [客户端配置](../README.zh-cn.md) / **surge_configuration**

<h1 align="center">Surge 配置文件</h1>

<p align="center">包含地区节点策略组、精细化服务策略组与出站分流规则的 <strong>Surge</strong> 完整配置文件</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#概述">概述</a> ·
  <a href="#订阅链接">订阅链接</a> ·
  <a href="#策略组说明">策略组说明</a>
</p>

## 概述

- 将已知受限 IP 与域名经由指定代理出站；
- 访问当前所在地区不可用的应用服务；
- 优化受当前 ISP 链路影响、连接缓慢或不稳定的服务。

如有问题或建议，请在 [Issues](https://github.com/Lolicandae/blacklist-rules/issues) 中反馈。

## 订阅链接

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接（Raw）。

> [!TIP]
> 使用前请将 `All Nodes` 策略组中的 `Your Subscription URL` 替换为实际订阅链接。

| 文件 | 说明 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [surge_configuration.conf](surge_configuration.conf) | 完整 Surge 配置文件。 | [CONF](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/surge_configuration/surge_configuration.conf) | [CONF](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/surge_configuration/surge_configuration.conf) |

## 策略组说明

### 节点选择

| 策略组 | 说明 |
| :--- | :--- |
| `Proxy` | 默认代理策略组。用于访问大多数受限 IP 与域名。 |
| `All Nodes` | 汇总已配置订阅中的全部节点，支持直接选用或供地区策略组筛选。 |
| `HK/TW/JP/US/SG/UK Nodes` | 按地区（`HK`、`TW`、`JP`、`US`、`SG`、`UK`）筛选订阅节点。 |
| `Minimum delay` | 自动选择 `All Nodes` 中延迟最低的节点。 |
| `Fallback` | 按顺序选用 `All Nodes` 中首个可用节点；故障时自动切换。 |
| `Load Balancing (Hashing)` | 将目标地址相同的请求分配至 `All Nodes` 中的同一节点。 |
| `Load Balancing (Round Robin)` | 将请求轮询分配至 `All Nodes` 中的不同节点。 |

### 核心策略组

| 策略组 | 默认出口 | 说明 |
| :--- | :---: | :--- |
| `Domestic` | `DIRECT` | 中国大陆域名与 IP 段。 |
| `Others` | `DIRECT` | 未匹配流量兜底。切换为代理后仅代理未列出的非国内服务，不影响国内连接。 |
| `AdBlock` | `REJECT` | 拦截跟踪连接与广告域名。 |
| `Adobe Activation Service` | `REJECT` | 使用正版 Adobe 软件时可切换为 `DIRECT`。 |
| `Safe Browse` | `Proxy` | 安全相关的域名与进程规则。 |
| `Game Boosting` | `DIRECT` | 优化直连不稳定的游戏联网流量。 |
| `Game Unlocking` | `Proxy` | 解除部分游戏的地区访问限制。 |
| `Google FCM` | `Proxy` | — |

<details>
<summary>展开查看全部 33 个服务分组</summary>

| 分类 | 策略组 | 默认出口 | 说明 |
| :--- | :--- | :---: | :--- |
| AI | `ChatGPT` | `Proxy` | — |
| AI | `Claude` | `Proxy` | — |
| AI | `Copilot` | `DIRECT` | 切换为代理后 `www.bing.com` 将同步走代理，可能影响 Bing 搜索体验。 |
| AI | `Gemini` | `Proxy` | — |
| 通讯 | `Discord` | `Proxy` | 涵盖文本、图片及游戏资源，不含语音频道服务。 |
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
| 开发与基础设施 | `Aliyun` | `DIRECT` | — |
| 开发与基础设施 | `Cloudflare` | `Proxy` | — |
| 开发与基础设施 | `Docker` | `DIRECT` | — |
| 开发与基础设施 | `GitHub` | `Proxy` | — |
| 开发与基础设施 | `GitLab` | `Proxy` | — |
| 开发与基础设施 | `Homebrew` | `DIRECT` | — |
| 开发与基础设施 | `Python` | `DIRECT` | — |
| 平台与应用 | `Apple` | `DIRECT` | — |
| 平台与应用 | `Google` | `Proxy` | — |
| 平台与应用 | `Microsoft` | `DIRECT` | — |
| 平台与应用 | `Steam` | `DIRECT` | — |
| 平台与应用 | `Canva` | `Proxy` | — |

</details>
