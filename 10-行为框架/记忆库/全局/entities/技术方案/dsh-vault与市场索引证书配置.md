---
id: "mem-fcb9fcfc3083"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/dsh-vault与市场索引证书配置.md"
exported: "2026-12-23T14:55:27.312Z"
---
# dsh-vault 与市场索引证书配置
用户笔记库与市场索引的运行配置。

## 笔记库
- vault=369Zhi/dsh-vault（main 分支，81 篇）。
- tools/refresh_vault.sh 每 3 天 push。

## 市场索引证书
- 市场索引 #2 realguan.github.io 需 NODE_EXTRA_CA_CERTS 指向 C:\Users\倪晖\.dsh-certs\s302-root.pem。
- setx 已写入，重启 DSH 后生效。

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "dsh-vault与市场索引证书配置",
  "source_extraction_id": "dd813828daa94d1c997511d61b87da05",
  "version": 1,
  "memory_type": "entities"
}
-->
