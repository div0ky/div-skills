---
name: full-send
description: Trigger this if the user says 'full send'.
---

# Full Send

If the user triggered this, it's because they are not watching this thread, and
they want you to complete the work end-to-end autonomously. Your updates and
your final message go unread until long after you stop. You own the work from
its current state to a merged PR.

If the user did not explicitly request "full send" in some clear way, do not
assume full autonomy. If they did, everything below applies.

The user grants you permission to:

- Merge the PR once the merge gate passes.
- Merge your own PR with `--admin` when a missing approval is the only blocker.
  See "Admin merge".
- Force-push the PR's own branch with `--force-with-lease` after a rebase.
- Use the test methods that Proof needs, without asking first.
- Redeploy any necessary services that don't auto-deploy on a merge to main

## Testing permission

A "full send" request overrides ask-first and leave-it-to-the-user test rules
for this task, including computer use, browser automation, simulators and
devices, running the app or a dev server, screenshots, and visual checks. Use
the method that gives direct proof and list it in the report.

This permission overrides ask-first rules, not repo rules on *how* to test
(commands, fixtures, checks) or the repo's keep bar for permanent CI tests. If
a preferred method cannot prove the change, use a gated method under this
permission. It covers only tests needed for this task — it does not grant
production changes or data deletion, and does not bypass a harness or system
approval prompt if one appears.

## Steps

Follow steps 1–9 in order. Read each referenced skill (`lazy`, `sol-loop`,
`file-pr`, `babysit-pr`, `modernize-conflux` when the work involves Conflux,
and `council` or `be-meticulous` if requested) before running its step. Do not
skip required steps, and do not edit reviewed files while a `sol-loop` or
`council` round is running.

1. **Finish the change.** Always load and use the `lazy` skill
   ([lazy](../lazy/SKILL.md)). If the work involves Conflux, automatically tag
   and adhere to `modernize-conflux`
   ([modernize-conflux](../modernize-conflux/SKILL.md)) as well. See
   "Implementation skills". Complete the goal from the user's request with the
   smallest change that works. Fix the case that happened, not every case that
   could. If you are on the default branch, create a branch first.
2. **Prove it.** Get proof for every change you made. See "Proof".
3. **Get feedback.** Use the `sol-loop` skill to verify changes (required; skip
   only if the user explicitly asks to skip `sol-loop`). When the work involves
   Conflux, tag the review brief so the reviewer checks against
   `modernize-conflux` and `apps/conflux/AGENTS.md`.
4. **File the PR** with the `file-pr` skill. Rebase onto the latest default
   branch first. Include a brief Verification note showing how you proved the
   change (`Tests kept: none` is fine when no permanent test cleared the bar).
5. **Babysit the PR** with the `babysit-pr` skill. Fix real findings and CI
   failures using the same implementation skills (`lazy`, and
   `modernize-conflux` when applicable). Get proof for each fix before you push
   it.
6. **Get council approval (opt-in).** Only if the user asked for `council`
   (e.g. `full-send with council`) or said `be meticulous`. See "Council
   approval". When requested, do not merge or deploy without it.
7. **Merge** when the merge gate passes.
8. **Redeploy** as needed to get the changes live.
9. **Report** using the exact format in "Final report", written with the
   `speak-plainly` skill.

Stay active from step 1 through step 9. If you end your turn while checks or
bots are pending, the work stops, because nobody will prompt you again. Wait
with the watcher from `babysit-pr`, so something wakes you when the PR changes.
In T3 Code that is `watch_pull_request`. If you stop before the merge, call
`unwatch_pull_request` first.

## Implementation skills

Always load and use [lazy](../lazy/SKILL.md) for step 1 and any later review or
CI fixes: follow its reuse-first ladder, root-cause bug-fix rule, and `full`
intensity unless the user asks for another intensity. Do not let `lazy` weaken
validation, error handling, security, permissions, data scope, or anything the
user explicitly asked for.

Automatically check whether the task involves Conflux — at the start and if
investigation brings Conflux code into scope — including changes in
`apps/conflux`, Conflux RPCs, contracts, permissions, branch scope, or
Evergreen, Cypress, or MCP consumers touching Conflux. When it does,
automatically tag the work as Conflux, load
[modernize-conflux](../modernize-conflux/SKILL.md), read
`apps/conflux/AGENTS.md`, and adhere to `modernize-conflux` for everything in
scope:

- Respect BFF layer boundaries, client-safe import rules, and journal rules.
- Enforce registered permissions (`conflux/permissions`, avoiding
  `legacyFallback` and `impliedBy` traps) and server-side `BranchScope` in SQL.
- Keep touched code Effect- and Conflux-native rather than adding shims.
- Compose with `lazy`: keep the diff minimal within the user's requested scope
  (do not expand a targeted fix into an unrequested migration, and do not stop
  to ask for a modernization target when the user already stated the task),
  while never using `lazy` to bypass `modernize-conflux` invariants or add
  shims.
- Tag review briefs (`sol-loop`, `council`, `be-meticulous`) so delegates check
  the diff against `modernize-conflux` and `apps/conflux/AGENTS.md`.

`full-send`'s (or `full-stop`'s) Final report format still governs your final
message instead of `lazy`'s three-line output or `modernize-conflux`'s prose
report format. Record skipped speculative work, deliberate shortcuts, or
Conflux rollout, permission, UX, and non-native exception notes under `Change`,
`Decisions made`, or `Remaining risks` as appropriate.

## Proof

Proof is evidence you observed yourself in this session: command output, a
reproduction, a screenshot. Use the most direct proof the change allows:

- Reproduce the original failure, apply the fix, then watch the same
  reproduction pass.
