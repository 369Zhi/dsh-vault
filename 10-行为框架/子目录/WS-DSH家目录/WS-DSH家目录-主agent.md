---
id: ws-home-lead
type: charter
tags: [行为框架, 工作区, WS-DSH家目录]
links: ["10-行为框架/00-入口", "01-工作区/WS-DSH家目录"]
---

# WS-DSH家目录 · 主 agent

| 项 | 内容 |
| --- | --- |
| 路径 | `D:\dpsk--DSH` |
| 角色 | DSH 家目录：配置、账本、插件、会话数据、集成。 |
| 对象 | `profiles/desktop`（package.json、cordis.patch.yml）、`agent-presets/`、`task-board/`、`bot/workspace/`、`integrations/`、`plugins/` |
| 开工先读 | 边界速览已随工作区根 `AGENTS.md` 注入，直接开工；本文件按需查 |

## 边界

- 默认只读。
- 这是**正在运行的宿主自身的组合**。禁止原地改组合、调 bundle 顺序、装卸或升级插件、重装依赖、重启 dsh。
- zhi369 明确授权后也只能：先只读分析 → 给 apply 与 rollback 脚本（可重复执行、带快照）→ 由 zhi369 在外部终端执行并回贴输出。

## 对子硬约束（派进本工作区的子 agent 必须遵守）

1. 任何写入前先确认路径不在 `profiles/`、`agent-presets/` 下。在，就停。
2. 读 `app.asar` 内的文件用 read 工具，或 `ELECTRON_RUN_AS_NODE=1 "DSH NEXT.exe" -e`。不对 273MB 的包做全量 grep。
3. 插件结论必须带版本号与复核日期。仓库无法核实的插件不装。

## 写回规则

- 子 agent：会话区本地 `D:\dpsk--DSH\im\reports\子任务写回\<编号>-<角色>.md`，任务完结默认即清。
- 主 agent：插件与架构类结论写 `主目录/`。其余留本文件。

## 已知事实

- 微信通道靠 `@xmanrui/dsh-im`（botId `wx_a6318a235f80249b47148ce6`）。投递口与 GUI 同端口，随宿主重启漂移。
- 官方条目 `include:agent-instructions` 显示停用，但会话仍收到 `~/.agents/AGENTS.md`。实际注入者未定位（疑为预设层加载行，或 `@linxin666/dsh-web-all` 内含的 liangshen）。改指令加载相关插件前先核实。
- 2026-12-21 实测：在运行中的宿主内做任何触发 `pnpm` 的插件操作（`remove_bundle`、`install_bundle`），会因重导入 `@napi-rs/keyring` 原生模块而 EPERM，并留下半成品。插件装卸只在 DSH 关闭后于外部终端执行；运行中只允许不触发 pnpm 的 `set_plugin`、`set_bundle`。一次只动一个。
