# 保留/已删模块清单（upstream-module-import 专用）

> 裁剪决策对齐后端 sunlin-admin 模块清单；页面路由由 vite-plugin-uni-pages 自动扫描 `src/pages-*` 生成，删除目录即自动注销路由。

## 现存 pages 目录（引入新页面的落点参照）

`src/pages/`（主包：工作台/审批/通讯录/消息/我的）+ `src/pages-{ai,bpm,core,im,infra,mp,pay,system}/`
（api 目录现场核对：`ls src/api/`；`pages-core` 是登录/我的等框架页，非上游业务模块）

## 已删模块（12 pages + 11 api，裁剪批次 `d3432aff`）

- pages：`pages-{mall,crm,erp,wms,hrm,mes,fms,pms,iot,member,oa,statistics}`
- api：`api/{crm,erp,fms,hrm,iot,mall,member,mes,oa,pms,wms}`（statistics 无独立 api 目录）
- 另：`pages-bpm/utils/index.ts` 已删 CRM/OA 公文跳转映射条目

跟版引入时若上游改动命中这些路径 → 保持删除（`git rm -r`），禁止恢复目录；确认要恢复某模块属治理决策，走 `docs/governance/patch-registry.md`。

## 引入检查清单（顺序固定）

1. 读本清单确认不推翻已删模块决策
2. `import-module.sh <tag> <上游路径...>`（窄路径，禁整仓 checkout）
3. `python3 scripts/brand-uiapp-core.py apply`
4. `bash .claude/skills/promo-scrub/scripts/scan-promo.sh --strict`
5. `python3 .claude/skills/dead-code-cleanup/scripts/scan-dead-refs.py <模块标识>`（查本仓缺失依赖）
6. `pnpm run type-check` + `pnpm run build:h5`（H5 构建验证路由与页面生成）
7. 需挂 tabbar 才改 `src/tabbar/config.ts`（不自动生成）

## 路径映射注意

- 上游组件库目录 `src/components/yudao-ui/` 已改名 `sunlin-ui`：组件库文件不走本 skill 引入（改动登记 patch-registry）；业务模块引入后由 brand apply 自动改写其 import
- `pages-*` 与 `api/` 的目录名两端一致，无需路径映射
