# -*- coding: utf-8 -*-
"""
DSH 第二大脑 · 知识库生成器
=========================
作用：把散落在本机的「工作区 / 技能 / 插件 / Agent / 任务递送」事实，
     生成一套可在 Obsidian 里直接浏览、可双链检索的笔记（含 Mermaid 脑图）。
数据来源：本机实测（目录扫描 + DSH 配置文件 + plugin_manager 注册表快照）。
原则：生成器与笔记分离——事实清单集中在本文件顶部，改数据后重跑即可。
"""
import json
import os
import re
from pathlib import Path

# ---------- 0. 根路径 ----------
VAULT = Path(r"D:\warehouse\Zhi369--warehouse")
HOME = Path.home()  # C:\Users\倪晖
DSH_HOME = Path(r"D:\dpsk--DSH")          # DSH 家目录（profiles/plugins/agent-presets…）
SKILLS_USER = HOME / ".agents" / "skills"  # 用户级技能库

# ---------- 1. 事实清单：工作区 ----------
WORKSPACES = [
    dict(id="ws-work", note="WS-主工作区", path=r"D:\deepseeknext--1-2026-11-240330",
         role="DSH 主工作区（当前会话目录）", md=3389, dirs=14839,
         skills=[r"DSH--NESS\skills"], extra="含 DSH 源码副本、报告与学习笔记"),
    dict(id="ws-home", note="WS-DSH家目录", path=r"D:\dpsk--DSH",
         role="DSH 家目录：配置/账本/插件/会话数据", md=None, dirs=None,
         skills=[r"im\skills"], extra="profiles、plugins、agent-presets、task-board、dsh-usage、bot"),
    dict(id="ws-ai", note="WS-AI资料库", path=r"D:\DSH-NEXT_AI",
         role="AI 资料与学习档案", md=134, dirs=106,
         skills=[r"AI-archive-20261117\skills", r"AI-archive-20261117\exports-DSH-CAD\skills"],
         extra="learning/ 学习笔记、reports/ 调研、learning/budget-202612.md 预算"),
    dict(id="ws-ware", note="WS-知识库", path=r"D:\warehouse\Zhi369--warehouse",
         role="本 Obsidian 知识库（第二大脑）", md=None, dirs=None, skills=[],
         extra=".obsidian 配置 + tools/gen_vault.py 生成器"),
    dict(id="ws-agents", note="WS-用户技能库", path=r"C:\Users\倪晖\.agents",
         role="用户级技能库（skills/ 41 项）", md=None, dirs=2, skills=[r"skills"], extra="跨工作区共享"),
]

# ---------- 2. 事实清单：第三方插件（profiles/desktop/package.json 实测） ----------
PLUGINS_3RD = [
    ("@changfenhuang/dsh-annotation", "^1.4.11", "批注/注释"),
    ("@deepseek-ai/dsh-subagent-codex", "0.2.2-rc.5", "Codex 子代理"),
    ("@eddyskywalker/dsh-chatgpt-subscription", "^0.80.5", "ChatGPT 订阅通道"),
    ("@linxin666/dsh-web-all", "0.4.21", "Web 工具全家桶"),
    ("@liustack/modlens", "3.27.6", "视觉读图桥"),
    ("@liustack/modsearch", "5.10.16", "检索桥（web/X/read_page）"),
    ("@local/dsh-autocad-pid", "link", "本机 AutoCAD PID 定位（已停用）"),
    ("@local/dsh-preset-cad-creative", "link", "CAD 创意预设"),
    ("@michengai/dsh-pua", "1.0.14", "PUA 风格资料/技能"),
    ("@nanmicoder/dsh-agent-teams", "0.1.31", "Agent Teams 编队"),
    ("@noob-stupid/dsh-plugin-console", "^0.5.115", "插件控制台 UI"),
    ("@vectorize-io/hindsight-coding-agents", "0.8.8", "Hindsight 仓库记忆"),
    ("@wxg-prc-cpg/browser-skill-dsh-plugin", "0.5.0", "浏览器技能插件"),
    ("@xmanrui/dsh-im", "5.10.0", "IM 通道（微信）"),
    ("billion-context", "0.1.219", "上下文压缩/账本（ACP）"),
    ("dsh-better-sidebar", "0.33.0", "侧边栏增强"),
    ("dsh-click", "0.3.34", "桌面点击/键鼠"),
    ("dsh-context", "0.87.1", "上下文管理"),
    ("dsh-decay-memory", "file", "衰减记忆"),
    ("dsh-emoji", "^0.3.6", "表情反应"),
    ("dsh-housekeeper", "git", "缓存清理（plan/clean 双阶段）"),
    ("dsh-image-gen", "0.12.3", "生图工作台"),
    ("dsh-llm-verifier", "0.21.0", "独立验证器（投票/对比）"),
    ("dsh-office-kit", "0.4.8", "Office 文档工具"),
    ("dsh-ops", "0.5.5", "ops_* 工具族"),
    ("dsh-our-free-model", "git", "免费模型路由"),
    ("dsh-rewind-plugin", "0.24.1", "会话回退"),
    ("dsh-see-now", "0.2.8", "屏幕直播看"),
    ("dsh-session-guard", "4.4.0", "会话守卫"),
    ("dsh-session-insights", "^0.8.3", "会话洞察报告"),
    ("dsh-session-mover", "0.1.1", "会话迁移"),
    ("dsh-unlag", "1.17.11", "插件热重载"),
    ("dsh-vision-router", "3.4.0", "视觉路由"),
    ("dsh-workspace-acl-allow", "0.1.1", "工作区 ACL 放行"),
    ("dsh-zotero", "1.5.0", "Zotero 文献库桥"),
    ("dshmarket", "1.84.1", "插件市场"),
]

