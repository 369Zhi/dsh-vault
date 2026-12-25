---
id: "mem-bf7a3087171f"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/openviking_部署方案.md"
exported: "2026-12-23T14:55:27.312Z"
---
# OpenViking 部署方案
OpenViking 记忆服务已部署并运行，47 条 decay-memory 已迁入。

## 服务端
- openviking 0.5.10，端口 1933，健康检查和 doctor 检查通过
- 两把天翼 key 写入 ~/.openviking/ov.conf 的 VLM 配置（xing4.1-preview + https://api-maas.teleai.com.cn/v1），主 key 放 api_key，第二把放 credentials 列表（双通道）

## 嵌入服务
- llama-server（官方 llama.cpp CPU 版）在 8800 端口提供嵌入服务
- 模型 bge-m3-q4_k_m（1024 维 / 4096 上下文），旧空库备份到 data.openviking-old-20261222

## 记忆迁移
- 47 条 decay-memory 用 openviking.exe add-memory 逐条写入（带 [记忆迁移 id:xxx 类别:xxx] 前缀）
- 首轮 41 条成功，6 条因 VLM 输出 32k token 截断失败，vlm.max_tokens 调到 65536 后重试全部成功
- 2026-12-23 确认 47/47 已提交完成，ov find 可检到「鼠标操控路线」「子代理白名单机制」
- 记忆树现有 88 个 md 文件
- pending 回放尚未清零（2026-12-23 实测 1235 条），需等清零后做最终验收

## 自启动
- tools\openviking\start-servers.ps1 + 计划任务 DSH-OpenViking-Start（登录时自动拉起 llama-server 和 openviking-server）

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "OpenViking 部署方案",
  "source_extraction_id": "983a58e2f3ad4766977770e8265f9c4b",
  "version": 2,
  "memory_type": "entities"
}
-->
