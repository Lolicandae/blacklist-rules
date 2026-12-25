[仓库首页](../../../../README.zh-cn.md) / **Bluesky 规则（sing-box）**

<h1 align="center">Bluesky 规则（sing-box）</h1>

<p align="center">适用于 sing-box 的独立 Bluesky 域名分流规则（原生 JSON version 3 格式）。</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#订阅链接">订阅链接</a> ·
  <a href="#配置示例">配置示例</a>
</p>

## 订阅链接

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接（Raw）。

| 范围 | 文件 | `format` | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: | :---: |
| 仅域名 | `bluesky.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/other/sing-box/bluesky/bluesky.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/sing-box/bluesky/bluesky.json) |

## 配置示例

> [!TIP]
> 请将示例中的 `outbound` 替换为配置中已有的出站标签；规则集遵循 JSON rule-set version 3 格式。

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
