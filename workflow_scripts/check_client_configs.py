"""Validate client configurations, modular fragments, override scripts, and README docs."""

from __future__ import annotations

import argparse
import copy
import ipaddress
import json
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
from unittest.mock import patch

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent

REPO_URL_PREFIXES = (
    "https://fastly.jsdelivr.net/gh/Lolicandae/blacklist-rules@main/",
    "https://raw.githubusercontent.com/Lolicandae/blacklist-rules/main/",
)

TEXT_SUFFIXES = {".yaml", ".yml", ".js", ".txt", ".conf", ".md"}
CDN_NOTICE_RE = re.compile(r"caching|lag|delay|缓存|滞后|延迟", re.IGNORECASE)
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_LINK_RE = re.compile(r'<a\b[^>]*\bhref="([^"]+)"', re.IGNORECASE)


class CheckError(RuntimeError):
    """Raised when a client configuration or documentation check fails."""


def read_utf8_no_bom(path: pathlib.Path, label: str | None = None) -> str:
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise CheckError(f"{label or path}: UTF-8 BOM is not allowed")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise CheckError(f"{label or path}: invalid UTF-8: {exc}") from exc


def load_yaml_mapping(path: pathlib.Path, *, forbid_anchors: bool = False, label: str | None = None) -> dict:
    text = read_utf8_no_bom(path, label)
    if forbid_anchors:
        for event in yaml.parse(text):
            if isinstance(event, yaml.AliasEvent):
                raise CheckError(f"{label or path}: YAML alias '*{event.anchor}' is not allowed")
            anchor = getattr(event, "anchor", None)
            if anchor is not None:
                raise CheckError(f"{label or path}: YAML anchor '&{anchor}' is not allowed")
    data = yaml.safe_load(text)
    if not isinstance(data, dict):
        raise CheckError(f"{label or path}: expected a YAML mapping")
    return data


def load_cidr_lines(path: pathlib.Path, label: str | None = None) -> list[str]:
    text = read_utf8_no_bom(path, label)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        raise CheckError(f"{label or path}: expected at least one CIDR entry")
    for line in lines:
        try:
            ipaddress.ip_network(line, strict=False)
        except ValueError as exc:
            raise CheckError(f"{label or path}: invalid CIDR '{line}': {exc}") from exc
    return lines


