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

## Make it pretty

Present the plan with the `make-it-pretty` skill: inline in the conversation,
never as a link to a file or page. End with one line asking the user to
approve, edit, or pick an option.
