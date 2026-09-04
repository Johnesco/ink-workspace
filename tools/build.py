#!/usr/bin/env python3
"""Build an Ink story for local play and IF Hub.

Usage:
    python tools/build.py <game> [--force]

<game> is a folder name in this workspace (text-games/ink/<game>) or a path.
ifhub.conf names the files:   source = story.ink      binary = story.json

Compiles the .ink with inklecate when one is installed (Inky ships one; see
web/setup_ink.py for the paths it checks). Without inklecate it uses the
committed .json. Then writes play.html (ink.js player with the story inlined)
and theme-listener.js (hub theme support).
"""

import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = TOOLS_DIR.parent
WEB_DIR = TOOLS_DIR / "web"


def read_conf(path: Path) -> dict:
    conf: dict[str, str] = {}
    if not path.exists():
        return conf
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("["):
            break
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        conf[k.strip()] = v.strip()
    return conf


def resolve(name_or_path: str) -> Path:
    p = Path(name_or_path)
    if p.is_absolute() or "/" in name_or_path or "\\" in name_or_path:
        return p.resolve()
    return WORKSPACE_ROOT / name_or_path


def inklecate_available() -> bool:
    spec = importlib.util.spec_from_file_location("setup_ink", WEB_DIR / "setup_ink.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.find_inklecate() is not None


def main() -> None:
    parser = argparse.ArgumentParser(description="Build an Ink story.")
    parser.add_argument("game", help="Game folder name in this workspace, or a path")
    parser.add_argument("--force", action="store_true", help="Overwrite play.html")
    args = parser.parse_args()

    project_dir = resolve(args.game)
    if not project_dir.is_dir():
        print(f"ERROR: not a folder: {project_dir}", file=sys.stderr)
        sys.exit(1)
    conf = read_conf(project_dir / "ifhub.conf")
    title = conf.get("title", project_dir.name)

    source = conf.get("source", "")
    if not source:
        inks = sorted(project_dir.glob("*.ink"))
        source = inks[0].name if inks else ""
    binary = conf.get("binary", "") or (Path(source).stem + ".json" if source else "")
    ink_path = project_dir / source if source else None
    json_path = project_dir / binary if binary else None

    print(f"=== build {project_dir.name} (Ink) ===")
    cmd = [sys.executable, str(WEB_DIR / "setup_ink.py"), "--title", title, "--out", str(project_dir)]
    if ink_path and ink_path.exists() and inklecate_available():
        cmd += ["--ink", str(ink_path)]
    elif json_path and json_path.exists():
        print(f"  inklecate not found: using the committed {json_path.name}")
        cmd += ["--json", str(json_path)]
    else:
        print("ERROR: no compiled .json and no inklecate to compile the .ink.", file=sys.stderr)
        print("  Install Inky (https://github.com/inkle/inky/releases) or commit the .json.", file=sys.stderr)
        sys.exit(1)
    if args.force:
        cmd.append("--force")
    r = subprocess.run(cmd)
    if r.returncode != 0:
        sys.exit(r.returncode)

    listener = project_dir / "theme-listener.js"
    if not listener.exists() or args.force:
        shutil.copy2(WEB_DIR / "theme-listener.js", listener)
        print("  Copied theme-listener.js")

    print()
    print(f"  Play locally:  python -m http.server 8000 --directory \"{project_dir}\"")
    print(f"  Ship to hub:   python C:/code/ifhub/tools/ship.py {project_dir.name}")


if __name__ == "__main__":
    main()
