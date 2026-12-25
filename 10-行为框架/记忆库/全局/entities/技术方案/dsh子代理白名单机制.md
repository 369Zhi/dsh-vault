---
id: "mem-4edcbb115b47"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/dsh子代理白名单机制.md"
exported: "2026-12-23T14:55:27.312Z"
---
# DSH子代理白名单机制
DSH 子代理可用 provider 列表在会话创建时冻结，活会话内修改磁盘配置无效。

## 机制
- 可用 provider 列表在会话创建时冻结，由事件流 subagent/model-selection-policy 与 projcache 投影行记录。
- 活会话里改磁盘 JSON 或事件流无效，旧会话实测被拒。

## 修正路径
- 修正路 = cordis.patch.yml 的 subagent-model-selection-settings.allowedModels。
- 修改后需重启或新开会话生效。

## 已接入 provider
- 2026-12-09 已接入 teleai（天翼AI，Xing4.0-29B-A4B/TeleChat3-438B-A24B/Xing4.1-Preview）。
- 2026-12-09 已接入 scnet（超算互联网，DeepSeek-V4.1-Flash-1017-Event）。
- 密钥/配置/白名单/端到端双路由四层验证通过，新会话可直接派子代理。

## 被拒路线
- our-free-model 子代理路线被宿主拒（2026-12-09），子代理改走 deepseek-account-vision/deepseek-flash 兜底 ≈0.02元/轮。

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "DSH子代理白名单机制",
  "source_extraction_id": "91ffa357fb9b41d7836031be24a6a0d3",
  "version": 2,
  "memory_type": "entities"
}
-->
