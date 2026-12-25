[Repository Home](../../../../README.md) / **Bluesky Rules (Surge)**

<h1 align="center">Bluesky Rules (Surge)</h1>

<p align="center">Standalone domain routing rules for Bluesky in Surge.</p>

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
| Domain Only | `bluesky.list` | `DOMAIN-SET` | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/other/surge/bluesky/bluesky.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/surge/bluesky/bluesky.list) |

## Configuration Example

```ini
[Rule]
# > bluesky
DOMAIN-SET, https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/surge/bluesky/bluesky.list, Bluesky, update-interval=86400
```
