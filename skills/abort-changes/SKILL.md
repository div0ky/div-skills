---
name: abort-changes
description: "Discard uncommitted file changes (staged, unstaged, and non-ignored untracked) in the current Git worktree. Use only when the user wants to throw away local edits, e.g. \"discard my changes\", \"git reset everything\", \"nuke uncommitted work\". Not for removing or retiring a feature from the codebase (use sunset-feature) or abandoning a branch/PR (use abort-work). Always list every affected path and get explicit confirmation before resetting or cleaning."
---

# Abort Changes

Discard uncommitted changes in the **current worktree only**. Keep commits, branches, PRs, other worktrees, and ignored files.

## Inspect and show the exact effect

1. Confirm the repository root, current branch or detached HEAD, and `HEAD` SHA. Inspect staged and unstaged changes, including deletions, renames, and conflict entries, with `git status --porcelain=v1 -z --untracked-files=all` and the corresponding diffs. Use `git clean -nffd` to preview non-ignored untracked files and directories, including nested Git repositories.
2. List **every affected tracked path** under staged and unstaged changes, and **every untracked file or directory** that cleaning would delete. If a directory is listed, state that its entire contents will be deleted. Do not hide paths behind a count or truncated output. Say whether any nested Git repository would be deleted.
3. If a merge, rebase, cherry-pick, or submodule change needs separate handling, stop and explain it rather than claiming this skill can clear it. If the inventory is empty, report that there is nothing to discard.
4. State the exact operations: `git reset --hard HEAD` will discard the listed staged and unstaged tracked changes; `git clean -ffd` will delete the listed non-ignored untracked paths. State that ignored files, existing commits, branch refs, PRs, and other worktrees will remain.
5. Warn plainly: **"This is destructive and cannot be undone by this skill. Discarded changes and deleted untracked files may be impossible to recover."** Ask for explicit confirmation of this exact inventory and the two operations. Silence or an earlier general request does not count. If declined, stop without changing anything.

## Execute only after confirmation

1. Recheck `HEAD`, branch, worktree, tracked status, and `git clean -nffd` output. If anything material differs from the approved inventory, show the new full inventory and ask again.
2. Run `git reset --hard HEAD`, then `git clean -ffd` for the approved non-ignored untracked paths. Do not add `-x` or `-X` and do not touch another worktree.
3. Verify `git status --porcelain=v1 --untracked-files=all` is empty. Report what was discarded and any remaining state or failure; do not claim completion if the worktree is still dirty.
