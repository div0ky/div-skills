---
name: yeet
description: "Track work in Linear, prepare its branch, group commits, and open a rollout-aware GitHub pull request against origin/main marked ready for review, then stop. Use when the user invokes $yeet or asks to commit and push, open a PR, or submit work for review. For shepherding the PR all the way through merge, use yeeet instead."
---

# Yeet

**Runtime compatibility.** Goal steps apply only when the runtime has a goal tool (for example Codex goals). Without one (for example Claude Code), make the goal's objective and acceptance criteria the first todo and read "create/continue the goal" as maintaining that todo, "mark the goal complete" as completing it, and "mark the goal blocked" as stopping and reporting the stated reason. Use the runtime's todo tool (`update_plan` in Codex; `TodoWrite` or the task tools in Claude Code). For timed waits, use the runtime's wake or monitor mechanism (in Claude Code, `Monitor` with a timed until-loop, or `ScheduleWakeup` under `/loop`) instead of foreground sleep.

Own the current work from Linear issue selection through a pull request marked ready for review. Run every phase in order, keep one goal active for the entire workflow, and use the todos tool to expose and maintain progress.

## 1. Start the overarching goal

1. Inspect the current goal state before performing any Linear, git, or GitHub mutation.
2. If no unfinished goal exists, create one immediately. Do not set a token budget. Make the objective identify the repository and current work and include these ordered phases and acceptance criteria:
   - complete Phase A: reuse the Linear issue already provided by the user for this work; only when none was provided, run `$linear-create-issue` completely, including classification and assignment; add the completion comment and check out the selected issue's branch;
   - run `$group-commits` completely, leaving all intentional work committed and the stage clear;
   - push the resulting branch and use the connected GitHub integration to open a ready-for-review pull request whose base is the `main` branch on the `origin` repository and whose title has the required migration or deployment prefix;
   - use the todos tool throughout the workflow, update it as work progresses, and finish with every required todo completed.
3. If an unfinished goal already covers this entire delivery workflow, continue it. If an unrelated or narrower unfinished goal prevents creating the required goal, explain the conflict and ask the user to resolve it. Do not replace the goal silently.

Use objective wording similar to:

> Deliver `<repository/current work>` by using and continuously updating the todos tool while running, in order, Phase A (reuse the user-provided Linear issue, or run `$linear-create-issue` only when none was provided, and prepare its branch), `$group-commits`, and opening a correctly deployment-prefixed GitHub PR from the resulting branch into `origin/main`. Finish after verifying all intended work is pushed, the PR is open and marked ready for review, and every required todo is complete.

## 2. Create and maintain the todos

Immediately after creating or confirming the overarching goal, call the runtime's todo tool; do not substitute a prose checklist when a todos tool is available.

Create at least these ordered todos:

1. Reuse the user-provided Linear issue, or create one only when none was provided, and switch to its branch.
2. Group and commit all intentional work.
3. Push and open the correctly rollout-prefixed ready-for-review pull request into `origin/main`.
4. Verify final branch, ready-for-review PR, rollout prefix, and reporting state.

Keep exactly one todo `in_progress` and all later todos `pending`. Update the todos immediately when a phase completes, before beginning the next phase. Do not batch progress updates at the end.

Mark a todo complete only after its acceptance evidence is verified.

When resuming interrupted work, reconcile the todos against the actual Linear, git, GitHub, and test state before continuing. If blocked, leave unfinished todos unfinished and record the blocker in the todo update; do not make the plan look complete.

## 3. Execute the phases in strict order

Do not overlap phases, skip a failed phase, or start a later phase merely because an earlier phase is waiting for required input. When resuming interrupted work, inspect the goal, repository, Linear issue, and pull request state and continue from the earliest incomplete phase.

### Phase A: Reuse or create the Linear issue and prepare its branch

Before creating an issue, look for one that already belongs to this work, in this order: (1) a Linear issue the user provided in the conversation or retained task context (identifier, URL, or attached issue); (2) an issue tied to the current branch, either an issue identifier in the branch name or the issue linked to an open pull request for this branch (check its title, body, and Linear attachment). The first match takes precedence. Never create a replacement or duplicate when either source identifies an issue. If the current branch already has an open pull request, keep that branch and reuse that pull request in Phase C instead of creating a new branch or pull request.

- **Issue provided:** Fetch and verify that exact issue. Do not invoke `$linear-create-issue`'s creation workflow. Preserve its existing title, description, team, classification, and assignee unless the user requested changes. Add the least-disclosure completion and verification comment to that issue, avoiding a duplicate comment on resume. Use its existing branch for this work, or generate and create one from its identifier and title following repository conventions. Inspect an existing branch before switching and preserve all worktree changes. If the issue cannot be accessed or multiple provided issues make the intended issue ambiguous, report the blocker or ask which issue to use; do not fall back to creating a new issue.
- **No issue provided:** Invoke `$linear-create-issue` and follow it completely, including required metadata, completion comment, and branch creation.

