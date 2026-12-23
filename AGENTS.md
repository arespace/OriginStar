# OriginStar — Agent 协作约定

## 团队与分工

| Agent | 定位 | 使用时机 |
|---|---|---|
| DSH（DeepSeek Harness） | 默认主力、协调者 | 拆解、实现、测试、文档、汇报；大部分任务都在这里 |
| Claude | 第二实现手 / 独立第二意见 | 需要并行实现、或 DSH 卡住时；重要审查用 Opus 5.6，日常用 Sonnet/Haiku |
| Trae | 常规独立 Review | 每个任务完成后的独立检查 |
| Codex | 按需升级（较贵，慎用） | 仅：疑难 bug、关键改动最终评审、单个高价值攻坚、视觉/GUI 问题；先 `gpt-6-luna` |

升级顺序：DSH → Claude（Sonnet/Haiku）→ Codex（luna → gpt-6.2-sol）。每个任务最多 1 次 Codex 调用（高危最多 2 次）。

## 协作规则

1. **一个任务一个 worktree**：不要多个 Agent 同时改同一个目录；并行任务用独立 worktree/分支。
2. **先读后写**：改代码前先读 `README.md`、本文件和目标文件。
3. **提交要求**：完成后跑测试/验收命令，`git add` 并 commit（提交信息写清楚），并在报告中给出分支名、提交哈希、改过的文件、验证结果。
4. **汇报**：由 Orca orchestration 启动的 worker，完成后发送 `worker_done` 汇报（含结论与证据）；不要修改任务范围之外的文件。
5. **Review 分离**：实现者不负责最终审查；常规 review 交给 Trae，关键改动可交给 Claude/Codex 做独立审查。
6. **成本纪律**：默认用 DSH 的 DeepSeek-V4.1-Flash；难任务才切 V4-Pro；Codex 必须显式指定且从便宜档开始。

## 常用命令

```powershell
# 看状态
orca worktree ps --json
orca agent list --json

# 新建独立工作区并启动 Agent
orca worktree create --name <task> --no-parent --agent dsh --prompt "..." --json
orca worktree create --name <task> --no-parent --agent claude --prompt "..." --json
orca worktree create --name <task> --no-parent --agent trae --prompt "..." --json
```
