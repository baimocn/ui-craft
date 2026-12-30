#!/usr/bin/env python3
"""墨构 (ui-craft v1.0) 仓库元数据、脚手架生成与静态设计门禁自动化全量自测脚本。"""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "ui-craft"
SCAFFOLD = SKILL_DIR / "scripts" / "scaffold_design_md.py"
CHECK_DESIGN = SKILL_DIR / "scripts" / "check_design.py"
INSTALL_KIT = SKILL_DIR / "scripts" / "install_motion_kit.py"
KIT_DIR = SKILL_DIR / "assets" / "motion-kit"


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def test_manifests_and_links() -> None:
    skill_md = SKILL_DIR / "SKILL.md"
    assert skill_md.is_file(), f"缺少 {skill_md}"
    content = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL)
    assert m, "SKILL.md 缺少 YAML frontmatter"
    fm = m.group(1)
    assert "name: ui-craft" in fm, "SKILL.md name 字段不匹配 ui-craft"
    assert "description:" in fm, "SKILL.md 缺少 description 字段"

    plugin_json = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
    allowed_plugin_keys = {
        "name",
        "description",
        "logo",
        "suggestedPrompts",
        "displayName",
        "version",
        "author",
        "homepage",
        "repository",
        "disabled",
    }
    extra_keys = set(plugin_json.keys()) - allowed_plugin_keys
    assert not extra_keys, f"plugin.json 存在未知顶层字段: {extra_keys}"
    assert plugin_json["name"] == "ui-craft"
    assert len(plugin_json.get("suggestedPrompts", [])) == 3, "plugin.json suggestedPrompts 应为 3 条"

    mp_json = json.loads((REPO_ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    assert mp_json["plugins"][0]["name"] == "ui-craft"
    assert mp_json["plugins"][0]["skills"] == ["./skills/ui-craft"]

    ref_files = sorted((SKILL_DIR / "references").glob("*.md"))
    assert len(ref_files) == 5, f"期望 5 份专业参考卷，实际 {len(ref_files)} 份"
    md_files = [skill_md] + ref_files
    link_re = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
    checked_links = 0
    for md in md_files:
        raw = md.read_text(encoding="utf-8")
        if md != skill_md:
            assert not raw.startswith("---\n"), f"参考手册不应包含顶层 YAML frontmatter: {md.name}"
        for hit in link_re.finditer(raw):
            rel = hit.group(1)
            if rel.startswith(("http://", "https://", "mailto:", "file://", "customization://")):
                continue
            target = (md.parent / rel).resolve()
            assert target.exists(), f"{md.name} 存在断链: {rel} -> {target}"
            checked_links += 1
    print(f"[PASS] 元数据与相对链接完整性检查通过（共核验 {len(md_files)} 份文档、{checked_links} 处本地链接）")


def test_scaffold_all_presets() -> None:
    for preset in ("consumer", "saas", "workspace"):
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / f"demo-{preset}"
            res = run_cmd(
                [
                    sys.executable,
                    str(SCAFFOLD),
                    "--project-dir",
                    str(proj),
                    "--preset",
                    preset,
                    "--name",
                    f"Demo {preset.upper()}",
                    "--stack",
                    "React + TypeScript + Tailwind CSS v4",
                ]
            )
            assert res.returncode == 0, f"scaffold ({preset}) 失败: {res.stderr}"
            assert (proj / "DESIGN.md").is_file()
            assert (proj / "design-tokens.css").is_file()

            # 无 --force 时不得覆盖已有文件
            res_dup = run_cmd([sys.executable, str(SCAFFOLD), "--project-dir", str(proj), "--preset", preset])
            assert res_dup.returncode == 1, "未传 --force 时应拒绝覆盖已有文件"

            # 生成结果必须以 --strict 0 错误 0 警告通过 check_design.py（含 WCAG 对比度与 reduced-motion）
            res_chk = run_cmd([sys.executable, str(CHECK_DESIGN), str(proj), "--strict"])
            assert res_chk.returncode == 0, f"脚手架输出未通过严格门禁 ({preset}):\n{res_chk.stdout}\n{res_chk.stderr}"
    print("[PASS] scaffold_design_md.py 三档预设（consumer/saas/workspace）生成与严格门禁自测通过")


def test_check_design_rules() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        # 1. 干净规范项目应完全通过
        clean_proj = Path(tmp) / "clean-app"
        assert run_cmd([sys.executable, str(SCAFFOLD), "--project-dir", str(clean_proj), "--preset", "saas"]).returncode == 0
        (clean_proj / "App.css").write_text(
            ".toolbar { display: flex; gap: var(--space-3); padding: var(--space-4); border-radius: var(--radius-md); }\n"
            ".btn:focus-visible { outline: 2px solid var(--brand-accent); outline-offset: 2px; }\n",
            encoding="utf-8",
        )
        (clean_proj / "App.tsx").write_text(
            "export function App() {\n"
            "  return <main className='p-4 gap-3 rounded-md'><img src='/logo.svg' alt='Acme Logo' /><button>Create</button></main>;\n"
            "}\n",
            encoding="utf-8",
        )
        res_clean = run_cmd([sys.executable, str(CHECK_DESIGN), str(clean_proj), "--strict"])
        assert res_clean.returncode == 0, f"干净规范项目误报:\n{res_clean.stdout}"

        # 2. 坏样本应精准拦截各类违规
        bad_proj = Path(tmp) / "bad-app"
        bad_proj.mkdir()
        (bad_proj / "design-tokens.css").write_text(
            ":root {\n  --bg-canvas: #ffffff;\n  --text-primary: #cccccc;\n}\n",
            encoding="utf-8",
        )
        (bad_proj / "Page.css").write_text(
            ".card {\n"
            "  padding: 13px;\n"
            "  border-radius: 7px;\n"
            "  color: #111111;\n"
            "  background: #fafafa;\n"
            "  border-color: #eeeeee;\n"
            "  box-shadow: 0 0 48px rgba(124, 58, 237, 0.8);\n"
            "  transition: all 0.3s ease;\n"
            "}\n"
            "button:focus { outline: none; }\n",
            encoding="utf-8",
        )
        (bad_proj / "Page.tsx").write_text(
            "export function Page() {\n"
            "  return (\n"
            "    <div className='p-[17px] rounded-[9px] bg-[#121212] text-[#f5f5f5] from-purple-600 to-cyan-400'>\n"
            "      <img src='/hero.png' />\n"
            "      <button>🚀 Launch Now</button>\n"
            "    </div>\n"
            "  );\n"
            "}\n",
            encoding="utf-8",
        )
        res_bad = run_cmd([sys.executable, str(CHECK_DESIGN), str(bad_proj), "--json"])
        assert res_bad.returncode == 1, f"坏样本应被门禁拦截，实际返回码 {res_bad.returncode}"
        report = json.loads(res_bad.stdout)
        rules = {item["rule"] for item in report["findings"]}
        expected_rules = {
            "missing-design-md",
            "wcag-contrast",
            "magic-spacing",
            "magic-radius",
            "hardcoded-color",
            "a11y-outline-none",
            "tw-magic-spacing",
            "tw-magic-radius",
            "tw-hardcoded-color",
            "a11y-img-alt",
            "ai-slop-emoji-icon",
            "ai-slop-gradient",
            "ai-slop-heavy-glow",
            "motion-transition-all",
            "missing-reduced-motion",
        }
        missing = expected_rules - rules
        assert not missing, f"check_design.py 漏检规则: {missing}（实际命中: {rules}）"

    print("[PASS] check_design.py 全部 15 项核心静态门禁规则（含 WCAG 对比度与 AI 味拦截）自测通过")


def test_motion_kit_embedded_and_installer() -> None:
    manifest = json.loads((KIT_DIR / "manifest.json").read_text(encoding="utf-8"))
    modules = manifest["modules"]
    assert len(modules) == 7, f"期望 7 组内嵌动效模块，实际 {len(modules)} 组"

    for mod_name, meta in modules.items():
        mod_dir = KIT_DIR / mod_name
        assert mod_dir.is_dir(), f"缺少内嵌模块目录: {mod_dir}"
        src_files = [p for p in mod_dir.rglob("*") if p.is_file() and p.suffix in {".js", ".ts", ".tsx"}]
        assert src_files, f"模块 {mod_name} 下未找到源码文件"
        if meta["mode"] == "vendored-upstream-mit":
            assert (mod_dir / "LICENSE.txt").is_file(), f"上游 MIT 模块 {mod_name} 缺少 LICENSE.txt"

    res_list = run_cmd([sys.executable, str(INSTALL_KIT), "--list", "--json"])
    assert res_list.returncode == 0, f"install_motion_kit --list 失败: {res_list.stderr}"
    listed = json.loads(res_list.stdout)
    assert set(listed.keys()) == set(modules.keys())

    # 校验 magic-ui 全量 80 组件与 CATALOG.md 分类索引
    assert (KIT_DIR / "magic-ui" / "CATALOG.md").is_file(), "magic-ui 缺少 CATALOG.md 分类索引"
    res_magic = run_cmd([sys.executable, str(INSTALL_KIT), "--list-components", "magic-ui", "--json"])
    assert res_magic.returncode == 0, f"--list-components magic-ui 失败: {res_magic.stderr}"
    magic_info = json.loads(res_magic.stdout)
    assert magic_info["count"] == 80, f"期望 magic-ui 80 个组件，实际 {magic_info['count']}"

    with tempfile.TemporaryDirectory() as tmp:
        proj = Path(tmp) / "target-app"
        proj.mkdir()
        res_inst = run_cmd(
            [
                sys.executable,
                str(INSTALL_KIT),
                "--project-dir",
                str(proj),
                "--modules",
                "bezier-easing,liquid-glass,micro-interactions",
            ]
        )
        assert res_inst.returncode == 0, f"install_motion_kit 植入失败: {res_inst.stderr}"
        assert (proj / "src/components/motion-kit/bezier-easing/presets.ts").is_file()
        assert (proj / "src/components/motion-kit/liquid-glass/index.tsx").is_file()
        assert (proj / "src/components/motion-kit/micro-interactions/SpringSwitch.tsx").is_file()

        # 精准点选植入 magic-ui 单个/多个组件
        res_pick = run_cmd(
            [
                sys.executable,
                str(INSTALL_KIT),
                "--project-dir",
                str(proj),
                "--modules",
                "magic-ui",
                "--components",
                "bento-grid,marquee,animated-theme-toggler",
            ]
        )
        assert res_pick.returncode == 0, f"magic-ui 精准点选植入失败: {res_pick.stderr}"
        assert (proj / "src/components/motion-kit/magic-ui/bento-grid.tsx").is_file()
        assert (proj / "src/components/motion-kit/magic-ui/marquee.tsx").is_file()
        assert (proj / "src/components/motion-kit/magic-ui/animated-theme-toggler.tsx").is_file()
        assert (proj / "src/components/motion-kit/magic-ui/LICENSE.txt").is_file()
        assert not (proj / "src/components/motion-kit/magic-ui/globe.tsx").exists(), "精准点选不应拷入未选组件"

        # 未加 --force 时禁止覆盖已有模块或组件
        res_dup = run_cmd(
            [
                sys.executable,
                str(INSTALL_KIT),
                "--project-dir",
                str(proj),
                "--modules",
                "bezier-easing",
            ]
        )
        assert res_dup.returncode == 1, "未传 --force 时应拒绝覆盖已有模块"

    print("[PASS] motion-kit 7 组内嵌源码（含 Magic UI 全量 80 组件）、MIT 协议与精准点选植入自测通过")


def main() -> int:
    test_manifests_and_links()
    test_scaffold_all_presets()
    test_check_design_rules()
    test_motion_kit_embedded_and_installer()
    print("\n🎉 墨构 (ui-craft) v1.2.0 全量自测 100% 通过！")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