Confirm the selected issue's identifier and URL and that its branch is checked out before continuing. Keep using that same issue throughout the remaining phases and final report.

Treat Linear as an external disclosure boundary. Send only the least-disclosure summary permitted by `$linear-create-issue`; keep private repository and production evidence local. Attempt the connector action directly and let its configured permission mode govern approval. Do not add a skill-level consent question. If Linear rejects specific content, make the rejected fields more abstract and retry with a minimal safe payload when necessary.

### Phase B: Group and commit the work

Invoke `$group-commits` and follow it completely. Confirm that all intentional changes are committed and `git diff --cached --quiet` succeeds. Preserve and report unrelated or suspicious changes as that skill directs. If there is no intentional change to commit, stop instead of creating an empty pull request.

### Phase C: Open the ready-for-review pull request into origin/main

1. Confirm the current branch is the branch selected or created in Phase A and is not `main` or `master`.
2. Confirm `origin` identifies the intended GitHub repository and that its target branch is `main`.
3. Push the current branch to `origin` with upstream tracking.
4. Inspect the complete committed diff from `origin/main` through `HEAD`, along with relevant database, schema, migration, deployment, Prisma, Convex, and repository configuration. Determine the actual production rollout requirements from evidence and repository conventions:
   - Treat Prisma as required when the change requires applying a Prisma database migration during rollout. A migration file or a Prisma schema change that requires migration is strong evidence; Prisma Client regeneration alone is not.
   - Treat Convex as required when the change modifies Convex backend schema, functions, configuration, or other deployed Convex code such that the rollout requires a Convex deployment. A client-only change that consumes an unchanged Convex API is not.
   - Apply the same evidence standard to non-Prisma migration systems and non-Convex deployment systems. Detect the actual migration or deployment step the repository requires rather than assuming a technology from path names.
   - If the rollout requirement remains ambiguous after inspecting the repository's scripts, docs, and CI/deployment configuration, stop and ask the user before creating the pull request.
5. Derive a concise base title and body from the committed diff and verification evidence. Apply one title prefix that accurately covers every required manual or ordered rollout action:
   - Prisma migration only: `PRISMA MIGRATE: `
   - Convex deployment only: `CONVEX DEPLOY: `
   - Both: `PRISMA/CONVEX MIGRATE: `
   - Neither Prisma nor Convex, but another migration or deployment is required: use the repository's established title convention when one exists. Otherwise create a concise uppercase prefix naming the actual system or rollout action, ending in `: `. Examples include `DRIZZLE MIGRATE: `, `DATABASE MIGRATE: `, or `HASURA METADATA: `. When multiple noncanonical actions are required, combine or reword the prefix so it clearly signals all of them.
   - No migration or special deployment action: no rollout prefix.
   Preserve the three canonical Prisma/Convex prefixes exactly when they apply. For other technologies, prioritize accurate and recognizable wording over copying Prisma or Convex terminology; do not label a non-Prisma migration as Prisma or an unrelated deployment as Convex. Remove any conflicting rollout prefix from the derived base title before adding the selected prefix. State every required migration or deployment action in the body. Follow repository conventions and do not mention Linear identifiers where the repository forbids them.
6. Use the connected GitHub integration, not a manually constructed URL, to create the pull request as ready for review in the repository identified by `origin`. Set the head to the pushed branch, the base to `main`, and the title to the correctly prefixed title from step 5. If an open pull request already exists for this branch, reuse it: push to it, update its title prefix and body to match the full committed diff, and mark it ready for review if it is a draft. Never open a second pull request for the same branch.
7. Re-fetch the pull request through the GitHub integration and confirm its URL, head branch, base branch, open state, non-draft state, and exact title before continuing. Correct the title if its deployment prefix does not match step 5. If it is a draft, mark it ready for review and verify the remote non-draft state.

## 4. Finish only at the terminal state

- Verify all intentional work is committed and pushed, the remote pull request is open and marked ready for review, its head and base are correct, and its rollout prefix matches the final diff. Complete the final-verification todo, confirm every required todo is complete, then mark the overarching goal complete and report the Linear issue, commits, branch, pull request URL, migration/deployment classification, tests, and known remaining risks.
- Do not run a local adversarial review loop, wait for reviews, or merge as part of this skill. Report ready-for-review status without claiming review approval or merge readiness. `$babysit` handles incoming review feedback when invoked.
- Do not mark the goal complete while any required todo is pending or in progress or before verifying the remote ready-for-review state.
- If blocked, do not skip ahead. Preserve the current phase, follow the platform's goal-blocking eligibility rules, and report the exact dependency and safe next action.
