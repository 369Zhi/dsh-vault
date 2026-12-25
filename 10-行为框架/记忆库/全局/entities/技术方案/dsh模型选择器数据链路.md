---
id: "mem-3d191d912063"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/dsh模型选择器数据链路.md"
exported: "2026-12-23T14:55:27.312Z"
---
# DSH 模型选择器数据链路
DSH 客户端模型选择器（picker）的数据链路：ModelCatalogDirectory.load() 调远程 RPC ctx.remote.session.modelCatalog()，仅 status==='ready'&&value!==null 才用缓存，无持久缓存。

## 数据获取
- 客户端 ModelCatalogDirectory.load() 调远程 RPC ctx.remote.session.modelCatalog()。
- 仅 status==='ready' 且 value!==null 才使用缓存，无持久缓存。

## 自动刷新订阅
- 订阅 llm/adapters-updated、llm/models-updated、settings/document-updated、credentials/record-updated、credentials/reference-updated 自动 refresh。
- connection/reset 触发 resetGeneration 清空重拉。

## 模型来源与验活
- 模型列表来自配置声明 + provider-data.generated.ts，不联网探测。
- 模型名写错不会在 picker 报错，必须实跑一次验活。

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "DSH模型选择器数据链路",
  "source_extraction_id": "6529cd5a5dc643c7b23fab3bf70816ed",
  "version": 1,
  "memory_type": "entities"
}
-->
