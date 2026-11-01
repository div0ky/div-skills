---
name: yeeet
description: "Ship work end to end: everything yeet does (Linear issue, branch, grouped commits, ready-for-review PR against origin/main), then babysit review feedback, approvals, and checks through a squash merge, plus any required production follow-through (Prisma migration, Convex redeploy, Railway verification, repo-approved release scripts). Use only when the user invokes $yeeet or explicitly asks to ship work through merge. For just committing and opening a PR, use yeet."
---

# Yeeet

**Runtime compatibility.** Goal steps apply only when the runtime has a goal tool (for example Codex goals). Without one (for example Claude Code), make the goal's objective and acceptance criteria the first todo and read "create/continue the goal" as maintaining that todo, "mark the goal complete" as completing it, and "mark the goal blocked" as stopping and reporting the stated reason. Use the runtime's todo tool (`update_plan` in Codex; `TodoWrite` or the task tools in Claude Code). For timed waits, use the runtime's wake or monitor mechanism (in Claude Code, `Monitor` with a timed until-loop, or `ScheduleWakeup` under `/loop`) instead of foreground sleep.

Own the current work from Linear issue selection through confirmed merge and any required production action. This skill is `$yeet` followed by `$babysit` and conditional production follow-through, all under one goal.

## 1. Start the overarching goal

1. Record the current time and a deadline exactly 90 minutes later for the babysitting timeout.
2. Inspect the current goal state before any Linear, git, or GitHub mutation. If an unfinished goal already covers this delivery, continue it and preserve its start time. If an unrelated or narrower unfinished goal blocks creating one, explain the conflict and ask the user; do not replace it silently.
3. Otherwise create one goal (no token budget) whose objective is:

> Deliver `<repository/current work>` by running `$yeet` Phases A–C (Linear issue and branch, `$group-commits`, rollout-prefixed ready-for-review PR into `origin/main`), then `$babysit` until the PR passes required checks and approvals and is confirmed squash merged. If the final diff requires a Prisma migration, Convex redeploy, or equivalent explicit production action, verify every affected deployment target, use `$use-railway` only for affected Railway services, and run every required repo-approved production script after explicit user approval; otherwise finish at confirmed merge without contacting Railway. Keep the todos current throughout. Start `<start>`, deadline `<deadline>`; after the deadline the goal may be marked blocked for reason `timeout` when platform rules allow.

4. Create the todos: Linear issue and branch, grouped commits, ready-for-review PR, babysit through merge, conditional production follow-through, terminal verification. Keep exactly one `in_progress`. Update after every phase transition, review-fix cycle, material PR-state change, blocker, merge verification, and production-action result. If the final classification is `neither`, complete the production item as not required.

## 2. Execute the phases in strict order

Do not overlap phases or skip a failed one. When resuming, reconcile the goal, todos, repository, Linear issue, and PR state, then continue from the earliest incomplete phase.

### Phases A–C: Run `$yeet`

Invoke `$yeet` and follow its Phases A, B, and C completely, with these overrides:

- Continue this skill's goal and todos. Do not create, complete, or replace a goal from `$yeet`.
- Skip `$yeet`'s terminal section. Reaching a ready-for-review PR is not the end here; proceed to Phase D after `$yeet`'s Phase C verification passes.

### Phase D: Babysit through merge

Invoke `$babysit` and follow it completely. The existing overarching goal already covers this work, so continue that goal rather than creating a second one, preserving its original start time and deadline.

After the merge, record the merge commit SHA and timestamp, then re-check the final committed diff, repository deployment conventions, and title classification because babysitting fixes may have changed the action set. Record the final action set as Prisma migration, Convex redeploy, equivalent explicit production action, a combination, or `neither`.

If the final action set is `neither`, complete the conditional production-follow-through todo as not required, mark the overarching goal complete, and finish. Do not invoke `$use-railway`, inspect Railway state, or require production-deployment evidence.

### Phase E: Run required production actions

Enter this phase only when the final action set is not `neither`. Continue the existing overarching goal and preserve its start time and deadline.

