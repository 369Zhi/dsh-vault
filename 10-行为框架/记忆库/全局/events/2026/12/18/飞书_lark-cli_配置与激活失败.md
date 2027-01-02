---
id: "mem-f09cd92991fa"
type: "memory"
tags: ["memory","openviking","events"]
source: "openviking"
workspace: "global"
source_path: "events/2026/12/18/飞书_lark-cli_配置与激活失败.md"
exported: "2027-01-02T19:15:03.089Z"
---
# Summary
用户批注要求配置飞书；已发起 lark-cli config init --new，提供链接 https://open.feishu.cn/page/cli?user_code=KNZP-FDK3 等待用户在浏览器完成应用配置；随后用户反馈飞书连接激活失败，错误码 FEISHU_PROVISION_FAILED。

# 2026-12-18 (Friday) ChatLog:
**user**: 我批注了以下 2 处内容（编号与原文对应），请针对它们回答我的问题：

1. D:\化工CAD插件 原目录已不存在，但对应“测试”会话（约 46.6MB）文件仍完整，已挂到 AutoCAD 项目；原文件需要从备份恢复。
   批注：恢复吧

2. 插件已安装，但 lark-cli 未配置：auth status --verify 返回 config.not_configured，需在 Plugins 页的飞书插件里连接
   批注：配置

请用「Annotation 1：…」到「Annotation 2：…」的格式，逐条回应上面每一条批注，最后再回答我的问题。

提问：
你的建议同意，执行
...
**assistant**: ...## Annotation 2：配置 `lark-cli`（飞书）

已发起配置流程，`lark-cli config init --new` 正在后台等待你在浏览器完成应用配置。请打开下面的链接，或直接扫二维码：

https://open.feishu.cn/page/cli?user_code=KNZP-FDK3&lpv=1.0.100&ocv=1.0.100&from=cli

![飞书配置二维码](<D:/DSH-NEXT--zotero/reports/feishu-setup-2026-12-18/feishu-config-qr.png>)

完成后告诉我“已完成”，我再运行 `lark-cli auth status --json --verify` 验证配置，并继续完成用户身份授权。

## 关于“你的建议同意，执行”...
...
**user**: 我批注了以下 1 处内容（编号与原文对应），请针对它们回答我的问题：

1. 需要安装/启动兼容的 openviking-server，或决定是否先禁用该插件。
   批注：同意

请用「Annotation 1：…」到「Annotation 1：…」的格式，逐条回应上面每一条批注，最后再回答我的问题。

提问：
Unable to activate the Feishu connection.
错误码: FEISHU_PROVISION_FAILED

<!-- MEMORY_FIELDS
{
  "event_name": "飞书 lark-cli 配置与激活失败",
  "goal": "配置飞书 lark-cli 连接",
  "summary": "用户批注要求配置飞书；已发起 lark-cli config init --new，提供链接 https://open.feishu.cn/page/cli?user_code=KNZP-FDK3 等待用户在浏览器完成应用配置；随后用户反馈飞书连接激活失败，错误码 FEISHU_PROVISION_FAILED。",
  "ranges": "45-46,88-90,97",
  "source_extraction_id": "645a58df18fc4da584b4a3cb2fe14c01",
  "version": 1,
  "memory_type": "events"
}
-->
