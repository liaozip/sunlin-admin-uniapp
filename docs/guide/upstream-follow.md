# 上游跟版与品牌治理指南（uniapp 移动端）

> 适用底座：sunlin-uiapp v1.0.0　最后校验：2026-11-17　责任人：liaozip
> 操作类判定树在各 skill 的 SKILL.md，本文只写原理与设计决策。

## 1. 三端同期跟版模型

后端 `sunlin-admin`（上游 ruoyi-vue-pro）、PC 端 `sunlin-admin-ui`（上游 yudao-ui-admin-vue3）、本仓（上游 yudao-ui-admin-uniapp）三端上游**同期月度发版**（tag 同号，如 `v2026.10`）。接口契约与治理规范权威在后端仓，跟版必须三端同期合入，避免移动端先合入后调到 PC 端已删/未合的接口。

## 2. 基线锚定

基线 tag `baseline/uiapp-1.0.0` 指向上游 `v2026.10^{}`（**对 tag 解引用取 commit** `0b5230e`，tag 本身会随上游重打漂移）。初始化细节见 `docs/governance/init-checklist.md` 第 2 节。

## 3. revert/apply 桥接机制原理

merge 上游前必须把本仓命名还原成上游命名（revert），merge 后再重放（apply）。原因：git 三方合并按内容相似度定位，若本仓已改名而上游未改，同一处会因"双侧都改"产生假冲突；revert 后本仓内容与上游一致，冲突只发生在真实内容差异处。

- 执行器：`scripts/brand-uiapp-core.py`，APPLY/REVERT 两表严格镜像
- 保护串：含 `Created by 芋道源码` 的行不参与替换（内部占位回写）
- 务实豁免：组件标签前缀 `yd-*`/`Yd*` 不改名（模板标签数量巨大，改名彻底破坏上游 merge 兼容），上游本身就叫 `yd-*`，无需处理

## 4. 跟版脚本链（sync-upstream.sh）

`fetch → git switch -C sync/<tag> → revert → commit → merge --no-ff <tag> → apply → promo-scrub --strict → type-check → git switch main → merge --squash`

关键事实：tag 被 fetch 后是 `refs/tags/<tag>`，不存在 `upstream-gitee/<tag>` ref。冲突时的续跑命令由脚本冲突分支输出，按序执行即可。

## 5. 已删模块与跟版的交互

本仓裁剪过 12 个 pages 目录与 11 个 api 目录（清单见 upstream-module-import 的 `references/module-map.md`）。上游对已删路径的改动在 merge 时表现为"上游新增 × 本仓删除"冲突，处理原则一律 `git rm -r` 保持删除；恢复模块属治理决策，登记 `docs/governance/patch-registry.md`。

## 6. 推广/演示残留治理基线（2026-11-17 全量清理结论）

清理判定边界（跟版/引入后按此复核，扫描器 `promo-scrub/scripts/scan-promo.sh`）：

- **须清理**：iocoder.cn、t.zsxq.com（知识星球付费社群）、oss.laf.run（上游云函数）、unibest.tech 官网/博客/演示站/打赏/赞助/微信群文档、演示账号 admin123、上游演示微信 appid（wx63c280fe3248a3e7）、package.json 的 unibest-* 模板字段
- **须保留（白名单）**：`LICENSE` 菲鸽 MIT 版权、README MIT 出处致谢、`unibest 官方维护`/`by 菲鸽`/`add by 芋艿` 技术署名注释、issue/PR 技术出处链接、`YuDaoLogin:` 扫码协议前缀、`yd-*` 标签前缀、`docs/governance/`、`scripts/brand-uiapp-core.py` 规则表
- 区分要点：`unibest-tech`（github org，出处引用）保留；`unibest.tech`（官网域名）清理
- docs/ 目录只保留 `governance/`（unibest 教学文档组已整组删除，含打赏/赞助/演示站）

## 7. 常用核查命令

```bash
git log --oneline baseline/uiapp-1.0.0..HEAD      # 本仓相对基线的全部差异
ls src/pages-* -d                                # 现存 pages 目录（对照 module-map）
bash .claude/skills/promo-scrub/scripts/scan-promo.sh --strict
pnpm run type-check && pnpm run build:h5
```
