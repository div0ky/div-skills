---
name: abort-work
description: "Close any open pull request for a selected branch, then delete that branch from origin and locally. Use when the user wants to abandon a branch or PR entirely, e.g. \"close the PR and delete the branch\", \"abandon this branch\". Not for removing a feature from the codebase (use sunset-feature) or discarding uncommitted edits (use abort-changes). Always inventory the exact effects and get explicit confirmation before any destructive action."
---

# Abort Work

Abandon one branch's work. Closing a PR and deleting refs are separate actions so each can be verified. Never merge, force-push new commits, discard worktree changes, or remove a worktree as part of this skill.

## Identify and inspect

1. Use a branch or PR explicitly named by the user; otherwise use the current branch. If the target is unclear, ask which branch or PR. Resolve an explicit PR to its head branch and repository through live GitHub data. Confirm `origin` is that repository; stop if the PR head belongs to a fork or another remote.
2. Verify the target with `git check-ref-format --branch`, identify `origin` and its default branch, and check live GitHub branch protection, rulesets, and open PR bases. Refuse to delete the default branch, a protected branch, or a branch used as a PR base. Do not infer a target from a stale `origin/*` tracking ref.
3. Query live GitHub data for **all open PRs whose head is this exact branch in the origin repository**. Record each number, title, URL, base, and head SHA. Closed or merged PRs need no close action. If an open PR's identity or head cannot be verified, stop.
4. Read the current remote branch tip with `git ls-remote --heads origin` and the local tip with `git show-ref --verify`, if each exists. Inspect `git worktree list --porcelain` and the target worktree's status. If the branch is checked out in another worktree, or the current worktree has uncommitted changes that prevent switching branches, stop and explain what needs attention. Never delete or overwrite those changes; `$abort-changes` is a separate, confirmed operation.
5. If there is no open PR and neither branch ref exists, report that there is nothing to abort.

## Show the deletion plan and ask

Before any close, checkout, or deletion, show:

- Repository and exact branch name.
- Every open PR that will be closed, or "none".
- Whether `origin/<branch>`, the local branch, and its local remote-tracking ref exist; give each current SHA and say which will be deleted.
- Any commits on the branch not reachable from the default branch, when the comparison can be made, and any worktree switch needed to free the local branch.
- Exactly what will be kept, including committed default-branch history, unrelated branches, and any ignored files.

State plainly: **"This is destructive and cannot be undone by this skill. Deleted branch refs and unmerged commits may be impossible to recover."** Ask for explicit confirmation of this specific plan. Silence, a prior general request to use the skill, or confirmation of an older plan does not count. If the user declines, stop without changing anything.

## Execute only after confirmation

1. Recheck the open PR set, PR head SHAs, branch tips, worktree use, and clean status against the approved plan. If anything material changed, show a revised plan and ask again.
2. Close each listed open PR without GitHub's automatic branch-deletion option. Verify each is closed before continuing.
3. If the remote branch exists, delete only that ref with an explicit SHA lease, for example `git push --force-with-lease="refs/heads/${branch}:${remote_sha}" origin ":refs/heads/${branch}"`. If the lease fails, stop and report the partial result; do not delete the local branch. Never use an unguarded remote delete.
4. If the local branch exists and is currently checked out in a clean worktree, switch to the default branch. If that branch is checked out in another worktree, detach at the freshly fetched default-branch commit instead. Delete the target local branch with `git branch -D -- "$branch"` only if it exists. Remove only its stale `origin/<branch>` tracking ref if present. Never run `git reset --hard`, `git clean`, or delete a worktree here.
5. Verify live PR states, the remote ref, and both local refs. Report exactly what succeeded and any partial failure.

Quote branch names in shell commands. Never use broad branch globs or delete additional branches found during inspection.
