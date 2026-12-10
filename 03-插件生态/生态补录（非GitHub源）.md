---
id: note-ecosystem-supplement
type: 参考
tags: [生态, MCP, 插件, 调研]
links: ["03-插件生态/插件总览", "05-插件架构/数据链链路", "08-学习与预算/技能目录成本"]
---

# 生态补录（非 GitHub 源）

> 2026-12-10 夜补：GitHub 一级源**仍不可用**（`gh` token 失效；Watt 未开，`127.0.0.1:443` 拒连）。以下用 GitLab + npm + PyPI 补，**不冒充 GitHub 结果**。

## 检索记录表

| 平台 | 级别 | 查询词 | 结果数 | 有效候选 | 备注 |
| --- | --- | --- | --- | --- | --- |
| GitHub | 一级 | — | 0 | 0 | **不可用**：`curl api.github.com:443` 连接失败；`gh auth status` 报 token invalid |
| GitLab | 一级 | `model context protocol` | 5 | 1 | `fforster/gitlab-mcp` ★85，2026-12-10 活跃；API 未给 license 字段，需网页核 |
| GitLab | 一级 | `agent harness` | 5 | 0 | 全 ★0/★1 的个人项目，不达门槛 |
| GitLab | 一级 | `obsidian mcp` | 5 | 0 | 最大 ★1，多为 2026-07 后停更 |
| npm | 二级 | `model context protocol` | 5 | 2 | `@modelcontextprotocol/sdk` 1.32.2 MIT；2.5.0 拆出 client/server/core（Apache-2.0） |
| npm | 二级 | `agent harness` | 5 | 1 | `opencode-agent-harness` 0.9.16 MIT，2026-12-09 在更 |
| PyPI | 二级 | `mcp` / `fastmcp` | 2 | 2 | `mcp` 2.3.0 MIT；`fastmcp` 4.2.8（license 字段空，需核） |

## 三条可用结论

1. **MCP 协议栈正在换代**：npm 上 `@modelcontextprotocol/sdk` 仍是 1.x（MIT）；2.5.0 起拆成 `client` / `server` / `core` 三个包并改用 Apache-2.0，`inspector` 2.18.0 单独发版（2026-12-05）。→ 接 MCP 前先确认宿主吃的是哪一代，两代 API 不通用。
2. **agent harness 是热词但不成熟**：npm 侧只有 `opencode-agent-harness`（MIT，0.9.x）在活跃迭代；GitLab 侧同类全是 ★0 个人仓库。→ 借鉴思路可以，直接依赖风险高。
3. **GitLab 上 MCP 桥最有价值的是 `fforster/gitlab-mcp`**（★85）：把 GitLab API 包成 MCP server，思路与 DSH 插件把宿主能力包成工具同构；许可证待核，**未读源码前不引用细节**。

## 与 DSH 的关系

- DSH 插件走「宿主 SDK + 工具注册」，不是 MCP；两者是**平行方案**（MCP = 跨进程协议，DSH 插件 = 同进程内注册）。
- 共同点：都靠「声明式工具清单 + 权限门禁」控制模型能做什么，可对照 [[05-插件架构/数据链链路]] 看 DSH 的等价机制。
- 若将来要接外部 MCP server 进 DSH：先看 [[03-插件生态/插件总览]] 的宿主边界，再评「加桥」成本。

## 缺口（未完成，别当完成）

- GitHub 级调研（含 LICENSE/archived/pushed_at 四字段复核）**没做**：需 `gh auth refresh -h github.com` 或先开 Watt 后重跑。
- `fforster/gitlab-mcp` 与 `fastmcp` 的许可证未从 API 拿到，只能网页核；未核前按「不确定」处理。