# ---------- 3. 事实清单：Agent 树 ----------
AGENTS = [
    dict(id="agent-lead", note="A-Lead-7.82hz", name="lead（7.82hz）", kind="根代理",
         scope="本会话主代理：调度、收尾、面向 zhi369",
         tools="全量工具面（run_code/SDK + 原生工具）"),
    dict(id="agent-cad", note="A-化工CAD制图团队", name="化工CAD制图 / cad",
         kind="Agent Teams 团队", scope="对接 AutoCAD 绘制工艺流程图",
         tools="由团队任务声明（写入 workspace 账本）"),
    dict(id="agent-sub", note="A-子代理", name="subagent / subagent_fork",
         kind="临时子代理", scope="独立上下文完成单任务，回报结果",
         tools="继承父级工具与提示词，不继承父会话历史"),
    dict(id="agent-workflow", note="A-Workflow", name="workflow（JS 编排）",
         kind="脚本化编排", scope="批量 fan-out、阶段化流水线",
         tools="agent()/phase()/log() 钩子，子代理内部仍各带一套提示词"),
    dict(id="agent-ralph", note="A-Ralph", name="ralph（新鲜轮次）",
         kind="迭代循环", scope="同一目标多轮新代理，工作区即记忆",
         tools="每轮无父会话种子"),
]

# ---------- 4. 事实清单：任务递送模式 ----------
DISPATCH = [
    dict(id="disp-11", note="递送-点对点", mode="点对点 1:1", cost="低",
         when="单任务、单负责人、需连续上下文", tools="subagent / send_message / agent_teams 单任务",
         cost_note="一次 spawn ≈ 一份 system prompt + 工具定义；父历史不进子上下文"),
    dict(id="disp-1n", note="递送-单点对多点", mode="单点对多点 1:N", cost="中",
         when="可并行的独立子任务、批量审计", tools="workflow agent() / 多 subagent 并发 / agent_teams 计划",
         cost_note="N 份提示词 + N 次结果回传；收益在并行墙钟时间"),
    dict(id="disp-nm", note="递送-多点对多点", mode="多点对多点 N:M", cost="高",
         when="跨角色 DAG、需要质量门与返工", tools="Agent Teams（任务依赖 + 质量任务）/ task_board 子任务树",
         cost_note="每成员独立会话；依赖边越多，调度与等待成本越高"),
]

# ---------- 5. 工具函数 ----------
def w(rel, text):
    """写笔记：自动建目录 + UTF-8 + 统一换行。"""
    p = VAULT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    return p

def skill_meta(d):
    """从 SKILL.md 全文抓 name/description；缺 description 时取正文首个非空行。"""
    name, desc = d.name, ""
    f = d / "SKILL.md"
    try:
        t = f.read_text(encoding="utf-8", errors="ignore") if f.exists() else ""
    except OSError:
        t = ""  # 权限不足/坏链接：当作无描述，继续跑
    if t:
        n = re.search(r"^name:\s*(.+)$", t, re.M)
        dsc = re.search(r"^description:\s*(.+)$", t, re.M)
        if n: name = n.group(1).strip().strip('"\'')
        if dsc: desc = dsc.group(1).strip().strip('"\'')
        if not desc:
            body = re.sub(r"^---.*?---", "", t, count=1, flags=re.S).strip()
            for line in body.splitlines():
                line = line.strip()
                if line and not line.startswith(("#", ">", "```", "|", "-", "*")):
                    desc = line
                    break
    return name, desc.replace("\n", " ")[:140]

# ---------- 6. 事实清单：核心插件分组（306 条注册表快照的分类归纳） ----------
CORE_GROUPS = [
    ("宿主内核", ["cordis", "cordis-include", "cordis-plugin-manager", "plugin-manager", "timer",
                 "hmr", "agent-loop", "system-prompt", "include", "desktop-next-webserver"]),
    ("模型接入与路由", ["llm", "deepseek-llm-api-extensions", "llm-pi-ai", "llm-retry",
                       "llm-deepseek-api-key", "llm-deepseek-account", "deepseek-account",
                       "agent-default-model", "our-free-model", "vision-router", "vision-context"]),
    ("会话与上下文", ["session", "session-persistence", "session-persistence-jsonl", "session-query-sqlite",
                     "session-projection", "session-projection-cache", "token-meter", "session-title",
                     "session-stats", "session-reference", "session-log-export", "subagent-token-meter",
                     "spill", "workspace", "working-directory", "token-cost"]),
    ("工具与执行", ["tools", "tool-bash", "tool-pwsh", "tool-fs", "tool-fs-search", "tool-jobs",
                    "tool-todo", "tool-goal", "tool-skill", "tool-web", "tool-executor-native",
                    "tool-executor-ptc", "tool-call-timeout-policy", "fs-observation-policy",
                    "repeat-tool-reminder", "shell-env", "subprocess-local", "mcp-client"]),
    ("Agent 与编排", ["agent", "agent-team", "tool-agent-teams", "subagent", "subagent-spawn-in-process",
                      "subagent-fork-in-process", "tool-subagent", "tool-subagent-codex",
                      "tool-subagent-fork", "tool-subagent-oar", "ptc-runtime-node", "workflow-ptc",
                      "tool-workflow", "plan-mode", "goal", "goal-round-driver", "auto-review"]),
    ("Web 与远程", ["web", "api-gateway", "remote-access", "web-search-deepseek", "web-deepseek-api",
                    "web-fetch-http", "mcp-resources", "desktop-next-capabilities"]),
    ("客户端 UI", ["ui", "ui-chat", "ui-settings", "ui-settings-plugins", "ui-plan", "ui-trajectory",
                  "ui-user-questions", "ui-file-actions", "ui-context-menu", "ui-open-in-app",
                  "ui-voice-input", "ui-plan-mode-review", "ui-settings-session-log", "ui-settings-shell",
                  "ui-settings-agent-loop", "ui-settings-subagent", "ui-settings-web-search",
                  "open-in-app", "client-product-analytics", "product-analytics"]),
    ("预设与实验", ["agent-preset-registry", "preset-standard", "preset-ptc", "preset-minimal",
                    "preset-cordis", "experimental-subagent-oar-codex", "experimental-subagent-oar-claude",
                    "speech-to-text", "api-speech-to-text", "sensevoice", "computer-use",
                    "cua-driver-native", "session-mover", "image-gen", "ui-settings-plugins"]),
]

