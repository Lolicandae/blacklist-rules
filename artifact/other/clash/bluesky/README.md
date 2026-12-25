[Repository Home](../../../../README.md) / **Bluesky Rules (Clash)**

<h1 align="center">Bluesky Rules (Clash)</h1>

<p align="center">Standalone domain routing rules for Bluesky in Clash and Mihomo.</p>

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
| Domain Only | `bluesky.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/other/clash/bluesky/bluesky.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/other/clash/bluesky/bluesky.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/clash/bluesky/bluesky.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/clash/bluesky/bluesky.mrs) |

## Configuration Example

> [!TIP]
> For Mihomo, prefer the `.mrs` file with `format: mrs` and `behavior: domain`, replacing the URL and cache path in the example with the `.mrs` file.

```yaml
rule-providers:
  bluesky:
    {
      type: http,
      interval: 86400,
      format: yaml,
      behavior: domain,
      url: "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/clash/bluesky/bluesky.yaml",
      path: "./ruleset/Lolicandae/bluesky.yaml",
    }
```
