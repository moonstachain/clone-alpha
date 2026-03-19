# CTS-001 Clone 自我介绍页

## Task Meta

- Task ID: `CTS-001`
- Clone ID: `clone-alpha`
- Workflow Chain: `WF-003 + WF-001`
- Status: `approved_for_local_execution`
- Prepared By: `Codex local simulation for Phase 1`

## Goal

在 `clone-alpha` 仓库中创建一个 `README.md`，明确说明 Alpha工作站是什么、运营者是谁、治理成熟度多少、关联的飞书 Base 当前状态是什么。

## Inputs

- `CLONE-INIT.md`
- `governance-dashboard.md`
- `clone-state/clone-registry.json`
- `TS-V2-PHASE1` spec

## Deliverables

- `README.md`
- `runs/2026-03-19/CTS-001/execution-report.json`
- `runs/2026-03-19/CTS-001/closure.md`
- `runs/2026-03-19/CTS-001/feishu-task-tracking.payload.json`

## Execution Steps

1. Read clone identity and governance facts from local canonical files.
2. Create `README.md` with identity, operator, maturity, and Feishu status.
3. Archive the task execution result under `runs/2026-03-19/CTS-001/`.
4. Prepare one Feishu `clone_task_tracking` payload locally without applying it.
5. Return evidence for later Claude review.

## Acceptance

- `README.md` exists and reflects clone facts consistently.
- Archive directory exists with one JSON report and one Markdown closure summary.
- Feishu task tracking payload exists locally.
- No external system is falsely marked as completed.

## Verification

- Artifact check: all listed deliverables exist.
- Goal check: README clearly states clone identity, operator, maturity, and Feishu blocker state.

## Human Boundary

- Approving real Feishu writes
- Running a real Claude cross-session review
- Creating the GitHub repo and posting feedback issue

## Task Spec "最后一步"标准

1. 是否更新 `CLONE-INIT.md`: 否，本轮不改启动记忆正文，只保留现有占位并通过外部 blocker 说明状态。
2. 是否更新飞书总控或其他 mirror: 是，先本地生成 `feishu-task-tracking.payload.json`，真实写表待授权。
3. 失败时是否输出兜底文件: 是，`runs/2026-03-19/TS-V2-PHASE1/phase1-partial-result.json`。
4. 最终回传什么 evidence 给 Claude: `README.md`、`runs/2026-03-19/CTS-001/closure.md`、`clone-state/heartbeat.json`、`phase1-partial-result.json`。
