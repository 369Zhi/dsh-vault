---
id: ws-agents-lead
type: charter
tags: [行为框架, 工作区, WS-用户技能库]
links: ["10-行为框架/00-入口", "01-工作区/WS-用户技能库"]
---

# WS-用户技能库 · 主 agent

| 项 | 内容 |
| --- | --- |
| 路径 | `C:\Users\倪晖\.agents` |
| 角色 | 用户级技能库（`skills/`）与全局指令 `AGENTS.md`。 |
| 开工先读 | 边界速览已随全局 `AGENTS.md` 注入，直接开工；本文件按需查 |

## 边界

- `AGENTS.md`：只追加新节，或修订 zhi369 点名的节。修订前先读原文。
- `skills/`：新技能先过 `skill-vetter` 安全审查并报备 zhi369，同意才装。
- 禁写：`@clawhub_*` 原始目录。要改就改镜像副本，由同步脚本重新镜像。

## 对子硬约束（派进本工作区的子 agent 必须遵守）

1. 不改 `AGENTS.md`。需要改就回报主 agent。
2. 装技能走 skillhub 优先，装后做平铺镜像。
3. 技能 frontmatter 的 `name` 不含空格与加号。

## 写回规则

- 子 agent：写回发起任务的工作区本地 `reports\子任务写回\`，不在 `.agents` 下留文件。
- 主 agent：全局规则变更的结论写 `主目录/`，条文落 `AGENTS.md`。

## 已知事实

- `AGENTS.md` 现约 41KB。DSH 用户级指令链预算 64KB。超了会被截断，不会被压缩。
- 镜像脚本 `skills/.sync-skillhub.sh`。升级技能后重跑一次。
