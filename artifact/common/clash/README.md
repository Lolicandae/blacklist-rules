[Repository Home](../../../README.md) / **BlacklistRules Collection (Clash)**

<h1 align="center">BlacklistRules Collection (Clash)</h1>

<p align="center">Combined custom domain routing rules for Clash and Mihomo.</p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#subscriptions">Subscriptions</a> ·
  <a href="#configuration-example">Configuration Example</a>
</p>

## Subscriptions

> [!NOTE]
> CDN links may lag due to caching. Prefer the Raw links when you need the latest files.

| Variant | File | `behavior` | Raw YAML | Raw MRS | CDN YAML | CDN MRS |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Domain Only | `blacklistrules_domainonly.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.mrs) |

## Configuration Example

> [!TIP]
> For Mihomo, prefer the `.mrs` file with `format: mrs` and `behavior: domain`, replacing the URL and cache path in the example with the `.mrs` file.

```yaml
rule-providers:
  blacklistrules:
    {
      type: http,
      interval: 86400,
      format: yaml,
      behavior: domain,
      url: "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.yaml",
      path: "./ruleset/Lolicandae/blacklistrules_domainonly.yaml",
    }
```
