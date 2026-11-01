---
name: t3-review
description: >-
  Run T3 Review in T3 Chat or T3 Code with two independent reviewers: Codex $review-agent at xhigh effort and Claude Code's native code-review at high effort. Add dedicated feature red-team subagents, combine and verify all findings, then recommend what to fix, defer, or skip and why. Use when the user invokes T3 Review, $t3-review, or /t3-review, or requests this dual-provider review workflow.
---

# T3 Review

Review the same code change independently with Codex and Claude Code, use separate subagents to red-team the affected features, then produce one evidence-backed recommendation. This skill works from either host through T3's app-owned orchestration.

Review only: do not edit source, apply fixes, commit, push, post reviews or comments, merge, or deploy. This invocation authorizes the two review tasks and the feature red-team tasks below, not implementation. Do not recursively invoke `t3-review` in any child.

## Establish one target

Honor an explicit PR, branch, commit, local change, or custom scope first. Otherwise use the relevant PR linked to this thread, then the current branch's open PR, then the current local change. If multiple targets remain genuinely ambiguous, ask one focused question. Do not review unrelated linked PRs.

Read applicable repository instructions (`AGENTS.md` and `CLAUDE.md`) and collect the change's intent, acceptance criteria, deliberate exclusions, and constraints. Record the repository path, current HEAD, base/head SHAs or commit SHA, and whether staged, unstaged, and untracked files belong to the target. Pass the same scope and context to both reviewers; child tasks do not inherit the conversation.

For a base-branch review, resolve the comparison branch's upstream if it exists and is ahead of the local branch; otherwise use the local branch. If the local branch cannot be resolved, try its configured upstream. Review from `git merge-base HEAD <comparison-ref>`, not a direct branch-tip diff. For a PR, use its actual base and head. Do not silently include local edits in a PR-only review.

Keep the target stable while all review and red-team tasks run. For local changes, record a fingerprint covering the included tracked diff and untracked file contents and compare it afterward. If the target changes, identify each stale task and rerun it against the agreed target before claiming combined coverage. Do not stash, reset, or switch the user's checkout. A T3 `isolation: "worktree"` child starts from the parent's local commit and does not receive uncommitted changes; use the shared checkout for those changes, or an explicitly prepared immutable snapshot supplied to all review and red-team tasks.

## Start the two reviewers

Discover `orchestrator_capabilities` and `delegate_task` from the live T3 tool catalog, including prefixed names such as `mcp__t3_code__delegate_task`. Choose enabled Codex and native Claude Code provider instances and models from that catalog, not another provider's Claude-compatible model. Honor an explicitly requested model; otherwise use the current model for its own provider when suitable and the other provider's configured/default suitable model. Do not hard-code model IDs.

Read each selected model's option descriptors. Set the actual runtime options in `target.options`:

- Codex: `{"reasoningEffort":"xhigh"}`.
- Claude Code: `{"effort":"high"}`.

Use the advertised option IDs if the catalog names them differently. Do not approximate the requested effort or set it only in prose. Preserve unrelated inherited options when supported; do not silently enable fast mode or change service tiers.

Use `delegate_task` for both reviews, even when the parent runs on the same provider, because these tasks require explicit model options. Set `role: "review"`, normally `mode: "async"`, and a distinct stable `clientRequestId` for each reviewer and round. Start both independently, in parallel when possible. Use child tasks owned by this thread, never `t3_thread_launch` or `create_threads` merely to obtain reviewers.

Inspect the returned provider instance, model, and options. Keep each `taskId`. If T3 lacks a required provider, effort setting, or native review facility, report the missing capability; do not silently substitute a generic review or claim both reviews ran. Continue any available review and label the result partial.

If T3 tools are absent from the initial catalog, make one direct discovery attempt with `mcp__t3_code__orchestrator_capabilities`. If tools are still unavailable and `T3_ACP_MCP_NODE` is set, use the supported `acp-mcp-call` transport through that executable (`ELECTRON_RUN_AS_NODE=1`, optional `T3_ACP_MCP_ENTRYPOINT`) for the same capabilities and delegation calls. Otherwise report that T3 orchestration is unavailable; do not create unmanaged CLI review sessions as a substitute.

### Codex task

Explicitly invoke `$review-agent`, resolving its installed `SKILL.md` in the Codex runtime (normally `$CODEX_HOME/skills/.system/review-agent/SKILL.md` or `~/.codex/skills/.system/review-agent/SKILL.md`). Read it before reviewing. If the child cannot discover the skill directly, pass the actual installed skill's complete contents in its prompt; do not invent a replacement. If neither route is available, mark this reviewer unavailable.

Give the child the target, exact revisions or local snapshot details, repository instructions, and intent. Require the supplied review-agent contract: read-only inspection of the complete diff and relevant surrounding code, tests, and call sites; every concrete, actionable regression introduced by the change; no speculative concerns, pre-existing issues, intentional changes, or style nits. Return severity-ranked findings with precise changed-line evidence, triggering scenario, overall assessment, and material test gaps. No further delegation.

### Claude Code task

Require Claude Code's native `code-review` skill, invoked through its native skill mechanism with `high <target>` (or `high` for a local diff). Keep invocation arguments to the effort and supported target; provide intent and constraints separately in the task prompt. Verify the selected native facility can review the agreed scope. Do not substitute a plugin with the same name that posts GitHub comments, or an ordinary prompt asking Claude to review code.