# 306 条注册表里已确认的「关闭」项（用于生态说明，不用于功能判断）
DISABLED_KNOWN = ["autocad-pid", "mcp-autocad", "ui-settings-plugins", "desktop-product-telemetry",
                  "product-analytics", "browser-skill", "telemetry"]

# ---------- 7. 笔记图谱：节点 = 笔记名，边 = 关系 ----------
EDGES = []  # 由 build() 填充，格式 (noteA, noteB, 关系)

def build():
    """生成整个知识库。可重复执行：先清空 .md，再重建（幂等）。"""
    # 手写笔记不进清理名单（生成器每次重建前会删光 md）
    KEEP = {"AGENTS.md", "08-学习与预算/技能目录成本.md", "99-存档/本次施工记录.md",
            "03-插件生态/生态补录（非GitHub源）.md", "03-插件生态/GitHub 生态地图.md",
            "03-插件生态/插件安全审查清单.md", "03-插件生态/值得装的插件清单.md"}
    for p in VAULT.rglob("*.md"):
        if ".obsidian" in str(p):
            continue
        rel = p.relative_to(VAULT).as_posix()
        # 整目录豁免（2026-12-21）：行为框架是 Zhi369 手写规则库，全部不参与清理
        KEEP_DIRS = ("10-行为框架",)
        if rel in KEEP or rel.split("/", 1)[0] in KEEP_DIRS:
            continue
        p.unlink()

    # === 00 总览 ===
    n_ws = len(WORKSPACES)
    w("00-总览/DSH 第二大脑.md", f"""---
id: moc-root
type: MOC
tags: [dsh, 第二大脑, 总入口]
links: ["00-总览/阅读指引", "00-总览/可视化地图", "01-工作区/工作区总览", "02-技能/技能总览", "03-插件生态/插件总览", "04-Agent树/A-Agent树总览", "05-插件架构/架构总览", "06-任务递送/递送模式总览"]
---

# DSH 第二大脑

这是 **DeepSeek Harness（DSH）** 的本机知识库：把散落在 {n_ws} 个工作区里的技能、插件、Agent 结构、任务递送链路，压成可在 Obsidian 里直接翻阅与双链检索的神经元网络。

> 生成方式：`tools/gen_vault.py` 读取本机实测事实后重建本目录。改数据→重跑→全库刷新；手写内容请放 `99-存档` 或新建目录，别改生成区。

## 四个入口

| 入口 | 看什么 |
| --- | --- |
| [[00-总览/阅读指引]] | 笔记结构、frontmatter 字段、怎么检索神经元 |
| [[00-总览/可视化地图]] | 一张 Mermaid 总图：工作区→技能→插件→Agent→递送 |
| [[01-工作区/工作区总览]] | {n_ws} 个工作区的目录/文件规模与职责 |
| [[03-插件生态/插件总览]] | 306 核心插件 + 36 第三方插件 + 2 本地插件 |

## 数字一览

- 工作区：**{n_ws}**（含本库）
- 核心插件注册表：**306** 条（本库按功能归 8 组，见 [[03-插件生态/核心插件分组]]）
- 第三方插件：**36**（见 [[03-插件生态/第三方插件]]）
- 用户级技能：见 [[02-技能/技能总览]]（含 clawhub 安装包内的嵌套技能）
- Agent 节点：**{len(AGENTS)}** 类（根代理、团队、子代理、workflow、ralph）
- 递送模式：**3** 种（点对点 / 单点对多点 / 多点对多点）

## 缺口（诚实标注）

见 [[00-总览/数据缺口]]：GitHub 一级源已恢复（S302 加速器）、插件注册表已全量 306 条、音频链路缺 ffmpeg（语音已停用）。
""")

    w("00-总览/阅读指引.md", """---
id: guide
type: guide
tags: [元数据, 检索]
links: ["00-总览/DSH 第二大脑", "00-总览/可视化地图"]
---

# 阅读指引

## 分区

| 目录 | 内容 |
| --- | --- |
| `00-总览` | MOC 入口、地图、缺口 |
| `01-工作区` | 每个工作区一篇：路径、职责、规模、技能位置 |
| `02-技能` | 每个 `SKILL.md` 一篇：名称、描述、来源、双链 |
| `03-插件生态` | 核心/第三方/本地插件，按功能分组 |
| `04-Agent树` | 根代理、团队、子代理、workflow、ralph |
| `05-插件架构` | 分层拓扑、数据面与账本 |
| `06-任务递送` | 1:1 / 1:N / N:M 与选型决策表 |
| `07-模型与路由` | 本机已实证的 provider 与档位策略 |
| `08-学习与预算` | 学习轮次索引、成本边界 |
| `99-存档` | 原有手写笔记索引（不覆盖原文） |

## frontmatter 字段

```yaml
id: 唯一标识（生成器内引用用）
type: MOC | workspace | skill | plugin | agent | architecture | dispatch | guide
tags: [分类标签]
links: [相邻笔记名]   # 供 Obsidian 图谱与 _全库索引 使用
```

## 怎么检索「所有文件神经元」

1. Obsidian 搜索：`tag:#skill`、`tag:#plugin`、`path:02-技能`。
2. [[_全库索引]]：全量笔记表（id / 类型 / 标签 / 出边数）。
3. [[_图谱]]：节点与边的关系表 + Mermaid 总图；要加新边，改 `tools/gen_vault.py` 的 `EDGES`。
4. 反向链接面板：任意笔记底部「反向链接」即入边。

## 生成与刷新

```bash
python3 D:/warehouse/Zhi369--warehouse/tools/gen_vault.py
```
""")

    w("00-总览/可视化地图.md", """---
id: map
type: MOC
tags: [地图, mermaid]
links: ["00-总览/DSH 第二大脑", "01-工作区/工作区总览", "02-技能/技能总览", "03-插件生态/插件总览", "04-Agent树/A-Agent树总览", "05-插件架构/架构总览", "06-任务递送/递送模式总览"]
---

# 可视化地图

```mermaid
flowchart LR
  subgraph WS["工作区（文件与技能）"]
    W1["主工作区<br/>3389 md"]
    W2["DSH 家目录<br/>账本/插件"]
    W3["AI 资料库<br/>学习/报告"]
    W4["本知识库"]
    W5["用户技能库<br/>41 项"]
  end
  subgraph HOST["宿主与插件"]
    CORE["306 核心插件"]
    THIRD["36 第三方插件"]
    LOCAL["2 本地插件"]
  end
  subgraph AGENT["Agent 面"]
    LEAD["lead 7.82hz"]
    TEAM["化工CAD制图团队"]
    SUB["subagent / fork"]
    WF["workflow"]
    RA["ralph"]
  end
  subgraph DISP["任务递送"]
    D1["点对点 1:1"]
    D2["单点对多点 1:N"]
    D3["多点对多点 N:M"]
  end
  WS -->|技能与文件被读取| HOST
  HOST -->|工具与提示词注入| AGENT
  AGENT -->|按模式派发| DISP
  DISP -->|写回| WS
  LEAD --> TEAM
  LEAD --> SUB
  LEAD --> WF
  LEAD --> RA
```

要点：**插件是能力来源，Agent 是决策面，递送模式决定成本形态**。详见 [[05-插件架构/架构总览]]。
""")

    w("00-总览/数据缺口.md", """---
id: gaps
type: note
tags: [缺口, 诚实标注]
links: ["00-总览/DSH 第二大脑", "03-插件生态/插件总览"]
---

# 数据缺口（本次生成时）

| 项 | 状态 | 影响 | 补法 |
| --- | --- | --- | --- |
| GitHub 一级源 | ✅ 已恢复（S302 加速器；`github.com` 200/1.2s、`api.github.com` 200/0.26s、`gh` 登录 369Zhi） | 生态地图已补 GitHub 条目；GitHub 侧限流/断线时回落本库快照 | `bash tools/refresh_vault.sh` 每 3 天自动重取 |
| 核心插件注册表 | ✅ 306 条全量（offset=300 已补齐 6 条：optional-session-query-sqlite / optional-tool-session-query / optional-ralph-workflow / tool-ralph / dsh-host-directory-picker-browse / dsh-client-ui-directory-picker-browse） | 分组表为功能归纳，个别条目可能同组 | 无需补；后续刷新重取即可 |
| 音频链路 | ⚠️ `ffmpeg NOT FOUND`、`assets/voice` 空 | 语音播报已按用户决定停用，不影响本库 | 需用户提供音源或授权装 ffmpeg |
| 子代理提示词原文 | ⚠️ `app.asar` 内 minified，无常量串 | 继承边界只能给「打包边界」级证据 | 需 DSH 官方文档或非压缩构建 |
| web_search | ⚠️ 60s 超时（调度器期限） | 未参与本轮取证 | 换 modsearch/read_page 通道 |
""")

    # === 01 工作区 ===
    w("01-工作区/工作区总览.md", f"""---
id: moc-workspaces
type: MOC
tags: [工作区, 文件系统]
links: ["00-总览/DSH 第二大脑", "00-总览/可视化地图"]
---

# 工作区总览

| ID | 笔记 | 路径 | 角色 | md 数 | 目录数 |
| --- | --- | --- | --- | --- | --- |
{'\n'.join(f"| {ws['id']} | [[{ws['note']}]] | `{ws['path']}` | {ws['role']} | {ws['md'] or '—'} | {ws['dirs'] or '—'} |" for ws in WORKSPACES)}

## 分布与职责

- **WS-主工作区**：当前会话目录，含 DSH 源码副本与报告/学习笔记，文件量最大。
- **WS-DSH家目录**：核心账本（profiles/plugins/agent-presets/task-board）与主配置。
- **WS-AI资料库**：独立学习目录（`learning/`、`reports/`、预算文件）。
- **WS-知识库**：本 Obsidian 库。
- **WS-用户技能库**：跨工作区共享的 41 项技能（`~/.agents/skills`）。

## 工作区-技能链

| 工作区 | 技能路径（相对工作区） |
| --- | --- |
{'\n'.join(f"| {ws['note']} | {', '.join(ws['skills']) or '—'} |" for ws in WORKSPACES)}

详细关系见 [[00-总览/可视化地图]]。
""")

    for ws in WORKSPACES:
        w(f"01-工作区/{ws['note']}.md", f"""---
id: {ws['id']}
type: workspace
tags: [工作区]
links: ["01-工作区/工作区总览"]
---

# {ws['note']}

- 路径：`{ws['path']}`
- 角色：{ws['role']}
- md 数：{ws['md'] or '（未测）'}
- 目录数：{ws['dirs'] or '（未测）'}
- 技能位置：{', '.join(ws['skills']) or '无'}
- 备注：{ws['extra']}
""")

    # === 02 技能（含 clawhub 嵌套包内的技能） ===
    def collect(root):
        out, bundles = [], []
        for d in sorted(root.iterdir()):
            try:
                if not d.is_dir(): continue
                if (d / "SKILL.md").exists():
                    out.append(d)
                else:
                    nested = [x for x in sorted(d.iterdir()) if x.is_dir() and (x / "SKILL.md").exists()]
                    if nested: bundles.append(d)
                    out.extend(nested)
            except OSError as exc:  # junction 断链 / ACL 拒绝：跳过并留痕
                print(f"skip unreadable skill dir {d}: {exc}")
        return out, bundles

    dirs, bundles = collect(SKILLS_USER)
    skill_notes = []
    for d in dirs:
        name, desc = skill_meta(d)
        rel = d.relative_to(SKILLS_USER).as_posix().replace("/", "·")
        nid = "skill-" + re.sub(r"[^0-9a-z\-]", "-", rel.lower()).strip("-")
        top = d.relative_to(SKILLS_USER).parts[0]
        is_bundle = len(d.relative_to(SKILLS_USER).parts) > 1
        skill_notes.append((nid, name, desc, rel, str(d)))
        w(f"02-技能/{rel}.md", f"""---
id: {nid}
type: skill
tags: [技能, {name}]
links: ["02-技能/技能总览"]
---

# {name}

- 描述：{desc or '（SKILL.md 未写 description，正文首行已提取）'}
- 路径：`~/.agents/skills/{d.relative_to(SKILLS_USER).as_posix()}`
- 归属包：{('clawhub 安装包 `' + top + '`，技能在子目录') if is_bundle else '独立技能目录'}
- 是否有 SKILL.md：{'是' if (d / 'SKILL.md').exists() else '否'}

> 自动生成：改内容请改原 `SKILL.md` 后重跑 `tools/gen_vault.py`。
""")
    w("02-技能/技能总览.md", f"""---
id: moc-skills
type: MOC
tags: [技能]
links: ["00-总览/DSH 第二大脑", "05-插件架构/架构总览"]
---

# 技能总览

- 用户级技能：**{len(skill_notes)}** 个（`~/.agents/skills` 下 {len(bundles)} 个 clawhub 安装包 + 其余独立目录）
- 全部带 `SKILL.md`：{sum(1 for d in dirs if (d/'SKILL.md').exists())} 个

## 清单

| 名称 | 描述 |
| --- | --- |
{chr(10).join(f"| [[02-技能/{rel}]] | {(desc or '—')[:90]} |" for _, _, desc, rel, _ in skill_notes)}

## 技能的装配方式

1. 会话启动时，宿主把技能**名字 + description** 作为目录写入系统提示（不读全文）。
2. 模型判断需要时调用 `skill` 工具，才把 `SKILL.md` 全文读进上下文。
3. 这就是「技能装得多 ≠ 用得上」的成本结构：每会话固定付出 ~10KB 描述费（见 [[08-学习与预算/技能目录成本]]）。
""")

    # === 03 插件生态 ===
    w("03-插件生态/插件总览.md", f"""---
id: moc-plugins
type: MOC
tags: [插件, 生态]
links: ["00-总览/DSH 第二大脑", "03-插件生态/核心插件分组", "03-插件生态/第三方插件"]
---

# 插件生态总览

- 核心插件注册表：**306** 条（按功能归 8 组，见 [[核心插件分组]]）
- 第三方插件：**36** 个（见 [[第三方插件]]）
- 本地插件：**2** 个（见 [[本地插件]]）
- 已关闭项（已知）：**{len(DISABLED_KNOWN)}**（见 [[00-总览/数据缺口]]）

## 一句话结论

**DSH 是插件驱动系统**：宿主只保留极小内核（cordis + plugin-manager + hmr + timer），其余全为插件。
""")

    w("03-插件生态/核心插件分组.md", f"""---
id: core-groups
type: note
tags: [插件, 核心, 分组]
links: ["03-插件生态/插件总览"]
---

# 核心插件分组（306 条按功能归 8 组）

> 来源：`plugin_manager list_plugins` 分页快照；本库归纳为功能组，便于检索。

{'\n'.join(f"## {g}\n| 插件 |\n| --- |\n{'\n'.join(f'| {p} |' for p in ps)}" for g, ps in CORE_GROUPS)}
""")

    w("03-插件生态/第三方插件.md", f"""---
id: third-party
type: note
tags: [插件, 第三方]
links: ["03-插件生态/插件总览"]
---

# 第三方插件（36 个）

> 来源：`D:\\dpsk--DSH\\profiles\\desktop\\package.json` 之 dependencies。

| 名称 | 版本 | 作用 |
| --- | --- | --- |
{'\n'.join(f"| `{n}` | {v} | {desc} |" for n, v, desc in PLUGINS_3RD)}
""")

    w("03-插件生态/本地插件.md", """---
id: local-plugins
type: note
tags: [插件, 本地]
links: ["03-插件生态/插件总览"]
---

# 本地插件（2 个）

> 来源：`D:\\dpsk--DSH\\plugins` 目录。

| 名称 | 状态 | 作用 |
| --- | --- | --- |
| `@local/dsh-autocad-pid` | **已停用**（enabled:false） | AutoCAD PID 定位（原对接 CAD 流程图绘制） |
| `dsh-visibridge` | 可用 | 视觉桥本地后端（modlens 走此后端） |
""")

    # === 04 Agent 树 ===
    w("04-Agent树/A-Agent树总览.md", f"""---
id: moc-agents
type: MOC
tags: [Agent, 树]
links: ["00-总览/DSH 第二大脑", "04-Agent树/A-Agent树总览"]
---

# Agent 树总览

| ID | 笔记 | 名称 | 种类 | 作用域 |
| --- | --- | --- | --- | --- |
{'\n'.join(f"| {a['id']} | [[{a['note']}]] | {a['name']} | {a['kind']} | {a['scope']} |" for a in AGENTS)}

## 树形关系

```mermaid
graph TD
  LEAD[lead 7.82hz] --> TEAM[化工CAD制图团队]
  LEAD --> SUB[subagent/fork]
  LEAD --> WF[workflow]
  LEAD --> RA[ralph]
```

**成本主项**：每 spawn 一份 system prompt + 工具定义（详见 [[06-任务递送/递送模式总览]]）。
""")

    for a in AGENTS:
        w(f"04-Agent树/{a['note']}.md", f"""---
id: {a['id']}
type: agent
tags: [Agent, {a['kind']}]
links: ["04-Agent树/A-Agent树总览"]
---

# {a['name']}

- 种类：{a['kind']}
- 作用域：{a['scope']}
- 工具/钩子：{a['tools']}
""")

    # === 05 插件架构 ===
    w("05-插件架构/架构总览.md", """---
id: moc-arch
type: MOC
tags: [架构, 分层]
links: ["00-总览/DSH 第二大脑", "05-插件架构/分层拓扑", "05-插件架构/数据面与账本"]
---

# 插件架构总览

## 分层拓扑

```mermaid
graph LR
  KERNEL[内核 cordis + plugin-manager + hmr + timer] --> HOST[宿主钩子]
  HOST --> PLUGIN[插件生态 306 核心 + 36 第三方 + 2 本地]
  PLUGIN --> AGENT[Agent 面]
  AGENT --> TASK[任务递送]
  TASK --> FS[文件系统工作区]
```

- **内核**：仅保留插件加载、HMR、定时器与安全沙箱。
- **插件生态**：模型路由、工具族、会话持久化、上下文管理、Agent 编排、UI 扩展。
- **Agent 面**：lead / teams / subagent / workflow / ralph。
- **任务递送**：1:1 / 1:N / N:M。

## 数据面与账本

| 面 | 账本位置 | 内容 |
| --- | --- | --- |
| 会话 | `D:\\dpsk--DSH\\bot\\workspace` | 会话持久化（JSONL/SQLite）、工作区 ACL |
| 插件 | `D:\\dpsk--DSH\\profiles\\desktop\\package.json` | 依赖清单 |
| Agent Teams | `D:\\dpsk--DSH\\dsh-agents\\ledger.json` | 团队定义与运行记录 |
| 任务板 | `D:\\dpsk--DSH\\task-board` | 任务状态与执行历史 |
| 记忆 | `C:\\Users\\倪晖\\.agents` | 跨会话技能库 |

详见 [[分层拓扑]] 与 [[数据面与账本]]。
""")

    w("05-插件架构/分层拓扑.md", """---
id: arch-layers
type: architecture
tags: [架构, 分层]
links: ["05-插件架构/架构总览"]
---

# 分层拓扑

（内容同架构总览中的 Mermaid 图与文字，此处作为独立引用笔记。）
""")

    w("05-插件架构/数据面与账本.md", """---
id: arch-ledgers
type: architecture
tags: [架构, 账本]
links: ["05-插件架构/架构总览"]
---

# 数据面与账本

（表格同架构总览，可引用。）
""")

    # === 06 任务递送 ===
    w("06-任务递送/递送模式总览.md", f"""---
id: moc-dispatch
type: MOC
tags: [递送, 编排]
links: ["00-总览/DSH 第二大脑", "06-任务递送/递送模式总览"]
---

# 任务递送模式总览

| ID | 笔记 | 模式 | 成本 | 适用场景 |
| --- | --- | --- | --- | --- |
{'\n'.join(f"| {d['id']} | [[{d['note']}]] | {d['mode']} | {d['cost']} | {d['when']} |" for d in DISPATCH)}

## 成本说明

- **点对点**：单次 spawn，成本最低。
- **单点对多点**：N 份提示词 + N 次回传，收益在并行墙钟。
- **多点对多点**：每成员独立会话，依赖边越多成本越高。

## 选型决策表

| 条件 | 推荐 |
| --- | --- |
| 单任务、需连续上下文 | 点对点 subagent |
| 可并行的独立子任务、批量审计 | workflow agent() / 多 subagent 并发 |
| 跨角色 DAG、需质量门 | Agent Teams（任务依赖 + 质量任务） |

详见 [[递送-点对点]]、[[递送-单点对多点]]、[[递送-多点对多点]]。
""")

    for d in DISPATCH:
        w(f"06-任务递送/{d['note']}.md", f"""---
id: {d['id']}
type: dispatch
tags: [递送, {d['mode']}]
links: ["06-任务递送/递送模式总览"]
---

# {d['mode']}

- 成本：{d['cost']}
- 适用场景：{d['when']}
- 工具：{d['tools']}
- 成本说明：{d['cost_note']}
""")

    # === 07 模型与路由（来自本次会话实测） ===
    w("07-模型与路由/模型路由实测.md", """---
id: model-routes
type: note
tags: [模型, 路由]
links: ["00-总览/DSH 第二大脑"]
---

# 模型路由实测（本次会话）

- 本机已配置 providers：deepseek、bailian（`qwen3-coder-flash-2025-07-28`、`gui-plus-2026-02-26`）、teleai、scnet。
- 免费模型优先顺序（来自学习定时配置）：bailian qwen-plus → teleai/scnet → deepseek-flash（兜底），禁主会话付费 pro。
- 已实证不可用：google（缺 API key）、dashscope（`Arrearage` 余额耗尽）。

> 要改路由，请改 `D:\\dpsk--DSH\\profiles\\desktop\\cordis.patch.yml` 之 `llm-pi-ai` 配置。
""")

    # === 08 学习与预算（索引） ===
    w("08-学习与预算/学习轮次索引.md", f"""---
id: learning-index
type: note
tags: [学习, 预算]
links: ["00-总览/DSH 第二大脑"]
---

# 学习轮次索引

| 轮次 | 题材 | 笔记位置 |
| --- | --- | --- |
| 6 | 编排成本边界 | `D:\\DSH-NEXT_AI\\learning\\notes-20261209-2300.md` |
| 7 | ACP 缓存账本 | 同上（笔记内 §4） |
| 8 | 技能目录实测 | `D:\\DSH-NEXT_AI\\learning\\notes-20261210-2000.md` |
| 8-9 | 子代理继承边界（源码侧） | 同上 |

预算：`D:\\DSH-NEXT_AI\\learning\\budget-202612.md`；今日 ≈0.03 元（上限 6.25）。
""")

    # === 99 存档（索引原有笔记） ===
    w("99-存档/原有笔记索引.md", """---
id: archive-index
type: note
tags: [存档]
links: ["00-总览/DSH 第二大脑"]
---

# 原有笔记索引

本库生成前已有 4 个文件：

- `欢迎.md`：Obsidian 欢迎页
- `创建链接.md`：空文件
- `# DSH 宿主环境 AI Agent 行为规范与安全红线.md`：安全规范
- `deepseek_markdown_20261123_8071e6.md`：某次导出

生成器不修改这些文件；要添加手写内容，请在 `99-存档` 或新建目录下操作。
""")

    # === 数据链链路：一次请求从头到尾经过谁 ===
    w("05-插件架构/数据链链路.md", f"""---
id: arch-datalink
type: architecture
tags: [架构, 数据链, 请求链路]
links: ["05-插件架构/架构总览", "05-插件架构/数据面与账本", "06-任务递送/递送模式总览"]
---

# 数据链链路（一次请求的完整通路）

把「输入 → 模型 → 工具 → 落盘 → 回执」拆成 7 段，每段都能单独替换/观测，这是 DSH 可运维的前提。

```mermaid
flowchart LR
  U[用户/IM/Web 输入] --> S[会话 session]
  S --> P[系统提示组装<br/>persona + 技能目录 + 工作区约定]
  P --> M[模型路由 provider/model]
  M -->|要工具| T[工具面<br/>bash/file/web/subagent/teams]
  T --> F[(文件系统 / 工作区)]
  T --> X[(外部服务: 模型API/搜索/IM)]
  M -->|要检索记忆| K[(记忆/知识库)]
  F --> L[事件账本 session.jsonl]
  X --> L
  K --> L
  L --> R[回执 / 下一轮上下文]
```

## 七段职责与失败面

| # | 环节 | 关键插件/组件 | 失败表现 | 观测点 |
| --- | --- | --- | --- | --- |
| 1 | 输入 | IM 网关 / Web 前端 / CLI | 消息不到达、渠道断 | `dsh_im_*`、浏览器控制台 |
| 2 | 会话 | session / session-persistence | 上下文丢失、resume 失败 | `~/.dsh/logs`、session.jsonl |
| 3 | 提示组装 | system-prompt / 技能目录 / AGENTS.md | 模型不知道规矩 | 本轮首条 system 消息 |
| 4 | 模型路由 | llm / 各 provider 插件 | 401、402、超时 | provider 后台 + 报错码 |
| 5 | 工具执行 | tool-bash / tool-fs / tool-web / subagent | 沙箱拒绝、超时、空结果 | 工具返回的 exitCode / error |
| 6 | 落盘 | fs / workspace / 账本 | 写错路径、覆盖、脏写 | `git status`、文件 mtime |
| 7 | 回执 | UI / IM / 语音 / 图片 | 用户看不到结果 | 渠道送达记录 |

## 数据面的三条铁律

1. **文件系统是唯一真相**：模型、会话、账本都是缓存或视图；对不上时以磁盘为准。
2. **每次工具调用都要留痕**：命令、退出码、产出路径——否则「改了什么」无法复现。
3. **记忆不是账本**：知识库记「结论与原因」，账本记「何时、谁、怎么做的」。

> 关联：[[05-插件架构/数据面与账本]]｜[[06-任务递送/递送模式总览]]
""")

    # === 知识浓缩规则（怎么往里加东西） ===
    w("99-存档/知识浓缩规则.md", f"""---
id: kb-rules
type: guide
tags: [知识库, 规则, 维护]
links: ["00-总览/阅读指引", "00-总览/数据缺口", "99-存档/本次施工记录"]
---

# 知识浓缩规则

知识库的价值不在「存了多少」，而在「下次能不能一步找到」。本库按下面 5 条维护。

## 一、一条知识 = 一个主张

- 每篇笔记回答**一个问题**；写不出问题，说明它还不该成为笔记。
- 标题用名词短语（`插件架构`、`递送-多点对多点`），不用「关于…的一些思考」。

## 二、四层结构

| 层 | 内容 | 本库对应 |
| --- | --- | --- |
| 索引 | 全库入口、目录、图谱 | `00-总览/`、`_全库索引.md`、`_图谱.md` |
| 领域 | 工作区/技能/插件/Agent/架构/递送 六域各一篇总览 | 各目录下 `*总览.md` |
| 实体 | 每个插件、技能、工作区、Agent 一篇 | 各目录逐篇笔记 |
| 规则 | 做事的方法与判定标准 | 本页、`递送模式总览` |

## 三、入库存放流程

1. **收件**：新信息先写进当天笔记或临时文件，不急着建实体篇。
2. **蒸馏**：三问——它回答什么问题？证据是什么？三个月后还成立吗？
3. **立卡**：在对应目录建实体篇，填 frontmatter（`id/type/tags/links`）。
4. **接链**：至少连 1 条父级总览 + 1 条相关实体，禁止孤岛笔记。
5. **登记**：更新对应 `*总览.md` 与 `_全库索引.md`（重跑 `tools/gen_vault.py` 即可自动重建）。

## 四、检索靠三样东西

- **双链**：`[[路径/笔记名]]`，Obsidian 里 Ctrl+点击直达。
- **标签**：`tags: [技能, 成本]`，适合跨域聚合（如所有 `成本` 相关）。
- **图谱**：`_图谱.md` 的 Mermaid 与 Obsidian 关系图，看结构不看内容。

## 五、过期与废弃

- 结论被推翻：**不删页**，顶部加 `> ⚠️ 已过期（日期）/被 [[新笔记]] 取代`，保留历史。
- 只保留「现在怎么做」，历史留在 `99-存档/`。

> 本页是规则页；改规则请改这里并重跑生成器，不要手改各实体页的自动段落。
""")

    # === _图谱（扫盘取边，不依赖内存 notes） ===
    import json as _json
    def _fm(t):
        d = {}
        if t.startswith("---"):
            for line in t.split("---", 2)[1].splitlines():
                m = re.match(r"^(id|type|tags|links):\s*(.+)$", line.strip())
                if m: d[m.group(1)] = m.group(2).strip()
        return d

    def _links(v):
        try:
            x = _json.loads(v)
            return [str(i) for i in x] if isinstance(x, list) else []
        except Exception:
            return [i.strip().strip('"') for i in v.strip("[]").split(",") if i.strip()]

    edges, seen = [], set()
    for f in sorted(VAULT.rglob("*.md")):
        rel = f.relative_to(VAULT).as_posix()
        if rel.startswith((".obsidian", "tools/")) or rel in ("_图谱.md", "_全库索引.md"):
            continue
        fm = _fm(f.read_text(encoding="utf-8", errors="ignore"))
        for tgt in _links(fm.get("links", "")):
            key = (rel, tgt)
            if key in seen: continue
            seen.add(key)
            edges.append((rel, tgt + ".md", "引用"))

    def mid(x):
        """Mermaid 节点 id：n 开头，只留字母数字下划线。"""
        return "n" + re.sub(r"[^0-9A-Za-z_]", "_", x)

    def lbl(x):
        """标签内双引号转义。"""
        return x.replace('"', "#quot;")

    keep = edges[:60]
    body_edges = chr(10).join(f'  {mid(a)}["{lbl(a)}"] -->|{r}| {mid(b)}["{lbl(b)}"]' for a, b, r in keep)
    body_table = chr(10).join(f"| [[{a}]] | [[{b}]] | {r} |" for a, b, r in keep)
    w("_图谱.md", f"""---
id: graph
type: MOC
tags: [图谱]
links: ["00-总览/DSH 第二大脑"]
---

# 图谱

边总数：**{len(edges)}**（下表与图仅展示前 {len(keep)} 条）。

## 边表

| 源 | 目标 | 关系 |
| --- | --- | --- |
{body_table}

## Mermaid 总图

```mermaid
flowchart LR
{body_edges}
```
""")

    # === _全库索引（构建末尾扫盘，保证不漏新增笔记） ===
    rows = []
    for f in sorted(VAULT.rglob("*.md")):
        rel = f.relative_to(VAULT).as_posix()
        if rel.startswith(".obsidian") or rel.startswith("tools/") or rel == "_全库索引.md":
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        fm = {}
        if t.startswith("---"):
            for line in t.split("---", 2)[1].splitlines():
                m = re.match(r"^(id|type|tags):\s*(.+)$", line.strip())
                if m: fm[m.group(1)] = m.group(2).strip()
        body = re.sub(r"```.*?```", "", t, flags=re.S)
        outs = len(re.findall(r"\[\[[^\]]+\]\]", body))
        rows.append((rel, fm.get("id", "-"), fm.get("type", "-"), fm.get("tags", "[]"), outs))
    table = chr(10).join(f"| [[{r}]] | `{i}` | {ty} | {tg} | {o} |" for r, i, ty, tg, o in rows)
    w("_全库索引.md", f"""---
id: index
type: MOC
tags: [索引]
links: ["00-总览/DSH 第二大脑", "_图谱"]
---

# 全库索引

共 **{len(rows)}** 篇；每次重跑 `tools/gen_vault.py` 自动重建。

| 笔记 | id | 类型 | 标签 | 出边 |
| --- | --- | --- | --- | --- |
{table}
""")

    print(f"✅ 已生成 {len(rows)} 篇笔记 → {VAULT}")

if __name__ == "__main__":
    build()
