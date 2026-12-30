#!/usr/bin/env python3
"""墨构 (ui-craft) 前端设计程序化静态质量门禁检查器。

检查维度：
1. 项目根目录 DESIGN.md 单一真相源完整性（7 大章节校验）
2. 间距/圆角/字号魔法数字（CSS px 与 Tailwind 任意值方括号）
3. 业务代码硬编码裸色值（自动豁免 token/theme 文件与 :root/[data-theme] 区块）
4. WCAG 2.1 AA 对比度核验（自动检测 tokens 文件中的 --bg-canvas 与 --text-primary）
5. AI 模板味反模式（无故紫蓝发光渐变、Emoji 充当 UI 图标、重霓虹发光）
6. 无障碍与动效底线（禁删 focus outline、img 缺 alt、动画缺 prefers-reduced-motion 与 transition: all）
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import sys

SCAN_EXTS = {".css", ".scss", ".sass", ".less", ".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
STYLE_EXTS = {".css", ".scss", ".sass", ".less"}
MARKUP_EXTS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    ".next",
    ".nuxt",
    "out",
    "coverage",
    "__pycache__",
    ".venv",
    "venv",
    ".cache",
}

ALLOWED_SPACING_PX = {
    0, 2, 4, 6, 8, 12, 16, 20, 24, 28, 32, 40, 48, 56, 64, 72, 80, 96, 128, 160
}
ALLOWED_RADIUS_PX = {0, 2, 4, 6, 8, 12, 16, 20, 24, 28, 32, 999, 9999}

REQUIRED_DESIGN_SECTIONS = [
    ("Design System", re.compile(r"##\s+.*(Design System|设计体系)", re.IGNORECASE)),
    ("Color & Surface", re.compile(r"##\s+.*(Color|色彩|Surface)", re.IGNORECASE)),
    ("Typography", re.compile(r"##\s+.*(Typography|字体|排版)", re.IGNORECASE)),
    ("Spacing & Grid", re.compile(r"##\s+.*(Spacing|Grid|间距|栅格)", re.IGNORECASE)),
    ("Radius & Elevation", re.compile(r"##\s+.*(Radius|Elevation|圆角|层级)", re.IGNORECASE)),
    ("Motion & Component Sizing", re.compile(r"##\s+.*(Motion|Component|动效|控件)", re.IGNORECASE)),
    ("Visual QA", re.compile(r"##\s+.*(Visual QA|验收|视觉)", re.IGNORECASE)),
]

CSS_SPACING_PROP_RE = re.compile(
    r"\b(?:padding(?:-(?:top|right|bottom|left|inline|block))?|"
    r"margin(?:-(?:top|right|bottom|left|inline|block))?|"
    r"(?:row-|column-)?gap)\s*:\s*([^;{}]+);"
)
CSS_RADIUS_PROP_RE = re.compile(r"\bborder(?:-(?:top|bottom)-(?:left|right))?-radius\s*:\s*([^;{}]+);")
PX_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9_-])-?(\d+(?:\.\d+)?)px\b")
TW_ARBITRARY_SPACING_RE = re.compile(
    r"\b(?:p|px|py|pt|pr|pb|pl|m|mx|my|mt|mr|mb|ml|gap|gap-x|gap-y|space-x|space-y)-\[(\d+)px\]"
)
TW_ARBITRARY_RADIUS_RE = re.compile(r"\brounded(?:-[a-z]+)?-\[(\d+)px\]")
TW_ARBITRARY_COLOR_RE = re.compile(r"\b(?:bg|text|border|ring|from|via|to)-\[#[0-9a-fA-F]{3,8}\]")
HEX_COLOR_RE = re.compile(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?\b")
AI_SLOP_GRADIENT_RE = re.compile(
    r"(?:from-(?:purple|violet|indigo)-\d+[^\n\"'`]{0,60}to-(?:cyan|pink|fuchsia|blue)-\d+)|"
    r"(?:linear-gradient\([^)]*(?:#7c3aed|#6366f1|#8b5cf6|purple|violet)[^)]*(?:#06b6d4|#ec4899|cyan|fuchsia)[^)]*\))",
    re.IGNORECASE,
)
HEAVY_GLOW_RE = re.compile(
    r"box-shadow\s*:[^;]*\b0\s+0\s+(?:[3-9]\d|\d{3,})px\s+[^;]*(?:rgba?\(|#)",
    re.IGNORECASE,
)
EMOJI_UI_RE = re.compile(
    r"<(?:button|a|h[1-6]|nav|li)[^>]*>[^<\n]{0,40}[🚀✨🔥💡🎯🎉⚡🌟💎🦄][^<\n]{0,40}</(?:button|a|h[1-6]|nav|li)>"
)
OUTLINE_NONE_RE = re.compile(r"\boutline\s*:\s*(?:none|0)\s*;")
IMG_TAG_RE = re.compile(r"<img\b([^>]*)>", re.IGNORECASE)
TRANSITION_ALL_RE = re.compile(r"\btransition\s*:\s*all\b", re.IGNORECASE)
MOTION_TRIGGER_RE = re.compile(r"@keyframes\b|\banimation(?:-name)?\s*:|\btransition(?:-property)?\s*:|motion\.", re.IGNORECASE)
REDUCED_MOTION_RE = re.compile(r"prefers-reduced-motion|reducedMotion|respectMotionPreference", re.IGNORECASE)
CSS_VAR_HEX_RE = re.compile(r"(--[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\s*;", re.IGNORECASE)


@dataclass
class Finding:
    severity: str  # ERROR | WARN
    rule: str
    path: str
    line: int
    message: str


def is_token_file(path: Path) -> bool:
    lower = path.name.lower()
    return any(key in lower for key in ("token", "theme", "variable", "palette"))


def strip_css_comments(text: str) -> str:
    return re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.DOTALL)


def hex_to_rgb(hex_color: str) -> tuple[int, int, int] | None:
    raw = hex_color.lstrip("#")
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    if len(raw) != 6:
        return None
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def channel(c: int) -> float:
        v = c / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(c1: str, c2: str) -> float | None:
    rgb1, rgb2 = hex_to_rgb(c1), hex_to_rgb(c2)
    if not rgb1 or not rgb2:
        return None
    l1, l2 = relative_luminance(rgb1), relative_luminance(rgb2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def line_number(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def collect_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target] if target.suffix.lower() in SCAN_EXTS else []
    files: list[Path] = []
    for path in sorted(target.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if ".min." in path.name.lower():
            continue
        if path.suffix.lower() in SCAN_EXTS:
            files.append(path)
    return files


def check_design_md(root: Path, findings: list[Finding]) -> str | None:
    design_md = root / "DESIGN.md"
    if not design_md.is_file():
        findings.append(
            Finding(
                "ERROR",
                "missing-design-md",
                str(design_md),
                1,
                "项目根目录缺少 DESIGN.md 单一真相源，请先运行 scaffold_design_md.py 初始化或补齐。",
            )
        )
        return None

    content = design_md.read_text(encoding="utf-8", errors="ignore")
    for label, pattern in REQUIRED_DESIGN_SECTIONS:
        if not pattern.search(content):
            findings.append(
                Finding(
                    "ERROR",
                    "incomplete-design-md",
                    str(design_md),
                    1,
                    f"DESIGN.md 缺少必备章节：{label}",
                )
            )
    preset_match = re.search(r"\*\*Preset\*\*:\s*`?(consumer|saas|workspace)`?", content)
    return preset_match.group(1) if preset_match else None


def check_token_contrast(path: Path, text: str, findings: list[Finding]) -> None:
    # Check light (:root) and dark ([data-theme="dark"]) blocks independently when present.
    blocks = re.findall(r"(:root|\[data-theme\s*=\s*['\"]dark['\"]\])\s*\{([^}]*)\}", text, flags=re.DOTALL)
    if not blocks:
        blocks = [("global", text)]
    for block_name, body in blocks:
        vars_map = {k.lower(): v for k, v in CSS_VAR_HEX_RE.findall(body)}
        bg = vars_map.get("--bg-canvas") or vars_map.get("--bg-surface")
        fg = vars_map.get("--text-primary")
        if bg and fg:
            ratio = contrast_ratio(bg, fg)
            if ratio is not None and ratio < 4.5:
                findings.append(
                    Finding(
                        "ERROR",
                        "wcag-contrast",
                        str(path),
                        1,
                        f"{block_name} 中正文与背景对比度仅 {ratio:.2f}:1（{fg} on {bg}），低于 WCAG AA 4.5:1 底线。",
                    )
                )


def scan_file(path: Path, root: Path, preset: str, findings: list[Finding]) -> tuple[bool, bool]:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    rel = str(path.relative_to(root)) if path.is_relative_to(root) else str(path)
    ext = path.suffix.lower()
    token_zone = is_token_file(path)

    has_motion = bool(MOTION_TRIGGER_RE.search(raw))
    has_reduced_motion = bool(REDUCED_MOTION_RE.search(raw))

    cleaned = strip_css_comments(raw) if ext in STYLE_EXTS else raw

    if token_zone or ":root" in cleaned:
        check_token_contrast(path, cleaned, findings)

    # 1. CSS spacing & radius magic numbers
    if ext in STYLE_EXTS and not token_zone:
        for match in CSS_SPACING_PROP_RE.finditer(cleaned):
            val = match.group(1)
            if "var(" in val:
                continue
            for px_m in PX_TOKEN_RE.finditer(val):
                num = float(px_m.group(1))
                if num != int(num) or int(num) not in ALLOWED_SPACING_PX or (preset != "saas" and int(num) == 2):
                    findings.append(
                        Finding(
                            "ERROR",
                            "magic-spacing",
                            rel,
                            line_number(cleaned, match.start()),
                            f"脱离标准间距刻度的魔法数字 `{px_m.group(0)}`（位于 `{match.group(0).strip()}`），请改用 Design Token。",
                        )
                    )
        for match in CSS_RADIUS_PROP_RE.finditer(cleaned):
            val = match.group(1)
            if "var(" in val:
                continue
            for px_m in PX_TOKEN_RE.finditer(val):
                num = float(px_m.group(1))
                if num != int(num) or int(num) not in ALLOWED_RADIUS_PX:
                    findings.append(
                        Finding(
                            "ERROR",
                            "magic-radius",
                            rel,
                            line_number(cleaned, match.start()),
                            f"脱离圆角梯度的魔法数字 `{px_m.group(0)}`（位于 `{match.group(0).strip()}`），请改用圆角 Token。",
                        )
                    )

        # Hardcoded hex colors outside :root / [data-theme] declarations
        non_root_css = re.sub(
            r"(?::root|\[data-theme[^\]]*\])\s*\{[^}]*\}",
            lambda m: "\n" * m.group(0).count("\n"),
            cleaned,
            flags=re.DOTALL,
        )
        raw_hex_hits = list(HEX_COLOR_RE.finditer(non_root_css))
        if len(raw_hex_hits) >= 3:
            findings.append(
                Finding(
                    "ERROR",
                    "hardcoded-color",
                    rel,
                    line_number(non_root_css, raw_hex_hits[0].start()),
                    f"非 Token 样式文件中出现 {len(raw_hex_hits)} 处裸写 Hex 色值（首个 `{raw_hex_hits[0].group(0)}`），请收口至语义 CSS Variables。",
                )
            )
        elif raw_hex_hits:
            findings.append(
                Finding(
                    "WARN",
                    "hardcoded-color",
                    rel,
                    line_number(non_root_css, raw_hex_hits[0].start()),
                    f"样式文件中存在 {len(raw_hex_hits)} 处裸写色值 `{raw_hex_hits[0].group(0)}`，建议改用 Design Token。",
                )
            )

        # outline: none without focus-visible / box-shadow replacement in the same rule block
        for match in OUTLINE_NONE_RE.finditer(cleaned):
            block_start = cleaned.rfind("{", 0, match.start())
            block_end = cleaned.find("}", match.end())
            block_body = cleaned[block_start + 1 : block_end] if block_start != -1 and block_end != -1 else ""
            if not re.search(r"box-shadow\s*:|border-color\s*:|ring", block_body):
                findings.append(
                    Finding(
                        "ERROR",
                        "a11y-outline-none",
                        rel,
                        line_number(cleaned, match.start()),
                        "禁止直接写 `outline: none/0` 而不提供可见的焦点替代样式（如 `:focus-visible` + `box-shadow`）。",
                    )
                )

        for match in TRANSITION_ALL_RE.finditer(cleaned):
            findings.append(
                Finding(
                    "WARN",
                    "motion-transition-all",
                    rel,
                    line_number(cleaned, match.start()),
                    "避免 `transition: all`，请显式指定 GPU 合成属性（如 `transform`、`opacity`）或具体颜色属性。",
                )
            )

    # 2. Tailwind arbitrary magic values & inline markup checks
    if ext in MARKUP_EXTS:
        for match in TW_ARBITRARY_SPACING_RE.finditer(raw):
            px_val = int(match.group(1))
            if px_val not in ALLOWED_SPACING_PX:
                findings.append(
                    Finding(
                        "ERROR",
                        "tw-magic-spacing",
                        rel,
                        line_number(raw, match.start()),
                        f"Tailwind 任意间距魔法值 `{match.group(0)}`，请改用标准刻度类或语义 Token。",
                    )
                )
        for match in TW_ARBITRARY_RADIUS_RE.finditer(raw):
            px_val = int(match.group(1))
            if px_val not in ALLOWED_RADIUS_PX:
                findings.append(
                    Finding(
                        "ERROR",
                        "tw-magic-radius",
                        rel,
                        line_number(raw, match.start()),
                        f"Tailwind 任意圆角魔法值 `{match.group(0)}`，请改用体系圆角档位。",
                    )
                )
        if not token_zone:
            tw_hex_hits = list(TW_ARBITRARY_COLOR_RE.finditer(raw))
            if len(tw_hex_hits) >= 2:
                findings.append(
                    Finding(
                        "ERROR",
                        "tw-hardcoded-color",
                        rel,
                        line_number(raw, tw_hex_hits[0].start()),
                        f"组件中存在 {len(tw_hex_hits)} 处 Tailwind 裸色值（首个 `{tw_hex_hits[0].group(0)}`），请统一映射至语义主题色。",
                    )
                )

        for match in IMG_TAG_RE.finditer(raw):
            attrs = match.group(1)
            if not re.search(r"\balt\s*=", attrs, re.IGNORECASE):
                findings.append(
                    Finding(
                        "ERROR",
                        "a11y-img-alt",
                        rel,
                        line_number(raw, match.start()),
                        "`<img>` 标签缺少 `alt` 属性（装饰性图片请显式设置 `alt=\"\"`）。",
                    )
                )

        for match in EMOJI_UI_RE.finditer(raw):
            findings.append(
                Finding(
                    "ERROR",
                    "ai-slop-emoji-icon",
                    rel,
                    line_number(raw, match.start()),
                    "检测到在按钮/标题/导航中直接使用 Emoji 充当 UI 图标，请改用成套线性 SVG 图标库。",
                )
            )

    # 3. Cross-file AI slop checks
    for match in AI_SLOP_GRADIENT_RE.finditer(cleaned):
        findings.append(
            Finding(
                "WARN",
                "ai-slop-gradient",
                rel,
                line_number(cleaned, match.start()),
                "检测到高频 AI 模板紫蓝/青粉渐变，若非品牌主色请替换为克制中性画布与单一强调色。",
            )
        )
    for match in HEAVY_GLOW_RE.finditer(cleaned):
        findings.append(
            Finding(
                "WARN",
                "ai-slop-heavy-glow",
                rel,
                line_number(cleaned, match.start()),
                "检测到超大扩散半径发光阴影，建议改用 Surface 明度层级 + 1px 细腻描边 + 克制短阴影。",
            )
        )

    return has_motion, has_reduced_motion


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="墨构 (ui-craft) 前端设计程序化静态质量门禁")
    parser.add_argument("target", help="待扫描的前端项目目录或单个样式/组件文件")
    parser.add_argument("--preset", choices=["consumer", "saas", "workspace"], help="指定设计体系档位（默认自动从 DESIGN.md 读取）")
    parser.add_argument("--allow-missing-design-md", action="store_true", help="跳过项目根目录 DESIGN.md 存在性检查")
    parser.add_argument("--strict", action="store_true", help="严格模式：存在 WARN 时也返回非零退出码")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出 JSON 格式报告")
    args = parser.parse_args(argv)

    target = Path(args.target).expanduser().resolve()
    if not target.exists():
        print(f"[ERROR] 目标路径不存在: {target}", file=sys.stderr)
        return 2

    findings: list[Finding] = []
    detected_preset: str | None = None
    root = target if target.is_dir() else target.parent

    if target.is_dir() and not args.allow_missing_design_md:
        detected_preset = check_design_md(target, findings)

    preset = args.preset or detected_preset or "workspace"
    files = collect_files(target)

    any_motion = False
    any_reduced_motion = False
    for fpath in files:
        m_used, rm_used = scan_file(fpath, root, preset, findings)
        any_motion = any_motion or m_used
        any_reduced_motion = any_reduced_motion or rm_used

    if any_motion and not any_reduced_motion:
        findings.append(
            Finding(
                "WARN",
                "missing-reduced-motion",
                str(target.name),
                1,
                "项目中使用了动画/过渡，但未检测到 `prefers-reduced-motion` 或 `reducedMotion` / `respectMotionPreference` 兜底。",
            )
        )

    errors = [f for f in findings if f.severity == "ERROR"]
    warns = [f for f in findings if f.severity == "WARN"]

    if args.as_json:
        print(
            json.dumps(
                {
                    "target": str(target),
                    "preset": preset,
                    "files_scanned": len(files),
                    "error_count": len(errors),
                    "warn_count": len(warns),
                    "findings": [asdict(f) for f in findings],
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(f"=== 墨构 (ui-craft) 静态设计门禁 | preset={preset} | 扫描文件={len(files)} ===")
        for f in findings:
            print(f"[{f.severity}] ({f.rule}) {f.path}:{f.line} — {f.message}")
        if not findings:
            print("[PASS] 零阻塞项、零警告项，符合设计规范与 Token 纪律。")
        else:
            print(f"汇总：{len(errors)} 个 ERROR，{len(warns)} 个 WARN。")

    if errors or (args.strict and warns):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
