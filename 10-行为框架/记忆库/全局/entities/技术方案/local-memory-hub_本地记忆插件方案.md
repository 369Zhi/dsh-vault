---
id: "mem-176b442f2b10"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/local-memory-hub_本地记忆插件方案.md"
exported: "2027-01-02T19:15:03.089Z"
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
- P0：等 pending 清零后跑验收脚本（进行中，pending 仍有 1131 条，2026-12-23 22:56 实测）
- P1：✅ 已完成（2026-12-23）——建 tools\memory-hub\ 并注册每 3 天计划任务
- P2：写 DSH 本地插件 local-memory-hub
- P3：每个工作区 .memory\workspace\ + 会话后可记忆成分提取
- P4：全量验收与回滚

## 当前进度（2026-12-23）
- 导出脚本 tools\memory-hub\export-obsidian.mjs、任务入口 sync-obsidian.bat 已创建
- 已导出 65 篇全局记忆到 D:\warehouse\Zhi369--warehouse\10-行为框架\记忆库\全局\（OpenViking 原文 + 统一 frontmatter）
- 生成 _索引.md、_manifest.json（清单 + sha256）
- check_vault.py 校验通过：166 篇、坏双链 0、缺 frontmatter 0、围栏失衡 0
- 重复运行导出已验证幂等
- 计划任务 DSH-Memory-Obsidian-Sync：每 3 天 03:15 运行，首次 2026-12-25 03:15；DSH-Vault-Refresh 在 03:30 做生成校验 + git 提交推送
- 工作区记忆目录（工作区\<WS名>）目前导出 0 篇，因 .memory\workspace 尚未建立，脚本已支持，P3 建好后会自动纳入

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "local-memory-hub 本地记忆插件方案",
  "source_extraction_id": "e644f40772504d208e05758379cef473",
  "version": 2,
  "memory_type": "entities"
}
-->
