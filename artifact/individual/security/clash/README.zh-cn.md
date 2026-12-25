[仓库首页](../../../../README.zh-cn.md) / **安全规则（Clash）**

<h1 align="center">安全规则（Clash）</h1>

<p align="center">适用于 Clash 与 Mihomo 的安全与匿名工具域名及进程规则。</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#订阅链接">订阅链接</a> ·
  <a href="#配置示例">配置示例</a>
</p>

## 订阅链接

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接（Raw）。

| 范围 | 文件 | `behavior` | 原始 YAML | 原始 MRS | 镜像 YAML | 镜像 MRS |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 仅域名 | `anonymityservice_domainonly.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) |
| 仅程序名 | `anonymityservice_processnameonly.yaml` | `classical` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | — |

## 配置示例

> [!TIP]
> Mihomo 可优先使用 `.mrs` 文件：配置 `format: mrs`、`behavior: domain`，并将示例中的 URL 与缓存路径替换为 `.mrs` 文件。

### 仅域名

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

### 仅程序名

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
