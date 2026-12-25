[仓库首页](../../../../README.zh-cn.md) / **安全规则（Surge）**

<h1 align="center">安全规则（Surge）</h1>

<p align="center">适用于 Surge 的安全与匿名工具域名及进程规则。</p>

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
| 仅域名 | `anonymityservice_domainonly.list` | `DOMAIN-SET` | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_domainonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_domainonly.list) |
| 仅程序名 | `anonymityservice_processnameonly.list` | `RULE-SET` | [LIST](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_processnameonly.list) | [LIST](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_processnameonly.list) |

## 配置示例

### 仅域名

```ini
[Rule]
# > blacklistrules-security_domain
DOMAIN-SET, https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_domainonly.list, Safe Browse, update-interval=86400
```

### 仅程序名

```ini
[Rule]
# > blacklistrules-security_process
RULE-SET, https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_processnameonly.list, Safe Browse, update-interval=86400
```
