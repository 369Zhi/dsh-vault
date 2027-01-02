---
id: "mem-2887f8e870eb"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/dsh工作区与会话存储.md"
exported: "2027-01-02T19:15:03.089Z"
---
# DSH 工作区与会话存储
DSH 工作区与本地会话文件的存储目录、编码规则与会话映射机制。

## 工作区与会话登记
- 工作区 `DSH-NEXT--AutoCAD` 登记 3 个会话：`675728e5…`、`fb737833…`、`dd8f7bd3…`（2026-12-18 排查确认）。
- 会话文件存放于 `D:\dpsk--DSH\sessions\`，目录名按工作区名编码，如 `--D-DSH-NEXT--AutoCAD--`。
- 「测试」工作区目录为 `--D-~5316~5DE5CAD~63D2~4EF6--`（非 ASCII 名被编码）。
- `dsh-session-mover` 负责会话到工作区的映射，如 `dd8f7bd3…`（原「测试」会话）映射到 AutoCAD 工作区。

## 会话文件格式
- 会话文件为压缩 JSON 行格式，可完整解压、逐行 JSON 解析。
- `dd8f7bd3…` 共 26,625 行无损坏（2026-12-18 实测）。

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "DSH工作区与会话存储",
  "source_extraction_id": "af744aa185ae47a9aa94fe19e256e95a",
  "version": 1,
  "memory_type": "entities"
}
-->
