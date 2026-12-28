---
name: linear-handle-issue
description: Handle an existing Linear issue. Use whenever a Linear issue is mentioned or worked on.
---

# Linear Handle Issue

When a Linear issue is mentioned or worked on, fetch the live issue through the
Linear MCP or plugin tools (and call `link_issue` in T3 Code when available).
Never create a duplicate issue; if no issue exists yet, use `linear-create-issue`.

## Checklist

Run through these against the live issue before and during work:

- **Description:** Check whether it matches the actual work. If it is missing,
  outdated, or off-scope, add a comment that clearly describes the real work
  instead of overwriting the original description.
- **Assignee:** Assign the issue to the currently authenticated Linear user.
- **Status:** Update the status to match the current phase (usually `In Progress`
  when starting) and keep it updated through the session (`In Review` when a PR
  opens if the team uses it; `Done` only after merge or completion). Check live
  status first so you do not fight Linear's GitHub automation.
- **Priority:** Set to `Medium` unless the user specifies another priority (or
  keep an already-set priority unless asked to change it).
- **Label:** Ensure one existing team label fits the work. Do not create labels
  unless asked.
- **Size:** Set `estimate` using the `DEV` T-shirt scale (numeric `estimate`
  field, not labels). When torn between two sizes, pick the smaller one.

| Size | `estimate` | Typical scope |
| --- | --- | --- |
| XS | 1 | One targeted fix or config/permission change; a few lines or one file. |
| S | 2 | Small bug fix or tweak touching a handful of files. |
| M | 3 | A self-contained feature or improvement, or a bug spanning several layers. |
| L | 5 | A multi-part feature or release bundling several changes. |
| XL | 8 | A large initiative: new app, migration, or multi-system build. |

## Branch and PR linking

- **Work has not started yet** (clean tree, no commits yet): make sure you are
  on a branch named for the issue (`claude/<issue-id-lowercase>-<short-slug>` in
  Claude Code, `codex/<issue-id-lowercase>-<short-slug>` in Codex, unless the
  repo or user specifies another format). Inspect any existing branch for the
  issue before switching, and preserve all worktree changes.
- **Work has already started** (commits, edits, or an open PR already exist on
  another branch): keep the branch and put `FIXES <ISSUE-ID>` (for example
  `FIXES DEV-1234`) in the PR description footer so Linear links the PR.

## Posting to Linear

Check every title and comment for secrets, credentials, customer data, and
private internal details before writing. Keep comments high-level and plain text
(images are fine; skip bare URLs and hyperlinks).

Comments stay internal by default. For Evergreen-synced helpdesk tickets, start
a comment with a prefix to show it to the reporter in plain, user-facing
language:

- `public: ` — regular reply to the reporter.
- `reason: ` — why the ticket was closed without doing the work (shown in the
  conversation and under **Why this ticket was closed**). Always post one when
  closing as `Canceled`, `Declined`, `Duplicate`, or similar. Never post one for
  completed work (`Done`, `Released`). Already visible to the reporter, so do
  not also post a `public:` comment.

Reporters read both `public:` replies and `reason:` explanations in Evergreen.
They don't know what Linear is and can't access it. Write each message in
plain language so it makes sense on its own.

Before posting a `public:` or `reason:` comment, check the entire message and
remove all references to Linear, links, issue mentions, and bare issue IDs.
Linear can turn even a team key and number like `HELP-123` into a link.
Evergreen may show raw Markdown or a link the reporter can't open. Put any
tracking references only in unprefixed internal notes.

For duplicates, keep the duplicate relationship in Linear. In the `reason:`
message, name the problem you're already tracking, explain why you're closing
this ticket, and say whether the reporter needs to do anything. Don't promise
updates the reporter won't receive.

> reason: We're already tracking the problem with missing appointment reminders,
> so we're closing this extra ticket. You don't need to do anything.

When finishing or handing off, add a brief unprefixed completion comment with
the outcome and verification status. Follow repository rules if a repo forbids
referencing Linear keys in commits or PRs.
