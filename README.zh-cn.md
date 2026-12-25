<p align="center">
  <img src="assets/blacklist-rules-icon.svg" width="112" height="112" alt="blacklist-rules">
</p>

<h1 align="center">blacklist-rules · 黑名单规则</h1>

<p align="center">面向 <strong>Clash / Mihomo</strong>（YAML / MRS）、<strong>sing-box</strong>（JSON v3 规则集）与 <strong>Surge</strong>（LIST）的出站分流规则、每日同步第三方规则集、模块化客户端配置及内置防 UDP 泄露的 JavaScript 覆写脚本</p>

<p align="center">
  <a href="https://github.com/Lolicandae/blacklist-rules/actions/workflows/build-rules.yml"><img src="https://img.shields.io/github/actions/workflow/status/Lolicandae/blacklist-rules/build-rules.yml?branch=main&style=flat-square&label=build-rules" alt="Build Rules 状态"></a>
  <a href="https://github.com/Lolicandae/blacklist-rules/actions/workflows/sync-third-party-rules.yml"><img src="https://img.shields.io/github/actions/workflow/status/Lolicandae/blacklist-rules/sync-third-party-rules.yml?branch=main&style=flat-square&label=sync-third-party" alt="Sync Third-Party Rules 状态"></a>
  <a href="https://github.com/Lolicandae/blacklist-rules/actions/workflows/validate-client-configs.yml"><img src="https://img.shields.io/github/actions/workflow/status/Lolicandae/blacklist-rules/validate-client-configs.yml?branch=main&style=flat-square&label=client-configs" alt="Client Configs 校验状态"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-4C3B78?style=flat-square" alt="GPL-3.0 许可证"></a>
</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#目录概览">目录概览</a> ·
  <a href="#核心特性">核心特性</a> ·
  <a href="#规则订阅">规则订阅</a> ·
  <a href="#维护方式">维护方式</a> ·
  <a href="#常见问题">常见问题</a> ·
  <a href="#免责声明与许可">免责声明与许可</a>
</p>

## 目录概览

| 模块 | 内容范围 | 更新频率 | 文档 |
| :--- | :--- | :---: | :--- |
| 客户端配置 | 完整配置、模块化配置片段及 JavaScript 覆写脚本。 | 按需更新 | [客户端配置文档](client_conf/README.zh-cn.md) |
| 自有规则集 | 由本仓库直接维护的出站分流规则集。 | 按需更新 | [规则订阅链接](#规则订阅) |
| 第三方规则集 | 上游规则集（国内、GFW、AI、流媒体、开发工具等）。 | 每日 03:23（UTC+8） | [第三方规则文档](third_party/README.zh-cn.md) |
| 维护指南 | 源规则格式规范、构建流程及本地校验。 | — | [维护指南](rule_sources/README.zh-cn.md) |

## 核心特性

- **多内核规则产物**：由统一源文件自动构建 Clash / Mihomo（`YAML` 与二进制 `MRS`）、sing-box（`JSON` 规则集 v3）及 Surge（`LIST`）规则集。
- **每日自动同步上游规则**：通过 GitHub Actions 定时同步 MetaCubeX、Loyalsoldier、Cats-Team、peiyingyao、blackmatrix7 与 coderbean 等上游规则集。
- **即用型客户端配置**：提供 Mihomo 完整配置、已展开锚点的模块化片段（`routing`、`dns`、`sniffer`、`tun`）、可选是否覆写 `dns` 的 JavaScript 覆写脚本，以及 Surge 配置文件。
- **逐规则防 UDP 泄露**：Mihomo 配置文件与覆写脚本内置逐规则 UDP 防护，避免纯 TCP 节点下的 UDP 流量穿透泄露，同时不影响国内直连 UDP 与支持 UDP 节点的 QUIC 流量。
- **CI 自动化校验**：Pull Request 与 `main` 构建均自动校验源规则语法、MRS 编译产物、客户端配置一致性及 Mihomo 内核语法。

## 规则订阅

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接（Raw）。

### Clash

域名规则提供 YAML 与 MRS 两种格式。Mihomo 可使用 MRS 格式（`format: mrs`、`behavior: domain`）；程序名规则仅提供 YAML 格式（`behavior: classical`）。

| 规则集 | 范围 | 原始 YAML | 原始 MRS | 镜像 YAML | 镜像 MRS |
| :--- | :--- | :---: | :---: | :---: | :---: |
| [自定义规则合集](artifact/common/clash/README.zh-cn.md) | 仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.mrs) |
| [通用-加速](artifact/individual/boost/clash/README.zh-cn.md) | 排除游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) |
| [通用-加速](artifact/individual/boost/clash/README.zh-cn.md) | 仅游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) |
| [通用-安全](artifact/individual/security/clash/README.zh-cn.md) | 仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) |
| [通用-安全](artifact/individual/security/clash/README.zh-cn.md) | 仅程序名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — |
| [通用-解锁](artifact/individual/unlock/clash/README.zh-cn.md) | 排除游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) |
| [通用-解锁](artifact/individual/unlock/clash/README.zh-cn.md) | 仅游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) |

### sing-box

| 规则集 | 范围 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [自定义规则合集](artifact/common/sing-box/README.zh-cn.md) | 仅域名 | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/sing-box/blacklistrules_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/sing-box/blacklistrules_domainonly.json) |
| [通用-加速](artifact/individual/boost/sing-box/README.zh-cn.md) | 排除游戏且仅域名 | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) |
| [通用-加速](artifact/individual/boost/sing-box/README.zh-cn.md) | 仅游戏且仅域名 | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) |
| [通用-安全](artifact/individual/security/sing-box/README.zh-cn.md) | 仅域名 | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) |
| [通用-安全](artifact/individual/security/sing-box/README.zh-cn.md) | 仅程序名 | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) |
| [通用-解锁](artifact/individual/unlock/sing-box/README.zh-cn.md) | 排除游戏且仅域名 | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) |
| [通用-解锁](artifact/individual/unlock/sing-box/README.zh-cn.md) | 仅游戏且仅域名 | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) |

