[Repository Home](../../../README.md) / **BlacklistRules Collection (Surge)**

<h1 align="center">BlacklistRules Collection (Surge)</h1>

<p align="center">Combined custom domain routing rules for Surge.</p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#subscriptions">Subscriptions</a> ·
  <a href="#configuration-example">Configuration Example</a>
</p>

## Subscriptions

> [!NOTE]
> CDN links may lag due to caching. Prefer the Raw links when you need the latest files.

| Variant | File | Rule Type | Raw | CDN |
| :--- | :--- | :---: | :---: | :---: |
| Domain Only | `blacklistrules_domainonly.list` | `DOMAIN-SET` | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/surge/blacklistrules_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list) |

## Configuration Example

```ini
[Rule]
# > blacklistrules
DOMAIN-SET, https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list, Proxy, update-interval=86400
```
