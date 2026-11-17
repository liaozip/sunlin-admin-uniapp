#!/usr/bin/env python3
"""sunlin-admin-uniapp 品牌桥接核心脚本（双向、幂等、可重放）。

apply  —— 上游命名 → sunlin 命名（跟版 merge 后重放）
revert —— sunlin 命名 → 上游命名（跟版 merge 前在临时分支执行）

取舍说明（docs/governance/init-checklist.md）：
  - 组件库目录 components/yudao-ui → components/sunlin-ui 与全部 import 路径已品牌化；
  - 组件标签前缀 yd-* 与类型名 Yd* 保留（模板标签数量巨大，改名会彻底破坏上游 merge 兼容）；
  - 作者署名注释（"Created by 芋道源码"）受保护串机制豁免；
  - yudaocode / yudao-cloud-architecture.png 等上游出处引用保留（MIT 合规）。
"""
import sys
from pathlib import Path

AUTHOR_MARK = "Created by 芋道源码"
PROTECT = "@@@AUTHOR_KEEP@@@"

APPLY = [
    ("yudao-ui-admin-uniapp", "sunlin-admin-uniapp"),
    ("components/yudao-ui", "components/sunlin-ui"),
    ("yudao.module.im.", "sunlin.module.im."),
    ("yudao.im.", "sunlin.im."),
    ("yudao.admin", "sunlin.admin"),
    ("yudao-version", "sunlin-version"),
    ("api-dashboard.yudao.iocoder.cn", "10.126.126.2:48080"),
    ("yudao.iocoder.cn", "sunlin.example.com"),
    ("Yudao", "Sunlin"),
    ("芋道管理系统", "燊霖数智 · SunLin-DIT"),
    ("芋道源码", "燊霖数智"),
    ("芋道", "燊霖数智"),
]
REVERT = [
    ("sunlin-admin-uniapp", "yudao-ui-admin-uniapp"),
    ("components/sunlin-ui", "components/yudao-ui"),
    ("sunlin.module.im.", "yudao.module.im."),
    ("sunlin.im.", "yudao.im."),
    ("sunlin.admin", "yudao.admin"),
    ("sunlin-version", "yudao-version"),
    ("10.126.126.2:48080", "api-dashboard.yudao.iocoder.cn"),
    ("sunlin.example.com", "yudao.iocoder.cn"),
    ("Sunlin", "Yudao"),
    ("燊霖数智 · SunLin-DIT", "芋道管理系统"),
    ("燊霖数智", "芋道"),
]

def git(*args):
    import subprocess
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout

SKIP_PREFIXES = ("docs/governance/", "docs/guide/", ".claude/")
SKIP_FILES = ("README.md", "AGENTS.md")

def files():
    # 治理/技能文档豁免：其中 yudao 字样是合法的上游对照与 MIT 出处（含真实 clone URL），
    # 参与品牌替换会把文档改坏（如 init-checklist 的 gitee clone URL），跟版时这些文件也不该被 merge 污染
    exts = {".vue", ".ts", ".tsx", ".js", ".json", ".html", ".md", ".scss", ".css", ""}
    for line in git("ls-files").splitlines():
        if line.startswith(SKIP_PREFIXES) or line in SKIP_FILES:
            continue
        p = Path(line)
        if p.suffix in exts or p.name.startswith((".env", "env.")) or p.name in ("manifest.config.ts", "pages.config.ts"):
            yield p

def run(direction):
    rules = APPLY if direction == "apply" else REVERT
    n_files = n_hits = 0
    for p in files():
        try:
            s = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        orig = s
        protected = AUTHOR_MARK in s
        if protected:
            s = s.replace(AUTHOR_MARK, PROTECT)
        hits = 0
        for old, new in rules:
            hits += s.count(old)
            s = s.replace(old, new)
        if protected:
            s = s.replace(PROTECT, AUTHOR_MARK)
        if s != orig:
            p.write_text(s, encoding="utf-8")
            n_files += 1
            n_hits += hits
    print(f"[{direction}] files={n_files}, replacements={n_hits}")

if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "apply"
    assert d in ("apply", "revert")
    run(d)
