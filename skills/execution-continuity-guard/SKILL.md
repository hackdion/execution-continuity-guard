---
name: execution-continuity-guard
description: Use when executing multi-step work where progress can stall between tasks, reviews, or agent handoffs
---

# Execution Continuity Guard

## Core Rules
- 真实状态优先
- 无 blocker 不停汇报
- 子任务回传后必须衔接下一步
- 旧执行单元及时回收

## Required Inputs
- 当前分支与工作区状态
- 当前 task 的最近一次结果
- 当前明确的下一步

## Required Output
- 当前真实状态摘要
- 识别到的停摆风险
- 已采取的恢复动作
- 当前明确的下一步

## References
- 触发前检查：`references/trigger-checklist.md`
- 触发该技能时，必须先执行 `references/trigger-checklist.md` 中的检查。
- 恢复模式：`references/recovery-patterns.md`
