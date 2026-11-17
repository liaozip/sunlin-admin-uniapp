<h1 align="center">sunlin-admin-uniapp · 燊霖数智移动端</h1>

<p align="center">
 <img src="https://img.shields.io/badge/uni--app-3.0.0--alpha-blue.svg" alt="uni-app">
 <img src="https://img.shields.io/badge/Vue-3.4-green.svg" alt="Vue 3.4">
 <img src="https://img.shields.io/badge/pnpm-10.10-orange.svg" alt="pnpm 10.10">
 <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="MIT">
</p>

**燊霖数智 · SunLin-DIT** 管理后台的 **uniapp 移动端**（移动审批 / 移动办公，H5 与小程序/App 多端），基于开源项目 [yudao-ui-admin-uniapp](https://github.com/yudaocode/yudao-ui-admin-uniapp)（`v2026.10`，MIT 协议）二次开发与长期治理。

> **三端体系**：本仓与后端 [sunlin-admin](https://github.com/liaozip/sunlin-admin)、PC 前端 [sunlin-admin-ui](https://github.com/liaozip/sunlin-admin-ui) **三仓同期月度发版、同期跟版**。API 契约与治理规范权威在后端仓 `docs/governance/`，本仓只记载移动端特化项。

## 技术栈（实测基线）

| 层 | 组件 | 版本 |
|---|---|---|
| 框架 | uni-app（Vue 3） | 3.0.0-4070620250821001 |
| UI | wot-design-uni（easycom `wd-*`）+ 自研组件库 `sunlin-ui`（`yd-*`） | — |
| 状态/请求 | Pinia 2.0.36 / 自研 http 模块 | — |
| 构建 | Vite + @uni-helper 生态，pnpm 10.10.0（packageManager 锁定） | — |

## 与后端的契约联动（必读）

1. **API 地址**：`env/` 目录按模式配置，指向后端 `sunlin-server`（48080）。
2. **配置键硬联动**：`sunlin.im.*` 等三端同名配置键由品牌桥接脚本（`scripts/brand-uiapp-core.py`）同步维护，跟版三端**必须同期合入同名上游 tag**。
3. **默认账号**：`SunLin / SunLin@888`，租户「燊霖数智」。

## 快速开始

前置：Node 22+、pnpm 10+（`packageManager` 锁定）、后端 sunlin-server 已运行。

```bash
pnpm install --registry=https://registry.npmmirror.com   # 安装依赖
pnpm dev:h5       # H5 开发服务
pnpm build:h5     # H5 生产构建（本仓治理的验证基准）
# 小程序/App 构建需 HBuilderX 或对应原生工具链（见 docs/governance/init-checklist.md）
```

## 治理规范

1. 提交遵循 Conventional Commits + sign-off；**本仓有 commitlint 强制**（header ≤100、body 每行 ≤100 字符，见 `docs/governance/commit-convention.md`）。
2. 推送双仓同步：`origin`（GitHub 主仓）+ `origin-gitee`（镜像）。
3. 品牌桥接：`scripts/brand-uiapp-core.py`（apply/revert 双向幂等）。**组件标签前缀 `yd-*` 为务实豁免项**（保留以维持上游 merge 兼容，见 init-checklist 第 3 节）。
4. 对上游缺陷的修复登记 `docs/governance/patch-registry.md`（与后端/PC 前端补丁表联动）。

## 上游项目与许可

- 本项目基于 [yudao-ui-admin-uniapp](https://github.com/yudaocode/yudao-ui-admin-uniapp)（芋道源码，MIT License）构建，页面体系与组件沿用其成果，在此致谢。
- 本仓库沿用 [MIT License](LICENSE)，协议文件保持上游原样。
