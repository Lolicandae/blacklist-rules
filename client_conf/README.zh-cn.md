# 客户端配置

**语言选择：[English](README.md) | 简体中文**

## 配置订阅与脚本链接

> **提示**：CDN 镜像链接可能因为缓存而滞后。需要最新文件时，请优先使用 `Raw` 链接。

### Mihomo — 基础与完整配置

用法与代理组说明详见 [mihomo 说明文档](mihomo/README.zh-cn.md) 和 [mihomo_configuration 说明文档](mihomo_configuration/README.zh-cn.md)。

| 文件 | 说明 | 链接 |
| :--- | :--- | :---: |
| [mihomo.yaml](mihomo/mihomo.yaml) | Mihomo 基础内核设置（端口、控制器、DNS、TUN）。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo/mihomo.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo/mihomo.yaml) |
| [mihomo_configuration_full_no_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) | 不含 `proxy-providers` 的完整配置。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) |
| [mihomo_configuration_full_with_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) | 带 `proxy-providers` 占位示例的完整配置。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) |

### Mihomo — 模块化片段

导入说明详见 [mihomo_configuration 说明文档](mihomo_configuration/README.zh-cn.md)。

| 文件 | 说明 | 链接 |
| :--- | :--- | :---: |
| [mihomo_configuration_routing.yaml](mihomo_configuration/routing/mihomo_configuration_routing.yaml) | 仅保留 `proxy-groups`、`rules` 与 `rule-providers`（已展开锚点）。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) |
| [mihomo_configuration_dns.yaml](mihomo_configuration/dns/mihomo_configuration_dns.yaml) | 展开锚点且不含外层 `dns:` 键的 DNS 纯片段。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) |
| [mihomo_configuration_sniffer.yaml](mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) | 展开锚点且不含外层 `sniffer:` 键的 Sniffer 纯片段。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) |
| [mihomo_configuration_tun_route_exclude_address.txt](mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) | 每行一个 CIDR，用于 TUN 排除路由网段批量导入。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) |

### Mihomo — 覆写脚本

用法与代理组说明详见 [mihomo_override 说明文档](mihomo_override/README.zh-cn.md)。

| 文件 | 说明 | 链接 |
| :--- | :--- | :---: |
| [mihomo_override.js](mihomo_override/mihomo_override.js) | 完整 JavaScript 覆写脚本（含 DNS、TUN、Sniffer、代理组与规则）。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override.js) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override.js) |
| [mihomo_override_no_dns.js](mihomo_override/mihomo_override_no_dns.js) | 保留现有 DNS 设置的 JavaScript 覆写脚本。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override_no_dns.js) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override_no_dns.js) |

### Surge

详细说明见 [surge_configuration 说明文档](surge_configuration/README.zh-cn.md)。

| 文件 | 说明 | 链接 |
| :--- | :--- | :---: |
| [surge_configuration.conf](surge_configuration/surge_configuration.conf) | Surge 配置文件。 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/surge_configuration/surge_configuration.conf) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/surge_configuration/surge_configuration.conf) |
