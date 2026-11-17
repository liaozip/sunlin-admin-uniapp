# 移动端仓库初始化操作清单

> 适用版本：sunlin-uiapp v1.0.0（baseline/uiapp-1.0.0）
> 对照上游：yudao-ui-admin-uniapp `v2026.10`（commit `0b5230e`）
> 本地差异：品牌替换（73 文件 108 处）+ 模块裁剪（12 个已删模块 pages 目录 + 11 个 api 目录 + bpm 映射表清理）
> 最后校验日期：2026-11-17
> 责任人：liaozip

## 1. 三端关系（必读）

| 仓库 | 角色 | 基线 |
|---|---|---|
| `liaozip/sunlin-admin`（后端） | 治理规范**权威**，API 来源 | 上游 ruoyi-vue-pro `v2026.10(jdk25)` |
| `liaozip/sunlin-admin-ui`（PC 前端） | 管理后台 PC 端 | 上游 yudao-ui-admin-vue3 `v2026.10` |
| `liaozip/sunlin-admin-uniapp`（本仓，移动端） | 管理后台 uniapp 手机端（移动审批/移动办公） | 上游 yudao-ui-admin-uniapp `v2026.10` |

三端上游**同期月度发版**（`v2026.10` 三仓同号），跟版必须**三端同期合入**，避免接口契约漂移。通用规范见后端仓 `docs/governance/`。

## 2. 基线锚定与 remote 结构

```bash
git clone https://gitee.com/yudaocode/yudao-ui-admin-uniapp.git SunLin-Admin-uniapp
cd SunLin-Admin-uniapp
git checkout -b main 'v2026.10^{}'    # 注意解引用（对 tag 打 tag）
git tag -f baseline/uiapp-1.0.0 'v2026.10^{}'
git remote rename origin upstream-gitee
git remote add upstream-github https://github.com/yudaocode/yudao-ui-admin-uniapp.git
git remote add origin git@github.com:liaozip/sunlin-admin-uniapp.git
git remote add origin-gitee git@gitee.com:liaozip/sunlin-admin-uniapp.git
```

## 3. 品牌替换与模块裁剪（已执行批次 `d3432aff`）

- 执行器：`scripts/brand-uiapp-core.py`（apply/revert 双向，作者注释保护串机制）
- **组件库目录改名**：`src/components/yudao-ui` → `src/components/sunlin-ui`（59 处 import + easycom 映射同步）
- **取舍**：组件标签前缀 `yd-*` 与类型名 `Yd*` **保留不改**（模板标签数量巨大，改名彻底破坏上游 merge 兼容）——登记为标识符规则的务实豁免
- **模块裁剪**（对齐后端模块清单）：删除 12 个已删模块 `pages-{mall,crm,erp,wms,hrm,mes,fms,pms,iot,member,oa,statistics}` 目录、11 个 `api/` 目录、`pages-bpm/utils/index.ts` 中 CRM/OA 公文跳转映射条目

## 4. 构建环境（本机实测）

| 项 | 值 | 坑 |
|---|---|---|
| Node 22 / pnpm | 10.10.0（packageManager 锁定） | 与 PC 前端的 pnpm 12 并存（各仓独立，`packageManager` 字段约束） |
| 依赖安装 | `pnpm install --registry=https://registry.npmmirror.com` | 14.8s |
| H5 构建 | `pnpm build:h5`（uni build，验证通过） | **本仓有 commitlint**：header ≤100 字符、body 每行 ≤100 字符（与后端/PC 前端不同，注意） |
| 多端构建 | H5 验证通过；小程序/App 构建需 HBuilderX 或对应原生工具链 | 本仓治理以 H5 为验证基准 |
| unocss 警告 | `failed to load icon "carbon-chat"` 等 | 上游遗留（图标集未装），非阻塞，登记观察 |

## 5. 页面路由机制

- 页面路由由 `@uni-helper/vite-plugin-uni-pages` **自动扫描** `src/pages-*` 目录生成——删除 `pages-*` 目录即自动注销路由，无需改 `pages.config.ts`；
- easycom 组件映射在 `pages.config.ts` 的 `custom` 段（`^yd-*` → 组件库目录）；
- tabbar 配置独立于 `pages.config.ts`，在 `src/tabbar/config.ts`。
