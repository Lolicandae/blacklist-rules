[仓库首页](../../../../README.zh-cn.md) / **Bluesky 规则（Clash）**

<h1 align="center">Bluesky 规则（Clash）</h1>

<p align="center">适用于 Clash 与 Mihomo 的独立 Bluesky 域名分流规则。</p>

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
| 仅域名 | `bluesky.yaml` | `domain` | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/other/clash/bluesky/bluesky.yaml) | [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/other/clash/bluesky/bluesky.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/clash/bluesky/bluesky.yaml) | [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/clash/bluesky/bluesky.mrs) |

## 配置示例

> [!TIP]
> Mihomo 可优先使用 `.mrs` 文件：配置 `format: mrs`、`behavior: domain`，并将示例中的 URL 与缓存路径替换为 `.mrs` 文件。

```yaml
rule-providers:
  bluesky:
    {
      type: http,
      interval: 86400,
      format: yaml,
      behavior: domain,
      url: "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/other/clash/bluesky/bluesky.yaml",
      path: "./ruleset/Lolicandae/bluesky.yaml",
    }
```
