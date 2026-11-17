#!/usr/bin/env bash
# 从上游 tag 提取指定路径到工作区（index+工作区，不自动提交）
# 用法: import-module.sh <tag> <路径...>      例: import-module.sh v2026.11 src/pages-pay/refund src/api/pay/refund
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"; cd "$ROOT"   # 仓库根（4 级上级）
TAG="${1:?用法: import-module.sh <tag> <路径...>}"; shift

[ -n "$(git status --porcelain --untracked-files=no)" ] && { echo "!! 工作区不干净，先提交或暂存"; exit 1; }
git fetch upstream-gitee --tags
git rev-parse -q --verify "refs/tags/$TAG" >/dev/null || { echo "!! tag 不存在: $TAG"; exit 1; }
git checkout "$TAG" -- "$@"

echo "OK: 已检出上游 $TAG 的: $*"
echo "下一步（顺序固定）:"
echo "  1) python3 scripts/brand-uiapp-core.py apply"
echo "  2) bash .claude/skills/promo-scrub/scripts/scan-promo.sh --strict"
echo "  3) python3 .claude/skills/dead-code-cleanup/scripts/scan-dead-refs.py <新模块标识>"
echo "  4) pnpm run type-check && pnpm run build:h5"