### Surge

| 规则集 | 范围 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [自定义规则合集](artifact/common/surge/README.zh-cn.md) | 仅域名 | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/surge/blacklistrules_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list) |
| [通用-加速](artifact/individual/boost/surge/README.zh-cn.md) | 排除游戏且仅域名 | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) |
| [通用-加速](artifact/individual/boost/surge/README.zh-cn.md) | 仅游戏且仅域名 | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) |
| [通用-安全](artifact/individual/security/surge/README.zh-cn.md) | 仅域名 | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_domainonly.list) |
| [通用-安全](artifact/individual/security/surge/README.zh-cn.md) | 仅程序名 | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_processnameonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_processnameonly.list) |
| [通用-解锁](artifact/individual/unlock/surge/README.zh-cn.md) | 排除游戏且仅域名 | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) |
| [通用-解锁](artifact/individual/unlock/surge/README.zh-cn.md) | 仅游戏且仅域名 | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockedgames_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockedgames_domainonly.list) |

## 维护方式

1. 修改 `rule_sources/*.rules` 中对应的源文件（切勿直接编辑 `artifact/` 下的生成产物）。
2. 提交并推送源文件变更。
3. 变更合并至 `main` 后，GitHub Actions 将执行校验、生成 Clash、Surge 与 sing-box 规则产物并自动提交。

<details>
<summary>本地校验与参考文档</summary>

Pull Request 中，GitHub Actions 仅校验源文件生成的候选结果，不写入产物文件。推送前可在本地运行：

```powershell
python workflow_scripts/build_rules.py --validate
python workflow_scripts/build_rules.py --check
```

- 源文件格式规范与维护约定：[rule_sources/README.zh-cn.md](rule_sources/README.zh-cn.md)
- 第三方规则同步与订阅链接：[third_party/README.zh-cn.md](third_party/README.zh-cn.md)
- 第三方规则上游许可声明：[third_party/NOTICE.zh-cn.md](third_party/NOTICE.zh-cn.md)

</details>

## 常见问题

<details>
<summary>Mihomo 中应优先选择 <code>.mrs</code> 还是 <code>.yaml</code> 规则集？</summary>

域名与 IP 规则建议在 Mihomo 中优先使用 `.mrs`（配置 `format: mrs` 与对应的 `behavior: domain` 或 `ipcidr`），文件体积更小、加载更快且内存占用更低。程序名规则不支持 MRS，保持使用 YAML（`behavior: classical`）。

</details>

<details>
<summary>原始链接（Raw）与 CDN 镜像链接有何区别？</summary>

原始链接（`raw.githubusercontent.com`）与 `main` 分支实时同步，适合需要立即获取最新提交的场景；CDN 镜像链接（`fastly.jsdelivr.net`）在部分网络环境下访问更快，但可能因缓存存在同步延迟。

</details>

<details>
<summary>Mihomo 完整配置、模块化片段与 JavaScript 覆写脚本分别适用于什么场景？</summary>

- **完整配置**（`client_conf/mihomo_configuration/full/`）：适合直接导入为独立配置文件。
- **模块化片段**（`client_conf/mihomo_configuration/`）：适合向自定义配置中分别导入 `routing`、`dns`、`sniffer` 或 `tun` 配置项。
- **JavaScript 覆写脚本**（`client_conf/mihomo_override/`）：适合在已有节点订阅基础上套用策略组、分流规则、TUN、Sniffer 及可选 DNS 配置。

详细对比请参阅 [客户端配置文档](client_conf/README.zh-cn.md)。

</details>

<details>
<summary>Mihomo 配置如何在不影响国内 UDP 与 QUIC 的前提下防止纯 TCP 节点 UDP 泄露？</summary>

除两条字面 `DIRECT` 规则（`private_ip` 与 `private_domain`）外，每条指向策略组的规则后均紧邻一条显式 UDP 兜底拦截规则（`AND,((NETWORK,UDP),(RULE-SET,<name>)),REJECT` 或 `AND,((NETWORK,UDP),(GEOIP,CN,no-resolve)),REJECT`），并在规则末尾提供 `NETWORK, UDP, Others` 与 `NETWORK, UDP, REJECT` 兜底。当所选出口为 `DIRECT` 或支持 UDP 的节点时，流量（含 QUIC）正常命中主规则；当所选节点仅支持 TCP 时，Mihomo 会跳过主规则并立即由紧邻的防护规则拦截该 UDP 数据包，避免穿透至直连或其他策略组。

</details>

<details>
<summary>sing-box 远程规则集应如何引用？</summary>

本仓库全部 sing-box 规则集均遵循 JSON rule-set format version 3 规范。在 `route.rule_set` 中配置 `"type": "remote"` 与 `"format": "source"` 即可引用，具体示例可参阅 `artifact/` 下各 `sing-box/README.zh-cn.md`。

</details>

## 免责声明与许可

请仅在合法且已获授权的场景下使用本仓库。本仓库规则仅用于网络分流、过滤、研究与维护，不得用于违法活动、违反服务条款或侵犯第三方权益。

使用、分发或修改本仓库产生的相关责任由使用者自行承担，维护者不承担因滥用导致的任何责任。本仓库按现状提供，不作任何担保；许可条款见 [GNU General Public License v3.0](LICENSE)。
