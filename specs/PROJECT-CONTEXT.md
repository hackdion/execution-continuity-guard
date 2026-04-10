# PROJECT-CONTEXT

## 项目定位

本仓库是一个单技能开源仓库，当前唯一业务对象为 `execution-continuity-guard`（中文名：`防停摆`）。

该技能面向 AI 多步骤执行流程，目标不是完成业务实现，而是约束执行链条持续推进，避免停在状态同步、错误分支、未衔接 review 或缺乏验证证据的伪完成状态。

## 当前代码与资产事实

- 主技能文件：`skills/execution-continuity-guard/SKILL.md`
- 引用资料：`skills/execution-continuity-guard/references/`
- 轻量校验脚本：`scripts/validate_execution_continuity_guard.py`
- 契约测试：`tests/test_execution_continuity_guard_skill.py`
- 历史设计文档：`docs/superpowers/specs/2026-04-10-防停摆-设计文档.md`
- 历史实现计划：`docs/superpowers/plans/2026-04-10-防停摆-实现计划.md`

## 当前边界

- 仓库不包含应用前后端、数据库或部署产物
- 仓库当前以 Markdown + Python 校验脚本 + pytest 测试为主
- 当前只维护单个技能，不再承载其他技能集合

## 当前整理目标

通过 SpecForge 项目级文档，把这个仓库整理为一个结构清晰、边界明确、可持续演进的单技能项目。`specs/` 下文档作为当前仓库的基线说明，后续优先以这些文档为准。
