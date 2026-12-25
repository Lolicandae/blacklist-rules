[Repository Home](../../../../README.md) / **Bluesky Rules (sing-box)**

<h1 align="center">Bluesky Rules (sing-box)</h1>

<p align="center">Standalone domain routing rules for Bluesky in native sing-box JSON format (version 3).</p>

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
| Domain Only | `bluesky.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/other/sing-box/bluesky/bluesky.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/sing-box/bluesky/bluesky.json) |

## Configuration Example

> [!TIP]
> Replace the `outbound` tag in the example with an existing outbound in your configuration. Files conform to JSON rule-set format version 3.

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "bluesky",
        "format": "source",
        "url": "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/sing-box/bluesky/bluesky.json",
        "update_interval": "24h"
      }
    ],
    "rules": [
      {
        "rule_set": [
          "bluesky"
        ],
        "outbound": "Bluesky"
      }
    ]
  }
}
```
