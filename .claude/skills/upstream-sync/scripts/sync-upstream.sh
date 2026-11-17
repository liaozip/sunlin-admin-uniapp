#!/usr/bin/env bash
# 跟版合并上游 tag：fetch → 临时分支 → revert → merge → apply → promo-scrub → type-check → squash 回 main
# 用法: sync-upstream.sh <tag>                     例: sync-upstream.sh v2026.11
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)" # .claude/skills/upstream-sync/scripts → 仓库根（4 级上级）
cd "$ROOT"
BRAND=scripts/brand-uiapp-core.py
PROMO=.claude/skills/promo-scrub/scripts/scan-promo.sh
TAG="${1:?用法: sync-upstream.sh <tag>，如 v2026.11}"

[ -n "$(git status --porcelain --untracked-files=no)" ] && { echo "!! 工作区不干净，先提交或暂存"; exit 1; }
git fetch upstream-gitee --tags
git rev-parse -q --verify "refs/tags/$TAG" >/dev/null || { echo "!! tag 不存在: $TAG"; exit 1; }

BR="sync/${TAG}"
git switch -C "$BR"
python3 "$BRAND" revert
git add -A && git commit -s -m "chore(brand): 跟版 $TAG 前临时 revert 品牌映射（勿单独双推）"

# tag 被 fetch 到 refs/tags/<tag>，不存在 upstream-gitee/<tag> ref（merge 会报 not something we can merge）
if ! git merge --no-ff "$TAG" -m "upstream(uiapp): merge 上游 $TAG"; then
  echo "!! merge 冲突：按 .claude/skills/upstream-sync/references/conflict-playbook.md 解决后："
  echo "   git add -A && git commit"
  echo "   python3 $BRAND apply && git add -A && git commit -s -m 'chore(brand): 跟版 $TAG 重放 apply'"
  echo "   bash $PROMO --strict && pnpm run type-check"
  echo "   git switch main && git merge --squash $BR"
  exit 2
fi

python3 "$BRAND" apply
git add -A
git diff --cached --quiet || git commit -s -m "chore(brand): 跟版 $TAG 重放 apply 品牌映射"
bash "$PROMO" --strict || echo "!! 检出推广/演示残留：按 promo-scrub skill 清理后重跑本扫描"
pnpm run type-check

git switch main
git merge --squash "$BR" >/dev/null
echo "OK: squash 变更已置于 main 工作区。人工复查后: git commit -s -m 'upstream(uiapp): 跟版 $TAG' 并双推（tags 另需 --tags）。"
echo "   临时分支 $BR 保留备查（确认无误后可 git branch -D $BR）。"
