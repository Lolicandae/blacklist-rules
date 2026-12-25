[Repository Home](../README.md) / **Rule Source Maintenance Guide**

<h1 align="center">Rule Source Maintenance Guide</h1>

<p align="center">Source rule format specifications, build workflow, and local verification commands</p>

<p align="center">English | <a href="README.zh-cn.md">简体中文</a></p>

<p align="center">
  <a href="#basic-format">Basic Format</a> ·
  <a href="#syntax-reference">Syntax Reference</a> ·
  <a href="#local-verification">Local Verification</a>
</p>

> [!IMPORTANT]
> Edit only the `*.rules` files in this directory. Never edit generated outputs under `artifact/` directly.

Pull requests and pushes to non-`main` branches validate generated candidates without writing output files. Once merged into `main`, GitHub Actions validates, builds, and commits the Clash, Surge, and sing-box outputs automatically.

## Basic Format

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

## Syntax Reference

| Syntax | Description | Clash | Surge | sing-box |
| :--- | :--- | :--- | :--- | :--- |
| `## <category>` | Top-level category | `# /*<category>*/` | `# /*<category>*/` | Omitted |
| `### <group>` | Group heading | `# <group>` | `# <group>` | Omitted |
| `domain` / IP / `PROCESS-NAME,...` | Enabled rule entry | Retained | Retained | Native JSON (`domain`, `domain_suffix`, `domain_regex`, `process_name`) |
| `+.example.com` | Domain and subdomains | Retained as `+.example.com` | Converted to `.example.com` | Suffix semantics |
| `! <entry>` | Disabled entry | Commented in YAML; omitted in MRS | Omitted | Omitted |
| `# note` (inline) | Maintenance note | Retained in YAML only | Omitted | Omitted |

- Clash outputs configured with `"mrs": "domain"` or `"mrs": "ipcidr"` in `rules.build.json` also emit a companion `.mrs` file alongside the YAML file. Process rules remain YAML; MRS omits comments and disabled entries.
- sing-box outputs conform to JSON rule-set format version 3.

## Local Verification

<details>
<summary>Optional local build and validation commands</summary>

The build targets Mihomo v1.19.32 (available on `PATH` or via `MIHOMO_BIN`):

```powershell
$env:MIHOMO_BIN = "C:\path\to\mihomo.exe"
python workflow_scripts/build_rules.py --self-test
python workflow_scripts/build_rules.py --validate
python workflow_scripts/build_rules.py
python workflow_scripts/build_rules.py --check
```

- `--validate`: Validates source-generated candidates (including MRS conversion) without writing files or requiring published outputs to match.
- `--check`: Compares generated candidates against existing committed outputs.
- Automated publishing executes exclusively on `main` (including manual workflow dispatch; dispatching another branch performs validation only).

</details>