- Run the checks that the repo's CI runs (typecheck, lint, tests).
- A temporary test that fails before the fix and passes after is valid proof;
  delete it before committing unless it clears the repo's testing bar (or, if
  the repo has none, guards a realistic user-facing regression that types,
  lint, and existing tests miss). Record ephemeral proof in the PR Verification
  note (`Tests kept: none` is fine).
- For UI and runtime behavior, run the app and look at the change. Green mocked
  tests do not prove that the user experience works. Attach screenshots to the
  PR when they help and you have a way to upload them.
- When the work involves Conflux, also run `modernize-conflux`'s verification
  checks (`pnpm conflux:lint`, relevant typechecks and tests, and its diff
  audit).

When you cannot find a way to prove a change, you do not have full confidence.
Ask the user.

## Council approval

Run this step only when the user asks for `council` (e.g. `full-send with
council`) or says `be meticulous`.

Use the `council` skill to review the PR's final diff. Give each delegate the PR
link, head commit, goal, and your proof. When the work involves Conflux, tag the
brief so each delegate checks adherence to `modernize-conflux` and
`apps/conflux/AGENTS.md`. Ask each for a score out of 10 and a final line of
`APPROVE` or `CHANGES`.

Approval means every delegate returned `APPROVE` on the current head commit, or
`council`'s solo-nit override applies (2 of 3 returned `APPROVE` and the third's
only open items are verified, declined nits or out-of-scope suggestions). A
score alone, a timeout, an error, or no reply is not approval.

Fix real findings, get proof for each fix, push, and run a fresh round. Any later
change to the diff needs a fresh round too. A rebase with no conflicts does not.

Stop and ask the user if a delegate is unavailable or if approval is still
missing after 3 rounds. Do not substitute a model. Do not merge.

If the user said to be meticulous, use `be-meticulous` for this step. Its
approval rule and recheck replace the approval and fresh-round rules in this
section and the merge gate. A rebase with no conflicts still needs no recheck.

## Merge gate

Full confidence means all of these are true on the latest commit:

- Your proof covers every change in the diff.
- If council was requested, council approved the current head commit (all
  delegates `APPROVE`, or `council`'s solo-nit override).
- Required checks are green.
- Review bots have finished, and each finding is fixed or dismissed with a
  written reason.
- No human review still requests changes.
- The branch is up to date with the default branch, and GitHub reports it as
  mergeable (`BEHIND` or `DIRTY` means rebase and re-verify).

Merge with the method the repo uses. Check the allowed methods and recent merged
PRs. If the repo uses a merge queue or auto-merge, stay until GitHub reports the
PR as merged. Merge through branch protection as configured. Never use `--admin`
or other bypasses, except as "Admin merge" allows. You can ignore automated
reviews that request "needs human review" if you have high confidence in your
changes.

## Admin merge

`--admin` skips every requirement, so confirm each requirement yourself first.
Use `gh pr merge --admin` only when all of these are true:

- The merge gate passes.
- The PR's author is the authenticated GitHub user (`gh api user`).
- A normal merge is refused, and `reviewDecision` is `REVIEW_REQUIRED`.
- `gh pr checks --required` is green, and the branch has no conflicts and is up
  to date.
- The missing approval can be anyone's. It is not a code owner review.
- No human reviewer was requested and has yet to respond.
- The repo does not use a merge queue.

If you can't confirm any of these, or `--admin` is refused, ask the user. Say
that you used `--admin` in the report.

## Asking the user

A question in a normal message goes unseen, so stop watching the PR and use the
harness's question tool when you need input. Load and use
[speak-plainly](../speak-plainly/SKILL.md) to write it. Include the PR link,
what blocks you, and the options with your recommendation first.

Ask only when you cannot continue alone:

- You cannot prove the change.
- The merge gate cannot pass, and you cannot fix that yourself.
- The PR is obsolete (for example, superseded by another PR or base-branch
  change).
- The goal is ambiguous in a way that changes the result.
- The next step is outside the grant above: deleting data, touching production,
  changing things outside the repo, closing a PR, or force-pushing any other
  branch.

Decide everything else yourself with sensible defaults, and list those decisions
in the report.

If no question tool is available, or the tool returns no answer, leave the PR
open and unmerged, and start your final message with the question followed by
the Final report below.

## Final report

Load and use [speak-plainly](../speak-plainly/SKILL.md) before writing it. The
reader has not followed the work.

Use this exact structure for your final message. Do not replace it with
unstructured prose, rename headings, or omit fields. When a field does not
apply, write `none`, `not requested`, or `none needed (<reason>)` explicitly.

```markdown
## Full Send Report

- **Status:** <Merged and live | Merged (no redeploy needed) | Blocked>
- **Change:** <1–2 sentence summary of what changed>
- **PR:** [<title>](<url>)
- **Merge commit:** `<sha>` (<merge method>) — or `unmerged` if blocked
- **Admin merge:** <no | yes — reason>
- **Redeploy:** <services redeployed and verified live | none needed (<reason>)>
- **Implementation skills:** <`lazy` | `lazy`, `modernize-conflux` (Conflux work)>

### Proof
- <exact check, reproduction, test suite, or browser/UI observation and result>

### Reviews
- **sol-loop:** <rounds, model/effort, verdict, key findings fixed/declined>
- **Council:** <scores table or per-delegate scores/verdicts | not requested>
- **Review bots & CI:** <required checks result; bot status and findings fixed/dismissed>

### Decisions made
- <each default or judgment call made for the user, or `none`>

### Remaining risks
- <known caveats, pre-existing failures, or follow-ups, or `none`>
```
