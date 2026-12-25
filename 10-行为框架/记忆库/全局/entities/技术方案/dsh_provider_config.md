---
id: "mem-09d2b23ffdab"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/dsh_provider_config.md"
exported: "2026-12-23T14:55:27.312Z"
---
# DSH Provider 配置热刷新
DSH 新增 provider 不需要重启，llm-pi-ai 的 config.providers 是 z. dict(profile).volatile()。

## 机制
- config.providers 是 z. dict(profile).volatile()（asar index.js:1094）。
- 配置变更时 resolveProfiles 只重解析变化的 provider（1104 行 deepEqualJson 过滤）。
- 随后发 llm/adapters-updated 事件，客户端 picker 自动 refresh。

## 操作
- 改完 cordis.patch.yml 保存等它自己刷即可。
- 密钥仍要单独在设置页填。

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "dsh_provider_config",
  "source_extraction_id": "57f078517df542d9863c1724cf5265d6",
  "version": 1,
  "memory_type": "entities"
}
-->
