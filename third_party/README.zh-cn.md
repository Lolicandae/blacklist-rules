[仓库首页](../README.zh-cn.md) / **第三方规则**

<h1 align="center">第三方规则</h1>

<div align="center">

每日自动同步的上游第三方规则集，覆盖 **Clash / Mihomo**（MRS / YAML）、**sing-box**（JSON v3）与 **Surge**（LIST），涵盖国内、GFW、AI、流媒体与开发工具等服务

[English](README.md) | 简体中文

[规则订阅](#规则订阅) · [第三方许可](#第三方许可) · [维护说明](#维护说明)

</div>

- **使用方式**：在下方选择适配客户端的规则链接，并在客户端配置中指定分流策略（直连、代理或拦截）。规则文件仅包含匹配条件，具体路由动作由客户端配置决定。
- **同步频率**：每日香港时间（UTC+8，与北京时间相同）**03:23**（UTC 前一日 **19:23**）通过 [Workflow](../.github/workflows/sync-third-party-rules.yml) 定时触发。[GitHub Actions 调度可能存在延迟](https://docs.github.com/en/actions/how-tos/troubleshoot-workflows#scheduled-workflows-running-at-unexpected-times)，实际执行与完成时间以运行记录为准。

## 规则订阅

> [!NOTE]
> CDN 镜像链接可能因缓存而存在延迟；如需获取最新版本，请优先使用原始链接。

### sing-box 内核

远程规则集请使用原始链接，并配置 `type: remote` 与 `format: source`。`applications` 为进程规则集，需运行在支持进程识别的环境中。

<table>
  <tr align="center">
    <td><b>类型</b></td>
    <td><b>通过原始链接以查看或下载</b></td>
    <td><b>通过镜像链接以查看或下载</b></td>
  </tr>
  <tr align="center">
    <td>adrules</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/cats-team/adrules/adrules_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/cats-team/adrules/adrules_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>private</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/private/private_ip.json">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/private/private_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/private/private_ip.json">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/private/private_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Steam</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/steam/steam_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/steam/steam_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>canva</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/canva/canva_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/canva/canva_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Copilot</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/copilot/copilot_ip.json">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/copilot/copilot_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/copilot/copilot_ip.json">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/copilot/copilot_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>google-gemini</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/google-gemini/google-gemini_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/google-gemini/google-gemini_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>adobe-activation</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/adobe-activation/adobe-activation_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/adobe-activation/adobe-activation_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>googlefcm</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/googlefcm/googlefcm_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/googlefcm/googlefcm_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>z-library</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/z-library/z-library_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/z-library/z-library_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>linuxdo</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/linuxdo/linuxdo_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/linuxdo/linuxdo_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>twitter</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/twitter/twitter_ip.json">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/twitter/twitter_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/twitter/twitter_ip.json">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/twitter/twitter_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>github</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/github/github_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/github/github_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>gitlab</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/gitlab/gitlab_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/gitlab/gitlab_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>onedrive</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/onedrive/onedrive_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/onedrive/onedrive_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Microsoft</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/microsoft/microsoft_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/microsoft/microsoft_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>openai</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/openai/openai_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/openai/openai_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>anthropic</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/anthropic/anthropic_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/anthropic/anthropic_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>discord</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/discord/discord_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/discord/discord_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>aliyun</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/aliyun/aliyun_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/aliyun/aliyun_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>cloudflare</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/cloudflare/cloudflare_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/cloudflare/cloudflare_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>docker</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/docker/docker_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/docker/docker_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>homebrew</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/homebrew/homebrew_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/homebrew/homebrew_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>python</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/python/python_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/python/python_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>icloud</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/icloud/icloud_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/icloud/icloud_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>apple</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/apple/apple_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/apple/apple_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>youtube</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/youtube/youtube_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/youtube/youtube_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Google</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/google/google_ip.json">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/google/google_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/google/google_ip.json">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/google/google_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>twitch</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/twitch/twitch_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/twitch/twitch_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>niconico</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/niconico/niconico_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/niconico/niconico_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Pixiv</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/pixiv/pixiv_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/pixiv/pixiv_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>netflix</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/netflix/netflix_ip.json">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/netflix/netflix_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/netflix/netflix_ip.json">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/netflix/netflix_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>disney</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/disney/disney_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/disney/disney_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>bilibili</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/bilibili/bilibili_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/bilibili/bilibili_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>spotify</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/spotify/spotify_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/spotify/spotify_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>dmm</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/dmm/dmm_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/dmm/dmm_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Telegram</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/telegram/telegram_ip.json">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/peiyingyao/telegram/telegram_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/telegram/telegram_ip.json">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/peiyingyao/telegram/telegram_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>gfw</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/gfw/gfw_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/gfw/gfw_domain.json">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>applications</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/loyalsoldier/applications/applications_process.json">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/loyalsoldier/applications/applications_process.json">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>cn</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/sing-box/metacubex/cn/cn_domain.json">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/sing-box/metacubex/cn/cn_domain.json">仅域名</a></td>
  </tr>
</table>

### Clash 内核

提供转换后的 YAML 规则集及原样同步的上游 MRS 文件。使用 Mihomo 时，建议优先选用 MRS 格式（`format: mrs`）。

<table>
  <tr align="center">
    <td><b>类型</b></td>
    <td><b>通过原始链接以查看或下载</b></td>
    <td><b>通过镜像链接以查看或下载</b></td>
  </tr>
  <tr align="center">
    <td>adrules</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/cats-team/adrules/adrules_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/cats-team/adrules/adrules_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/cats-team/adrules/adrules_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/cats-team/adrules/adrules_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>private</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/private/private_ip.mrs">MRS · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/private/private_ip.yaml">YAML · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/private/private_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/private/private_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/private/private_ip.mrs">MRS · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/private/private_ip.yaml">YAML · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/private/private_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/private/private_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Steam</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/steam/steam_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/steam/steam_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/steam/steam_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/steam/steam_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>canva</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/canva/canva_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/canva/canva_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/canva/canva_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/canva/canva_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Copilot</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/copilot/copilot_ip.mrs">MRS · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/copilot/copilot_ip.yaml">YAML · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/copilot/copilot_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/copilot/copilot_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/copilot/copilot_ip.mrs">MRS · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/copilot/copilot_ip.yaml">YAML · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/copilot/copilot_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/copilot/copilot_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>google-gemini</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/google-gemini/google-gemini_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/google-gemini/google-gemini_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/google-gemini/google-gemini_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/google-gemini/google-gemini_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>adobe-activation</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/adobe-activation/adobe-activation_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/adobe-activation/adobe-activation_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/adobe-activation/adobe-activation_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/adobe-activation/adobe-activation_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>googlefcm</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/googlefcm/googlefcm_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/googlefcm/googlefcm_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/googlefcm/googlefcm_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/googlefcm/googlefcm_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>z-library</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/z-library/z-library_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/z-library/z-library_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/z-library/z-library_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/z-library/z-library_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>linuxdo</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/linuxdo/linuxdo_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/linuxdo/linuxdo_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/linuxdo/linuxdo_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/linuxdo/linuxdo_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>twitter</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/twitter/twitter_ip.mrs">MRS · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/twitter/twitter_ip.yaml">YAML · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/twitter/twitter_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/twitter/twitter_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/twitter/twitter_ip.mrs">MRS · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/twitter/twitter_ip.yaml">YAML · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/twitter/twitter_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/twitter/twitter_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>github</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/github/github_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/github/github_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/github/github_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/github/github_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>gitlab</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/gitlab/gitlab_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/gitlab/gitlab_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/gitlab/gitlab_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/gitlab/gitlab_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>onedrive</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/onedrive/onedrive_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/onedrive/onedrive_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/onedrive/onedrive_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/onedrive/onedrive_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Microsoft</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/microsoft/microsoft_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/microsoft/microsoft_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/microsoft/microsoft_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/microsoft/microsoft_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>openai</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/openai/openai_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/openai/openai_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/openai/openai_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/openai/openai_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>anthropic</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/anthropic/anthropic_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/anthropic/anthropic_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/anthropic/anthropic_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/anthropic/anthropic_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>discord</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/discord/discord_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/discord/discord_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/discord/discord_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/discord/discord_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>aliyun</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/aliyun/aliyun_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/aliyun/aliyun_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/aliyun/aliyun_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/aliyun/aliyun_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>cloudflare</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/cloudflare/cloudflare_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/cloudflare/cloudflare_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/cloudflare/cloudflare_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/cloudflare/cloudflare_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>docker</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/docker/docker_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/docker/docker_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/docker/docker_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/docker/docker_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>homebrew</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/homebrew/homebrew_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/homebrew/homebrew_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/homebrew/homebrew_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/homebrew/homebrew_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>python</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/python/python_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/python/python_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/python/python_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/python/python_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>icloud</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/icloud/icloud_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/icloud/icloud_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/icloud/icloud_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/icloud/icloud_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>apple</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/apple/apple_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/apple/apple_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/apple/apple_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/apple/apple_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>youtube</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/youtube/youtube_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/youtube/youtube_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/youtube/youtube_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/youtube/youtube_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Google</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/google/google_ip.mrs">MRS · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/google/google_ip.yaml">YAML · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/google/google_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/google/google_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/google/google_ip.mrs">MRS · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/google/google_ip.yaml">YAML · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/google/google_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/google/google_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>twitch</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/twitch/twitch_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/twitch/twitch_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/twitch/twitch_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/twitch/twitch_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>niconico</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/niconico/niconico_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/niconico/niconico_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/niconico/niconico_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/niconico/niconico_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Pixiv</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/pixiv/pixiv_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/pixiv/pixiv_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/pixiv/pixiv_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/pixiv/pixiv_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>netflix</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/netflix/netflix_ip.mrs">MRS · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/netflix/netflix_ip.yaml">YAML · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/netflix/netflix_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/netflix/netflix_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/netflix/netflix_ip.mrs">MRS · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/netflix/netflix_ip.yaml">YAML · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/netflix/netflix_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/netflix/netflix_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>disney</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/disney/disney_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/disney/disney_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/disney/disney_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/disney/disney_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>bilibili</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/bilibili/bilibili_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/bilibili/bilibili_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/bilibili/bilibili_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/bilibili/bilibili_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>spotify</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/spotify/spotify_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/spotify/spotify_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/spotify/spotify_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/spotify/spotify_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>dmm</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/dmm/dmm_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/dmm/dmm_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/dmm/dmm_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/dmm/dmm_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Telegram</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/telegram/telegram_ip.mrs">MRS · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/telegram/telegram_ip.yaml">YAML · 仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/telegram/telegram_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/peiyingyao/telegram/telegram_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/telegram/telegram_ip.mrs">MRS · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/telegram/telegram_ip.yaml">YAML · 仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/telegram/telegram_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/peiyingyao/telegram/telegram_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>gfw</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/gfw/gfw_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/gfw/gfw_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/gfw/gfw_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/gfw/gfw_domain.yaml">YAML · 仅域名</a></td>
  </tr>
  <tr align="center">
    <td>applications</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/loyalsoldier/applications/applications_process.yaml">YAML · 仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/loyalsoldier/applications/applications_process.yaml">YAML · 仅进程</a></td>
  </tr>
  <tr align="center">
    <td>cn</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/cn/cn_domain.mrs">MRS · 仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/clash/metacubex/cn/cn_domain.yaml">YAML · 仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/cn/cn_domain.mrs">MRS · 仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/clash/metacubex/cn/cn_domain.yaml">YAML · 仅域名</a></td>
  </tr>
</table>

### Surge 内核

包含转换后的通用规则集与按匹配类型拆分的 Surge 专有规则列表。

<table>
  <tr align="center">
    <td><b>类型</b></td>
    <td><b>通过原始链接以查看或下载</b></td>
    <td><b>通过镜像链接以查看或下载</b></td>
  </tr>
  <tr align="center">
    <td>private</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/private/private_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/private/private_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/private/private_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/private/private_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Copilot</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/copilot/copilot_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/copilot/copilot_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/copilot/copilot_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/copilot/copilot_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>adobe-activation</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/adobe-activation/adobe-activation_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/adobe-activation/adobe-activation_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>googlefcm</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/googlefcm/googlefcm_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/googlefcm/googlefcm_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>z-library</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/z-library/z-library_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/z-library/z-library_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>twitter</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/twitter/twitter_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/twitter/twitter_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/twitter/twitter_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/twitter/twitter_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>github</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/github/github_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/github/github_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>onedrive</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/onedrive/onedrive_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/onedrive/onedrive_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Microsoft</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/microsoft/microsoft_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/microsoft/microsoft_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>openai</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/openai/openai_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/openai/openai_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>anthropic</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/anthropic/anthropic_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/anthropic/anthropic_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>discord</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/discord/discord_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/discord/discord_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>docker</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/docker/docker_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/docker/docker_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>icloud</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/icloud/icloud_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/icloud/icloud_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>apple</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/apple/apple_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/apple/apple_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>youtube</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/youtube/youtube_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/youtube/youtube_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Google</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/google/google_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/google/google_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/google/google_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/google/google_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>twitch</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/twitch/twitch_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/twitch/twitch_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>niconico</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/niconico/niconico_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/niconico/niconico_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Pixiv</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/pixiv/pixiv_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/pixiv/pixiv_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>netflix</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/netflix/netflix_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/netflix/netflix_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/netflix/netflix_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/netflix/netflix_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>disney</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/disney/disney_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/disney/disney_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>bilibili</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/bilibili/bilibili_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/bilibili/bilibili_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>spotify</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/spotify/spotify_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/spotify/spotify_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>dmm</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/dmm/dmm_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/dmm/dmm_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Telegram</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/telegram/telegram_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/telegram/telegram_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/telegram/telegram_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/telegram/telegram_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>gfw</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/gfw/gfw_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/gfw/gfw_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>applications</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/loyalsoldier/applications/applications_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/loyalsoldier/applications/applications_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>cn</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/cn/cn_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/cn/cn_domain.list">仅域名</a></td>
  </tr>
<!-- synced-surge-rules:begin -->
  <tr align="center">
    <td>CatsTeam_AdRules</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/cats-team/adrules/adrules_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/cats-team/adrules/adrules_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Lan</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/lan/lan_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/lan/lan_ip.list">仅 IP</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/lan/lan_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/lan/lan_ip.list">仅 IP</a></td>
  </tr>
  <tr align="center">
    <td>RuleForOCD_Steam</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/steam/steam_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/steam/steam_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/peiyingyao/steam/steam_ip.list">仅 IP</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/steam/steam_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/steam/steam_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/peiyingyao/steam/steam_ip.list">仅 IP</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_canva</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/canva/canva_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/canva/canva_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_AdobeActivation</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/adobeactivation/adobeactivation_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/adobeactivation/adobeactivation_ip.list">仅 IP</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/adobeactivation/adobeactivation_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/adobeactivation/adobeactivation_ip.list">仅 IP</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_GoogleFCM</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/googlefcm/googlefcm_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/googlefcm/googlefcm_ip.list">仅 IP</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/googlefcm/googlefcm_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/googlefcm/googlefcm_ip.list">仅 IP</a></td>
  </tr>
  <tr align="center">
    <td>Geosite2Surge_z-library</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/coderbean/z-library/z-library_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/coderbean/z-library/z-library_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_linuxdo</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/linuxdo/linuxdo_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/linuxdo/linuxdo_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Twitter</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/twitter/twitter_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/twitter/twitter_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/twitter/twitter_ip.list">仅 IP</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/twitter/twitter_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/twitter/twitter_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/twitter/twitter_ip.list">仅 IP</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Claude</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/claude/claude_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/claude/claude_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_OpenAI</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/openai/openai_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/openai/openai_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/openai/openai_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/openai/openai_asn.list">仅 ASN</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/openai/openai_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/openai/openai_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/openai/openai_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/openai/openai_asn.list">仅 ASN</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Copilot</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/copilot/copilot_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/copilot/copilot_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/copilot/copilot_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/copilot/copilot_asn.list">仅 ASN</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/copilot/copilot_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/copilot/copilot_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/copilot/copilot_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/copilot/copilot_asn.list">仅 ASN</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_google-gemini</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/google-gemini/google-gemini_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/google-gemini/google-gemini_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_GitHub</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/github/github_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/github/github_keyword.list">仅关键词</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/github/github_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/github/github_keyword.list">仅关键词</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_gitlab</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/gitlab/gitlab_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/gitlab/gitlab_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_OneDrive</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/onedrive/onedrive_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/onedrive/onedrive_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/onedrive/onedrive_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/onedrive/onedrive_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/onedrive/onedrive_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/onedrive/onedrive_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Microsoft</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/microsoft/microsoft_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/microsoft/microsoft_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/microsoft/microsoft_useragent.list">仅 User-Agent</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/microsoft/microsoft_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/microsoft/microsoft_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/microsoft/microsoft_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/microsoft/microsoft_useragent.list">仅 User-Agent</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/microsoft/microsoft_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Discord</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/discord/discord_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/discord/discord_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_aliyun</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/aliyun/aliyun_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/aliyun/aliyun_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_cloudflare</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/cloudflare/cloudflare_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/cloudflare/cloudflare_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Docker</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/docker/docker_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/docker/docker_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_homebrew</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/homebrew/homebrew_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/homebrew/homebrew_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>MetaCubeX_python</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/metacubex/python/python_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/metacubex/python/python_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_iCloud</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/icloud/icloud_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/icloud/icloud_keyword.list">仅关键词</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/icloud/icloud_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/icloud/icloud_keyword.list">仅关键词</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_AppleDomain</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/apple/apple_domainset.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/apple/apple_domainset.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Apple</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/apple/apple_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/apple/apple_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/apple/apple_useragent.list">仅 User-Agent</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/apple/apple_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/apple/apple_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/apple/apple_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/apple/apple_useragent.list">仅 User-Agent</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/apple/apple_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_YouTube</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/youtube/youtube_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/youtube/youtube_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/youtube/youtube_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/youtube/youtube_useragent.list">仅 User-Agent</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/youtube/youtube_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/youtube/youtube_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/youtube/youtube_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/youtube/youtube_useragent.list">仅 User-Agent</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Google</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/google/google_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/google/google_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/google/google_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/google/google_useragent.list">仅 User-Agent</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/google/google_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/google/google_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/google/google_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/google/google_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/google/google_useragent.list">仅 User-Agent</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/google/google_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Twitch</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/twitch/twitch_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/twitch/twitch_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/twitch/twitch_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/twitch/twitch_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/twitch/twitch_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/twitch/twitch_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/twitch/twitch_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/twitch/twitch_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Niconico</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/niconico/niconico_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/niconico/niconico_useragent.list">仅 User-Agent</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/niconico/niconico_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/niconico/niconico_useragent.list">仅 User-Agent</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Pixiv</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/pixiv/pixiv_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/pixiv/pixiv_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Netflix</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/netflix/netflix_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/netflix/netflix_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/netflix/netflix_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/netflix/netflix_useragent.list">仅 User-Agent</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/netflix/netflix_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/netflix/netflix_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/netflix/netflix_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/netflix/netflix_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/netflix/netflix_useragent.list">仅 User-Agent</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/netflix/netflix_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Disney</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/disney/disney_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/disney/disney_useragent.list">仅 User-Agent</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/disney/disney_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/disney/disney_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/disney/disney_useragent.list">仅 User-Agent</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/disney/disney_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_BiliBili</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/bilibili/bilibili_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/bilibili/bilibili_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/bilibili/bilibili_useragent.list">仅 User-Agent</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/bilibili/bilibili_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/bilibili/bilibili_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/bilibili/bilibili_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/bilibili/bilibili_useragent.list">仅 User-Agent</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/bilibili/bilibili_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Spotify</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/spotify/spotify_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/spotify/spotify_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/spotify/spotify_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/spotify/spotify_useragent.list">仅 User-Agent</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/spotify/spotify_process.list">仅进程</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/spotify/spotify_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/spotify/spotify_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/spotify/spotify_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/spotify/spotify_useragent.list">仅 User-Agent</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/spotify/spotify_process.list">仅进程</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_DMM</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/dmm/dmm_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/dmm/dmm_ip.list">仅 IP</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/dmm/dmm_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/dmm/dmm_ip.list">仅 IP</a></td>
  </tr>
  <tr align="center">
    <td>Blackmatrix7_Telegram</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/telegram/telegram_domain.list">仅域名</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/telegram/telegram_keyword.list">仅关键词</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/telegram/telegram_ip.list">仅 IP</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/telegram/telegram_asn.list">仅 ASN</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/telegram/telegram_process.list">仅进程</a><br><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/blackmatrix7/telegram/telegram_logical.list">仅逻辑规则</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/telegram/telegram_domain.list">仅域名</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/telegram/telegram_keyword.list">仅关键词</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/telegram/telegram_ip.list">仅 IP</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/telegram/telegram_asn.list">仅 ASN</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/telegram/telegram_process.list">仅进程</a><br><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/blackmatrix7/telegram/telegram_logical.list">仅逻辑规则</a></td>
  </tr>
  <tr align="center">
    <td>Loyalsoldier_gfw</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/loyalsoldier/gfw/gfw_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/loyalsoldier/gfw/gfw_domain.list">仅域名</a></td>
  </tr>
  <tr align="center">
    <td>Loyalsoldier_direct</td>
    <td><a href="https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/third_party/surge/loyalsoldier/direct/direct_domain.list">仅域名</a></td>
    <td><a href="https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/third_party/surge/loyalsoldier/direct/direct_domain.list">仅域名</a></td>
  </tr>
<!-- synced-surge-rules:end -->
</table>

## 第三方许可

规则沿用各上游来源的版权与许可条款，本仓库许可证不替代第三方许可。完整声明及原文见 [NOTICE.zh-cn.md](NOTICE.zh-cn.md) 与 [licenses/](licenses/)。AdRules 生成数据聚合自多个来源，其脚本的 0BSD 许可不涵盖全部规则数据；未明确声明许可的条目按上游说明保留。

## 维护说明

<details>
<summary>展开查看同步机制与异常处理策略</summary>

同步清单固定定义于 `workflow_scripts/sync_third_party_rules.py` 中的 `UPSTREAM_RULES`，不从客户端配置读取。每个条目明确指定上游地址、输入类型与产物名称；`third_party/sources.json` 记录下载结果与产物路径。

- Workflow 将 Domain / IP / Process 来源转换为 Clash YAML、Surge 与 sing-box 格式，同时原样同步上游 MRS 文件。同一来源与服务若已提供 Surge 规则，则直接采用上游文件，不再生成转换副本。
- MRS 文件由 Mihomo 校验；本地运行同步脚本时需通过 `MIHOMO_BIN` 指定内核路径，Workflow 已预先配置。
- Surge 来源按匹配类型分别输出并保留 Surge 专有语法，列于上方 Surge 表格中。不同上游分目录独立存放与更新；遇到暂不支持的规则将直接校验失败，避免静默遗漏。
- 同步成功时按上游最新内容更新并移除上游已删除规则；上游返回 HTTP 404/410 时保留现有文件与最后成功记录，其余来源继续同步。缺失来源无匹配的本地副本、其他下载错误或校验失败时，Workflow 将终止且不提交变更。内容无变化时不生成提交；需要时可在 Actions 中手动触发 Sync Third-Party Rules。
- 仅针对存在规则的分类生成文件；当上游某分类为空时，同步移除对应文件、下载链接及示例配置引用。许可文件保留固定副本，变更须经人工审核。

</details>
