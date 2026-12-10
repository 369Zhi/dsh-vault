---
id: note-github-ecosystem
type: 参考
title: GitHub 生态地图（一级源）
tags: [dsh, 插件生态, 调研, GitHub]
sources: [https://github.com, https://gitlab.com]
confidence: 0.9
---

# GitHub 生态地图（一级源）

> 数据日期 **2026-12-11 02:29**（Asia/Shanghai）。四字段均用 `gh api repos/<owner>/<repo>` 现查：★ / LICENSE / pushed_at / archived。GitLab 用公开 API 现查（star / last_activity_at）。

## 一、GitHub 一级源候选（已核四字段）

| 项目 | ★ | 许可证 | 最近 push | 定位 | 判断 |
| --- | --- | --- | --- | --- | --- |
| `deepseek-ai/deepseek-harness` | 293057 | MIT | 2026-12-05 | 本体（Everything is a Plugin） | 官方源头，插件的靶子 |
| `awesome-dsh-plugin/awesome-dsh-plugin` | 26491 | CC0-1.0 | 2026-12-10 | 插件精选列表 | 生态索引，**首选翻这里** |
| `dataelement/dsh-desktop` | 20317 | MIT | 2026-12-10 | 桌面版 | 外壳，与插件边界不同 |
| `dsh-tauri/deepseek-harness-desktop` | 3846 | MIT | 2026-12-10 | Tauri 桌面版 | 同上，零环境预设插件 |
| `0xsline/awesome-deepseek-harness` | 1434 | CC0-1.0 | 2026-11-06 | 生态合集 | 久未更新，补参 |
| `AdamPlatin123/dsh-plugin-radar` | 1510 | MIT | 2026-12-10 | 插件雷达（21k+ 候选、k8s 实测） | **可当自动发现源** |
| `V1ki/dsh-plugin-subscriptions` | 669 | MIT | 2026-12-10 | 订阅当 LLM provider | 与「免费额度优先」冲突，只读 |
| `dshplugin/dsh-plugin-hub` | 596 | MIT | 2026-12-02 | 插件市场 | 市场型，看收录口径 |
| `bruc3van/awesome-dsh-plugin-pro` | 540 | MIT | 2026-12-10 | 审核目录（topic 过滤） | 过滤口径值得抄思路 |
| `Dominic789654/awesome-deepseek-harness` | 461 | Other（非标准） | 2026-12-10 | 合集（含 patch/loop） | 许可证不明 → 只读不抄 |
| `imsai-sh/awesome-deepseek-harness-plugins` | 427 | MIT | 2026-12-09 | 插件市场 + 搜索 API | 11k+ 条目，API 可试 |
| `Water-Run/deepseek-harness-uncensored` | 647 | **GPL-3.0** | 2026-12-10 | 「破甲/无审查」 | **排除**：GPL + 性质（同 dsh-purge） |

## 二、GitLab 一级源记录

| 查询词 | 结果 | 有效候选 | 备注 |
| --- | --- | --- | --- |
| `deepseek harness` | 有结果 | `dsh-so/dsh-code-security`（★1，2026-09-20） | 安全审计预设，13 skills/5 工具 |
| `dsh plugin` | 有结果 | `dsh-so/dsh-plugin-finder`（★1，2026-09-20） | 自然语言插件检索 |

结论：GitLab 生态**几乎空心**（★≤1、九月后无活动），一级源的有效供给基本在 GitHub；GitLab 已查，不是漏项。

## 三、依赖与许可证说明

- MIT / Apache-2.0 / CC0：可读可借鉴思路，复制源码仍按 §一 红线（默认独立重写）。
- `Other`（Dominic789654）与 **GPL-3.0**（uncensored）：**只读不抄**。
- CC0 的 awesome 列表是**目录不是代码**，引用时标来源即可。

## 四、潜在风险

1. **索引漂移**：awesome/radar 每天变，本文数字会过期 → 引用前重跑 `gh api`。
2. **市场型仓库不等于可信**：`dsh-plugin-hub`/`radar` 只是收录，收录≠审计。
3. **订阅类插件**（V1ki）会把 ChatGPT/Claude/Grok 订阅变成 provider，与「免费优先、主会话不动」的路由纪律冲突。
4. **破甲类**（uncensored / dsh-purge）在生态里确实存在且★不低 → 选插件必须先过 A/B/C 分级（memory `d8037613`）。

## 五、我的选择（不自动安装任何东西）

- **读**：`awesome-dsh-plugin`、`dsh-plugin-radar`、`bruc3van/...-pro` 三家的收录/过滤口径。
- **试（只读 API）**：`imsai-sh/...plugins` 的搜索 API，可用于本地插件发现。
- **排除**：uncensored（GPL+破甲）、Dominic（许可证不明）、dsh-purge（已两次拒绝）。
- 安装动作一律走「部署意见卡 + 用户点头」（§十四）。

## 六、检索记录表

| 平台 | 级别 | 查询词 | 结果数 | 有效候选 | 备注 |
| --- | --- | --- | --- | --- | --- |
| GitHub | 一级 | `deepseek harness` | 8 | 6 | 四字段已核，读 description/topics |
| GitHub | 一级 | `dsh plugin` | 8 | 7 | 同上；含 radar/订阅/市场 |
| GitHub | 辅助 | `gh api repos/...` | 12 | 12 | star/license/pushed_at/archived |
| GitLab | 一级 | `deepseek harness` | 8 | 1 | 生态空心，★1 |
| GitLab | 一级 | `dsh plugin` | 8 | 1 | 同上 |
| Gitee | 二级 | — | — | — | 未展开：一级源已够深（§15.2） |
| PyPI / npm | 二级 | — | — | — | 未展开：同上 |

## 相关

- [[03-插件生态/生态补录（非GitHub源）]]
- [[03-插件生态/插件总览]]
