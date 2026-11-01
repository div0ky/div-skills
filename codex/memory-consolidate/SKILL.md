---
name: memory-consolidate
description: "Weekly consolidation pass over Aaron's Basic Memory Cloud projects (wintergreen and Spurlock): fold the week's new session notes into topic hub notes, mark notes that later notes replaced, and move unambiguously misfiled notes. Use when the weekly scheduled run fires, or when the user asks to consolidate, tidy, or roll up Basic Memory. Not for writing a single session note (use memory-capture)."
---

# Memory Consolidate

Agents save a dated note at the end of most sessions. Recording is not the problem; this pass keeps the notes usable. It folds new notes into "current state" hubs, marks replaced notes, and fixes misfiled paths. It never changes application code or business data.

## Projects and their rules

Pass `project_id` explicitly on every call. Read each project's rules note first and follow it over this skill when they disagree.

| Project | project_id | Rules note |
|---|---|---|
| wintergreen | `b64bc763-699b-473d-9585-fb04a0a1768d` | `midtown-tech/wintergreen/instructions/startup-router` and `midtown-tech/wintergreen/decisions/repository-memory-organization` |
| Spurlock | `8c452d4b-7f1e-4b85-88bd-2567cbc2c596` | `midtown-tech/spurlock/standing-rules/spurlock-folder-map` |

## 1. Collect the week

For each project, call `recent_activity` with `timeframe` "7d" and `output_format` "json", paging until done. Read every new or changed note in full; `read_note` paginates, so keep reading pages. Skip notes this skill wrote on its previous run.

`updated_at` is also bumped by moves and by superseded banners, so it doesn't mean the content changed. Judge what's new by the dates written in the note body and its change table. Skip notes whose only recent change is a move or a banner.

## 2. Fix misfiled notes

A note is misfiled only when its path repeats the workspace or project as a folder, such as `midtown-tech/wintergreen/…`, `Midtown Tech/Wintergreen/…` or `wintergreen/…`, or when it sits in a folder the rules note sends elsewhere (for example Spurlock `hiring/` → `midtown/hiring/`). Move it with `move_note` and `destination_folder` set to the obvious intended folder, which keeps its permalink. Don't move anything else, and don't create folders the rules note doesn't list. If the right folder is unclear, report the note instead of moving it.

## 3. Update hubs

Hub notes say where a topic stands now, with links to the dated notes as evidence. Current hubs:
- wintergreen `lead-scoring/Lead Scoring - Current State`: the Ragnarok lead score leaderboard, scoring, explanations, and assignment simulation.
- wintergreen `apps/everphone/Everphone - Current State`: Everphone bots, Eva, classification/shadow mode, incidents.
- An app overview or plan hub already serves as the hub for its folder (for example the Evergreen → Ragnarok migration plan).

For each new note that belongs to a hub's topic:
1. Rewrite the affected hub sections in place so they state the current position. Don't append a dated log.
2. Cite the note's permalink on every bullet it supports.
3. Add a row to the hub's change table.
4. Use `edit_note` with the `expected_checksum` from your read. On a conflict, re-read and merge.

When three or more notes from the last 30 days share a topic that has no hub, create one with `note_type` knowledge, following `Templates/Knowledge Note Template`: a `[scope]` and a `[source]` observation, plus typed relations. Put it in the topic's existing folder and link it from the nearest index or overview. List any new hub in the report.

## 4. Mark replaced notes

When a newer note reverses, replaces, or completes something an older note states, don't delete the older note. Prepend one line under its title:

> **Superseded (YYYY-MM-DD):** <what changed, in one sentence>. Current: [[<newer note or hub>]].

Then add a `superseded_by [[…]]` relation. Only mark a note when you can quote the conflicting statements from both notes. Leave anything less certain for the report. Exception: wintergreen sunsets follow the tombstone rule in the Startup Router.

## 5. Log and report

Append one dated line to each project's `log.md`, saying what moved, which hubs changed, and what was marked superseded. Then return a short report:
- Notes moved (from → to).
- Hubs updated or created.
- Notes marked superseded, with the evidence.
- **Needs Aaron:** possible conflicts you didn't mark, misfiled notes with no obvious home, and topics that look like they need a decision.

## Never

- Never delete a note (outside the sunset tombstone rule, which needs the user).
- Never rewrite a session note's own content beyond the superseded banner and relation.
- Never save credentials or customer records.
- Never change the rules notes themselves; propose changes in the report instead.
