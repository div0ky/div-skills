---
name: linear-create-issue
description: Create a Linear issue in DEV and switch to its branch. Use when the user asks to create a Linear issue, file a DEV ticket, or start a branch from a new issue.
---

# Linear Create Issue

Turn actual completed or in-progress work into a classified `DEV` Linear issue
and a matching git branch using the Linear MCP or plugin tools (and call
`link_issue` in T3 Code when available). If an issue already exists for this
work, use `linear-handle-issue` instead — never create a duplicate.

## Workflow

Inspect the work first (`git status --short`, plus `git diff --stat` and focused
reads if the scope is not clear from the conversation), then create the issue
with live Linear metadata (never guess team, assignee, status, or label):

- **Team:** Create in `DEV`. Do not silently substitute another team if `DEV` is
  unavailable.
- **Assignee:** Assign to the currently authenticated Linear user.
- **Status:** Use the `DEV` status named `In Progress`.
- **Priority:** Set to `Medium` unless the user specifies another priority.
- **Label:** Pick one existing team label that best fits the work. Do not create
  labels unless asked.
- **Size:** Set `estimate` using the `DEV` T-shirt scale (numeric `estimate`
  field, not labels). Do not pick a default size; when torn between two sizes,
  pick the smaller one.

| Size | `estimate` | Typical scope |
| --- | --- | --- |
| XS | 1 | One targeted fix or config/permission change; a few lines or one file. |
| S | 2 | Small bug fix or tweak touching a handful of files. |
| M | 3 | A self-contained feature or improvement, or a bug spanning several layers. |
| L | 5 | A multi-part feature or release bundling several changes. |
| XL | 8 | A large initiative: new app, migration, or multi-system build. |

- **Wording:** Use [speak-plainly](../speak-plainly/SKILL.md) for the title,
  body, and comments.
- **Title and body:** Write a concise outcome-based title and a high-level body
  covering the problem, implemented outcome, and verification status.
- **Completion comment:** Add one high-level comment summarizing the completed
  fix and verification status. If tests were not run, say so plainly.

## Branch

Generate the branch from the new issue identifier and title using the running
agent's prefix unless the repo or user specifies another format:
`claude/<issue-id-lowercase>-<short-slug>` in Claude Code,
`codex/<issue-id-lowercase>-<short-slug>` in Codex.

Create and switch with `git switch -c <branch>`, preserving all worktree changes
(never stash, reset, or discard). If the branch already exists, stop and ask
before switching or renaming anything.

## Posting to Linear

Check every title, description, and comment for secrets, credentials, customer
data, and private internal details before writing — keep summaries high-level
and omit exact file paths, internal table names, raw logs, and stack traces.
Keep comments plain text (images are fine; skip bare URLs and hyperlinks).

Attempt Linear writes directly without a separate consent prompt. If Linear
rejects content, make it more abstract and retry before treating it as a
blocker. Only if Linear tools are unavailable or cannot authenticate, report
what is missing and ask before falling back to browser UI. Follow repository
rules if a repo forbids referencing Linear keys or branch names in code,
commits, or PRs.

Report the issue identifier and title, selected label and size, branch name, and
any verification gaps.
