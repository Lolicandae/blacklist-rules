[仓库首页](../../../README.zh-cn.md) / **黑名单规则合集（Surge）**

<h1 align="center">黑名单规则合集（Surge）</h1>

<p align="center">适用于 Surge 的自有域名分流规则合集。</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#订阅链接">订阅链接</a> ·
  <a href="#配置示例">配置示例</a>
</p>

## 订阅链接

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接（Raw）。

| 范围 | 文件 | 规则类型 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: | :---: |
| 仅域名 | `blacklistrules_domainonly.list` | `DOMAIN-SET` | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/surge/blacklistrules_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list) |

## 配置示例

```ini
[Rule]
# > blacklistrules
DOMAIN-SET, https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list, Proxy, update-interval=86400
```
