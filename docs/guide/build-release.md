# 构建与发布指南（uniapp 移动端）

> 适用底座：sunlin-uiapp v1.0.0　最后校验：2026-11-17　责任人：liaozip
> 本文档是 `.claude/skills/` 各 skill 的原理引用源；治理规范见 `docs/governance/`。

## 1. 三层配置生成关系（改配置的唯一入口）

| 文件 | 生成 | 机制 |
|---|---|---|
| `pages.config.ts` | `src/pages.json` | `@uni-helper/vite-plugin-uni-pages` 扫描 `src/pages-*` 目录 + `definePage` 宏；页面路由增删靠目录增删，**禁手改生成物** |
| `manifest.config.ts` | `src/manifest.json` | `@uni-helper/vite-plugin-uni-manifest`；appid/safearea/原生插件在此配 |
| `src/tabbar/config.ts` | 自定义 tabbar 渲染 | 独立于 pages.config.ts；tabbar 策略见该文件 `TABBAR_STRATEGY_MAP` |

easycom 组件映射在 `pages.config.ts` custom 段：`^wd-*` → wot-design-uni，`^yd-*` → `src/components/sunlin-ui`（组件文件名即标签名，模板直接用）。

## 2. 环境变量叠加规则

- 加载顺序：`env/.env`（基座）→ `env/.env.<mode>`（按 `--mode` 叠加覆盖）
- 常用命令矩阵：`dev:h5` / `dev:mp`（微信小程序）/ `dev:app`；`build:h5` / `build:mp` / `build:app`；各可后缀 `:test` / `:prod` 切 mode
- 关键键：`VITE_SERVER_BASEURL`（后端 sunlin-server，默认 `http://localhost:48080/admin-api`）、`VITE_APP_DEFAULT_LOGIN_*`（仅 DEV 预填登录表单）、`VITE_WX_APPID`（须自有值）、`VITE_APP_TENANT_ENABLE`/`VITE_APP_CAPTCHA_ENABLE`
- 三端联动键：`sunlin.im.*` 等同名配置键由后端下发，改键名必须三端同期（见 `docs/guide/upstream-follow.md`）

## 3. 验证基准与类型检查

- **H5 是本仓治理验证基准**：任何提交前 `pnpm run type-check`（vue-tsc 全量）必须 0 错误；涉及路由/页面/依赖改动加跑 `pnpm run build:h5`
- `vue-tsc` 无增量缓存假阴性问题（与 PC 仓不同），无需清缓存步骤
- 构建期 unocss 图标警告（`failed to load icon "carbon-chat"` 等）为上游遗留非阻塞项，登记在 `docs/governance/init-checklist.md` 第 4 节

## 4. 生成物清单（fresh clone 即存在，已提交入库，勿手改）

`src/types/auto-import.d.ts`、`local-components.d.ts`、`async-component.d.ts`、`async-import.d.ts`、`src/types/uni-pages.d.ts`、`src/pages.json`、`src/manifest.json`

## 5. 小程序/App 发布

- 微信小程序上传：`pnpm upload:mp-weixin`（`scripts/upload-weixin.js`，版本号读 `package.json` 的 `sunlin-version` 字段，私有钥按脚本参数传）
- App/其他小程序端需 HBuilderX 或对应原生工具链；本仓治理与 CI 不覆盖，构建结果由发布人自验

## 6. 版本与提交约束

- 版本口径：`sunlin-version` = `v2026.10.0`（三端同期同号，跟版随 tag 升）
- 提交：Conventional Commits + `git commit -s`；**commitlint 强制 header ≤100、body 每行 ≤100 字符**
- 推送：`git push origin main && git push origin-gitee main`
