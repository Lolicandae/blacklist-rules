[Repository Home](../../../../README.md) / **Security Rules (Clash)**

<h1 align="center">Security Rules (Clash)</h1>

<p align="center">Domain and process routing rules for security and anonymity tools in Clash and Mihomo.</p>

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
| Domain Only | `anonymityservice_domainonly.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) |
| Process Name Only | `anonymityservice_processnameonly.yaml` | `classical` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — |

## Configuration Example

> [!TIP]
> For Mihomo, prefer the `.mrs` file with `format: mrs` and `behavior: domain`, replacing the URL and cache path in the example with the `.mrs` file.

### Domain Only

```yaml
rule-providers:
  blacklistrules-security_domain:
    {
      type: http,
      interval: 86400,
      format: yaml,
      behavior: domain,
      url: "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.yaml",
      path: "./ruleset/Lolicandae/anonymityservice_domainonly.yaml",
    }
```

### Process Name Only

```yaml
rule-providers:
  blacklistrules-security_process:
    {
      type: http,
      interval: 86400,
      format: yaml,
      behavior: classical,
      url: "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml",
      path: "./ruleset/Lolicandae/anonymityservice_processnameonly.yaml",
    }
```
