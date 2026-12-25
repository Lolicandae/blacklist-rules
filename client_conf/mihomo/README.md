[Repository Home](../../README.md) / [Client Configurations](../README.md) / **mihomo**

<h1 align="center">Mihomo Base Core Configuration</h1>

<p align="center">Base <strong>Mihomo (Clash Meta)</strong> YAML core template with local proxy ports, TUN, DNS, traffic sniffer, and RESTful controller settings</p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#subscriptions">Subscriptions</a> ·
  <a href="#deployment-steps">Deployment Steps</a>
</p>

## Subscriptions

> [!NOTE]
> CDN links may lag due to caching. Prefer the Raw links when you need the latest files.

| File | Description | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [mihomo.yaml](mihomo.yaml) | Base core template without proxies, proxy groups, or routing rules. | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo/mihomo.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo/mihomo.yaml) |

## Deployment Steps

1. Download `mihomo.yaml` and replace `secret` with a secure controller password.
2. Configure `proxies` or `proxy-providers`.
3. Add `proxy-groups` and `rules` (see [Mihomo Configuration Profiles & Fragments](../mihomo_configuration/README.md)), then launch Mihomo.

Please submit issues or suggestions in [Issues](https://github.com/Lolicandae/blacklist-rules/issues).
