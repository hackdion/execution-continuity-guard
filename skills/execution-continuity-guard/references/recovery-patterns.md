# Recovery Patterns

## 分支漂移
- 重新检查 `git branch --show-current`
- 确认目标工作分支
- 切回真实工作分支后再继续

## 代理额度占满
- 列出当前仍有后续任务的代理
- 关闭无后续任务的代理
- 释放额度后再派发新的 reviewer 或 worker

## review 已返回但未衔接
- 先读取 findings
- 判断是否进入 fix
- fix 后立即验证
- 验证后再进入下一个 task

## 没有新验证证据
- 不得宣称推进完成
- 必须先补运行结果、review 结果或脚本输出
