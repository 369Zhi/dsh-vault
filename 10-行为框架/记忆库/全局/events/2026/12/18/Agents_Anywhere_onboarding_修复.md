---
id: "mem-dcd4cf4e5378"
type: "memory"
tags: ["memory","openviking","events"]
source: "openviking"
workspace: "global"
source_path: "events/2026/12/18/Agents_Anywhere_onboarding_修复.md"
exported: "2026-12-30T19:15:02.975Z"
---
# Summary
停掉占用 anywhere-cli.exe 的残留进程（PID 3924、21708 及 python 包装进程）后自动重试重装 14 个包，20:21:39 control_connected，20:22:04 达到 ready，现已 running。

# 2026-12-18 (Friday) ChatLog:
**user**: 我批注了以下 2 处内容（编号与原文对应），请针对它们回答我的问题：

1. D:\化工CAD插件 原目录已不存在，但对应“测试”会话（约 46.6MB）文件仍完整，已挂到 AutoCAD 项目；原文件需要从备份恢复。...
...
**assistant**: ...目前实际执行了以下三项：

- **CAD 工作区恢复**：完成（见 Annotation 1）。
- **飞书配置**：已发起，等你在链接/二维码完成应用配置。
- **顺带修复了 Agents Anywhere 新 onboarding**：停掉了占用 `anywhere-cli.exe` 的残留进程，20:21:39 自动重试重新安装 14 个包，20:21:56 显示 `control_connected`，20:22:04 达到 `ready`，现已 `[process] running`。...

<!-- MEMORY_FIELDS
{
  "event_name": "Agents Anywhere onboarding 修复",
  "goal": "修复 onboarding 文件占用失败",
  "summary": "停掉占用 anywhere-cli.exe 的残留进程（PID 3924、21708 及 python 包装进程）后自动重试重装 14 个包，20:21:39 control_connected，20:22:04 达到 ready，现已 running。",
  "ranges": "45,91-92",
  "source_extraction_id": "645a58df18fc4da584b4a3cb2fe14c01",
  "version": 1,
  "memory_type": "events"
}
-->
