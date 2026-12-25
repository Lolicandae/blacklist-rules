[Repository Home](../../../../README.md) / **Security Rules (sing-box)**

<h1 align="center">Security Rules (sing-box)</h1>

<p align="center">Domain and process routing rules for security and anonymity tools in native sing-box JSON format (version 3).</p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#subscriptions">Subscriptions</a> ·
  <a href="#configuration-example">Configuration Example</a>
</p>

## Subscriptions

> [!NOTE]
> CDN links may lag due to caching. Prefer the Raw links when you need the latest files.

| Variant | File | `format` | Raw | CDN |
| :--- | :--- | :---: | :---: | :---: |
| Domain Only | `anonymityservice_domainonly.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) |
| Process Name Only | `anonymityservice_processnameonly.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) |

## Configuration Example

> [!TIP]
> Replace the `outbound` tag in the example with an existing outbound in your configuration. Files conform to JSON rule-set format version 3.
>
> Source `PROCESS-NAME,...` entries are converted to `process_name`. Matching requires local process information; application package names use `package_name` and are not converted automatically.

### Domain Only

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "blacklistrules-security_domain",
        "format": "source",
        "url": "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_domainonly.json",
        "update_interval": "24h"
      }
    ],
    "rules": [
      {
        "rule_set": [
          "blacklistrules-security_domain"
        ],
        "outbound": "Safe Browse"
      }
    ]
  }
}
```

### Process Name Only

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "blacklistrules-security_process",
        "format": "source",
        "url": "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json",
        "update_interval": "24h"
      }
    ],
    "rules": [
      {
        "rule_set": [
          "blacklistrules-security_process"
        ],
        "outbound": "Safe Browse"
      }
    ]
  }
}
```
