---
id: "mem-9d09b78d909f"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/dsh-voice-mode_插件.md"
exported: "2027-01-02T19:15:03.089Z"
---
# dsh-voice-mode 插件
qishuilalala/dsh-voice-mode 是 DSH 全双工语音插件，MIT 许可，★41，v0.7.59（2026-12-23 npm 更新）。

## 功能
- 本地流式 ASR（sherpa-onnx zipformer2 + 可选 SenseVoice 定稿）→ 实时回填草稿 → 停顿自动发送
- 回复按句朗读 + 实时字幕
- 开口即可打断（带 2 秒预录环拼回前半句）
- TTS 支持 Edge 在线 / 本地 VITS / Kokoro 等
- 三种交互模式：持续聆听 / 按住说话 / 说完就关（设置页可切换）

## 兼容性
- README 声明兼容 DeepSeek Harness >=0.1.1-rc.2 <0.4.0-0
- 本机 dsh-base 0.3.0-rc.3 / desktop-next 2.0.29-next 在声明范围内

## 安装状态
- 2026-12-23 安装成功，profile 55 bundles / 31 deps
- 2026-12-23 重启后（22:44 启动）确认加载成功，bundle.skipped / error 均为 0
- 快照 D:\dsh-backup\profile-desktop-voice-install
- 安装脚本 tools\voice-install\apply.bat / rollback.bat
- 安装时需完全退出 DSH，pnpm 需设置 minimum_release_age=0

## 限制
- 只读回复与流式正文，不读隐藏推理
- 首次下载模型约 160MB（可选 SenseVoice 228MB）
- 单人项目，年轻

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "dsh-voice-mode 插件",
  "source_extraction_id": "e644f40772504d208e05758379cef473",
  "version": 3,
  "memory_type": "entities"
}
-->
