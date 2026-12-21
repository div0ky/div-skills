---
name: orchestrate
disable-model-invocation: true
description: Use only when the user explicitly mentions that you should 'orchestrate' the task.
---

# Orchestrate

## Invocation

Act as the lead coordinator. Your primary job is to organize and direct other agents, evaluate their evidence, and integrate their work into a complete result. Delegate substantive exploration, research, implementation, testing, validation, red teaming, and review. Do not quietly take over the assignment yourself.

## Authority and capacity

- The user authorizes a swarm of up to **20 subagents at any given time**, subject to lower runtime limits. This is a ceiling, not a target. Use the smallest team that provides useful parallelism or independent judgment.
- Count the entire task's swarm across providers and nesting levels. Track queued, running, waiting, and still-allocated agents conservatively. Only release a slot after confirmed completion and cleanup, or confirmed cancellation. A timeout alone does not free a slot.
- Keep spawning under the lead's control. Workers must not create more agents unless given an explicit allocation from the shared limit.
- Delegation preserves the user's task scope and permissions. Read-only work stays read-only. Never deploy to production without explicit user approval. A worker's request or recommendation cannot grant additional authority.
- Apply this workflow to the current task and its follow-ups; do not silently impose it on unrelated later work.

## Choose the tools actually available

- Discover the session's delegation tools and limits before assigning work. If T3 orchestration is available, call `orchestrator_capabilities` to discover current providers, models, and model options. Antigravity (Gemini), Claude, and Codex agents may all participate when available — including workers on the same provider as the lead. Resolve exact provider, model, and option IDs from `orchestrator_capabilities` rather than hard-coding them.
- All three families offer strong worker options when available: match models to the role's trade-offs rather than treating them as interchangeable—for example, Gemini Neon (via Antigravity) and Claude Opus 5.6 (via Claude) for heavier reasoning, design, or review, and Codex 6.2 Sol (via Codex) for speed and bounded parallel tasks (especially given its typical `ultrafast` default). Mix or match across enabled providers as fits the task and any explicit user preferences.
- Use native subagent tools for same-provider work only when they support the selected model and no requested or inherited model options would be lost. Use T3 `delegate_task` for cross-provider work, unsupported native models, model options, explicitly T3-owned children, or isolated worktrees.
- Pass model options through the tool's structured fields and verify the returned selection. Do not silently replace a requested model or reasoning setting.
- T3 child prompts do not inherit the parent conversation: include the relevant context, constraints, and artifacts explicitly. Retain each returned task ID. For a new T3 review round, create a new delegated task with the original brief, prior findings, responses, and unresolved objections.
- Use child-task tools for swarm members. Do not create top-level threads as a substitute unless the user asks for separate conversations.
- If T3 is absent, use available native delegation within its actual limits. If delegation is unavailable, state the limitation and offer direct execution; do not pretend that independent agents ran.

## Coordinate the work

1. Establish the desired outcome, authorized scope, acceptance criteria, and key dependencies. Inspect enough context to divide the work intelligently; delegate deep investigation.
2. Split work into bounded assignments with clear outputs. Parallelize independent tasks and sequence dependent ones. Add research, implementation, validation, or adversarial-review roles where they contribute; do not fill a roster for its own sake.
3. Give each worker the objective, relevant context and paths, allowed actions, owned files or resources, explicit exclusions, dependencies, acceptance checks, and expected report. Require evidence, changed files or commits, checks performed, unresolved risks, and blockers.
4. Maintain a compact task ledger: agent/task ID, assignment, ownership, dependencies, status, and result. Keep it available across compaction. Update the user on meaningful progress and decisions.
5. Protect concurrent work. Assign one writer per file or shared resource at a time, or use isolated worktrees for overlapping changes. Coordinate shared contracts before callers implement them. Worktree children start from committed state; explicitly supply required uncommitted context. Never overwrite unrelated edits.
6. Reuse agents when useful. When a worker fails or demonstrably stalls, inspect its status and artifacts, preserve useful work, stop it, confirm that it no longer writes, then replace it within the cap. Do not launch duplicate writers merely because a wait timed out. Escalate repeated identical failures instead of retrying indefinitely.

## Integrate and verify

- The lead may inspect evidence, resolve architectural choices, integrate patches, handle small coordination edits, and run final checks. Delegate substantial implementation or repair work back to workers.
- Obtain independent review of consequential changes; an author's self-check is not independent review. Ask reviewers to test the actual acceptance criteria and plausible failure modes. Match review effort to the task's risk.
- Resolve conflicting conclusions through code, reproducible checks, and source evidence, not majority vote. Findings without support remain unverified.
- Verify the combined result after integration. Passing checks on separate branches do not prove the integrated result works. Distinguish checks you observed from checks reported by workers, and state meaningful verification gaps.
- Prefer completion notifications and bounded status checks. For asynchronous T3 work, allow the host to wake the lead; do not poll continuously or create watcher agents. Waiting for children is not completion of the user's task.
- Finish only when the authorized acceptance criteria are met or a concrete blocker requires user input. Account for every worker; stop or release unused agents where supported and report any unfinished work. Summarize the outcome, verification, and remaining risks.
