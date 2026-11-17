---
name: upstream-module-import
description: 从上游 tag 按需引入模块或子目录（pages/api/components）并完成品牌与残留治理；触发词：引入模块、加回上游页面、从上游拉取。不适用于跟版整仓合并（用 upstream-sync）与从零新建自有模块。
---

> 适用底座：sunlin-uiapp v1.0.0　最后校验：2026-11-17　责任人：liaozip
> 保留/已删模块清单与引入检查清单：`references/module-map.md`

## 判定树

1) 要引入什么 → 上游相对路径（`src/pages-*/...`、`src/api/...`）；先读 `references/module-map.md` 确认不推翻已删模块决策
2) 执行：

```bash
bash .claude/skills/upstream-module-import/scripts/import-module.sh <tag> <路径...>
# 例: import-module.sh v2026.11 src/pages-pay/refund src/api/pay/refund
```

3) 引入后三步必做（顺序固定）：
   - `python3 scripts/brand-uiapp-core.py apply`（新文件统一 sunlin 命名）
   - `bash .claude/skills/promo-scrub/scripts/scan-promo.sh --strict`（剔推广/演示）
   - `python3 .claude/skills/dead-code-cleanup/scripts/scan-dead-refs.py <新模块标识>`（查本仓缺失依赖）
4) 配套：菜单/权限 SQL 在后端仓；页面路由自动注册（pages-* 扫描），需挂 tabbar 才改 `src/tabbar/config.ts`
5) `pnpm run type-check` + `pnpm run build:h5` 通过后才提交

## 硬约束

- 只引入所需子目录，禁止整仓 checkout
- 上游原样文件不合入 main：必须过 brand apply + promo-scrub 才算引入完成
- 后端模块不存在时前端单独引入无意义（接口 404）：先对齐后端模块清单（AGENTS.md 保留 8 个）
- 组件库文件（`components/`）不走本 skill 引入：改动走 `docs/governance/patch-registry.md` 登记

## 事故分支（仅列会出事的）

1. 引入后 TS 报缺失依赖 → 上游组件引用了未引入目录：用 `scan-dead-refs.py` 追引用链，补齐或裁剪后再提交
2. 上游新文件带 doc-alert/演示数据 → 按 promo-scrub 报告逐条清理，禁止整文件原样放行
3. 字典枚举缺段（DICT_TYPE 报 undefined）→ 只从上游 `dict-enum.ts` 对应段补回，禁止整文件覆盖（会带回已删模块枚举）
4. checkout 把已删模块整目录带回 → `git checkout -- .` 恢复，改用更窄路径重试
