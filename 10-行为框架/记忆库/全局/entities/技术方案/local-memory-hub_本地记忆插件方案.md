---
id: "mem-176b442f2b10"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/local-memory-hub_本地记忆插件方案.md"
exported: "2026-12-23T14:55:27.312Z"
---
# local-memory-hub 本地记忆插件方案
用户决定建立 local-memory-hub 本地记忆插件，反代聚合现有记忆插件并连接 Obsidian 做备份。

## 设计
- 反代式：不重写各插件，统一代理 OpenViking、billion-context、dsh-context
- 统一工具：memory_search / memory_write / memory_scope / memory_sync
- 适配器：A=OpenViking HTTP/MCP（主读写）、B=billion-context（摘要/压缩状态）、C=dsh-context（观测）、D=本地 Markdown/JSON 镜像

## 两级记忆模型
- 全局记忆：偏好、规则、跨工作区事实（OpenViking user 级 + memory-hub\global\）
- 工作区记忆：每个工作区本地 .memory\workspace\*.md，来源是会话提炼的可记忆成分
- 跨工作区命中或用户 pin 的晋升进全局层，保留 promoted_from 溯源

## Obsidian 备份
- 路径 D:\warehouse\Zhi369--warehouse\10-行为框架\记忆库\（全局\ + 工作区\<WS>\ + _索引.md）
- 必须放在 10-行为框架 下，否则 3 天刷新时会被删
- 每 3 天计划任务 DSH-Memory-Obsidian-Sync 导出 Markdown + manifest
- 与 DSH-Vault-Refresh（12-25 03:30）错开/加锁
- 导出前过滤 sk-/token/密码等密钥

## 落地步骤
- P0：等 pending 清零后跑验收脚本
- P1：建 tools\memory-hub\ 并注册每 3 天计划任务
- P2：写 DSH 本地插件 local-memory-hub
- P3：每个工作区 .memory\workspace\ + 会话后可记忆成分提取
- P4：全量验收与回滚

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "local-memory-hub 本地记忆插件方案",
  "source_extraction_id": "983a58e2f3ad4766977770e8265f9c4b",
  "version": 1,
  "memory_type": "entities"
}
-->
