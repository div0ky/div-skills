---
name: approve
description: Attempt to approve an existing PR. Use when the user asks to approve a PR or requests an approval on a PR from a different author.
---

# Approve

Take responsibility for reviewing the PR associated with the branch you're on.
If there's no obvious PR, or there is more than one, ask the user which PR to approve.

Read the source PR, branch, or thread, including review findings and the user's
later corrections. Resolve the handoff to the actual code and current head,
and account for uncommitted work. Treat the handoff as context, not proof.

Use a single round of `council` to get approval for the PR, and make no edits
during it. Decline findings that do not block. If a finding still blocks approval
after that round and any second opinions, stop the council and begin using
`takeover` on the original PR (not a replacement).

Ask each delegate for a final line of `APPROVE` or `CHANGES`, using `CHANGES`
only for a finding that blocks. The council approves when every delegate
returned `APPROVE` on the current head, or when `council`'s solo-nit override
applies (2 of 3 returned `APPROVE` and the third's only open items are verified,
declined nits or out-of-scope suggestions). A score alone, a timeout, an error,
or no reply is not approval. If the user said to be meticulous, use
`be-meticulous` for the review. Its approval rule replaces this one.

After a takeover, run a fresh `council` review of the whole current diff.

Once the council approves the PR's current head, submit the approval for that
exact commit:

`gh api repos/{owner}/{repo}/pulls/<number>/reviews -f event=APPROVE -f commit_id=<reviewed head>`

Confirm GitHub shows your approval on that commit and that it is still the PR's
head, then check `reviewDecision`. If GitHub refuses, the head moved, or
`reviewDecision` is still `REVIEW_REQUIRED` or `CHANGES_REQUESTED`, report why.
If the council has not approved, do not submit one.
