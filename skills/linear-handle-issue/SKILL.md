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

## Common handling scenarios

Helpdesk and Evergreen-synced tickets mirror Linear comments and statuses to the
reporter using comment prefixes:

- **Closing a ticket:** Include a comment prefixed with `reason: ` (for example,
  `reason: This was fixed in the latest update.`). The reporter sees it in the
  ticket conversation and under **Why this ticket was closed** once the Linear
  status moves to a closed state. The status change itself can happen without a
  reason, so post the `reason:` comment explicitly. Because a `reason:` comment
  is already visible to the reporter, you only need that one comment when
  explaining a closure — do not add a separate `public:` comment for the same
  explanation. Editing a `reason:` comment replaces the close reason, and
  reopening a closed ticket clears it (post a new `reason:` comment if you close
  it again).
- **Replying to the reporter (user-visible update):** Prefix any comment the
  user should see with `public: ` (for example, `public: We're looking into it.`).
  The reporter sees it as a regular reply in the ticket conversation. Write both
  `public:` and `reason:` comments directly for the user in plain language
  without internal engineering details.
- **Internal notes (default):** Leave comments unprefixed so they stay internal
  and hidden from the reporter. Use unprefixed comments for investigation notes,
  description clarifications, handoffs, and technical verification details.
- **Prefix format:** Put `reason: ` or `public: ` at the start of the comment.
  Evergreen strips both prefixes from the displayed text and accepts either
  casing.

## Posting to Linear

Check every title and comment for secrets, credentials, customer data, and
private internal details before writing. Keep comments high-level and plain text
(images are fine; skip bare URLs and hyperlinks). When finishing or handing off,
add a brief unprefixed completion comment with the outcome and verification
status, plus a `reason:` comment if you are closing the ticket. Follow
repository rules if a repo forbids referencing Linear keys in commits or PRs.
