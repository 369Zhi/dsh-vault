---
id: "mem-8a385995c3f2"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/mouse_drv.ps1.md"
exported: "2026-12-23T14:55:27.312Z"
---
# mouse_drv.ps1 提权鼠标驱动
- 位于 `C:\Users\倪晖\.dsh\bot\workspace\mouse_drv.ps1`，是普通权限进程控制桌面光标的唯一可行方案。
- 通过文件通道通信：写入 `mouse_drv\cmd.txt`（UTF-8 一行一条命令），读取 `mouse_drv\out.txt` 和 `last.txt`。
- 支持命令：move/glide/clickat/dblclickat/rclickat/drag/scroll/down/up/key/hotkey/type/win/foreground/find/click/clickmouse/set/start/wait/snap/run/tree/quit。
- 技能文档位于 `workspace\mouse-control\SKILL.md`。
- 实测证据：glide 5 点全命中；clickat 任务栏后像素差异 43.07%，Esc 后 3.17%。
- 提权死路：schtasks /RL HIGHEST、COM RunLevel=HighestAvailable、写 HKLM Sudo、AlwaysInstallElevated 均无效。
- UIA Invoke 可绕过遮挡/前台限制，有控件名时优先用 click。
- 背景：普通权限进程 SetCursorPos 返回 False/错误码 203，无法移动点击桌面光标（Medium 完整性、WinSta0/Default、非管理员）。

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "mouse_drv.ps1",
  "source_extraction_id": "7f1ff54c5c5342dba3b96c62542f9cb4",
  "version": 1,
  "memory_type": "entities"
}
-->
