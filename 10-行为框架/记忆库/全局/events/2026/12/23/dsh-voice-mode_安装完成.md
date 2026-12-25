---
id: "mem-bd26d23345fd"
type: "memory"
tags: ["memory","openviking","events"]
source: "openviking"
workspace: "global"
source_path: "events/2026/12/23/dsh-voice-mode_安装完成.md"
exported: "2026-12-23T14:55:27.312Z"
---
# Summary
2026-12-23 用户选择安装 dsh-voice-mode@0.7.59，经 rollback 修复 pnpm 最小发布年龄策略问题后安装成功。profile 55 bundles / 31 deps，node_modules\dsh-voice-mode 存在。快照 D:\dsh-backup\profile-desktop-voice-install 保留。首次使用需下载约 160MB 本地中文识别模型。

# 2026-12-23 (Wednesday) ChatLog:
**user**: 1，
...
**assistant**: **装成功了 ✅** — `voice-install-apply.log` 末尾显示 `installed dsh-voice-mode@0.7.59 — OK`；profile 里依赖 `dsh-voice-mode@0.7.59`、bundle 已加入、`node_modules\dsh-voice-mode` 存在（55 bundles / 31 deps）。快照 `D:\dsh-backup\profile-desktop-voice-install` 保留着，方便回退。

不过你这次启动 DSH 的时机刚好在 pnpm 安装完成之前：日志显示 **22:40:35 `bundle.skipped`：cannot resolve profile bundle "dsh-voice-mode"**（那时 node_modules 还没装完）。所以**不用再跑 apply.bat**，只需要：

1. **完全退出当前 DSH**（含托盘）
2. 重新启动 DSH
3. 回我一声「重启了」

重启后我会核对启动日志确认 `dsh-voice-mode` 已正常加载；然后你就可以用：
- 快捷键 `Ctrl+Shift+V` 或在输入框旁麦克风按钮进入语音模式
- 首次识别会自动下载约 160MB 本地中文流式模型
- 支持「持续聆听 / 按住说话 / 说完就关」三种模式（设置页可切换）；默认 TTS 走 Edge 在线，想离线可在设置里换本地 VITS/Kokoro

确认语音插件加载正常后，我们按顺序进入第 2 步：**memory-hub 导出脚本 + Obsidian 每 3 天备份**，然后是第 3 步 pending 清零验收。

<!-- MEMORY_FIELDS
{
  "event_name": "dsh-voice-mode 安装完成",
  "goal": "安装全双工语音插件",
  "summary": "2026-12-23 用户选择安装 dsh-voice-mode@0.7.59，经 rollback 修复 pnpm 最小发布年龄策略问题后安装成功。profile 55 bundles / 31 deps，node_modules\\dsh-voice-mode 存在。快照 D:\\dsh-backup\\profile-desktop-voice-install 保留。首次使用需下载约 160MB 本地中文识别模型。",
  "ranges": "66,161-165",
  "source_extraction_id": "983a58e2f3ad4766977770e8265f9c4b",
  "version": 1,
  "memory_type": "events"
}
-->
