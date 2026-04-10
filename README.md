# 防停摆-技能

单技能仓库，仅包含 `execution-continuity-guard`（中文名：`防停摆`）。

这个技能用于约束 AI 在多步骤任务中的推进纪律，重点处理这些常见失速场景：

- 停在状态汇报，没有继续执行
- 子任务或 review 已返回，但没有衔接下一步
- 分支、工作区状态与口头叙述脱节
- 没有新验证证据，却误判为“已继续推进”

## 仓库结构

```text
specs/
docs/
  superpowers/
    specs/
    plans/
scripts/
skills/
tests/
```

## 环境要求

- Python 3.10+

安装依赖：

```bash
python3 -m pip install -r requirements.txt
```

## 如何验证

运行完整测试：

```bash
python3 -m pytest -q
```

运行独立校验脚本：

```bash
python3 scripts/validate_execution_continuity_guard.py
```

## 开源说明

- 本仓库默认使用 Apache License 2.0。
- 文档与测试已去除本机绝对路径依赖，适合直接 clone 后验证。
- 第三方代码与侵权风险排查流程见 [`THIRD_PARTY_AUDIT.md`](THIRD_PARTY_AUDIT.md)。
