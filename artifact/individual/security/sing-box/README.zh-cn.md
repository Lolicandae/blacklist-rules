[仓库首页](../../../../README.zh-cn.md) / **安全规则（sing-box）**

<h1 align="center">安全规则（sing-box）</h1>

<p align="center">适用于 sing-box 的安全与匿名工具域名及进程规则（原生 JSON version 3 格式）。</p>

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
| 仅域名 | `anonymityservice_domainonly.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) |
| 仅程序名 | `anonymityservice_processnameonly.json` | `source` | [JSON](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) | [JSON](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) |

## 配置示例

> [!TIP]
> 请将示例中的 `outbound` 替换为配置中已有的出站标签；规则集遵循 JSON rule-set version 3 格式。
>
> 源文件中的 `PROCESS-NAME,...` 条目已转换为 `process_name`，需启用本地进程匹配；应用包名请使用 `package_name` 字段，此处不自动转换。

### 仅域名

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

### 仅程序名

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
