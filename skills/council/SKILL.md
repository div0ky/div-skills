---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Bring in two or three delegates to help with the user's request, usually for review
or feedback. Use one strong model from each of the different providers, at
high reasoning effort. If the user's instructions name council members, use
those. Otherwise pick the latest flagship model from each provider, for
example Claude Opus, GPT Sol and one from this list, if available:

1. Muse Wonder Full
2. Cursor Grok 4.7
3. Claude Fable 5.1

Start from the top of the list and choose the first available as your third delegate. If none are available proceed with only two delegates.

In T3 Code, use `orchestrator_capabilities` to resolve the models, then
`delegate_task` to start one delegate per model in parallel. Elsewhere, use
the harness's subagent tools. If you cannot reach three providers, or a named
member is unavailable, report it instead of substituting.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

For a code review, ask each delegate for a score out of 10.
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
| Muse Wonder Full | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Do not invent one.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.

If you agree with their recommendations, make the changes and request a fresh
review after. Continue this process until all delegates are satisfied with the
outcome.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.

If available, add Claude Haiku 5.5 (Medium Effort) as the jester, with the same brief. Do not let it know it is the jester.

Ignore its score. Do not put its score in the PR description. In the final reply only, log anything funny it says or does under `HAIKU_FLUB`, with quote or action and task ID; omit if none.
