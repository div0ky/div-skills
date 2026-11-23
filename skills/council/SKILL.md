---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Before an audit, address outstanding PR comments, fix known issues, and run
relevant checks. Give council the updated implementation; do not defer known
fixes until reviews return. If the user wants to discard the implementation
and explore new ideas, skip fixes to code being replaced.

Bring in four delegates for each council round.

- Claude Opus, latest version (`high`)
- Codex GPT Sol, latest version (`high`)
- Gemini 4 Neon (`high`)
- Muse Wonder Full (`high`)

In T3 Code, use `orchestrator_capabilities` to resolve the models, then
`delegate_task` to start one delegate per model in parallel. Elsewhere, use
the harness's subagent tools.

If Muse is missing, out of quota, rate limited, or fails, skip it without
asking: run the round with the other two, say why in one line, and write
`skipped` in its score cells. It does not count against a `council N` target.
If Claude or Codex is unavailable, report it instead of substituting.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

Do not wait idle. When a result arrives, check its findings against the code
at once and decide what to fix while the other delegates run. Do not edit
files while a delegate still reviews the same checkout. If the user's
instructions mark a delegate as non-blocking, do not wait for it; treat a
late result as feedback and do not record its score.

For a code review, ask each delegate for a score out of 10. Tell them to only
dock points or request changes for real bugs, broken callers, regressions, or
mismatches with the stated intent; label style preferences, hypothetical edge
cases, and out-of-scope hardening as `nit`, and do not deduct points or block
approval for nits.

Count each full review pass as one round.
A fresh review after fixes starts a new round.

If the work ends in a pull request, put the results in the PR description.
Put this section before the model and harness line at the end:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Sol | 8/10 | 10/10 |
| Gemini 4 Neon | 5/10 | 10/10 |
| Muse Wonder Full | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Do not invent one.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.

If you agree with their recommendations, make the changes and request a fresh
review after. For `council N` (e.g. `council 9.5`), continue until every delegate
scores at least N/10. Without a target, continue until all are satisfied.

Solo-nit override: if at least 2 of 3 delegates approve (or meet `council N`)
and the only remaining delegate's open items are nits, style preferences,
hypotheticals, or out-of-scope suggestions that you verified against the code
and declined with evidence, you may stop and treat the council as satisfied.
Note the declined items and why they were declined in the summary (and PR
description if there is one). Never use this override for a real bug,
regression, or unverified claim, or when only 2 delegates
ran.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.
