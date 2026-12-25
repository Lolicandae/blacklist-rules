[仓库首页](../../../../README.zh-cn.md) / **加速规则（sing-box）**

<h1 align="center">加速规则（sing-box）</h1>

<p align="center">针对直连较慢或不稳定的服务的加速域名规则（sing-box 原生 JSON version 3 格式）。</p>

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
| 排除游戏且仅域名 | `slowdomains_nogame_domainonly.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) |
| 仅游戏且仅域名 | `slowdomains_gameonly_domainonly.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) |

## 配置示例

> [!TIP]
> 请将示例中的 `outbound` 替换为配置中已有的出站标签；规则集遵循 JSON rule-set version 3 格式。

### 排除游戏且仅域名

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "blacklistrules-boost_nogame",
        "format": "source",
        "url": "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json",
        "update_interval": "24h"
      }
    ],
    "rules": [
      {
        "rule_set": [
          "blacklistrules-boost_nogame"
        ],
        "outbound": "Proxy"
      }
    ]
  }
}
```

### 仅游戏且仅域名

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "blacklistrules-boost_game",
        "format": "source",
        "url": "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json",
        "update_interval": "24h"
      }
    ],
    "rules": [
      {
        "rule_set": [
          "blacklistrules-boost_game"
        ],
        "outbound": "Game Boosting"
      }
    ]
  }
}
```
