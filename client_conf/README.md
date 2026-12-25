[Repository Home](../README.md) / **Client Configurations**

<h1 align="center">Client Configurations</h1>

<p align="center">Full YAML profiles, anchor-free modular fragments (DNS, TUN, sniffer, routing), and JavaScript override scripts with per-rule UDP leak protection for <strong>Mihomo (Clash Meta)</strong> and <strong>Surge</strong></p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#configuration-selection">Configuration Selection</a> ·
  <a href="#subscriptions-and-scripts">Subscriptions and Scripts</a>
</p>

## Configuration Selection

| Profile Type | Best For | Included Scope | Files |
| :--- | :--- | :--- | :--- |
| Full Mihomo Profile | Standalone profile import | DNS, TUN, sniffer, proxy groups, and routing rules | `mihomo_configuration_full_*.yaml` |
| Modular Mihomo Fragments | Per-section import into a custom profile | Separate `routing`, `dns`, `sniffer`, and `tun` files | `mihomo_configuration/*` |
| Mihomo Override Scripts | Applying rules on top of a subscription | JS override with or without replacing existing `dns` | `mihomo_override*.js` |
| Surge Profile | Direct Surge profile deployment | Proxy groups and routing rules | `surge_configuration.conf` |

## Subscriptions and Scripts

> [!NOTE]
> CDN links may lag due to caching. Prefer the Raw links when you need the latest files.

### Mihomo — Base and Full Configurations

See [Mihomo Base Documentation](mihomo/README.md) and [Mihomo Configuration Documentation](mihomo_configuration/README.md) for deployment and proxy group details.

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [mihomo.yaml](mihomo/mihomo.yaml) | Base Mihomo core settings (ports, controller, DNS, TUN). | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo/mihomo.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo/mihomo.yaml) |
| [mihomo_configuration_full_no_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) | Complete configuration without `proxy-providers`. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml) |
| [mihomo_configuration_full_with_providers.yaml](mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) | Complete configuration with placeholder `proxy-providers`. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml) |

### Mihomo — Modular Fragments

See [Mihomo Configuration Documentation](mihomo_configuration/README.md) for import details.

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [mihomo_configuration_routing.yaml](mihomo_configuration/routing/mihomo_configuration_routing.yaml) | `proxy-groups`, `rules`, and `rule-providers` only (anchors expanded). | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml) |
| [mihomo_configuration_dns.yaml](mihomo_configuration/dns/mihomo_configuration_dns.yaml) | Anchor-free DNS fragment without the outer `dns:` key. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml) |
| [mihomo_configuration_sniffer.yaml](mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) | Anchor-free sniffer fragment without the outer `sniffer:` key. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml) |
| [mihomo_configuration_tun_route_exclude_address.txt](mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) | One CIDR per line for TUN route exclude addresses. | [TXT](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) | [TXT](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt) |

### Mihomo — Override Scripts

See [Mihomo Override Documentation](mihomo_override/README.md) for script usage and proxy group details.

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [mihomo_override.js](mihomo_override/mihomo_override.js) | Full JavaScript override script (DNS, TUN, sniffer, proxy groups, and rules). | [JS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override.js) | [JS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override.js) |
| [mihomo_override_no_dns.js](mihomo_override/mihomo_override_no_dns.js) | JavaScript override script that preserves the existing `dns` configuration. | [JS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo_override/mihomo_override_no_dns.js) | [JS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo_override/mihomo_override_no_dns.js) |

### Surge

See [Surge Configuration Documentation](surge_configuration/README.md) for details.

> [!TIP]
> Replace `Your Subscription URL` inside the `All Nodes` policy group with your actual subscription URL before use.

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [surge_configuration.conf](surge_configuration/surge_configuration.conf) | Surge configuration profile. | [CONF](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/surge_configuration/surge_configuration.conf) | [CONF](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/surge_configuration/surge_configuration.conf) |
