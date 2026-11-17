# SunLin-Admin-uniapp · 燊霖数智移动端（SunLin-DIT）

> 适用底座：sunlin-uiapp v1.0.0（基线 tag `baseline/uiapp-1.0.0` = 上游 yudao-ui-admin-uniapp `v2026.10` @ `0b5230e`，月度跟版）
> 最后校验：2026-11-17　责任人：liaozip
> 治理权威在后端仓 `sunlin-admin/docs/governance/`；本仓治理文档在 `docs/governance/`（init-checklist / version-map / commit-convention / patch-registry）

## 技术栈（实测基线，勿凭上游文档想象）

- uni-app 3.0.0-4070620250821001（Vue 3.4 / Vite 5 / TypeScript 5.8），构建脚本 `uni` / `uni build` 多端矩阵
- UI：wot-design-uni（easycom `wd-*`）+ 自研组件库 `sunlin-ui`（标签前缀 `yd-*`，easycom 映射在 `pages.config.ts` custom 段）
- 状态 Pinia 2.0.36 + persistedstate；请求为自研 `src/http` 模块（refresh-token 重入与 401 防死循环已内置）
- 脚手架底座：unibest（hooks/router/tabbar/http/store）；`unibest 官方维护`注释标记的文件属上游代码，改动须克制（保 merge 兼容）
- pnpm 10.10.0（`packageManager` 锁定；与 PC 前端仓 pnpm 12 并存，各仓独立）+ Node 22+
- 验证基准 = H5：`pnpm build:h5`；小程序/App 构建需 HBuilderX 或原生工具链，非 H5 平台改动至少过 type-check

## 目录约定

- 业务成对：`src/pages-<模块>/`（页面）+ `src/api/<模块>/`（接口）；保留模块对齐后端 8 个（system/infra/bpm/report/pay/ai/mp/im）
- 路由：`@uni-helper/vite-plugin-uni-pages` 自动扫描 `src/pages-*` 生成 `src/pages.json` —— 增删页面目录即自动注册/注销路由，**禁止手改生成的 pages.json**
- 配置唯一入口：`pages.config.ts` / `manifest.config.ts`（生成 pages.json/manifest.json），改配置改 `.ts` 不改生成物
- tabbar 独立配置：`src/tabbar/config.ts`
- 环境变量：`env/`（`.env` 基座 + `.env.development/.env.test/.env.production` 按 mode 叠加）
- `scripts/brand-uiapp-core.py`：品牌桥接唯一入口（apply/revert 双向）；`docs/guide/` 开发指南；`.claude/skills/` 代理技能
- `src/uni_modules/`：DCloud 生态插件，勿混入业务代码

## 标识符映射（唯一一套，与后端/PC 仓一致，详见 docs/guide/upstream-follow.md）

| 上游 | 本仓 |
| --- | --- |
| `yudao-ui-admin-uniapp`（工程/仓库名） | `sunlin-admin-uniapp` |
| `yudao.*`（配置键，如 im 段） | `sunlin.*` |
| `yudao.module.im.*` | `sunlin.module.im.*` |
| `components/yudao-ui` | `components/sunlin-ui` |
| 芋道管理系统 / 芋道 | 燊霖数智 · SunLin-DIT |
| 默认账号 | SunLin / SunLin@888（租户「燊霖数智」，只存 `env/.env`） |

**保护项（清理/替换不得触碰）**：`LICENSE`（菲鸽 MIT 版权）、README/docs/LICENSE 的 MIT 出处致谢、`unibest 官方维护`/`by 菲鸽`/`add by 芋艿` 技术署名注释、issue/PR 技术出处链接、`YuDaoLogin:` 扫码协议前缀（与后端扫码登录约定）、`yd-*`/`Yd*` 标签前缀（merge 兼容豁免）、`docs/governance/`、`scripts/brand-uiapp-core.py` 规则表本身。

## 禁止事项（事故级）

1. 禁止向 `upstream-gitee` / `upstream-github` 推送；它们只读，仅作跟版源。
2. 禁止对已推送提交 `git commit --amend`（历史分叉）；修正一律新提交。
3. 禁止绕过 `scripts/brand-uiapp-core.py` 手改全局命名；散改无法随跟版重放，会永久漂移。
4. 跟版/引入上游模块后，必须 promo-scrub 无命中 + `pnpm run type-check` 0 错误才可提交。
5. `sunlin.im.*` 等配置键三端硬联动，跟版必须三端（后端/PC/移动）同期合入同名上游 tag。
6. 演示账号、上游演示 appid 一律不入库：账号只存 `env/.env`，appid 留空待自有值。
7. 上游 tag 被 fetch 后是 `refs/tags/<tag>`，不存在 `upstream-gitee/<tag>` ref（merge 会报 not something we can merge）。

## 提交与推送

- Conventional Commits + sign-off：`git commit -s`；**本仓 commitlint 强制**：header ≤100 字符、body 每行 ≤100 字符（与后端/PC 仓不同）。
- 推送双仓：`git push origin main && git push origin-gitee main`（tags 需显式 `--tags`）。

## 命令速查

```bash
pnpm install --registry=https://registry.npmmirror.com   # 安装依赖
pnpm dev:h5         # H5 开发
pnpm build:h5       # H5 生产构建（治理验证基准）
pnpm type-check     # vue-tsc 全量类型检查（提交门槛）
pnpm lint           # eslint（带缓存）
```

## 代理技能索引（.claude/skills/，每个 SKILL.md 自含触发词与不适用边界）

- upstream-sync：跟版合并上游月度 tag（revert→merge→apply 一键链）
- upstream-module-import：按需引入上游模块/子目录
- brand-replace：品牌映射重放与规则维护
- promo-scrub：演示数据与推广信息残留扫描清理
- dead-code-cleanup：死引用与模块裁剪扫描
