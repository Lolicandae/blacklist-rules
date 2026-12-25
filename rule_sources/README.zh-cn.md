[仓库首页](../README.zh-cn.md) / **规则源文件维护说明**

<h1 align="center">规则源文件维护说明</h1>

<p align="center">源规则格式规范、自动构建流程与本地校验命令</p>

<p align="center"><a href="README.md">English</a> | 简体中文</p>

<p align="center">
  <a href="#基本格式">基本格式</a> ·
  <a href="#语法对照">语法对照</a> ·
  <a href="#本地校验">本地校验</a>
</p>

> [!IMPORTANT]
> 请仅修改本目录中的 `*.rules` 源文件，切勿直接编辑 `artifact/` 下的生成产物。

Pull Request 与非 `main` 分支推送仅执行校验，不写入产物文件；合并至 `main` 后，GitHub Actions 将自动校验、构建并提交 Clash、Surge 与 sing-box 产物。

## 基本格式

```text
## ApplicationService
### google
cable.ua5v.com # Google Authenticator.
doodles.google # Currently blocked.
+.jotform.com # Form builder.

## Game
### pokemonmasters
! 3b8d4a717682c1cc5839b50bc93667cf.baas.nintendo.com # Disabled note.
```

## 语法对照

| 语法 | 说明 | Clash | Surge | sing-box |
| :--- | :--- | :--- | :--- | :--- |
| `## <category>` | 顶层分类 | `# /*<category>*/` | `# /*<category>*/` | 不输出 |
| `### <group>` | 分组标题 | `# <group>` | `# <group>` | 不输出 |
| 域名 / IP / `PROCESS-NAME,...` | 启用条目 | 原样输出 | 原样输出 | 原生 JSON（`domain`、`domain_suffix`、`domain_regex`、`process_name`） |
| `+.example.com` | 域名及子域名 | 保留 `+.example.com` | 转换为 `.example.com` | 后缀语义 |
| `! <entry>` | 禁用条目 | YAML 保留注释；MRS 忽略 | 不输出 | 不输出 |
| `# note`（行尾） | 维护备注 | 仅 YAML 输出 | 不输出 | 不输出 |

- 在 `rules.build.json` 的 Clash 输出项中配置 `"mrs": "domain"` 或 `"mrs": "ipcidr"` 时，将在 YAML 同级生成同名 `.mrs` 文件。进程规则保留 YAML 格式；MRS 不包含注释与禁用条目。
- sing-box 输出遵循 JSON rule-set version 3 格式规范。

## 本地校验

<details>
<summary>展开查看可选本地构建与校验命令</summary>

构建依赖 Mihomo v1.19.32（请加入 `PATH` 或通过 `MIHOMO_BIN` 指定）：

```powershell
$env:MIHOMO_BIN = "C:\path\to\mihomo.exe"
python workflow_scripts/build_rules.py --self-test
python workflow_scripts/build_rules.py --validate
python workflow_scripts/build_rules.py
python workflow_scripts/build_rules.py --check
```

- `--validate`：校验源文件生成的候选产物（含 MRS 转换），不写入文件，且不要求已有产物与源文件一致。
- `--check`：比对生成候选与现有已提交产物是否一致。
- 自动发布仅在 `main` 分支执行（含手动触发；选择其他分支时仅执行校验）。

</details>
