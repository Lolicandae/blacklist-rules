[Repository Home](../../../../README.md) / **Boost Rules (Clash)**

<h1 align="center">Boost Rules (Clash)</h1>

<p align="center">Domain rules for services with slow or unstable direct ISP connectivity, separated into non-game and game sets.</p>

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
| Non-Game & Domain Only | `slowdomains_nogame_domainonly.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) |
| Game Only & Domain Only | `slowdomains_gameonly_domainonly.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) |

## Configuration Example

> [!TIP]
> For Mihomo, prefer the `.mrs` file with `format: mrs` and `behavior: domain`, replacing the URL and cache path in the example with the `.mrs` file.

### Non-Game & Domain Only

```yaml
rule-providers:
  blacklistrules-boost:
    {
      type: http,
      interval: 86400,
      format: yaml,
      behavior: domain,
      url: "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml",
      path: "./ruleset/Lolicandae/slowdomains_nogame_domainonly.yaml",
    }
```

### Game Only & Domain Only

```yaml
rule-providers:
  blacklistrules-boost:
    {
      type: http,
      interval: 86400,
      format: yaml,
      behavior: domain,
      url: "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml",
      path: "./ruleset/Lolicandae/slowdomains_gameonly_domainonly.yaml",
    }
```
