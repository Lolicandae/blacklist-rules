# 黑名单规则

**语言选择：[English](README.md) | 简体中文**

## 项目介绍

用于进行出站分流的规则。

**更新频率**：任何时候。

## 免责声明

请只在合法且已获授权的场景下使用本仓库。这里的规则用于网络分流、过滤、研究和维护，不应用于违法活动、违反服务条款或侵犯第三方权益。

你需要自行确认使用、分发或修改这些规则是否符合所在地和具体场景的要求。维护者不承担滥用产生的责任。本仓库按现状提供，不作担保；许可条款见 [GNU General Public License v3.0](LICENSE)。

## 仓库维护方式

手动维护规则时，只改 `rule_sources/*.rules`。生成产物位于 `artifact/common/`、`artifact/individual/` 和 `artifact/other/`。

维护流程：

1. 修改 `rule_sources/` 中对应的源文件。
2. 提交并推送源文件改动。
3. 变更进入 `main` 后，GitHub Actions 先校验，再生成并提交规则产物。

Pull Request 中，GitHub Actions 校验源文件生成的候选结果，不写入产物，无需预先提交生成文件。推送前可在本地运行 `python workflow_scripts/build_rules.py --validate`；如需检查现有产物是否与源文件一致，使用 `--check`。

源文件格式与维护约定见 [rule_sources/README.zh-cn.md](rule_sources/README.zh-cn.md)。

第三方规则每天同步，并提供 Clash、Surge 和 sing-box 三种格式。订阅链接与维护说明见 [third_party/README.zh-cn.md](third_party/README.zh-cn.md)，上游许可见 [third_party/NOTICE.zh-cn.md](third_party/NOTICE.zh-cn.md)。

## 相关文档与链接

> **提示**：CDN 镜像链接可能因为缓存而滞后。需要最新文件时，请优先使用 `Raw` 链接。

客户端配置、模块化片段与覆写脚本见 [client_conf/README.zh-cn.md](client_conf/README.zh-cn.md)。

### Clash

域名规则提供 YAML 和 MRS 两种格式。Mihomo 可使用 MRS，设置 `format: mrs` 和 `behavior: domain`；程序名规则使用 YAML，设置 `behavior: classical`。

| 类型 | 规则 | Raw | CDN |
| :--- | :--- | :---: | :---: |
| [自定义规则合集](artifact/common/clash/README.zh-cn.md) | 仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/clash/blacklistrules_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/clash/blacklistrules_domainonly.mrs) |
| [通用-加速](artifact/individual/boost/clash/README.zh-cn.md) | 排除游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_nogame_domainonly.mrs) |
| [通用-加速](artifact/individual/boost/clash/README.zh-cn.md) | 仅游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/clash/slowdomains_gameonly_domainonly.mrs) |
| [通用-安全](artifact/individual/security/clash/README.zh-cn.md) | 仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_domainonly.mrs) |
| [通用-安全](artifact/individual/security/clash/README.zh-cn.md) | 仅程序名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/clash/anonymityservice_processnameonly.yaml) |
| [通用-解锁](artifact/individual/unlock/clash/README.zh-cn.md) | 排除游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockeddomains_nogame_domainonly.mrs) |
| [通用-解锁](artifact/individual/unlock/clash/README.zh-cn.md) | 仅游戏且仅域名 | [YAML](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) · [MRS](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) | [YAML](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.yaml) · [MRS](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/clash/blockedgames_domainonly.mrs) |

### sing-box

| 类型 | 规则 | 链接 |
| :--- | :--- | :---: |
| [自定义规则合集](artifact/common/sing-box/README.zh-cn.md) | 仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/sing-box/blacklistrules_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/sing-box/blacklistrules_domainonly.json) |
| [通用-加速](artifact/individual/boost/sing-box/README.zh-cn.md) | 排除游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_nogame_domainonly.json) |
| [通用-加速](artifact/individual/boost/sing-box/README.zh-cn.md) | 仅游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/sing-box/slowdomains_gameonly_domainonly.json) |
| [通用-安全](artifact/individual/security/sing-box/README.zh-cn.md) | 仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_domainonly.json) |
| [通用-安全](artifact/individual/security/sing-box/README.zh-cn.md) | 仅程序名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/sing-box/anonymityservice_processnameonly.json) |
| [通用-解锁](artifact/individual/unlock/sing-box/README.zh-cn.md) | 排除游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockeddomains_nogame_domainonly.json) |
| [通用-解锁](artifact/individual/unlock/sing-box/README.zh-cn.md) | 仅游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/sing-box/blockedgames_domainonly.json) |

### Surge

| 类型 | 规则 | 链接 |
| :--- | :--- | :---: |
| [自定义规则合集](artifact/common/surge/README.zh-cn.md) | 仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/common/surge/blacklistrules_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/common/surge/blacklistrules_domainonly.list) |
| [通用-加速](artifact/individual/boost/surge/README.zh-cn.md) | 排除游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_nogame_domainonly.list) |
| [通用-加速](artifact/individual/boost/surge/README.zh-cn.md) | 仅游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/boost/surge/slowdomains_gameonly_domainonly.list) |
| [通用-安全](artifact/individual/security/surge/README.zh-cn.md) | 仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_domainonly.list) |
| [通用-安全](artifact/individual/security/surge/README.zh-cn.md) | 仅程序名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/security/surge/anonymityservice_processnameonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/security/surge/anonymityservice_processnameonly.list) |
| [通用-解锁](artifact/individual/unlock/surge/README.zh-cn.md) | 排除游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockeddomains_nogame_domainonly.list) |
| [通用-解锁](artifact/individual/unlock/surge/README.zh-cn.md) | 仅游戏且仅域名 | [Raw](https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/artifact/individual/unlock/surge/blockedgames_domainonly.list) · [CDN](https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/artifact/individual/unlock/surge/blockedgames_domainonly.list) |
