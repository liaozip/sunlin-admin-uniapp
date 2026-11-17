---
name: brand-replace
description: 品牌映射的全局替换重放与桥接脚本规则维护；触发词：品牌替换、前缀改名、yudao 残留清理。不适用于单文件文案微调（直接编辑）与界面中文文案修改。
---

> 适用底座：sunlin-uiapp v1.0.0　最后校验：2026-11-17　责任人：liaozip
> 映射总表与保护项：根 `AGENTS.md`「标识符映射」；唯一执行入口：`scripts/brand-uiapp-core.py`
> 映射设计与取舍记录（yd-* 豁免等）：`docs/governance/init-checklist.md` 第 3 节

## 判定树

1) 跟版/引入后的映射重放（对已是 sunlin 命名的文件幂等无副作用）：

```bash
python3 scripts/brand-uiapp-core.py apply
```

2) merge 前反向还原（仅 upstream-sync 场景内使用，勿单独使用后长期留存）：

```bash
python3 scripts/brand-uiapp-core.py revert
```

3) 新增/修改替换规则 → 编辑 `scripts/brand-uiapp-core.py`：APPLY 与 REVERT 两表必须成对镜像；改完做双向闭环验证——`apply` 后 grep 旧标识=0，`revert`→`apply` 后 `git diff` 为空
4) 保护串机制：含 `Created by 芋道源码` 的文件自动豁免（内部 `@@@AUTHOR_KEEP@@@` 占位回写）；扩保护项改脚本的 AUTHOR_MARK/PROTECT 逻辑，禁止往规则表里塞绕行规则

## 硬约束

- 禁止绕过脚本手改全局命名（散改无法随跟版重放，会永久漂移）
- 规则表只做标识符与配置键替换，不做语义文案翻译
- 规则 pattern 要带上下文（如 `yudao.im.` 而非裸 `yudao`）：`sunlin.im.*` 是配置键、`yd-*` 标签与 MIT/出处引用是保护项，裸替换必误伤
- 脚本覆盖面（files() 实测）：.vue/.ts/.tsx/.js/.json/.html/.md/.scss/.css + 无后缀文件 + `.env*`/`env.*` + `manifest.config.ts`/`pages.config.ts`；新类型改动须同步补 exts
- 治理文档豁免（SKIP_PREFIXES：`docs/governance/`、`docs/guide/`、`.claude/`，外加根 `README.md`）：其内 yudao 字样是合法上游对照与 MIT 出处（含真实 clone URL），apply/revert 不得触碰；扩豁免改脚本的 SKIP 常量，禁止往规则表里塞绕行规则

## 事故分支（仅列会出事的）

1. 替换误伤 URL/字面量 → 用带上下文的长 pattern 补规则或加排除，重跑 apply 修复误伤提交
2. apply 后仍见旧标识 → 先查文件类型是否在覆盖清单（尤其无后缀与 `.env*` 类），再补规则重跑；禁止手改文件
3. revert 用在长期分支/忘记 apply → 全仓变上游命名：立即 `apply` 恢复并 `git status` 核对，期间不提交
4. 规则表只改了单向（APPLY 加了 REVERT 没加）→ 跟版时 revert 不掉、假冲突爆炸：提交前必跑双向闭环验证
