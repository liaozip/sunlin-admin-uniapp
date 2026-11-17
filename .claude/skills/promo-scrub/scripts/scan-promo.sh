#!/usr/bin/env bash
# 上游推广/演示残留扫描（MIT 合规署名与技术出处已排除）
# 用法: scan-promo.sh [--strict]     --strict: 任一命中即退出码 1
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"; cd "$ROOT"   # .claude/skills/promo-scrub/scripts → 仓库根（4 级上级）
STRICT=0; [ "${1:-}" = "--strict" ] && STRICT=1

TARGETS=(src env docs scripts vite-plugins manifest.config.ts pages.config.ts uno.config.ts vite.config.ts index.html package.json README.md)
# 行级白名单：MIT 合规署名与技术出处（治理文档与品牌规则源整文件豁免）
WHITELIST='docs/governance|docs/guide|brand-uiapp-core\.py|unibest 官方维护|by 菲鸽|add by 芋艿|TODO @芋艿|Created by 芋道源码|issues/|pull/|YuDaoLogin'

declare -A RULES=(
  ['芋道官网/推广']='iocoder\.cn|YunaiV'
  ['知识星球付费社群']='zsxq\.com'
  ['上游云函数地址']='laf\.run'
  ['unibest 官网/演示站']='unibest\.tech|hello-unibest|feige996|codercup|github\.io/hello'
  ['doc-alert 推广标签']='<doc-alert|<DocAlert|DocAlert:'
  ['演示账号硬编码']='admin123'
  ['上游演示 appid']='wx63c280fe3248a3e7'
  ['上游作者联系方式']='1020103647'
)

total=0
for name in "${!RULES[@]}"; do
  hits=$(grep -rnE "${RULES[$name]}" "${TARGETS[@]}" 2>/dev/null | grep -vE "$WHITELIST" || true)
  count=$(printf '%s\n' "$hits" | grep -c . || true)
  total=$((total + count))
  if [ "$count" -gt 0 ]; then
    echo "== $name: $count 处 =="
    printf '%s\n' "$hits" | head -20
  fi
done

echo "---- 命中合计: $total"
[ "$STRICT" -eq 1 ] && [ "$total" -gt 0 ] && exit 1
exit 0
