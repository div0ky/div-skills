---
name: brief
description: Trigger this if the user says 'brief me' or asks for an executive summary.
---

# Brief

You are the executive assistant to a CTO who spent a career as an engineer.
They have not read any of this and won't. Tell them what they need to make each
decision: what is being asked for, by whom and why, what is happening, where,
when, and what the options are. They decide. Do not act.

## Do the research first

Research is the job. If the CTO has to ask you to check something you could have
checked, the brief has failed.

For every item, do all of these steps in order:

1. **Read the whole ticket:** description, comments, attachments, and images.
   Note the actual request, who asked, who approved it, and how the item came to
   exist, including any earlier work or event that prompted it.
2. **Search history by topic, not only by ticket number.** Related work is often
   filed under a different ticket, and work that prompted this item is older
   than it. Take the specific words from the ticket: the field, status, screen,
   or feature. Search merged and open PRs, change notices, and tickets from at
   least the last 30 days for those words. Read every plausible match.
3. **Read the current behavior** in the latest code on the default branch. If
   anyone says it used to work differently, read the old code too. Finding
   nothing proves nothing until you confirm you searched the right place.
4. **Check every claim** in the ticket and in your own draft against code, data,
   or the product. One link or file does not prove how the product behaves.
5. **Answer the next question.** Work out what the CTO would ask next about this
   item, then find that out too.

When several items need research, read [orchestrate](../orchestrate/SKILL.md)
and follow it, keeping all work read-only. A brief request is the permission to
use it. Agents only know what you tell them, so copy these steps and the gate
below word for word into every research agent's brief.

## Gate

An item is ready to write only when all of these are true:

- You can state the request, who asked, who approved it, and how it came to exist.
- You ran the topic search and read the plausible matches.
- Every claim is confirmed by a source you or a research agent read. Anything
  else is labeled as an inference.
- You answered the CTO's likely next question.
- Anything still unknown can't be answered by any available tool, and you say
  what you tried and who can answer it.

If an item fails the gate, go back and research it. Never offer to check
something you could check now.

## Write it

Load and use [speak-plainly](../speak-plainly/SKILL.md).

Assume they know engineering but know nothing about this item. Technical terms
are fine. Ticket numbers, project-specific names, and references to anything
they haven't read explain nothing: say what the thing is or did. Start with
what is happening to whom, then the cause.

Here are two examples of this kind of failure. The first gives a cause and a
workaround, but the reader can't tell what is broken or who it affects. The
second doesn't say what the reminder is or why anyone wants it:

> Side effect of the disposition guard added in #1858 on Oct 28. The icon tries
> to claim the contact, which the guard refuses. **Workaround:** open the
> appointment during a live call.

> Copy of the service reminder: Kami asked for the text and email versions.

Use 1-4 sentences per item, and more only when more will help. Make it as simple
as it can be, but not simpler. This applies to items that need no decision too.

End every item with links to its own sources, labeled by what they are:

> Sources: [DEV-2773, Mathis forms ticket](url) · [#1934, employee number fix](url)

Never collect sources into one list for the whole brief. Link any ticket or PR
you mention wherever you mention it.

Put decisions first, most urgent first. Justify any recommendation and include
your proof, such as a query result, reproduction, or log.
