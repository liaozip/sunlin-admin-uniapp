---
name: upstream-sync
description: 跟版合并上游 yudao-ui-admin-uniapp 月度 tag 并重放品牌映射；触发词：跟版、合并上游、同步上游 tag。不适用于按需引入单个模块（用 upstream-module-import）与日常功能提交。
---

> 适用底座：sunlin-uiapp v1.0.0（基线 `baseline/uiapp-1.0.0` = 上游 v2026.10 @ `0b5230e`）
> 最后校验：2026-11-17　责任人：liaozip
> 版本配对见 `docs/governance/version-map.md`；跟版原理见 `docs/guide/upstream-follow.md`；冲突解法见 `references/conflict-playbook.md`

## 判定树

1) 工作区干净（`git status --porcelain` 为空）且目标 tag 存在？否 → 先处理
2) 执行（勿手搓 merge，顺序已固化在脚本内）：

```bash
bash .claude/skills/upstream-sync/scripts/sync-upstream.sh <tag>    # 例: v2026.11
```

3) 脚本流程：fetch → 临时分支 `sync/<tag>` → revert 品牌映射 → merge 上游 → apply 品牌映射 → promo-scrub → type-check → squash 回 main 工作区
4) merge 冲突退出时：按 `references/conflict-playbook.md` 解决 → `git add -A && git commit` → 按脚本输出的续跑命令执行（先 apply 再提交，再跑扫描与 type-check）
5) squash 置于 main 工作区后人工复查 diff → 提交（type 用 `upstream(uiapp)`）→ 双推；tags 需显式 `git push origin --tags && git push origin-gitee --tags`

## 硬约束

- revert 与 apply 必须成对：跳过 revert 会放大假冲突，跳过 apply 会把上游命名带进 main
- 完成标准 = promo-scrub `--strict` 无命中 + `pnpm run type-check` 0 错误，两者都绿才允许提交
- 三端同期：后端 `sunlin-admin`、PC 前端 `sunlin-admin-ui` 必须合入同名上游 tag，禁止单端先行
- 上游 merge 必带推广/演示新内容，promo-scrub 不是可选项

## 事故分支（仅列会出事的）

1. apply 后仍 grep 到 `yudao.`/`iocoder` 残留 → 文件类型未覆盖（补规则进 `scripts/brand-uiapp-core.py` 的 files() exts，APPLY/REVERT 两表成对）后重跑 apply；禁止手改文件了事
2. 冲突满屏且两侧只差命名 → revert 未生效（漏跑/失败），`git merge --abort` 从头走脚本
3. type-check 报"找不到模块"且指向已删目录 → 上游带回了已删模块引用，用 dead-code-cleanup 的 `scan-dead-refs.py` 定位删净
4. squash 回 main 后 diff 异常膨胀 → 临时分支里混入了人工改动，检查 `sync/<tag>` 分支的两个 chore(brand) 提交是否干净
