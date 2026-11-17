#!/usr/bin/env python3
"""死引用扫描：词边界匹配符号，报告 src 下的引用文件清单。

用法:
  python3 scan-dead-refs.py <符号> [<符号>...] [--strict] [--exclude=路径片段]
  例: python3 scan-dead-refs.py DiyEditor member_point pages-mall --strict

输出: 每个符号按文件列出命中行；文件名/目录名含符号本身的行标为 [def?]（定义处）。
--strict: 存在任何非定义处命中时退出码 1（便于脚本链）。
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]  # .claude/skills/dead-code-cleanup/scripts → 仓库根（4 级）
SCOPE = ROOT / "src"

args = sys.argv[1:]
syms = [a for a in args if not a.startswith("--")]
excludes = [a.split("=", 1)[1] for a in args if a.startswith("--exclude=")]
strict = "--strict" in args
if not syms:
    print(__doc__)
    sys.exit(1)

INCLUDES = ["--include=*.vue", "--include=*.ts", "--include=*.tsx", "--include=*.js",
            "--include=*.uts", "--include=*.scss", "--include=*.css"]
fail = False
for sym in syms:
    cmd = ["grep", "-rnE", rf"\b{re.escape(sym)}\b", *INCLUDES, str(SCOPE)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    lines = [ln for ln in r.stdout.splitlines() if not any(e in ln for e in excludes)]
    print(f"== {sym}: {len(lines)} 行命中 ==")
    for ln in lines:
        fpath, _, text = ln.partition(":")
        is_def = sym.lower() in Path(fpath).stem.lower() or sym.lower() in Path(fpath).parent.name.lower()
        print(("  [def?] " if is_def else "  ref    ") + ln.replace(str(ROOT) + "/", ""))
    refs = [ln for ln in lines if sym.lower() not in Path(ln.split(":", 1)[0]).stem.lower()]
    if refs:
        fail = True

if strict and fail:
    sys.exit(1)
