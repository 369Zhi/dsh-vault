---
id: "mem-17f14e541ef2"
type: "memory"
tags: ["memory","openviking","entities"]
source: "openviking"
workspace: "global"
source_path: "entities/技术方案/本机cad环境.md"
exported: "2026-12-23T14:55:27.312Z"
---
# 本机 CAD 环境与 DSH 桥
本机唯一安装的 AutoCAD 为 AutoCAD 2025 简体中文，DSH 通过 MCP stdio 桥操作 CAD。

## 安装情况
- 唯一安装 AutoCAD 2025 简体中文，exe 位于 `D:\CAD2025\AutoCAD 2025\acad.exe`（2026-11-28 实测）。
- `D:\新建文件夹\AutoCAD 2020` 已不存在，旧「AutoCAD 2020」记录作废。
- COM ProgID `AutoCAD.Application` 实际绑定 `AutoCAD.Application.25`（25.0s）。

## DSH 桥接方式
- DSH 通过 MCP stdio 桥操作 CAD：command=`D:\dpsk--DSH\bot\workspace\.venv\Scripts\python.exe`，args=`D:\dpsk--DSH\bot\workspace\cad-bridge\server.py`，toolCallTimeoutMs=180000。
- 桥内置 `ensure_conn`：GetActiveObject 失败会 Dispatch 自动拉起 CAD（首次 60–90 s，_LAUNCH_TIMEOUT=180）。
- 「只是想读图」也可能拉起吃 ~1.8 GB 提交的 acad.exe。

## 图纸主库
- 图纸主库位于 `D:\DSH+CAD图形数据库`。

## MCP 工具实测能力（2026-11-14）
- 写通道可用：draw_line/add_text 均返回 handle，模型空间实体数随之增加。
- erase_layer 是空操作：两次调用均返回 erased:0，实体仍在；layer 参数疑似被忽略（显式指定 layer 且设为当前层后仍擦不到）。
- 没有「按 handle 删实体」的工具；画错图元只能靠用户在 CAD 里 Ctrl+Z。

<!-- MEMORY_FIELDS
{
  "category": "技术方案",
  "name": "本机CAD环境",
  "source_extraction_id": "8197b6276f8c47ad9c8d4a338d7eac4a",
  "version": 2,
  "memory_type": "entities"
}
-->
