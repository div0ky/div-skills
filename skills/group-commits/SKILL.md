---
name: group-commits
description: Group git worktree changes into a series of coherent commits, staging unstaged or untracked related changes unless they look unintentional or unrelated. Use when the user asks to make grouped commits, split changes into logical commits, commit all current work, clear the git stage, or run a commit workflow that stops only after intentional changes have been committed and `git diff --cached --quiet` succeeds.
---

# Group Commits

## Overview

Make a sequence of focused commits from the current git worktree. Include staged, unstaged, and untracked changes that appear intentional and related to the requested commit set. Continue until there are no intentional changes left to commit and the index is clear.

## Guardrails

- Treat the whole worktree as the candidate commit set by default. Stage unstaged and untracked changes when they clearly belong with the same current work.
- Preserve changes that look unintentional, unrelated, local-only, generated accidentally, or too ambiguous to classify. Do not commit those changes without explicit confirmation.
- Do not use broad `git add .` or `git add -A` until after inspecting `git status --short` and confirming the entire worktree belongs in the commit set. Prefer path or patch staging for known commit groups.
- If the current branch is `main` or `master`, warn the user before the first commit and ask whether to continue. Do not commit on `main` or `master` until the user confirms.
- Do not rewrite history, amend commits, reset the worktree, or discard changes unless the user explicitly asks.
- Stop and report the blocker if a commit cannot be made cleanly because related and unrelated hunks are interleaved in a way that cannot be separated confidently.

## Workflow

1. Inspect repository state:
   - Run `git branch --show-current`.
   - Run `git status --short`.
   - Run `git diff --cached --stat` and `git diff --cached --name-status`.
   - Run `git diff --stat` and `git diff --name-status`.
   - Inspect untracked paths from `git status --short`.
   - If there are no staged, unstaged, or untracked changes, say so and stop.

2. Apply the protected-branch check:
   - If the branch is `main` or `master`, tell the user commits would be made on that branch and ask for explicit confirmation.
   - Continue only after confirmation.

3. Classify the worktree:
   - Read enough of `git diff --cached`, `git diff`, and relevant untracked files to understand all current changes.
   - Identify intentional changes that belong to the user's current work.
   - Identify unrelated or suspicious changes and keep them out of commits. Examples include editor backups, local config or secret files, accidental debug prints, broad formatting churn unrelated to the staged intent, build outputs without matching source changes, and files whose purpose is unclear.
   - If a change is ambiguous but likely important, ask before committing it. If it is merely unrelated, leave it unstaged and mention it in the final report.

4. Plan commit groups from the intentional changes:
   - Group by behavior or intent, not by file extension alone.
   - Prefer small, reviewable commits that each build and make sense independently.
   - Keep generated files, lockfiles, migrations, tests, and implementation changes with the commit they support when that is the clearest review unit.
   - Include unstaged and untracked changes in the group they support instead of leaving them behind just because they were not staged at the start.

5. Commit one group at a time:
   - Stage only the hunks for the next group.
   - Use `git add <path>` for files whose full content belongs in the next group.
   - Use `git add -p` or `git apply --cached` with a reviewed patch when only selected hunks belong in the next group.
   - Use `git commit -m "<subject>"` after confirming the index contains only that group with `git diff --cached --stat` and, when needed, `git diff --cached`.
   - Use imperative, concise commit subjects. Add a body only when it materially helps future readers.

6. Repeat until intentional changes are committed:
   - After each commit, run `git diff --cached --name-status`.
   - Run `git status --short` to catch remaining unstaged or untracked intentional changes.
   - Continue planning, staging, and committing remaining intentional changes.
   - Finish only when `git diff --cached --quiet` succeeds and remaining unstaged/untracked changes, if any, have been classified as unrelated, suspicious, or intentionally left out.

7. Report the result:
   - List the commits created with short SHAs and subjects.
   - State that the stage is clear.
   - Explain exactly what unstaged or untracked changes remain and why they were not committed.
   - Mention any tests or verification run, if applicable.

## Splitting Safely

When changes should be split into multiple commits, first understand whether files contain both staged and unstaged hunks:

```bash
git status --short
git diff --cached --name-only
git diff --name-only
```

If a staged file also has unstaged changes, avoid `git add <path>` because it can stage more than the original index content. Prefer interactive staging or index-only patch application for that file.

For simple file-level splits where files have no mixed-intent overlap, it is acceptable to unstage the index with `git restore --staged :/`, stage the files for one group, commit, and repeat. Before doing this, make sure the remaining changes can be restored from the worktree without including unrelated edits.

For untracked files, inspect names and contents before staging. Stage new files with the commit group they support, but leave them untracked if they look like scratch files, logs, local environment files, generated artifacts without matching source changes, or unrelated work.
