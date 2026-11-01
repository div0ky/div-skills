---
name: workflow
description: Orchestrate a task as a dynamic multi-agent workflow with parallel work, dependent stages, independent verification, bounded iteration, and resumable progress. Use when the user asks to use a workflow, fan out work, run a pipeline, or coordinate a substantial task with multiple agents. Does not refer to GitHub Actions or business-process documentation.
---

# Workflow

Turn the user's task into a small, task-specific orchestration plan, then execute it with the current host's agent tools. Preserve the original objective, scope, constraints, and completion criteria across every stage. This skill supplies orchestration instructions; it does not install Claude Code's Workflow engine or promise its JavaScript API, progress UI, replay guarantees, or token accounting.

## Choose the shape

Read the relevant instructions and enough source material to identify the work before assigning it. Choose only the stages the task needs:

- **Fan out and synthesize:** divide an inventory into independent chunks, process them concurrently, then reconcile all results.
- **Pipeline:** pass each item's output to its next stage; independent items may progress concurrently.
- **Independent verification:** give a fresh reviewer the acceptance criteria and raw evidence needed to challenge a result. Resolve disagreements against evidence, not a vote.
- **Generate and filter:** produce alternatives independently, evaluate against an explicit rubric, then retain supported choices.
- **Bounded iteration:** run a check, address verified failures within scope, and repeat until acceptance or a stopping condition.

Combine shapes where useful. A small task can use one worker and one check; do not turn every request into a panel. Do not create a persistent goal, recurring schedule, new top-level conversation, or external artifact unless the user requests it or the task requires it.

## Establish the contract

Briefly state the intended stages and start work without another approval when already authorized. If the user requested a plan or read-only investigation, honor that boundary. A workflow request permits delegation within the task, not broader edits, publication, or deployment. Never deploy to production without explicit user approval.

Record:

- Objective, allowed actions, excluded areas, and acceptance criteria.
- Work inventory with stable item IDs and the dependencies between stages.
- Agent roles, write ownership or isolation, and the maximum useful concurrency allowed by the host.
- A finite round limit for iterative work and what counts as progress. Default to at most three repair rounds and stop earlier after two rounds without measurable progress; use a user's limits instead when supplied.
- Known model, time, cost, or token constraints. Do not claim a hard budget is enforced unless the runtime actually enforces it.

For a short run, keep this in the host's plan tool. For a multi-stage run that needs recovery, create a compact state file in a task-specific working directory, such as `.workflow/<run-name>/state.json`, respecting repository and write restrictions. Keep transient state out of commits unless requested. Record only relevant context, never credentials.

## Select the runtime

Discover current agent capabilities before assuming tools or model names. Read [references/runtimes.md](references/runtimes.md) for host-specific routing and lifecycle rules.

Prefer the existing runtime over building a runner, adding dependencies, invoking nested CLIs, or using shell processes as agents. Use T3-owned child tasks when required for model options, cross-provider work, or isolated worktrees. Otherwise native Codex agents are sufficient when available. If neither is available, say so and execute sequentially if that still satisfies the request; never report parallel or independent work that did not occur.

In a code-mode host, JavaScript may coordinate independent tool calls and process their results using the documented tools. Await all launched calls before a cell exits. Keep task handles in recoverable state; do not rely on local JavaScript variables surviving interruption. A saved script is a host-specific recipe, not a portable standalone workflow engine.

## Run the stages

Give each worker a self-contained brief containing:

1. Its exact item or question, relevant source paths, and dependency outputs.
2. The original constraints and its explicit read/write scope. Use read-only workers for research and review.
3. Acceptance criteria, required evidence, and the checks it should run.
4. A requested result shape: item ID, outcome (`complete`, `partial`, `blocked`, or `failed`), findings or changes, evidence, checks, and unresolved issues. Request JSON only when downstream processing benefits; validate it before use.

Send the minimum context needed, not the entire parent conversation. For independent reasoning, do not seed a worker with another worker's conclusions before its first pass. Reviewers may inspect the proposed result afterward and must have access to raw evidence.

Assign disjoint write ownership. When edits overlap or callers must change together, use one owner for that unit or separate worktrees and integrate serially. A worktree starts from a commit, so uncommitted parent edits are not automatically available. Explicitly pass needed context or finish the prerequisite before delegation. Do not silently commit the parent's changes to make delegation easier.

Launch ready, independent units up to the concurrency limit. Start dependent work only after verifying its prerequisites succeeded. Retain every returned task or agent ID immediately. Keep user progress concise and update the state when a stage starts or finishes.

Treat tool failures, missing artifacts, invalid structured results, and incomplete worker answers as unresolved items. Never filter them out and call the run complete. Retry only when justified and within the round limit; inspect existing task state before retrying an ambiguous launch so the same work does not run twice.

For review and repair loops, establish the failure from evidence, make the authorized correction, run relevant checks, and use a fresh review round when needed. A new review must include the original brief, previous findings, their disposition, and unresolved objections. Stop on acceptance, the round limit, repeated lack of progress, a necessary user decision, or unavailable prerequisites. Report the precise reason and remaining work.

## Reconcile and finish

The coordinator owns completeness and integration:

- Account for every inventory item, including failed, skipped, and blocked items.
- Inspect actual changes and artifacts; worker summaries alone are not proof.
- Resolve contradictory findings and deduplicate supported ones without losing distinct issues.
- Integrate authorized edits serially, preserve unrelated changes, and run checks appropriate to the combined result.
- Confirm no owned child work remains active before declaring completion. If background work remains, report it as pending and preserve its handle.

Return one concise result: outcome, useful artifacts or changes, verification evidence, and remaining limits. Distinguish local work, committed work, published work, merged work, and deployed behavior. If the task calls for a reusable workflow, retain the task-specific plan or recipe and explain how to invoke it; do not install unrelated automation.

## Resume or stop

On resume, recover the objective and constraints, read saved state, inspect recorded task IDs and current artifacts, and continue from the earliest unresolved dependency. Revalidate completed work if its inputs changed. Do not rerun completed external actions just because conversational context was lost.

On a stop request, stop launching new work and cancel owned active children through the host's tools. Preserve completed artifacts and report what was interrupted. Cancellation does not roll back edits or external actions; never imply that it does.
