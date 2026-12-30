#!/usr/bin/env python3
"""墨构 (ui-craft) 内嵌开源 UI 动效套件（motion-kit）清单查询与按需植入工具。

支持：
1. `--list`：查看全部 7 组内嵌模块、协议与依赖；
2. `--list-components <module>`：查看指定模块内所有可点选的单组件（如 magic-ui 全量 80 组件）；
3. `--project-dir <dir> --modules <mod1,mod2>`：植入完整模块；
4. `--project-dir <dir> --modules magic-ui --components bento-grid,marquee`：按组件名精准点选植入并自动计算实际外部 npm 依赖。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import shutil
import sys

SKILL_DIR = Path(__file__).resolve().parent.parent
KIT_ROOT = SKILL_DIR / "assets" / "motion-kit"
MANIFEST_PATH = KIT_ROOT / "manifest.json"
IMPORT_RE = re.compile(r"""from\s+["']([^"']+)["']""")


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def extract_external_deps(files: list[Path]) -> list[str]:
    deps: list[str] = []
    for path in files:
        if path.suffix not in {".ts", ".tsx", ".js", ".jsx"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for raw in IMPORT_RE.findall(text):
            if raw.startswith((".", "@/", "react", "react-dom")):
                continue
            pkg = "/".join(raw.split("/")[:2]) if raw.startswith("@") else raw.split("/")[0]
            if pkg not in deps:
                deps.append(pkg)
    return deps


def list_modules(manifest: dict, as_json: bool) -> int:
    modules = manifest["modules"]
    if as_json:
        print(json.dumps(modules, indent=2, ensure_ascii=False))
        return 0
    print("=== 墨构 (ui-craft) 本地内嵌动效组件套件 (motion-kit) ===")
    for key, meta in modules.items():
        mod_dir = KIT_ROOT / key
        file_count = sum(1 for p in mod_dir.rglob("*") if p.is_file() and p.suffix in {".js", ".ts", ".tsx"})
        deps = ", ".join(meta["peerDeps"]) if meta["peerDeps"] else "无（零外部依赖）"
        print(f"- {key} [{meta['mode']} | {meta['license']} | {file_count} code files]")
        print(f"    说明: {meta['title']} — {meta['summary']}")
        print(f"    来源: {meta['upstream']}")
        print(f"    常规依赖: {deps}")
    return 0


def list_module_components(manifest: dict, mod_name: str, as_json: bool) -> int:
    if mod_name not in manifest["modules"]:
        print(f"[ERROR] 未知模块: {mod_name}", file=sys.stderr)
        return 2
    mod_dir = KIT_ROOT / mod_name
    slugs = sorted(p.stem for p in mod_dir.glob("*.tsx"))
    if as_json:
        print(json.dumps({"module": mod_name, "count": len(slugs), "components": slugs}, indent=2, ensure_ascii=False))
        return 0
    print(f"=== 模块 `{mod_name}` 可点选组件列表（共 {len(slugs)} 个）===")
    for slug in slugs:
        deps = extract_external_deps([mod_dir / f"{slug}.tsx"])
        dep_note = f" (deps: {', '.join(deps)})" if deps else ""
        print(f"  - {slug}{dep_note}")
    return 0


def install_modules(
    manifest: dict,
    project_dir: Path,
    selected: list[str],
    components: list[str],
    dest_subdir: str,
    force: bool,
) -> int:
    modules = manifest["modules"]
    if selected == ["all"]:
        targets = list(modules.keys())
    else:
        unknown = [m for m in selected if m not in modules]
        if unknown:
            print(f"[ERROR] 未知模块名: {', '.join(unknown)}（可用: {', '.join(modules.keys())}）", file=sys.stderr)
            return 2
        targets = selected

    if components and len(targets) != 1:
        print("[ERROR] 使用 --components 精准点选时，--modules 只能指定 1 个模块（如 --modules magic-ui）。", file=sys.stderr)
        return 2

    dest_root = (project_dir / dest_subdir).resolve()
    copied_files: list[Path] = []
    peer_deps: list[str] = []

    if components:
        mod = targets[0]
        src_dir = KIT_ROOT / mod
        dst_dir = dest_root / mod
        resolved_src: list[Path] = []
        for comp in components:
            stem = comp[:-4] if comp.endswith(".tsx") else comp
            cand = src_dir / f"{stem}.tsx"
            if not cand.is_file():
                print(f"[ERROR] 模块 `{mod}` 中未找到组件 `{stem}`（可先运行 --list-components {mod} 查看）", file=sys.stderr)
                return 2
            resolved_src.append(cand)

        existing = [dst_dir / p.name for p in resolved_src if (dst_dir / p.name).exists()]
        if existing and not force:
            for p in existing:
                print(f"[SKIP/EXISTS] 目标文件已存在（加 --force 可覆盖）: {p}", file=sys.stderr)
            return 1

        dst_dir.mkdir(parents=True, exist_ok=True)
        for src in resolved_src:
            dst = dst_dir / src.name
            shutil.copy2(src, dst)
            copied_files.append(dst)
            print(f"[OK] 已精准植入 `{mod}/{src.name}` -> {dst}")

        lic = src_dir / "LICENSE.txt"
        if lic.is_file() and not (dst_dir / "LICENSE.txt").exists():
            shutil.copy2(lic, dst_dir / "LICENSE.txt")

        peer_deps = extract_external_deps(copied_files)
    else:
        existing = [dest_root / m for m in targets if (dest_root / m).exists()]
        if existing and not force:
            for path in existing:
                print(f"[SKIP/EXISTS] 目标目录已存在（加 --force 可覆盖）: {path}", file=sys.stderr)
            return 1

        dest_root.mkdir(parents=True, exist_ok=True)
        for mod in targets:
            src = KIT_ROOT / mod
            dst = dest_root / mod
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
            mod_files = [p for p in dst.rglob("*") if p.is_file()]
            copied_files.extend(mod_files)
            print(f"[OK] 已植入模块 `{mod}` ({len(mod_files)} files) -> {dst}")
            for dep in modules[mod]["peerDeps"]:
                if dep not in peer_deps:
                    peer_deps.append(dep)

    print(f"\n汇总：共植入 {len(copied_files)} 个文件至 {dest_root}")
    non_react = [d for d in peer_deps if d not in {"react", "react-dom"}]
    if non_react:
        print(f"按需安装目标项目依赖：npm i {' '.join(non_react)}")
    else:
        print("无需额外安装第三方 npm 依赖，可直接引用。")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="列出或将墨构本地内嵌的 motion-kit 模块/单组件一键拷入目标前端项目")
    parser.add_argument("--list", action="store_true", help="列出所有本地内嵌的动效模块与协议信息")
    parser.add_argument("--list-components", metavar="MODULE", help="列出指定模块下可精准点选的全部组件（如 magic-ui）")
    parser.add_argument("--json", action="store_true", dest="as_json", help="配合 --list 或 --list-components 输出 JSON")
    parser.add_argument("--project-dir", help="目标前端项目根目录")
    parser.add_argument("--modules", help="逗号分隔的模块名，或 all（例如 bezier-easing,liquid-glass,motion-primitives）")
    parser.add_argument("--components", help="配合单个模块使用，逗号分隔的组件名（如 bento-grid,marquee,animated-theme-toggler）")
    parser.add_argument(
        "--dest-subdir",
        default="src/components/motion-kit",
        help="拷入目标项目的相对路径（默认 src/components/motion-kit）",
    )
    parser.add_argument("--force", action="store_true", help="覆盖已存在的模块或组件文件")
    args = parser.parse_args(argv)

    manifest = load_manifest()
    if args.list_components:
        return list_module_components(manifest, args.list_components, args.as_json)
    if args.list or (not args.project_dir and not args.modules):
        return list_modules(manifest, args.as_json)

    if not args.project_dir or not args.modules:
        parser.error("植入模块时需同时提供 --project-dir 与 --modules")

    selected = [m.strip() for m in args.modules.split(",") if m.strip()]
    components = [c.strip() for c in (args.components or "").split(",") if c.strip()]
    return install_modules(
        manifest,
        Path(args.project_dir).expanduser().resolve(),
        selected,
        components,
        args.dest_subdir,
        args.force,
    )


if __name__ == "__main__":
    raise SystemExit(main())
