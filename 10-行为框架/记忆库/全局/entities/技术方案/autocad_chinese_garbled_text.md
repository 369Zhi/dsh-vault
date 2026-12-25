---
id: "mem-bd2697075c70"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/autocad_chinese_garbled_text.md"
exported: "2026-12-23T14:55:27.312Z"
---
# AutoCAD 中文乱码根因与修复
- AutoCAD 中文乱码的根因是 TextStyle.fontFile 使用了 .ttc 字体集合文件，会静默回退到 txt.shx。
## 根因
- TextStyle.fontFile 使用 .ttc（字体集合）会静默回退 txt.shx。
## 修复
- 必须使用 .ttf（如 simfang.ttf）。
## 验真
- SaveAs DXF(13) 读组码 1 文本。


<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "autocad_chinese_garbled_text",
  "source_extraction_id": "b1256ceaa3194bfa8f63fd7233369bae",
  "version": 1,
  "memory_type": "entities"
}
-->