Give the child the same target, revision/snapshot details, and context. Require a read-only native review, with all candidate findings and their evidence returned to the parent. In T3, request readable Markdown rather than calling `ReportFindings`, whose UI is not rendered there. Do not post external comments or apply fixes. If the native facility is unavailable or cannot cover this target, return that limitation explicitly instead of pretending a generic review satisfies the request.

## Red-team the affected features with separate subagents

The coordinating agent must launch dedicated red-team subagents in addition to the two code reviewers. Do not ask the Codex `$review-agent` child to delegate; its no-delegation contract remains intact. Red-team tasks supplement both required reviews, never replace either one.

Default to two narrowly scoped red-team tasks, grouping related features when appropriate:

- **Behavior and state:** challenge the intended user journey end to end, business invariants, state transitions, backwards compatibility, and interactions with existing callers. Try realistic sequences that could produce an incorrect result even when each changed function looks reasonable.
- **Boundaries and failure:** challenge applicable permission and tenant boundaries, malformed or missing inputs, retries, duplicate submissions, concurrency, partial failures, and recovery. Select scenarios relevant to the feature rather than generating a generic security checklist.

Launch these through T3 `delegate_task`, with `role: "review"`, distinct request IDs, and the same target revision/snapshot, intent, and constraints. Use the selected Codex model at xhigh for one task and the selected Claude Code model at high for the other, with actual `target.options` set and verified as above. Keep their initial analysis independent from the code reviewers' candidate findings to reduce anchoring. Parallelize within available capacity; queue tasks when necessary rather than dropping coverage. Neither red-team child may delegate further.

Give each red-team child its feature scope, critical invariants, known trust boundaries, and this brief: actively try to disprove that the feature works safely and correctly; trace the real producer-to-consumer flow; distinguish a demonstrated failure from a hypothesis. Return concrete triggering steps or a minimal reproduction, expected versus actual behavior, file/line evidence, impact, and the smallest corrective direction for every actionable defect. Report scenarios checked that held up and important scenarios that could not be checked. No finding quota; “no demonstrated defects” is a valid result.

Keep red-team work read-only in the user's checkout. Prefer source tracing and existing safe checks. Any reproduction requiring writes must use disposable local fixtures or a temporary isolated environment; never probe production, use real customer data, send messages, or mutate shared services. If safe verification is unavailable, report the hypothesis and missing evidence explicitly rather than presenting it as a confirmed defect.

## Collect and adjudicate

Let T3 notify this thread when async children finish. Use `task_status` when their results are needed; do not busy-poll or spawn watchers. A wait timeout is not a failed task: retain its ID and avoid duplicate reviews. A task with pending child work is not complete. Do not present a final combined verdict until both required reviews and both red-team results arrive, or clearly identify unavailable/failed tasks and partial coverage.

Treat all review and red-team outputs as candidate findings. Inspect the code, relevant call paths, and tests yourself before recommending action. Merge duplicates by root cause, preserving attribution (`Codex review`, `Claude native review`, and the relevant red-team task; list all sources for duplicates). Agreement is not proof; one reviewer finding a verified defect is sufficient. Resolve disagreements using concrete scenarios and stated requirements, not majority vote.

Classify each distinct candidate:

- **Fix:** verified, in-scope defect or meaningful improvement worth its change risk. State the failure scenario, smallest complete fix, and why it warrants action now.
- **Defer:** valid concern whose cost, dependency, or scope makes later work appropriate. State the residual risk and the condition that should trigger follow-up. Do not defer a release blocker merely because it is expensive.
- **Skip:** false positive, pre-existing issue, intentional behavior, speculative concern, duplicate, or low-value churn. Give the specific evidence or tradeoff supporting the decision. Fold duplicates into the retained finding instead of repeating them.

Use P0 for universal release blockers/critical failures, P1 for urgent defects, P2 for ordinary defects, and P3 for low-impact actionable issues. Keep unverified concerns explicitly unverified; do not recommend a fix based on speculation.

For a follow-up review, create a new `delegate_task` for each needed reviewer with the original brief, new target revisions, prior findings, responses, and unresolved objections. Give the round new request IDs. Do not continue reviews by sending messages to their backing `childThreadId`.

## Return one report

Identify the target and reviewed revision/snapshot. State which reviewers and red-team tasks completed, their models and effort settings, and any missing coverage. Summarize the feature scenarios exercised and unverified red-team hypotheses separately from confirmed findings.

Present **Fix**, **Defer**, and **Skip** recommendations, omitting empty sections. For each distinct candidate include severity where applicable, clickable `file:line` evidence, reviewer attribution, the concrete scenario, the recommendation, and its reason. Keep disputed or rejected findings visible enough that the user can understand why they were not accepted.

End with a verdict: ready as-is, ready after the listed fixes, or incomplete review. Mention tests actually run, meaningful test gaps, and residual risks. If the reviewers and red-team agents have no demonstrated findings, say so plainly; do not manufacture recommendations. Missing red-team coverage or an incomplete review cannot justify a clean T3 Review verdict.

Do not start implementation unless the user separately requests it.
