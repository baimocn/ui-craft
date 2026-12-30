#!/usr/bin/env python3
"""墨构 (ui-craft) 内嵌开源 UI 动效套件（motion-kit）清单查询与一键拷入工具。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys

SKILL_DIR = Path(__file__).resolve().parent.parent
KIT_ROOT = SKILL_DIR / "assets" / "motion-kit"
MANIFEST_PATH = KIT_ROOT / "manifest.json"


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def list_modules(manifest: dict, as_json: bool) -> int:
    modules = manifest["modules"]
    if as_json:
        print(json.dumps(modules, indent=2, ensure_ascii=False))
        return 0
    print("=== 墨构 (ui-craft) 本地内嵌动效组件套件 (motion-kit) ===")
    for key, meta in modules.items():
        mod_dir = KIT_ROOT / key
        file_count = sum(1 for p in mod_dir.rglob("*") if p.is_file())
        deps = ", ".join(meta["peerDeps"]) if meta["peerDeps"] else "无（零外部依赖）"
        print(f"- {key} [{meta['mode']} | {meta['license']} | {file_count} files]")
        print(f"    说明: {meta['title']} — {meta['summary']}")
        print(f"    来源: {meta['upstream']}")
        print(f"    目标项目可选依赖: {deps}")
    return 0


def install_modules(
    manifest: dict,
    project_dir: Path,
    selected: list[str],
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

    dest_root = (project_dir / dest_subdir).resolve()
    existing = [dest_root / m for m in targets if (dest_root / m).exists()]
    if existing and not force:
        for path in existing:
            print(f"[SKIP/EXISTS] 目标目录已存在（加 --force 可覆盖）: {path}", file=sys.stderr)
        return 1

    dest_root.mkdir(parents=True, exist_ok=True)
    peer_deps: list[str] = []
    copied_files = 0
    for mod in targets:
        src = KIT_ROOT / mod
        dst = dest_root / mod
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        count = sum(1 for p in dst.rglob("*") if p.is_file())
        copied_files += count
        print(f"[OK] 已植入模块 `{mod}` ({count} files) -> {dst}")
        for dep in modules[mod]["peerDeps"]:
            if dep not in peer_deps:
                peer_deps.append(dep)

    print(f"\n汇总：共植入 {len(targets)} 个模块、{copied_files} 个源码文件至 {dest_root}")
    non_react = [d for d in peer_deps if d not in {"react", "react-dom"}]
    if non_react:
        print(f"按需安装目标项目依赖：npm i {' '.join(non_react)}")
    else:
        print("无需额外安装第三方 npm 依赖，可直接引用。")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="列出或将墨构本地内嵌的 motion-kit 模块一键拷入目标前端项目")
    parser.add_argument("--list", action="store_true", help="列出所有本地内嵌的动效模块与协议信息")
    parser.add_argument("--json", action="store_true", dest="as_json", help="配合 --list 输出 JSON")
    parser.add_argument("--project-dir", help="目标前端项目根目录")
    parser.add_argument("--modules", help="逗号分隔的模块名，或 all（例如 bezier-easing,liquid-glass,motion-primitives）")
    parser.add_argument(
        "--dest-subdir",
        default="src/components/motion-kit",
        help="拷入目标项目的相对路径（默认 src/components/motion-kit）",
    )
    parser.add_argument("--force", action="store_true", help="覆盖已存在的模块目录")
    args = parser.parse_args(argv)

    manifest = load_manifest()
    if args.list or (not args.project_dir and not args.modules):
        return list_modules(manifest, args.as_json)

    if not args.project_dir or not args.modules:
        parser.error("植入模块时需同时提供 --project-dir 与 --modules")

    selected = [m.strip() for m in args.modules.split(",") if m.strip()]
    return install_modules(manifest, Path(args.project_dir).expanduser().resolve(), selected, args.dest_subdir, args.force)


if __name__ == "__main__":
    raise SystemExit(main())
