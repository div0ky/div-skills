# Runtime routing

Use the tools actually exposed in the current session; names may have an MCP prefix. Inspect their current schemas rather than assuming the examples below are exact API signatures.

## T3 Code

1. Call `orchestrator_capabilities` for the live provider/model catalog, inherited options, and orchestration features. If absent from discovery, make one bounded direct attempt at the known tool name before concluding it is unavailable.
2. Prefer native agents only for same-provider work when they support the chosen model and no model options are requested or inherited. Use `delegate_task` for cross-provider work, unsupported native models, any requested/inherited model options, explicitly T3-owned child tasks, and `isolation: "worktree"`.
3. Pass exact supported settings through `target.options`, not just in prose. Options inherit only for the same provider instance and model. Do not translate unsupported settings to approximate ones silently. Verify the returned provider, model, and options.
4. Use a self-contained `task` and `mode: "async"` for long work. Retain `taskId` and `childThreadId`, but manage the task with `taskId`. Use a distinct `clientRequestId` for each logical launch or review round; reuse it only to retry that same launch.
5. Async completion wakes the parent. Do useful independent work, or yield when all remaining work depends on children. Do not poll in a loop or spawn watchers. Use `task_status` when a result is needed during the turn or when recovering a run.
6. A timeout from `mode: "wait"` does not cancel the child. Preserve the handle and inspect it before any retry. `hasPendingChildRuns` and `workState` matter: a completed turn with live nested work is not a completed task.
7. Questions and approvals are different. Read a pending question in the backing child thread before answering it within your authority. A pending approval grants the coordinator no additional authority; leave it with the existing approval holder.
8. For every delegated review round, call `delegate_task` again with the full review brief and previous disposition. Do not send a new round to `childThreadId` with `t3_thread_send`.
9. Use `task_cancel` to stop owned child work. Do not use `t3_thread_launch` or `create_threads` for subagents: those create top-level conversations.

When the host explicitly documents an ACP transport fallback, use it only as documented. Do not invent another CLI transport or start a new Codex/Claude session to bypass missing tools.

## Native Codex agents

- Use available spawn, message, wait, and interrupt tools according to their current documentation. Parent history can bias independent work: prefer a fresh context with a self-contained brief when the API supports it.
- Respect the current concurrency cap, including the coordinator. Queue additional items until slots are available.
- Native workers may share the working directory. Explicit write scopes are essential; native delegation does not create worktree isolation by itself.
- If model options or isolation cannot be honored, use a capable host adapter or report the limitation. Do not pretend a setting in the task prompt configures the runtime.
- Retain IDs and results. Wait using the native wait mechanism and interrupt owned agents on cancellation. A message announcing completion is not a substitute for inspecting required artifacts.

## Recoverable state

Use a small record of the actual run rather than a second task framework. For example:

```json
{
  "name": "route-audit",
  "objective": "Audit the requested routes for missing authorization",
  "constraints": ["Read only; no production calls"],
  "acceptance": ["Every inventoried route accounted for", "Findings independently checked"],
  "limits": {"concurrency": 3, "maxRounds": 3},
  "items": [
    {
      "id": "route-1",
      "input": "src/routes/example.ts",
      "stage": "audit",
      "status": "pending",
      "dependsOn": [],
      "taskId": null,
      "round": 0,
      "artifact": null
    }
  ]
}
```

Extend only with facts needed for recovery, such as provider identity, input revision, review result, or a cancellation request. Update after task launches and result reconciliation; write atomically when using a file. A state file is a checkpoint for the coordinator, not a background executor. Interrupted launches or external mutations still require inspection before retry.
