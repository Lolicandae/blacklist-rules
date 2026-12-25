[仓库首页](../../README.zh-cn.md) / [客户端配置](../README.zh-cn.md) / **mihomo**

<h1 align="center">Mihomo 基础内核配置</h1>

<p align="center"><strong>Mihomo（Clash Meta）</strong>基础 YAML 内核配置模板，包含本地代理端口、TUN、DNS、流量嗅探与控制面板设置</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#订阅链接">订阅链接</a> ·
  <a href="#部署步骤">部署步骤</a>
</p>

## 订阅链接

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接（Raw）。

| 文件 | 说明 | 原始链接 | 镜像链接 |
| :--- | :--- | :---: | :---: |
| [mihomo.yaml](mihomo.yaml) | 基础内核模板（不含代理节点、策略组与分流规则）。 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/client_conf/mihomo/mihomo.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/client_conf/mihomo/mihomo.yaml) |

## 部署步骤

1. 下载 `mihomo.yaml`，并将 `secret` 修改为自定义控制面板密钥。
2. 配置 `proxies` 或 `proxy-providers`。
3. 补充 `proxy-groups` 与 `rules`（可参考 [Mihomo 配置文件与模块化片段](../mihomo_configuration/README.zh-cn.md)），随后启动 Mihomo。

如有问题或建议，请在 [Issues](https://github.com/Lolicandae/blacklist-rules/issues) 中反馈。
