[仓库首页](../../../../README.zh-cn.md) / **加速规则（Clash）**

<h1 align="center">加速规则（Clash）</h1>

<p align="center">针对直连较慢或不稳定的服务的加速域名规则，分为非游戏与游戏两组。</p>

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
| 排除游戏且仅域名 | `slowdomains_nogame_domainonly.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) |
| 仅游戏且仅域名 | `slowdomains_gameonly_domainonly.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) |

## 配置示例

> [!TIP]
> Mihomo 可优先使用 `.mrs` 文件：配置 `format: mrs`、`behavior: domain`，并将示例中的 URL 与缓存路径替换为 `.mrs` 文件。

### 排除游戏且仅域名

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

### 仅游戏且仅域名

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
