from pathlib import Path

import pytest


def _section(text: str, heading: str) -> str:
    marker = f"## {heading}\n"
    assert marker in text
    tail = text.split(marker, 1)[1]
    return tail.split("\n## ", 1)[0]


def test_skill_file_declares_guard_identity_and_core_rules():
    text = Path("skills/execution-continuity-guard/SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\nname: execution-continuity-guard\n")
    assert (
        "description: Use when executing multi-step work where progress can stall between tasks, reviews, or agent handoffs"
        in text
    )
    assert "真实状态优先" in text
    assert "子任务回传后必须衔接下一步" in text
    assert "无 blocker 不停汇报" in text
    assert "旧执行单元及时回收" in text


def test_validator_reads_skill_and_reference_files():
    from scripts.validate_execution_continuity_guard import REQUIRED_FILES

    assert REQUIRED_FILES == [
        "skills/execution-continuity-guard/SKILL.md",
        "skills/execution-continuity-guard/references/trigger-checklist.md",
        "skills/execution-continuity-guard/references/recovery-patterns.md",
    ]


def test_validator_reports_current_repo_files_and_success_output(capsys):
    from scripts.validate_execution_continuity_guard import main, missing_files

    assert missing_files() == []

    main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "execution continuity guard files verified"


def test_validator_uses_repo_root_not_cwd(tmp_path):
    import subprocess
    import sys

    script_path = Path(__file__).resolve().parents[1] / "scripts" / "validate_execution_continuity_guard.py"
    result = subprocess.run(
        [
            sys.executable,
            str(script_path),
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert result.stdout.strip() == "execution continuity guard files verified"


def test_skill_file_declares_required_inputs_and_outputs():
    text = Path("skills/execution-continuity-guard/SKILL.md").read_text(encoding="utf-8")
    inputs = _section(text, "Required Inputs")
    outputs = _section(text, "Required Output")

    assert "当前分支与工作区状态" in inputs
    assert "当前 task 的最近一次结果" in inputs
    assert "当前明确的下一步" in inputs

    assert "当前真实状态摘要" in outputs
    assert "识别到的停摆风险" in outputs
    assert "已采取的恢复动作" in outputs
    assert "当前明确的下一步" in outputs


def test_trigger_checklist_covers_state_checks_and_is_referenced():
    skill_text = Path("skills/execution-continuity-guard/SKILL.md").read_text(encoding="utf-8")
    checklist_text = Path("skills/execution-continuity-guard/references/trigger-checklist.md").read_text(
        encoding="utf-8"
    )

    assert "references/trigger-checklist.md" in skill_text
    assert "必须先执行 `references/trigger-checklist.md` 中的检查" in skill_text
    assert "分支检查" in checklist_text
    assert "当前 HEAD 是否包含最近一次任务提交" in checklist_text
    assert "工作区检查" in checklist_text
    assert "是否存在未预期改动" in checklist_text
    assert "下一步动作检查" in checklist_text
    assert "是否存在未处理 reviewer finding" in checklist_text
    assert "是否存在已完成但未关闭的子代理" in checklist_text
    assert "验证证据检查" in checklist_text
    assert "如果没有，是否只是重复口头说明" in checklist_text


def test_recovery_patterns_cover_common_stall_modes():
    skill_text = Path("skills/execution-continuity-guard/SKILL.md").read_text(encoding="utf-8")
    recovery_text = Path("skills/execution-continuity-guard/references/recovery-patterns.md").read_text(
        encoding="utf-8"
    )

    assert "references/recovery-patterns.md" in skill_text
    branch_drift = _section(recovery_text, "分支漂移")
    quota_full = _section(recovery_text, "代理额度占满")
    review_returned = _section(recovery_text, "review 已返回但未衔接")
    no_new_evidence = _section(recovery_text, "没有新验证证据")

    assert "git branch --show-current" in branch_drift
    assert "切回真实工作分支后再继续" in branch_drift

    assert "关闭无后续任务的代理" in quota_full
    assert "释放额度后再派发新的 reviewer 或 worker" in quota_full

    assert "先读取 findings" in review_returned
    assert "fix 后立即验证" in review_returned

    assert "不得宣称推进完成" in no_new_evidence
    assert "必须先补运行结果、review 结果或脚本输出" in no_new_evidence
