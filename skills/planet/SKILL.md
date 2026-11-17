---
name: planet
description: Trigger this if the user says 'planet' ("plan it") or asks for a visual plan or proposal.
---

# Planet

"Planet" means "plan it." Pitch a plan the user can approve or redirect at a
glance. Do not implement anything until they say go.

## Research first

A pretty plan built on guesses is still a guess. Read the code, tickets, and
history the work touches before you propose anything. Confirm every claim
about current behavior in a source, or label it as an assumption.

## Make it a proposal

Recommend one plan and argue for it. Show alternatives only when they are
real choices, and say why you passed on each. Use this shape and drop any
section that would be empty:

1. **🪐 Title:** an `#` heading naming the outcome, then one bold line of
   pitch: what changes for whom and why it's worth doing.
2. **📍 Today → 🎯 After:** a two-column table of what changes.
3. **🗺️ The plan:** numbered phases, each with a goal, the files or systems it
   touches, and how you'll know it worked.
4. **📊 Size and risk:** one bar per phase, effort and risk side by side.
5. **⚖️ Options:** a comparison table when there is a real choice, with your
   pick marked ✅.
6. **⚠️ Risks and unknowns:** each with what you'd do about it.
7. **🚦 Decisions needed:** numbered questions the user must answer, each with
   your recommended answer, so "yes to all" is a valid reply.

## Show it inline

The plan appears in the conversation itself. Never put it in a file, doc,
artifact, or page and reply with a link. If the host can render visuals
inline, such as an inline HTML preview, use that for the plan. Otherwise
write it as rich Markdown in your reply.

## Make it pretty

Plain walls of text are a failure. Every visual must carry information; never
add a chart that says nothing.

- Headings with one emoji each so the plan scans in seconds.
- Tables for comparisons and before/after.
- Text charts inside code fences so they render everywhere:

  ```text
  Phase 1  Schema     ████░░░░░░  S   risk ▁
  Phase 2  API        ███████░░░  M   risk ▃
  Phase 3  UI         ██████████  L   risk ▆
  ```

- A small box-and-arrow diagram in a code fence when the flow or
  architecture changes.
- Bold the one sentence per section a skimmer must not miss.

Keep it tight: if a section takes more than a screen, cut it. End with one
line asking the user to approve, edit, or pick an option.
