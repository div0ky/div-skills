---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Bring in two delegates to help with the user's request, usually for review
or feedback. Use one strong model from each of the different providers, at
high reasoning effort. If the user's instructions name council members, use
those. Otherwise pick the latest flagship model from each provider, for
example Claude Opus and GPT Sol.

In T3 Code, use `orchestrator_capabilities` to resolve the models, then
`delegate_task` to start one delegate per model in parallel. Elsewhere, use
the harness's subagent tools. If you cannot reach two providers, or a named
member is unavailable, report it instead of substituting.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

For a review that is not a code review, ask each delegate for one overall
score out of 10, and report those scores instead of the table below. If you
agree with their recommendations, make the changes and request a fresh review
after.
Continue until all delegates are satisfied.

## Code review

For a code review, including a diff of skills or config, start one finder per
category per model instead of two delegates: 16 finders. Finders are delegates
with one job. If capacity runs out, queue them. Do not drop any.

Delegates cannot see this skill. Give each finder the request, relevant context,
its one category, and these rules:

```text
Line-by-line: read each hunk and its whole function, including unchanged
lines. Look for wrong conditions, off-by-one errors, null values, missing
awaits, copy-paste mistakes, and swallowed errors.
Removed behavior: for each deleted or replaced line, name what it enforced and
find what enforces it now.
Cross-file: check callers of each changed function for broken preconditions,
return shapes, exceptions, or ordering. Check that callees are still safe.
Reuse: name the existing helper that new code duplicates.
Simplification: name the simpler form of redundant state, duplicated code,
deep nesting, or dead code.
Efficiency: name the cheaper form of repeated work or I/O, needless sequential
steps, or blocking work on startup or hot paths.
Altitude: flag symptom patches and special cases on shared code, and name the
simpler general fix.
Conventions: quote the CLAUDE.md or AGENTS.md rule and the line breaking it.
```

```text
Review only your category. Score it out of 10, or write n/a if it does not
apply. A score below 10 needs a finding.
For each finding, give the file, line, and concrete failure or cost.
End with a final line of APPROVE or CHANGES. Use CHANGES only for a reachable
bug, a quoted rule violation, or a diff you could not fully cover.
For skills or config, read function as section or rule, and caller as anything
that depends on it.
```

Approval means every finder's reply ends in APPROVE or CHANGES, and each
finding behind a CHANGES was fixed and rechecked, or dismissed by a second
opinion or the user. A timeout, an error, no reply, no final verdict, or a
CHANGES that names no finding is not approval: restart that finder, with any
access it lacked, without counting a new round. If it fails again, report it
as unavailable. Only a finder that covers the diff can clear a coverage gap.

Count each full review pass as one round. A recheck after fixes starts a new
round.

Check each finding against the code. If you agree with it, make the change.
Decline a finding that does not block in one line, with the reason.

After fixing a round's findings or otherwise changing the diff, start fresh
finders. On both models, Line-by-line, Removed behavior, Cross-file, and
Conventions review only the change, unless it only touches comments or
formatting. The category and model of each blocking finding you fixed also
rechecks that finding and the fix. Other approvals stand.

If you dispute a finding that blocks, start a fresh delegate from the other
provider for that category. Give it the finding and the code, not your
objection. It returns CONFIRMED or REFUTED, quoting the line that proves it. If
REFUTED, dismiss the finding and record why. Otherwise fix it, or ask the user
if you still disagree. If both providers raised it, skip the second opinion: fix
it, or ask the user.

## Results

If the work ends in a pull request, put the results in the PR description.
Put this section before the model and harness line at the end:

```markdown
## Council review

Rounds: 2
Status: <approved on `head commit`, or what blocks approval>

| Category | Claude Opus | GPT Sol |
| --- | --- | --- |
| Line-by-line | 9/10 | 10/10 |
| Efficiency | n/a | n/a |

Dismissed or declined: <each finding and why, or none>
```

Use one row per category, with each finder's latest score.
If a finder gives no score, write `no score`.
Do not invent one.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.

Continue a code review until the outcome is approved or a finder is reported
unavailable.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.
