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

When you're ready, run a full `council` review of the current diff, not a recheck.
