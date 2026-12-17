---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Before an audit, address outstanding PR comments, fix known issues, and run
relevant checks. Give council the updated implementation; do not defer known
fixes until reviews return. If the user wants to discard the implementation
and explore new ideas, skip fixes to code being replaced.

Run three delegates in parallel for each council round (keep their work
read-only for review or feedback):

- Claude Opus, latest version (`high`)
- Codex GPT-6.3 Astra (`gpt-6.3-astra`, `medium`; set `serviceTier: "default"`
  unless the user asks for another supported tier)
- Gemini 4 Neon (`medium`)

Give each delegate the request and relevant context. Collect their responses
and summarize the useful findings, disagreements, and recommended next steps.

Do not wait idle. When a result arrives, check its findings against the code
at once and decide what to fix while the other delegates run. Do not edit
files while a delegate still reviews the same checkout.

For a code review or `council N`, ask each delegate for a score out of 10. Tell
them to:

- Only dock points or request changes for real bugs, broken callers,
  regressions, or mismatches with the stated intent.
- Label style preferences, hypothetical edge cases, and out-of-scope hardening
  as `nit`, without deducting points or blocking approval.
- Flag low-value or redundant tests, and do not deduct points for missing
  permanent tests on narrow fixes or UI polish when proof is provided.

Count each full review pass as one round. A fresh review after fixes starts a
new round.

If you agree with their recommendations, make the changes and request a fresh
review after. For `council N` (e.g. `council 9.5`), continue until every delegate
scores at least N/10. Without a target, continue until all are satisfied.

Solo-nit override: if at least 2 of 3 delegates approve (or meet `council N`)
and the only remaining delegate's open items are nits, style preferences,
hypotheticals, or out-of-scope suggestions that you verified against the code
and declined with evidence, you may stop and treat the council as satisfied.
Note the declined items and why they were declined in the summary (and PR
description if there is one). Never use this override for a real bug,
regression, or unverified claim, or when only 2 delegates ran.

Fight scope creep: never add tests or helpers just to chase nits or higher
scores. If the PR size starts to grow meaningfully from review changes, stop
immediately and check with the user.

## Reporting

If the work ends in a pull request, put the results in the PR description.
Put this section before the model and harness line at the end:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Astra | 8/10 | 10/10 |
| Gemini 4 Neon | 5/10 | 10/10 |
```

If a delegate gives no score, write `no score`. Do not invent one.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.
