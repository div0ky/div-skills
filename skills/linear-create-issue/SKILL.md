---
name: linear-create-issue
description: Create a Linear issue for completed or in-progress work, assign it to the current user, classify it with status, priority, label, and T-shirt size, add a completion summary comment, then create and switch to a git branch generated from the new Linear issue. Use when the user asks to make a Linear issue for a task, create a DEV ticket, file work after a completed fix, or start a branch from a new Linear issue.
---

# Linear Create Issue

## Overview

Use this skill to turn actual work into a correctly classified Linear issue and a matching local git branch. The workflow is intentionally strict because it creates live Linear state and changes the local branch.

## Required Tools

Use the available Linear plugin or MCP tools for all Linear reads and writes. If they are not currently exposed, discover them with `tool_search` or the available tool-discovery mechanism before concluding they are unavailable. Do not use computer use or browser UI automation while suitable Linear plugin or MCP tools are available.

Only when those tools are unavailable or cannot authenticate, explain what is missing and ask the user whether to use computer use as a fallback. Wait for explicit approval before accessing Linear through the UI. A rejected write is not tool unavailability; follow the safe-rewrite guidance below rather than switching to the UI.

Use local git commands for branch inspection and branch creation. Preserve all existing worktree changes.

## External Disclosure Boundary

Treat every Linear title, description, comment, attachment, and metadata value as content sent to an external system. Before each Linear write, rewrite the local evidence into the least-disclosure summary that still makes the issue useful:

- Describe the problem, outcome, implementation category, and verification at a high level.
- Omit secrets, credentials, personal or customer data, production payloads, incident details, private repository identifiers or URLs, internal database or table names, exact file paths, raw logs, stack traces, and exploit details.
- Generalize sensitive implementation nouns instead of reproducing or lightly redacting them. For example, say `persistence migration` or `service configuration` when the exact private name is unnecessary.
- Keep sensitive evidence local. Never paste it into Linear merely to justify the summary.

Do not add a separate consent preflight to this skill. Attempt Linear actions directly and let the connector's configured permission mode determine whether the platform surfaces an approval control. Do not ask the user an agent-authored disclosure-consent question before calling Linear, and do not turn a platform approval into a repeated conversational loop.

If Linear rejects specific content, immediately make the rejected fields more abstract and retry. If needed, reduce the issue to a concise outcome-based title, a generic problem/fix/verification body, and the required classification metadata. Treat the rejection as a blocker only after a minimal safe payload still does not satisfy the connector. Report the blocked field or category without echoing the sensitive value.

## Workflow

Follow these steps in order. Do not skip classification discovery or use defaults for label or size.

1. Inspect the current work.
   - Run `git status --short`.
   - If the completed fix is not obvious from the conversation, inspect the relevant diff with `git diff --stat` and focused file reads.
   - Summarize the actual completed scope in your own words before creating the issue, then convert it to the least-disclosure Linear summary required above.

2. Discover Linear metadata.
   - Find the `DEV` team.
   - Find the current Linear user and assign the issue to that user.
   - List issue statuses for `DEV` and select the status named `In Progress`.
   - Use priority `Medium`.
   - List available issue labels and select exactly one label that best fits the work. Do not create a label unless the user explicitly asks.
   - Choose the T-shirt size that best fits the actual scope of the work. Do not choose a default size, and do not spend time discovering the scale; it is fixed below. `DEV` uses Linear's T-shirt estimate scale, which is the numeric `estimate` field, not labels. Pass the number as `estimate` to `save_issue`; Linear displays it as the letter.

     | Size | `estimate` | Typical scope |
     |------|-----------|---------------|
     | XS | 1 | One targeted fix or config/permission change; a few lines or one file. |
     | S | 2 | Small bug fix or tweak touching a handful of files. |
     | M | 3 | A self-contained feature or improvement, or a bug spanning several layers. |
     | L | 5 | A multi-part feature or release bundling several changes. |
     | XL | 8 | A large initiative: new app, migration, or multi-system build. |

     When torn between two sizes, pick the smaller one and move on.

3. Create the Linear issue.
   - Create the issue in `DEV`.
   - Use a concise title that describes the completed task.
   - Write a least-disclosure body that explains the problem category, implemented outcome, and verification performed or still missing without exposing sensitive local evidence.
   - Set assignee, status `In Progress`, priority `Medium`, the single chosen label, and the selected T-shirt size as its numeric `estimate` during creation when the tool supports it. Otherwise create first, then update the issue immediately with the missing fields.

4. Add the completion comment.
   - Add one least-disclosure Linear comment summarizing the completed fix.
   - Use plain text for the comment body; images are also allowed. Do not include bare URLs, Markdown or HTML hyperlinks, linked citations, non-image attachments, or non-image embeds. Image attachments or inline images must follow the external disclosure boundary above; do not add a separate link to the image. Summarize other supporting evidence in words.
   - Include verification status. If tests were not run, say so plainly.

5. Create and switch to the branch.
   - Generate the branch name from the new Linear issue identifier and title.
   - Prefix the branch with the running agent's name: `claude/<issue-id-lowercase>-<short-slug>` in Claude Code, `codex/<issue-id-lowercase>-<short-slug>` in Codex, unless the repository or user specifies a different branch format.
   - Create and switch to the branch with `git switch -c <branch>`.
   - If the branch already exists, stop and ask before switching or renaming anything.

6. Report the result.
   - Include the Linear issue identifier/title, selected label, selected size, branch name, and any verification gaps.

## Guardrails

- Do not reference Linear issue keys or branch names inside code, comments, docs, commit messages, or PR descriptions when the repository forbids that.
- Do not overwrite, stash, reset, or discard worktree changes.
- Do not create multiple labels or sizes.
- Do not silently substitute another team if `DEV` is unavailable.
- Do not proceed with a guessed assignee, status, or label when Linear metadata cannot be fetched.
- For plugin or MCP actions, do not impose a manual consent requirement that is not surfaced by the connector's configured permission mode. The computer-use fallback requires the explicit approval described above.
- Do not paraphrase a connector approval request into repeated assistant messages; use the platform approval control and continue when the tool permits it.
- Do not turn a content-policy rejection into an approval loop; attempt the safe rewrite and minimal-payload retry first.
