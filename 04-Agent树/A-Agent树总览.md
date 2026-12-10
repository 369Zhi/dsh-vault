---
id: moc-agents
type: MOC
tags: [Agent, 树]
links: ["00-总览/DSH 第二大脑", "04-Agent树/A-Agent树总览"]
---

# Agent 树总览

| ID | 笔记 | 名称 | 种类 | 作用域 |
| --- | --- | --- | --- | --- |
| agent-lead | [[A-Lead-7.82hz]] | lead（7.82hz） | 根代理 | 本会话主代理：调度、收尾、面向 zhi369 |
| agent-cad | [[A-化工CAD制图团队]] | 化工CAD制图 / cad | Agent Teams 团队 | 对接 AutoCAD 绘制工艺流程图 |
| agent-sub | [[A-子代理]] | subagent / subagent_fork | 临时子代理 | 独立上下文完成单任务，回报结果 |
| agent-workflow | [[A-Workflow]] | workflow（JS 编排） | 脚本化编排 | 批量 fan-out、阶段化流水线 |
| agent-ralph | [[A-Ralph]] | ralph（新鲜轮次） | 迭代循环 | 同一目标多轮新代理，工作区即记忆 |

## 树形关系

```mermaid
graph TD
  LEAD[lead 7.82hz] --> TEAM[化工CAD制图团队]
  LEAD --> SUB[subagent/fork]
  LEAD --> WF[workflow]
  LEAD --> RA[ralph]
```

**成本主项**：每 spawn 一份 system prompt + 工具定义（详见 [[06-任务递送/递送模式总览]]）。
