# Client Configurations

**Language: English | [简体中文](README.zh-cn.md)**

## Subscriptions & Scripts

> **Note**: CDN links may lag due to caching. Use the `Raw` links if you need the latest files.

### Mihomo — Base & Full Configurations

See [Mihomo Base Docs](mihomo/README.md) and [Mihomo Configuration Docs](mihomo_configuration/README.md) for usage and proxy group details.

| File | Description | Links |
| :--- | :--- | :---: |
| [mihomo.yaml](mihomo/mihomo.yaml) | Base Mihomo core settings (ports, controller, DNS, TUN). | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo/mihomo.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo/mihomo.yaml) |
| [mihomo_configuration_full_no_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) | Full configuration without `proxy-providers`. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) |
| [mihomo_configuration_full_with_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) | Full configuration with placeholder `proxy-providers`. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) |

### Mihomo — Modular Fragments

See [Mihomo Configuration Docs](mihomo_configuration/README.md) for import details.

| File | Description | Links |
| :--- | :--- | :---: |
| [mihomo_configuration_routing.yaml](mihomo_configuration/routing/mihomo_configuration_routing.yaml) | Only `proxy-groups`, `rules`, and `rule-providers` (anchors expanded). | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) |
| [mihomo_configuration_dns.yaml](mihomo_configuration/dns/mihomo_configuration_dns.yaml) | Anchor-free DNS fragment without the outer `dns:` key. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) |
| [mihomo_configuration_sniffer.yaml](mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) | Anchor-free sniffer fragment without the outer `sniffer:` key. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) |
| [mihomo_configuration_tun_route_exclude_address.txt](mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) | One CIDR per line for TUN route exclude addresses. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) |

### Mihomo — Override Scripts

See [Mihomo Override Docs](mihomo_override/README.md) for script usage and proxy group details.

| File | Description | Links |
| :--- | :--- | :---: |
| [mihomo_override.js](mihomo_override/mihomo_override.js) | Full JavaScript override script (includes DNS, TUN, sniffer, proxy groups, and rules). | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override.js) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override.js) |
| [mihomo_override_no_dns.js](mihomo_override/mihomo_override_no_dns.js) | JavaScript override script that preserves your existing DNS settings. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override_no_dns.js) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override_no_dns.js) |

### Surge

See [Surge Configuration Docs](surge_configuration/README.md) for details.

| File | Description | Links |
| :--- | :--- | :---: |
| [surge_configuration.conf](surge_configuration/surge_configuration.conf) | Surge configuration profile. | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/surge_configuration/surge_configuration.conf) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/surge_configuration/surge_configuration.conf) |
