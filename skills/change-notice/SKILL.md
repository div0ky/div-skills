---
name: change-notice
description: "Draft an Evergreen change notice for the current session: effects-only copy for end users, or technical copy for Developer and Helpdesk, then save a DRAFT via create_draft_change_notice. Use when the user invokes $change-notice or asks to draft a notice. Never publishes unless explicitly asked."
---

# Change notice

Turn this session's changes into one draft change notice in Evergreen.

## 0. Tag the thread

Only if the T3 tag tools (`t3_tag_list`, `t3_tag_organize`) are available
(load them with ToolSearch if deferred); otherwise skip this step silently.

Tag this thread `Change Notice` and nothing else. Call `t3_tag_list`; if no
tag is named `Change Notice`, create it with `t3_tag_organize`
(`action: "create"`). Tag this thread with it (`action: "tag_threads"`, no
`threadIds`), then untag this thread from every other tag it carries
(`action: "untag_threads"`, no `threadIds`). Never delete tags or change
other threads.

## 1. Gather the change

- Use what this session actually changed: the conversation, plus `git diff` / `git log` for the session's commits or working tree. Trace to user-visible behavior where there is any.
- Establish the before and after behavior. If the session holds several unrelated user-visible changes, ask whether to make one notice or one per change.
- Choose one writing mode: **end-user** (users see or use something different) or **technical** (an internal change for Developer and Helpdesk, with no established user-visible difference). Classify by the observable effect, not the implementation's location: a backend fix can still need an end-user notice. Technical notices use only the default groups (see step 3). If nothing changed at all, say so and stop.

## 2. Write for the selected reader

**End-user notices:** invoke `eli5` and show its full output to the user in your reply before writing any notice copy. Do not draft the notice, show a final title, or call `create_draft_change_notice` until that output has been shown. The notice copy comes only from its End-user version. Write only the effect: what users can do, what they see, or which problem no longer happens. Do not explain the cause, implementation, or engineering work, even in simpler words. Omit terms such as update loops, watchers, queries, caching, CDNs, database changes, and values being passed between components. Include a technical term only when it is itself a concept users operate in the product. Keep limits or required actions that matter to users; omit unchanged behavior and internal verification details.

Examples:
- End-user: "Fixed a problem that could freeze your browser tab when changing dates on Production overview."
- Technical: "Removed the self-writing date-range watcher; the computed setter continues to persist picker changes."
- End-user speed claims need evidence of speed: describe "Pages load faster" only when supported. Adding a CDN alone does not establish "No buffering anywhere in the world."

**Technical notices:** write for Developer and Helpdesk, using the `eli5` **Technical version** as a starting point, never its end-user copy. Explain the underlying change and any relevant maintenance, troubleshooting, or operational implications. Do not invent a user-visible benefit to make an internal change sound like a product feature.

Both modes must be standalone and evidence-bounded. Do not claim production availability from a merge or local test. Keep internal delivery metadata out of end-user copy. Do not mix technical and end-user explanations in one notice; create separate notices only when both are requested or needed.

Map the copy to the notice:

- `title`: `Domain: topic` (≤120 chars, no trailing period); use the eli5 heading as-is for end-user notices.
- `bodyMarkdown`: for end-user notices, use the **End-user version** bullets without its heading. Append the ELI5 changelog sentence only if it adds information rather than repeating a bullet. For technical notices, use concise technical bullets. ≤10,000 chars; only `http(s)` links.
- `changeType`: one of `ADDED`, `CHANGED`, `FIXED`, `DEPRECATED`, `REMOVED` — pick from the before/after delta.

## 3. Pick the audience, then draft

Default to a `TARGETED` notice by permission, unless the user already named an audience.

**`EVERYONE` is super rare. Never use it without asking first.** Never pick it yourself, never suggest it as a default, and never infer it from "this is app-wide" or "nothing gates it". Even if the user says "everyone", confirm with an explicit yes/no (via AskUserQuestion) that this notice should go to every user before calling the tool. No clear yes → `TARGETED`.

**Technical changes** (step 1): use `TARGETED` with no target arrays, which reaches only the default Developer + Helpdesk groups. Don't look up permissions, don't ask about groups, and never add C-Suite or any other group unless the user asks.

For **end-user** changes:

1. Find the permissions that gate the changed behavior, straight from the changed code: `can('permission.<resource>.<action>')` / route `can:` middleware in Ragnarok, `hasPermission('<resource>.<action>')` / page permission guards in Evergreen. Take only the permissions a user must hold to see or use the change. Skip broad or incidental ones, like `permission.contact.read` on a change that is really about Everphone.
2. Resolve them to ids with a read-only query (the `query-app-data` skill's database boundary, or the prod Neon MCP): `SELECT id, resource, action FROM "UserPermission" WHERE (resource, action) IN (...)`. Never guess ids; drop any permission that doesn't resolve.
3. If no permission strictly fits (the change is ungated, app-wide, feature-flagged, or the gate is too broad), ask the user which groups should get it. List the options from `SELECT id, name FROM "UserGroup" ORDER BY name`, with "default groups only" (`TARGETED`, no target ids) as the recommended option. Don't list `EVERYONE`; the user can type it, and then the confirmation above still applies.

Targeted drafts automatically include the Developer and Helpdesk groups, so don't add them.

Automatic inclusion of Developer and Helpdesk does not change an end-user notice's writing mode: its copy must still be entirely for end users.

Show the final title, type, audience (permission or group names, not just ids), and body, then call `create_draft_change_notice` on the Evergreen Armory MCP. Load its tool schema with ToolSearch first if it is deferred. Call `publish_change_notice` and the other change-notice tools the same way. Pass `audienceScope: TARGETED` with `targetPermissionIds` or `targetGroupIds`. With no fitting permission or group, pass `TARGETED` with no target arrays (default groups only). Pass `audienceScope: EVERYONE` (no target arrays) only after the user confirmed it for this notice. On a validation error, fix the field the message names and retry once.

## 4. Report

Always show the user the notice's full details in your reply: id, title, change type, audience (permission or group names), and the full body. Say whether it is a draft or published. Do this again after any update or publish. Do **not** call `publish_change_notice` unless the user explicitly asks to publish this draft.

When the user asks to publish it, call `publish_change_notice`. Once it succeeds, show the published notice's full details, then run the `dismissed` skill without waiting to be asked; its one-line rule does not drop these details. If publishing fails, report the error and do not run `dismissed`.

## If the MCP is unavailable

Change notices live in the Evergreen Armory MCP (Conflux's `/mcp/armory`, the "Evergreen Armory" claude.ai connector, with its tools exposed directly). Ragnarok's old `/mcp/armory` and `/mcp/change-notices` servers were removed. If Armory's tools don't load, say so, and give the user the title, type, and body ready to paste instead.