def run_js_override(script_path: pathlib.Path) -> dict:
    runner = (
        "const fs = require('node:fs');"
        "const vm = require('node:vm');"
        "const file = process.argv[1];"
        "const main = vm.runInNewContext(fs.readFileSync(file, 'utf8') + '\\nmain;', {}, { filename: file });"
        "const out = main({ proxies: [{ name: 'ci-stub', type: 'direct' }] });"
        "process.stdout.write(JSON.stringify(out));"
    )
    proc = subprocess.run(
        ["node", "-e", runner, str(script_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if proc.returncode != 0:
        raise CheckError(f"{script_path}: node execution failed: {proc.stderr.strip() or proc.stdout.strip()}")
    data = json.loads(proc.stdout)
    if not isinstance(data, dict):
        raise CheckError(f"{script_path}: override script must return an object")
    return data


def validate_rules_and_providers(root: pathlib.Path, rules: list[str], providers: dict, label: str) -> None:
    if not isinstance(rules, list) or not rules or not all(isinstance(r, str) for r in rules):
        raise CheckError(f"{label}: rules must be a nonempty list of strings")
    if not isinstance(providers, dict) or not providers:
        raise CheckError(f"{label}: rule-providers must be a nonempty mapping")

    if rules[-3:] != ["NETWORK, UDP, Others", "NETWORK, UDP, REJECT", "MATCH, Others"]:
        raise CheckError(f"{label}: unexpected rules tail {rules[-3:]}")

    for idx, rule in enumerate(rules):
        fields = [part.strip() for part in rule.split(",")]
        kind = fields[0].upper()
        if kind == "RULE-SET":
            if len(fields) < 3 or fields[1] not in providers:
                raise CheckError(f"{label}: invalid RULE-SET reference at index {idx}: {rule}")
            name, target = fields[1], fields[2]
            if target != "DIRECT":
                expected = f"AND,((NETWORK,UDP),(RULE-SET,{name})),REJECT"
                if idx + 1 >= len(rules) or rules[idx + 1] != expected:
                    raise CheckError(f"{label}: missing UDP guard '{expected}' after '{rule}'")
        elif kind == "GEOIP" and len(fields) >= 3 and fields[1].upper() == "CN" and fields[2] != "DIRECT":
            expected = "AND,((NETWORK,UDP),(GEOIP,CN,no-resolve)),REJECT"
            if idx + 1 >= len(rules) or rules[idx + 1] != expected:
                raise CheckError(f"{label}: missing UDP guard '{expected}' after '{rule}'")
        elif kind in {"AND", "OR", "NOT"}:
            for nested in re.finditer(r"\(\s*RULE-SET\s*,\s*([^,()]+?)\s*\)", rule):
                name = nested.group(1).strip()
                if name not in providers:
                    raise CheckError(f"{label}: invalid nested RULE-SET '{name}' in '{rule}'")

    for name, entry in providers.items():
        if not isinstance(entry, dict):
            raise CheckError(f"{label}: provider '{name}' must be a mapping")
        url = entry.get("url")
        if not isinstance(url, str):
            continue
        for prefix in REPO_URL_PREFIXES:
            if url.startswith(prefix):
                rel = url[len(prefix) :]
                if not (root / rel).is_file():
                    raise CheckError(f"{label}: provider '{name}' points to missing repo file '{rel}'")


def validate_encoding(root: pathlib.Path) -> None:
    client_conf = root / "client_conf"
    if client_conf.is_dir():
        for path in sorted(client_conf.rglob("*")):
            if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
                read_utf8_no_bom(path, path.relative_to(root).as_posix())
    for path in sorted(root.rglob("*README*.md")):
        if ".git" not in path.parts and path.is_file():
            read_utf8_no_bom(path, path.relative_to(root).as_posix())


def validate_readmes(root: pathlib.Path, routing_data: dict) -> None:
    for path in sorted(root.rglob("*README*.md")):
        if ".git" in path.parts or not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        txt = read_utf8_no_bom(path, rel)
        if "jsdelivr" in txt.lower() and not CDN_NOTICE_RE.search(txt):
            raise CheckError(f"{rel}: contains jsdelivr link(s) without a CDN cache/delay notice")

    check_links = [
        p
        for p in (
            root / "README.md",
            root / "README.zh-cn.md",
            *sorted((root / "client_conf").rglob("*README*.md")),
        )
        if p.is_file()
    ]
    for path in check_links:
        rel = path.relative_to(root).as_posix()
        cleaned = FENCED_CODE_RE.sub("", read_utf8_no_bom(path, rel))
        targets = MD_LINK_RE.findall(cleaned) + HTML_LINK_RE.findall(cleaned)
        for target in targets:
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            if not (path.parent / target_path).exists():
                raise CheckError(f"{rel}: broken relative link '{target}'")

    group_defaults = {
        g["name"]: g["proxies"][0]
        for g in routing_data.get("proxy-groups", [])
        if isinstance(g, dict) and g.get("proxies")
    }
    for name in ("README.md", "README.zh-cn.md"):
        doc = root / "client_conf/mihomo_configuration" / name
        if not doc.is_file():
            continue
        rel = doc.relative_to(root).as_posix()
        txt = read_utf8_no_bom(doc, rel)
        for match in re.finditer(r"\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|", txt):
            group, documented_default = match.group(1), match.group(2)
            if group in group_defaults and group_defaults[group] != documented_default:
                raise CheckError(
                    f"{rel}: group '{group}' default is '{documented_default}', "
                    f"expected '{group_defaults[group]}'"
                )


def stage_config_for_mihomo(root: pathlib.Path, config: dict, home: pathlib.Path, out_path: pathlib.Path) -> None:
    staged = copy.deepcopy(config)
    rulesets_dir = home / "rulesets"
    rulesets_dir.mkdir(parents=True, exist_ok=True)

    providers = staged.get("rule-providers")
    if isinstance(providers, dict):
        for name, entry in providers.items():
            if not isinstance(entry, dict):
                continue
            url = entry.get("url")
            if not isinstance(url, str):
                continue
            for prefix in REPO_URL_PREFIXES:
                if url.startswith(prefix):
                    rel = url[len(prefix) :]
                    src = root / rel
                    if not src.is_file():
                        raise CheckError(f"Cannot stage missing rule-provider '{name}': {rel}")
                    dst = rulesets_dir / rel
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
                    rewritten = {
                        "type": "file",
                        "behavior": entry["behavior"],
                        "path": f"./rulesets/{rel}",
                    }
                    if "format" in entry:
                        rewritten["format"] = entry["format"]
                    providers[name] = rewritten
                    break

    proxy_providers = staged.get("proxy-providers")
    if isinstance(proxy_providers, dict) and proxy_providers:
        stub_proxies_file = home / "stub-proxies.yaml"
        if not stub_proxies_file.is_file():
            stub_proxies_file.write_text(
                yaml.safe_dump({"proxies": [{"name": "ci-stub", "type": "direct"}]}, sort_keys=False),
                encoding="utf-8",
            )
        for name, entry in proxy_providers.items():
            if isinstance(entry, dict):
                url = str(entry.get("url", ""))
                if not url.startswith(("http://", "https://")):
                    proxy_providers[name] = {"type": "file", "path": "./stub-proxies.yaml"}

    if not staged.get("proxies") and not staged.get("proxy-providers"):
        staged["proxies"] = [{"name": "ci-stub", "type": "direct"}]

    # Keep local rule-providers offline-safe and deterministic inside the temporary home dir.
    staged.pop("geo-auto-update", None)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(yaml.safe_dump(staged, allow_unicode=True, sort_keys=False), encoding="utf-8")


def run_mihomo_tests(root: pathlib.Path, mihomo_bin: str, configs: list[tuple[str, dict]], home: pathlib.Path) -> None:
    home.mkdir(parents=True, exist_ok=True)
    staged_dir = home / "staged"
    staged_dir.mkdir(parents=True, exist_ok=True)
    for label, cfg in configs:
        slug = re.sub(r"[^a-zA-Z0-9_.-]+", "_", label)
        stem = slug.removesuffix(".yaml")
        cfg_path = staged_dir / f"{stem}.yaml"
        stage_config_for_mihomo(root, cfg, home, cfg_path)
        proc = subprocess.run(
            [mihomo_bin, "-t", "-d", str(home), "-f", str(cfg_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        if proc.returncode != 0:
            detail = "\n".join(part for part in (proc.stdout.strip(), proc.stderr.strip()) if part)
            raise CheckError(f"Mihomo test failed for {label}:\n{detail}")
        print(f"[OK] Mihomo -t passed: {label}")


def validate_repository(root: pathlib.Path, *, require_mihomo: bool = False, mihomo_home: pathlib.Path | None = None) -> None:
    validate_encoding(root)

    base_path = root / "client_conf/mihomo/mihomo.yaml"
    routing_path = root / "client_conf/mihomo_configuration/routing/mihomo_configuration_routing.yaml"
    dns_path = root / "client_conf/mihomo_configuration/dns/mihomo_configuration_dns.yaml"
    sniffer_path = root / "client_conf/mihomo_configuration/sniffer/mihomo_configuration_sniffer.yaml"
    tun_path = root / "client_conf/mihomo_configuration/tun/mihomo_configuration_tun_route_exclude_address.txt"
    full_no_prov_path = root / "client_conf/mihomo_configuration/full/mihomo_configuration_full_no_providers.yaml"
    full_with_prov_path = root / "client_conf/mihomo_configuration/full/mihomo_configuration_full_with_providers.yaml"
    js_full_path = root / "client_conf/mihomo_override/mihomo_override.js"
    js_no_dns_path = root / "client_conf/mihomo_override/mihomo_override_no_dns.js"

    base_data = load_yaml_mapping(base_path, label=base_path.relative_to(root).as_posix())
    routing_data = load_yaml_mapping(routing_path, forbid_anchors=True, label=routing_path.relative_to(root).as_posix())
    if set(routing_data.keys()) != {"proxy-groups", "rules", "rule-providers"}:
        raise CheckError(f"routing YAML top-level keys mismatch: {sorted(routing_data.keys())}")

    dns_data = load_yaml_mapping(dns_path, forbid_anchors=True, label=dns_path.relative_to(root).as_posix())
    if "dns" in dns_data:
        raise CheckError("DNS fragment must not contain an outer 'dns:' key")

    sniffer_data = load_yaml_mapping(sniffer_path, forbid_anchors=True, label=sniffer_path.relative_to(root).as_posix())
    if "sniffer" in sniffer_data:
        raise CheckError("Sniffer fragment must not contain an outer 'sniffer:' key")

    tun_cidrs = load_cidr_lines(tun_path, tun_path.relative_to(root).as_posix())

    full_no_prov_data = load_yaml_mapping(full_no_prov_path, label=full_no_prov_path.relative_to(root).as_posix())
    full_with_prov_data = load_yaml_mapping(full_with_prov_path, label=full_with_prov_path.relative_to(root).as_posix())

    js_full_data = run_js_override(js_full_path)
    js_no_dns_data = run_js_override(js_no_dns_path)

    for label, js_data in (("mihomo_override.js", js_full_data), ("mihomo_override_no_dns.js", js_no_dns_data)):
        if "sub-rules" in js_data:
            raise CheckError(f"{label}: unexpected 'sub-rules' key in output")

    js_cidrs = js_full_data.get("tun", {}).get("route-exclude-address", [])
    if tun_cidrs != js_cidrs:
        raise CheckError(f"TUN route-exclude-address mismatch: txt={tun_cidrs}, js={js_cidrs}")

    clients = [
        ("routing", routing_data),
        ("full_no_providers", full_no_prov_data),
        ("full_with_providers", full_with_prov_data),
        ("mihomo_override.js", js_full_data),
        ("mihomo_override_no_dns.js", js_no_dns_data),
    ]
    baseline_rules = routing_data["rules"]
    for label, data in clients:
        validate_rules_and_providers(root, data.get("rules"), data.get("rule-providers"), label)
        if data["rules"] != baseline_rules:
            raise CheckError(f"{label}: rules differ from routing YAML baseline")

    validate_readmes(root, routing_data)
    print(f"[OK] Validated YAML fragments, TUN CIDRs, {len(clients)}-way rules parity ({len(baseline_rules)} rules), and READMEs.")

    mihomo_bin = os.environ.get("MIHOMO_BIN", "").strip()
    if require_mihomo and not mihomo_bin:
        raise CheckError("MIHOMO_BIN is required for CI validation but is not set")
    if mihomo_bin:
        assembled = {
            "dns": dns_data,
            "sniffer": sniffer_data,
            "tun": {"enable": True, "route-exclude-address": tun_cidrs},
            **routing_data,
        }
        core_targets = [
            ("mihomo.yaml", base_data),
            ("full_no_providers.yaml", full_no_prov_data),
            ("full_with_providers.yaml", full_with_prov_data),
            ("assembled_fragments.yaml", assembled),
            ("mihomo_override.js", js_full_data),
            ("mihomo_override_no_dns.js", js_no_dns_data),
        ]
        if mihomo_home is not None:
            run_mihomo_tests(root, mihomo_bin, core_targets, mihomo_home)
        else:
            with tempfile.TemporaryDirectory(prefix="mihomo-home-") as tmp:
                run_mihomo_tests(root, mihomo_bin, core_targets, pathlib.Path(tmp))
    else:
        print("[SKIP] MIHOMO_BIN not set; skipping Mihomo core -t checks.")


def expect_failure(fn, substring: str, description: str) -> None:
    try:
        fn()
    except CheckError as exc:
        if substring not in str(exc):
            raise AssertionError(f"{description}: expected '{substring}' in '{exc}'") from exc
    else:
        raise AssertionError(f"{description}: expected CheckError containing '{substring}'")


def self_test() -> None:
    with tempfile.TemporaryDirectory(prefix="client-check-") as tmp:
        root = pathlib.Path(tmp)

        # 1. Anchor/alias rejection
        bad_anchor = root / "bad_anchor.yaml"
        bad_anchor.write_text("a: &x\n  k: 1\nb: *x\n", encoding="utf-8")
        expect_failure(lambda: load_yaml_mapping(bad_anchor, forbid_anchors=True), "anchor", "YAML anchor rejection")

        # Glob '*' must NOT trigger alias rejection
        good_glob = root / "good_glob.yaml"
        good_glob.write_text("fake-ip-filter:\n  - '*.lan'\n", encoding="utf-8")
        assert load_yaml_mapping(good_glob, forbid_anchors=True) == {"fake-ip-filter": ["*.lan"]}

        # 2. Invalid CIDR rejection
        bad_cidr = root / "bad.txt"
        bad_cidr.write_text("127.0.0.1/8\nnot-a-cidr\n", encoding="utf-8")
        expect_failure(lambda: load_cidr_lines(bad_cidr), "invalid CIDR", "CIDR rejection")

        # 3. Missing UDP guard & bad tail rejection
        prov_file = root / "third_party/clash/sample.mrs"
        prov_file.parent.mkdir(parents=True)
        prov_file.write_bytes(b"MRS")
        providers = {
            "sample": {
                "type": "http",
                "format": "mrs",
                "behavior": "domain",
                "url": REPO_URL_PREFIXES[0] + "third_party/clash/sample.mrs",
            }
        }
        good_rules = [
            "RULE-SET, sample, Proxy",
            "AND,((NETWORK,UDP),(RULE-SET,sample)),REJECT",
            "GEOIP, CN, Domestic, no-resolve",
            "AND,((NETWORK,UDP),(GEOIP,CN,no-resolve)),REJECT",
            "NETWORK, UDP, Others",
            "NETWORK, UDP, REJECT",
            "MATCH, Others",
        ]
        validate_rules_and_providers(root, good_rules, providers, "good")
        expect_failure(
            lambda: validate_rules_and_providers(root, good_rules[0:1] + good_rules[2:], providers, "unguarded"),
            "missing UDP guard",
            "Missing UDP guard rejection",
        )
        expect_failure(
            lambda: validate_rules_and_providers(root, good_rules[:-2] + ["MATCH, Others"], providers, "tail"),
            "unexpected rules tail",
            "Bad tail rejection",
        )

        # 4. README checks: CDN notice, broken relative link, mismatched group default
        routing_stub = {"proxy-groups": [{"name": "Cloudflare", "proxies": ["Proxy", "DIRECT"]}]}
        (root / "client_conf/mihomo_configuration").mkdir(parents=True)
        (root / "README.md").write_text("[CDN](https://fastly.jsdelivr.net/gh/example/repo@main/a.yaml)\n", encoding="utf-8")
        expect_failure(lambda: validate_readmes(root, routing_stub), "without a CDN", "Missing CDN notice")

        (root / "README.md").write_text(
            "> **Note**: CDN links may lag due to caching.\n[CDN](https://fastly.jsdelivr.net/gh/example/repo@main/a.yaml)\n"
            "[Missing](does_not_exist.md)\n",
            encoding="utf-8",
        )
        expect_failure(lambda: validate_readmes(root, routing_stub), "broken relative link", "Broken link")

        (root / "README.md").write_text("> **Note**: CDN links may lag due to caching.\n", encoding="utf-8")
        (root / "client_conf/mihomo_configuration/README.md").write_text(
            "| AI | `Cloudflare` | `DIRECT` | — |\n",
            encoding="utf-8",
        )
        expect_failure(lambda: validate_readmes(root, routing_stub), "default is 'DIRECT'", "Group default mismatch")

        # 5. Mock MIHOMO_BIN staging check (offline file rewrite + stub proxy-provider)
        home = root / "mihomo-home"
        cfg = {
            "proxy-providers": {"p1": {"type": "http", "url": "Your Subscription's URL."}},
            "rule-providers": providers,
            "rules": good_rules,
            "geo-auto-update": True,
        }
        seen_commands = []

        def fake_run(cmd, **_kwargs):
            seen_commands.append(cmd)
            staged = yaml.safe_load(pathlib.Path(cmd[-1]).read_text(encoding="utf-8"))
            assert staged["rule-providers"]["sample"]["type"] == "file"
            assert (home / staged["rule-providers"]["sample"]["path"].removeprefix("./")).is_file()
            assert staged["proxy-providers"]["p1"]["type"] == "file"
            assert "geo-auto-update" not in staged
            return subprocess.CompletedProcess(cmd, 0, stdout="ok", stderr="")

        with patch("subprocess.run", side_effect=fake_run):
            run_mihomo_tests(root, "mock-mihomo", [("test.yaml", cfg)], home)
        assert len(seen_commands) == 1 and seen_commands[0][1] == "-t"

    print("[OK] check_client_configs.py self-tests passed.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="Run isolated self-tests")
    parser.add_argument("--require-mihomo", action="store_true", help="Fail if MIHOMO_BIN is not set")
    parser.add_argument("--mihomo-home", type=pathlib.Path, default=None, help="Shared directory for Mihomo -d")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        else:
            validate_repository(REPO_ROOT, require_mihomo=args.require_mihomo, mihomo_home=args.mihomo_home)
    except (OSError, ValueError, CheckError) as exc:
        parser.exit(1, f"[ERROR] {exc}\n")


if __name__ == "__main__":
    main()
