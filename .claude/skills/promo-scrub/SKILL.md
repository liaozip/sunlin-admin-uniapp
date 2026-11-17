---
name: promo-scrub
description: 扫描并清理上游演示数据与推广信息残留；触发词：推广清理、演示数据、上游残留。不适用于 MIT 合规署名与技术出处链接（在白名单内）、也不适用于死引用裁剪（用 dead-code-cleanup）。
---

> 适用底座：sunlin-uiapp v1.0.0　最后校验：2026-11-17　责任人：liaozip
> 保留边界见根 `AGENTS.md`「保护项」；2026-11-17 全量清理结论见 `docs/guide/upstream-follow.md` 第 6 节；本 skill 不决定删什么业务代码，只管推广/演示物

## 判定树

1) 扫描（收尾闸门，跟版/引入模块后必跑）：

```bash
bash .claude/skills/promo-scrub/scripts/scan-promo.sh --strict
```

2) 对每条命中按类别处理：
   - 芋道官网（iocoder.cn）/知识星球（zsxq）/上游云函数（laf.run）→ 注释改中性 example.com 或删句；功能 URL 改配置驱动
   - unibest 官网/演示站/打赏/赞助/微信群/优秀案例类文档 → 整文件删除（docs/ 只留 governance/）
   - 演示账号（admin123）、上游演示 appid（wx63c280fe…）→ 改本仓值（env/.env：SunLin/SunLin@888）或清空待自有值
   - package.json 上游元数据（author/homepage/repository/unibest-* 字段）→ 改本仓信息并删模板占位字段
3) 清理后重跑扫描至 0 命中 → `pnpm run type-check` → 提交

## 硬约束

- 白名单不可清理：`LICENSE`（菲鸽 MIT）、README/docs/LICENSE 的 MIT 出处致谢、`unibest 官方维护`/`by 菲鸽`/`add by 芋艿` 技术署名注释、issue/PR 技术出处链接、`YuDaoLogin:` 扫码协议、`yd-*` 前缀、`docs/governance/`、`scripts/brand-uiapp-core.py` 规则表
- 功能性保留不算残留：社交登录渠道枚举（微信公众号等业务字典）、扫码登录组件
- 新增推广模式必须沉淀为本脚本 RULES 新条目（白名单同步），禁止只手工清一次了事

## 事故分支（仅列会出事的）

1. 误清署名/版权头 → `git restore <file>` 立即回滚，该行在白名单
2. 业务枚举/字典段（如"微信公众号"文案）当推广误删 → 枚举归 dead-code-cleanup 管，先跑引用扫描再删
3. `unibest-tech`（github org，出处引用）与 `unibest.tech`（官网域名，推广）混淆 → 前者保留，后者清理；扫描器按域名匹配不会混
4. 删除 docs/ 上游文档后 skill/指南引用断链 → 同步更新引用该文档的 SKILL.md 与 docs/guide/ 路径