1. Determine which affected deployment targets, if any, use Railway. A Prisma, Convex, or other technology reference does not by itself make Railway relevant; require evidence that the final diff affects a service deployed there.
2. For affected Railway targets, invoke `$use-railway` and follow it completely. Prefer the connected Railway plugin or MCP for platform reads. If neither is available, this is not by itself a blocker: use the Railway CLI fallback below.
   - Resolve the production project, environment, and service context. When the plugin or MCP is unavailable, first confirm that the CLI is installed and authenticated with read-only checks such as `command -v railway` and `railway whoami --json`. A sandbox can block outbound DNS or API access even when the CLI is installed and authenticated; if a read-only Railway command fails with a connectivity error, retry that same command with permitted network access before classifying the CLI, credentials, or target discovery as unavailable. A worktree link is optional: use `railway status --json` only as a possible local-context hint. If it is absent or does not identify the affected service, discover the authenticated account's projects with read-only CLI queries such as `railway project list --json`, then match the intended project from repository deployment configuration and repository identity. Proceed only when the evidence uniquely identifies the project, environment, and service; pass explicit resolved identifiers to later read commands rather than creating a link. Do not run `railway login`, `railway link`, `railway up`, a redeploy, or any other Railway mutation as a fallback. If the CLI is missing, unauthenticated, or read-only discovery cannot unambiguously identify the intended target, leave Phase E incomplete and report the exact missing evidence. Never treat an unlinked worktree alone as a blocker.
   - Monitor the deployment produced by the recorded merge commit; do not treat an older successful deployment as evidence. Use Railway's deployment source metadata to match the commit SHA. If the available metadata cannot establish that match, stop and report the missing evidence rather than guessing.
   - Do not run a production release script for a Railway-dependent action until the matched deployment reaches terminal `SUCCESS`. A queued, building, or streaming deployment is not success. On `FAILED`, `CRASHED`, `NEEDS_APPROVAL`, `SLEEPING`, `SKIPPED`, `REMOVED`, `REMOVING`, or an unknown status, retain the current phase, report the exact state, and follow `$use-railway`'s failure or blocker guidance. Never redeploy or mutate Railway merely to make this verification pass.
3. If no affected target uses Railway, do not invoke `$use-railway` and do not treat unavailable Railway context as a blocker. A Convex-only change normally follows this path unless the same final diff also affects a Railway-deployed service.
4. Operate from a clean local checkout of the recorded merge commit. For each required action, first verify that its exact production script is declared by the repository at that commit. Treat only an existing, explicitly production-named repository script as approved. Do not infer, construct, substitute, or run a direct tool command such as `prisma migrate deploy`, `npx prisma`, `convex deploy`, `pnpx convex`, `railway run`, or an ad-hoc shell command.
   - After resolving the exact production target and repository-declared command, present both to the user and obtain explicit approval before execution. Invoking `$yeeet`, approving the pull request, or asking to ship code does not authorize a newly discovered production mutation. Until approval is received, perform read-only verification only and leave Phase E incomplete.
   - For a required Prisma migration, run the repository's declared production migration command exactly as documented—for example, `pnpm run db:prod:migrate`.
   - If the repository's instructions say migrations run automatically on deploy, run no migration command; confirm the matched deploy applied them with the repository's declared read-only status script.
   - For a required Convex redeploy, run the repository's declared production Convex command exactly as documented—for example, `pnpm convex:prod:deploy`.
   - If a required approved script is absent, ambiguous, or fails, do not substitute another command. Leave Phase E incomplete and report the action, expected script, command output, and safe next action.
5. Capture the exit status and relevant verification output for every executed script. Complete Phase E only after every required deployment verification and approved production script succeeds.

## 3. Finish only at the terminal state

- **Confirmed merge with no production action:** Verify the remote merged state and final `neither` classification. Mark every todo complete, mark the overarching goal complete, and report the Linear issue, commits, branch, pull request URL, review findings and fixes, tests, approvals/checks, merge result, and that no post-merge production action was required.
- **Verified required production actions:** Verify the remote merged state, every required deployment target, and every required approved production-script result. Require Railway `SUCCESS` evidence only for affected Railway targets. Mark every todo complete, mark the overarching goal complete, and report the Linear issue, commits, branch, pull request URL, review findings and fixes, tests, approvals/checks, merge result, applicable deployment evidence, and production script results.
- **90-minute timeout:** Once at least 90 minutes have elapsed from the recorded start and either the pull request remains unmerged or a required Phase E action remains incomplete, follow `$babysit`, applicable deployment skills, and the platform's goal-blocking rules. Update the todos to show completed work, leave the current phase incomplete, and record the timeout in the todo update explanation when supported; then report the pull request URL, current approval/check/merge/deployment state, production-action state, and exact timeout reason.
- **Other blocker:** Do not skip ahead or claim success. Update the todos to preserve completed phases, leave the current phase incomplete, and identify the dependency in the todo update explanation when supported. Preserve the current phase, follow the platform's goal-blocking eligibility rules, and report the exact external dependency and safe next action.

Do not mark the goal complete after ticket creation, commit, push, pull request creation, or review feedback alone. Confirmed merge is the successful terminal state when the final action set is `neither`; otherwise every required deployment verification and approved production action must also succeed.
