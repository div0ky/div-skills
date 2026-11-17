---
name: make-it-pretty
description: Trigger this if the user says 'make it pretty' or asks for a reply, plan, or report that scans at a glance.
---

# Make It Pretty

Plain walls of text are a failure. Make the reply scan in seconds, and make
every visual carry information. Never add a chart that says nothing.

## Show it inline

The result appears in the conversation itself. Never put it in a file, doc,
artifact, or page and reply with a link. If the host can render visuals
inline, such as an inline HTML preview, use that. Otherwise write rich
Markdown in your reply.

## Tools

- Headings with one emoji each.
- Tables for comparisons and before/after.
- Text charts inside code fences so they render everywhere:

  ```text
  Phase 1  Schema     ████░░░░░░  S   risk ▁
  Phase 2  API        ███████░░░  M   risk ▃
  Phase 3  UI         ██████████  L   risk ▆
  ```

- A small box-and-arrow diagram in a code fence when a flow or architecture
  changes.
- Bold the one sentence per section a skimmer must not miss.

## Keep it tight

If a section takes more than a screen, cut it. Drop any section that would be
empty. Pretty never replaces accuracy: don't round, invent, or decorate facts
to fill a chart.
