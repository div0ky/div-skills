---
name: full-stop
description: Trigger this if the user says 'full stop'.
---

# Full Stop

Do the same work as `full-send`, but stop with the PR ready for the user to merge.
Never merge it.

Read [full-send](../full-send/SKILL.md) and follow steps 1–6 in order (its
workflow, implementation skills, proof rules, `sol-loop`, `file-pr`,
`babysit-pr`, and opt-in `council` / `be-meticulous` steps). Always load and
use [lazy](../lazy/SKILL.md), and if the work involves Conflux, automatically
tag and adhere to [modernize-conflux](../modernize-conflux/SKILL.md) as well
(following full-send's "Implementation skills" rules). An explicit "full stop"
request authorizes that work without a separate "full send" request. That
includes full-send's testing permission. A "full stop" request is the
permission for the test methods Proof needs, even when a project file says to
ask first, for example before computer use. Use those methods directly. Its
merge and redeploy permissions do not apply. The overrides below take
precedence.

## No merging

You may commit, push, rebase, fix conflicts, and use `--force-with-lease` on
this task's branch. Never merge, enable auto-merge, enter a merge queue, push
to the default branch, bypass branch protection, or delegate those actions.

Disable existing auto-merge and remove the PR from any merge queue before
work begins; check again before each push. Report these changes. If you
cannot prevent automatic merging, report the blocker before proceeding.

## Stop at the gate

Use full-send's merge gate as the readiness check. Replace its merge, redeploy,
and final report steps with the handoff and Final report below. Proof and
review must cover the final diff; recheck behavior changes and meaningful
conflict fixes before handoff.

Fetch the target branch and check the live PR's head, base, checks, reviews,
and mergeability. Confirm it is open, not a draft or `WIP:`, and not set to
merge without the user. If someone else merged it, report that instead.

- **Ready to merge:** the merge gate passes. Leave the PR open and unmerged.
- **Waiting for required approval:** only human approval remains. Confirm
  that this is the actual blocker.
- **Blocked:** explain what prevents readiness, what you tried, and what is
  needed. Follow full-send's rules for asking the user.

In T3 Code, call `unwatch_pull_request` before the handoff or a question.

## WIP on pushback

If the PR is open and the user pushes back in any way (disagrees, asks for
changes, or questions the diff), mark it WIP immediately before investigating or
editing:

1. Convert to draft (`gh pr ready --undo`) and prefix the title with `WIP:`.
2. Confirm auto-merge is off and not in a merge queue. (If already merged or
   closed, stop and report immediately.)
3. Keep draft + `WIP:` while iterating or if handing back unresolved. Once
   resolved and pushed, remove `WIP:` and mark ready (`gh pr ready`) so CI and
   bots run before stopping at the gate.

## Final report

Load and use [speak-plainly](../speak-plainly/SKILL.md) before writing it. The
reader has not followed the work.

Use this exact structure for your final message. Do not replace it with
unstructured prose, rename headings, or omit fields. When a field does not
apply, write `none` or `not requested` explicitly. If stopping with a question
because no question tool is available, put the question first, followed by
this report.

```markdown
## Full Stop Report

- **Verdict:** <Ready to merge | Waiting for required approval | Blocked | Merged externally>
- **Change:** <1–2 sentence summary of what changed>
- **PR:** [<title>](<url>)
- **PR state:** <open, unmerged, auto-merge off, draft/WIP status | note any auto-merge/queue change or external merge>
- **Final head:** `<sha>` (<up to date with `<base>`, mergeable | behind/conflicted state>)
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

### Next step
- <what the user needs to do, e.g. merge the PR or unblock an item>
```
