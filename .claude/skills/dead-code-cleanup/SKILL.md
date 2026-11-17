---
name: dead-code-cleanup
description: 死引用与已删模块残留扫描裁剪；触发词：死引用、模块裁剪、废弃代码清理。不适用于推广/演示残留清理（用 promo-scrub）与运行时逻辑缺陷修复。
---

> 适用底座：sunlin-uiapp v1.0.0　最后校验：2026-11-17　责任人：liaozip
> 已删模块决策清单：`.claude/skills/upstream-module-import/references/module-map.md`；路由生成机制见 `docs/guide/build-release.md`

## 判定树

1) 确认符号/目录是否仍被引用（词边界匹配，报告引用文件清单）：

```bash
python3 .claude/skills/dead-code-cleanup/scripts/scan-dead-refs.py <符号|目录名...> [--strict]
# 例: scan-dead-refs.py DiyEditor member_point pages-mall --strict
```

2) 输出读法：`[def?]`=定义处（文件/父目录名含该符号），`ref`=引用处；`--strict` 存在引用即退出码 1
3) 裁剪顺序：先删 `src/api/<模块>/` 再删 `src/pages-<模块>/` 与组件；**删 pages-* 目录即自动注销路由**（无需改 pages.config.ts），但 enum/字典段要按段删
4) 删除后必跑 `pnpm run type-check` + `pnpm run build:h5`（H5 构建会暴露断链路由与缺段枚举）

## 硬约束

- 枚举/字典只删对应段，禁止整文件覆盖式删除（会连带删除仍被引用的段）
- 裁剪决策对齐后端模块清单（保留 8 模块）：前端单独保留无意义，恢复模块属治理决策（登记 patch-registry）
- 组件走 easycom 自动注册（`wd-*`/`yd-*`），删组件前必须用脚本确认模板引用，禁凭 grep 单文件判断

## 事故分支（仅列会出事的）

1. 删了仍被引用的模块 → type-check/build:h5 报缺失：恢复文件（`git restore`）或补齐引用方，禁硬注释引用行
2. 上游跟版把已删目录带回 → 对照 module-map 清单 `git rm -r` 保持删除，再重跑本脚本确认无引用
3. 整文件覆盖 dict-enum/biz-enum 类文件 → 其他页面运行时报 undefined 枚举：恢复整文件，改用"只删段"重做
4. easycom 组件删引用漏判 → 模板里动态字符串引用不在脚本扫描范围（词边界匹配按标识符），删前人工 grep `yd-<name>` 标签
