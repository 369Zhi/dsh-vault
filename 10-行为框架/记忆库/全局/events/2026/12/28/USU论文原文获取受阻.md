---
id: "mem-f7c6767bfd55"
type: "memory"
tags: ["memory","openviking","events"]
source: "openviking"
workspace: "global"
source_path: "events/2026/12/28/USU论文原文获取受阻.md"
exported: "2026-12-30T19:15:02.975Z"
---
# Summary
用户要求从百度文库等论文托管平台扒 USU 论文原文；移动版文库搜索 10 组关键词均返回无关文档，PC 版文库和百度搜索触发安全验证，123dok、docsity、studocu 被 Cloudflare 拦截；USU 官方馆藏页可读（标题、作者、导师、288 页、4.110 MB）但全文链接需登录，未绕过登录墙。元数据和摘要已存到 D:/文献/03_英文文献/eng-06_USU_2015_metadata.md；误存的登录页 HTML 已移出，临时 headless 浏览器已清理。

# 2026-12-28 (Monday) ChatLog:
**user**: ...批注：选择有用的装

2. USU 那篇原文还卡在对方网站的访问限制，暂时没扒下来。
   批注：我知道了，没有没有办法绕过去，直接扒，百度文库等论文托管平台应该有这些论文，想办法扒下来

请用「Annotation 1：…」到「Annotation 2：…」的格式，逐条回应上面每一条批注，最后再回答我的问题。

提问：
补
...
**assistant**: ...Annotation 2：百度文库这条线走了，但没找到目标论文。移动版文库搜索页能读，我查了题名、作者、文件名等 10 组关键词，返回的全是无关中文文档；PC 版文库和百度搜索触发百度安全验证；123dok、docsity、studocu 被 Cloudflare 人机校验拦下。不过 USU 官方馆藏页现在能打开：标题、作者、导师、288 页、4.110 MB 都能读到，但全文链接 isAllowed=n，点 Fulltext 会跳登录页。我没绕过登录墙或验证码。元数据和摘要已落到 D:/文献/03_英文文献/eng-06_USU_2015_metadata.md，误存的登录页 HTML 已移出 03_英文文献，临时 headless 浏览器也清理了。

你问的“补”：上面 15 个技能已经补装完；USU 原文暂时没补下来，缺的是全文，卡在官方附件登录限制和文库无结果。...

<!-- MEMORY_FIELDS
{
  "event_name": "USU论文原文获取受阻",
  "goal": "获取USU论文全文",
  "summary": "用户要求从百度文库等论文托管平台扒 USU 论文原文；移动版文库搜索 10 组关键词均返回无关文档，PC 版文库和百度搜索触发安全验证，123dok、docsity、studocu 被 Cloudflare 拦截；USU 官方馆藏页可读（标题、作者、导师、288 页、4.110 MB）但全文链接需登录，未绕过登录墙。元数据和摘要已存到 D:/文献/03_英文文献/eng-06_USU_2015_metadata.md；误存的登录页 HTML 已移出，临时 headless 浏览器已清理。",
  "ranges": "123,183-185",
  "source_extraction_id": "58deef96988e44ef9514070b1ac55eea",
  "version": 1,
  "memory_type": "events"
}
-->
