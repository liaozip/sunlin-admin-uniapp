# 提交信息规范与签名规则（移动端仓）

> 适用版本：自 sunlin-uiapp v1.0.0 起
> 权威来源：与后端仓 `sunlin-admin/docs/governance/commit-convention.md` 同一规范（Conventional Commits + sign-off + 双推）
> 最后校验日期：2026-11-17
> 责任人：liaozip

## 移动端特化规则

1. **本仓有 commitlint 强制校验**（husky 钩子，与后端/PC 前端不同）：
   - header ≤ **100 字符**；
   - body **每行 ≤ 100 字符**——多段详情请拆成多个 `-m` 段落，每段内再控制行长；
   - 例：`git commit -s -m 'refactor(brand): 主题' -m '要点一' -m '要点二'`。
2. **双推**：在前端目录显式执行（后端 `scripts/git-push-all.sh` 不可跨仓复用）：

```bash
cd /home/liaozip/development/SunLin-Admin-uniapp
git push origin main && git push origin-gitee main
```

3. 环境文件提交纪律：`env/` 目录下的模式 env（.env/.env.test 等）提交；本地个人覆盖不提交。
