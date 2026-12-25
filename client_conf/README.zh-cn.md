[仓库首页](../README.zh-cn.md) / **客户端配置**

<h1 align="center">客户端配置</h1>

<p align="center">面向 <strong>Mihomo（Clash Meta）</strong>与 <strong>Surge</strong> 的完整 YAML 配置、已展开锚点的模块化配置片段（DNS、TUN、Sniffer、路由）及内置逐规则防 UDP 泄露的 JavaScript 覆写脚本</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#配置方案对比">配置方案对比</a> ·
  <a href="#配置订阅与脚本链接">配置订阅与脚本链接</a>
</p>

## 配置方案对比

| 方案类型 | 适用场景 | 包含内容 | 对应文件 |
| :--- | :--- | :--- | :--- |
| Mihomo 完整配置 | 直接导入独立配置文件 | DNS、TUN、Sniffer、策略组与分流规则 | `mihomo_configuration_full_*.yaml` |
| Mihomo 模块化片段 | 向自定义配置分项导入 | 独立的 `routing`、`dns`、`sniffer` 与 `tun` 文件 | `mihomo_configuration/*` |
| Mihomo 覆写脚本 | 在现有订阅上套用分流配置 | 可选是否保留原订阅 `dns` 配置的 JS 脚本 | `mihomo_override*.js` |
| Surge 配置 | Surge 客户端直接导入 | 策略组与分流规则 | `surge_configuration.conf` |

## 配置订阅与脚本链接

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接（Raw）。

### Mihomo — 基础与完整配置

部署方式与策略组说明见 [Mihomo 基础内核配置文档](mihomo/README.zh-cn.md) 与 [Mihomo 配置文件与模块化片段文档](mihomo_configuration/README.zh-cn.md)。

| 文件 | 说明 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [mihomo.yaml](mihomo/mihomo.yaml) | Mihomo 基础内核设置（端口、控制器、DNS、TUN）。 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo/mihomo.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo/mihomo.yaml) |
| [mihomo_configuration_full_no_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) | 不含 `proxy-providers` 的完整配置。 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) |
| [mihomo_configuration_full_with_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) | 包含 `proxy-providers` 占位示例的完整配置。 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) |

### Mihomo — 模块化片段

导入说明见 [Mihomo 配置文件与模块化片段文档](mihomo_configuration/README.zh-cn.md)。

| 文件 | 说明 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [mihomo_configuration_routing.yaml](mihomo_configuration/routing/mihomo_configuration_routing.yaml) | 仅保留 `proxy-groups`、`rules` 与 `rule-providers`（已展开锚点）。 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) |
| [mihomo_configuration_dns.yaml](mihomo_configuration/dns/mihomo_configuration_dns.yaml) | 已展开锚点且不含外层 `dns:` 键的 DNS 配置片段。 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) |
| [mihomo_configuration_sniffer.yaml](mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) | 已展开锚点且不含外层 `sniffer:` 键的 Sniffer 配置片段。 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) |
| [mihomo_configuration_tun_route_exclude_address.txt](mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) | 每行一个 CIDR，用于批量导入 TUN 排除路由网段。 | [TXT](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) | [TXT](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) |

### Mihomo — 覆写脚本

脚本用法与策略组说明见 [Mihomo 覆写脚本文档](mihomo_override/README.zh-cn.md)。

| 文件 | 说明 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [mihomo_override.js](mihomo_override/mihomo_override.js) | 完整 JavaScript 覆写脚本（DNS、TUN、Sniffer、策略组与分流规则）。 | [JS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override.js) | [JS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override.js) |
| [mihomo_override_no_dns.js](mihomo_override/mihomo_override_no_dns.js) | 保留现有 `dns` 配置的 JavaScript 覆写脚本。 | [JS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override_no_dns.js) | [JS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override_no_dns.js) |

### Surge

详细说明见 [Surge 配置文件文档](surge_configuration/README.zh-cn.md)。

> [!TIP]
> 使用前请将 `All Nodes` 策略组中的 `Your Subscription URL` 替换为实际订阅链接。

| 文件 | 说明 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [surge_configuration.conf](surge_configuration/surge_configuration.conf) | Surge 配置文件。 | [CONF](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/surge_configuration/surge_configuration.conf) | [CONF](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/surge_configuration/surge_configuration.conf) |
