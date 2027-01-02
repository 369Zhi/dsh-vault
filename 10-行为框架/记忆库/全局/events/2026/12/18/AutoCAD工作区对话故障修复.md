---
id: "mem-cacfb837ca08"
type: "memory"
tags: ["memory","openviking","events"]
source: "openviking"
workspace: "global"
source_path: "events/2026/12/18/AutoCAD工作区对话故障修复.md"
exported: "2027-01-02T19:15:03.089Z"
---
# Summary
2026-12-18 排查 DSH-NEXT--AutoCAD 工作区对话无法打开：工作区登记的 3 个会话（675728e5…、fb737833…、dd8f7bd3…）数据完好；真正故障是此前 @linxin666/dsh-web-all 升级失败后 @linxin666/dsh-pet 与 @linxin666/dsh-win-bash 被 pnpm 删除，DSH 日志报 ModuleNotFoundError、config reload 失败（2 entries 未激活）；已从 npm 镜像补回两包到 profile 的 node_modules/@linxin666/，plugins.summary 恢复 entries=357、enabled=322、active=322、failed=0；另提醒插件/文件锁问题未完全收尾，重启 DSH 可释放 @napi-rs/keyring 文件锁。

# 2026-12-18 (Friday) ChatLog:
**user**: 检查DSH-NEXT--AutoCAD工作区对话为什么开启不了了，飞书先搁置，先处理工作区对话问题
**assistant**: ## 排查结果

AutoCAD 的对话**数据本身没坏**，问题很可能是我们昨晚升级失败留下的插件残骸。我按这个方向做了修复：

1. **会话数据检查**
   - `DSH-NEXT--AutoCAD` 工作区登记了 3 个会话：`675728e5…`、`fb737833…`、`dd8f7bd3…`
   - 前两个在 `D:\dpsk--DSH\sessions\--D-DSH-NEXT--AutoCAD--`；`dd8f7bd3…`（原「测试」会话）在 `D:\dpsk--DSH\sessions\--D-~5316~5DE5CAD~63D2~4EF6--`，由 `dsh-session-mover` 映射到 AutoCAD 工作区
   - 3 个会话文件都能完整解压、逐行 JSON 解析无坏行；`dd8f7bd3` 共 26,625 行无损坏
   - 我没有改动任何会话或 workspace 登记

2. **发现的真实故障：插件残留**
   - 之前升级 `@linxin666/dsh-web-all` 失败后，`@linxin666/dsh-pet` 和 `@linxin666/dsh-win-bash` 两个包被 pnpm 删掉了；DSH 日志在 22:12、22:55 两次报：
     - `ModuleNotFoundError: Cannot find package '@linxin666/dsh-win-bash'`
     - `ModuleNotFoundError: Cannot find package '@linxin666/dsh-pet'`
     - `config reload ... failed: 2 entries did not activate`
   - 这导致 DSH 的 UI 插件层反复重载失败。

3. **修复动作**
   - 已从 npm 镜像补回这两个包到 profile 的 `node_modules/@linxin666/`
   - 23:32–23:34 的宿主日志显示 `plugins.summary` 恢复到 **entries=357, enabled=322, active=322, failed=0, notLoaded=0, pending=0**（与故障前一致）

## 现在请你做

先 **Ctrl+R 刷新 DSH 页面**，再点 `DSH-NEXT--AutoCAD` 工作区里的对话试一次。

如果还是打不开，请告诉我具体现象（点了没反应 / 弹错 / 空白页 / 一直加载），最好把错误文字或截图发我——现在宿主日志里没有留下会话打开失败的具体报错，我需要更精确的症状才能继续定位。

另外提醒：插件/文件锁的问题还没有完全收尾，**重启 DSH** 可以同时释放 `@napi-rs/keyring` 的文件锁，让后续升级和状态校正正常进行。

![hehe-opt.png](<D:/DSH-NEXT--zotero/assets/hehe-opt.png>)

<!-- MEMORY_FIELDS
{
  "event_name": "AutoCAD工作区对话故障修复",
  "goal": "修复工作区对话无法打开",
  "summary": "2026-12-18 排查 DSH-NEXT--AutoCAD 工作区对话无法打开：工作区登记的 3 个会话（675728e5…、fb737833…、dd8f7bd3…）数据完好；真正故障是此前 @linxin666/dsh-web-all 升级失败后 @linxin666/dsh-pet 与 @linxin666/dsh-win-bash 被 pnpm 删除，DSH 日志报 ModuleNotFoundError、config reload 失败（2 entries 未激活）；已从 npm 镜像补回两包到 profile 的 node_modules/@linxin666/，plugins.summary 恢复 entries=357、enabled=322、active=322、failed=0；另提醒插件/文件锁问题未完全收尾，重启 DSH 可释放 @napi-rs/keyring 文件锁。",
  "ranges": "0-64",
  "source_extraction_id": "af744aa185ae47a9aa94fe19e256e95a",
  "version": 1,
  "memory_type": "events"
}
-->
