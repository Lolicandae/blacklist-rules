[Repository Home](../../../../README.md) / **Unlock Rules (Surge)**

<h1 align="center">Unlock Rules (Surge)</h1>

<p align="center">Region-restricted domain and game rules for Surge, separated into non-game and game sets.</p>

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
| Non-Game & Domain Only | `blockeddomains_nogame_domainonly.list` | `DOMAIN-SET` | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) |
| Game Only & Domain Only | `blockedgames_domainonly.list` | `DOMAIN-SET` | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockedgames_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockedgames_domainonly.list) |

## Configuration Example

### Non-Game & Domain Only

```ini
[Rule]
# > blacklistrules-unlock_nogame
DOMAIN-SET, https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list, Proxy, update-interval=86400
```

### Game Only & Domain Only

```ini
[Rule]
# > blacklistrules-unlock_game
DOMAIN-SET, https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockedgames_domainonly.list, Game Unlocking, update-interval=86400
```
