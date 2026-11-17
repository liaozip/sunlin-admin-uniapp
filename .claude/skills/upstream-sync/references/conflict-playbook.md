# 跟版冲突解法手册（upstream-sync 专用）

> 先判断冲突是"命名差"还是"内容差"：命名差一律走 revert/apply 重放，禁止手改对齐。

## 1. 命名差冲突（绝大多数）

症状：`yudao.*` vs `sunlin.*`、`components/yudao-ui` vs `components/sunlin-ui` 满屏冲突。
原因：merge 前 revert 未生效或规则漏覆盖。
处理：`git merge --abort` → 从头重跑 sync-upstream.sh；若复现，把漏的映射补进 `scripts/brand-uiapp-core.py`（APPLY/REVERT 成对）再跑。

## 2. package.json

原则：**scripts/dependencies 取上游，元数据取本仓**。

- 合并后核对：`name`/`repository`/`homepage`/`bugs`/`author`/`description` 必须为本仓值（上游会带回 unibest 元数据）；`unibest-version`/`unibest-update-time`/`generate-time` 直接删除
- `sunlin-version` 字段保留本仓值（`scripts/upload-weixin.js` 读它做小程序 versionName）；上游新增 scripts 按需采纳

## 3. env/.env

原则：**我方值为准**。上游会带回演示账号（admin/admin123）、演示 appid、laf.run/unibest.tech 示例——合并后重跑 promo-scrub 逐条清理。

## 4. pages.json / manifest.json（生成物）

- `src/pages.json` 由 vite-plugin-uni-pages 扫描 `src/pages-*` 生成：冲突时接受任一侧即可，随后 `pnpm build:h5` 让生成器重写校正；**不允许手工逐行合并**
- 若生成结果包含已删模块页面段（pages-mall 等）→ 说明 checkout 带回了已删目录，按 dead-code-cleanup 裁剪后重新生成

## 5. 已删模块被上游改动命中

症状：冲突文件路径在 `pages-mall/`、`api/crm/` 等已删区域。
处理：本仓已删 → `git rm -r <路径>` 保持删除状态。这是"上游改动 × 本地裁剪"的正常冲突，不是恢复裁剪决策的理由。

## 6. yd-* 标签 / Yd* 类型名

上游本身就叫 `yd-*`/`Yd*`，理论上不冲突。若出现 → 品牌脚本误替换了标签，检查规则表是否混入裸 `yudao`→`sunlin` 之类的宽 pattern（裸替换必误伤，见 brand-replace skill）。

## 7. 工具链版本

上游可能带回 `@dcloudio/*` 版本升级与 `packageManager` 变更：uniapp 锁 pnpm 10，若上游要求 pnpm 12（PC 仓版本）需人工评估，禁止盲目升级后直接提交。
