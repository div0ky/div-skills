---
name: document-wintergreen
description: Document a user-specified Wintergreen repository section, page, or feature end to end in Basic Memory Cloud, updating technical notes and linked coverage indexes from source code.
---

# Document Wintergreen

Use the scope supplied alongside the invocation, for example:
`$document-wintergreen Document Evergreen's scheduling section, including its detail pages and actions.`

This is documentation work. Read application source; do not change application code, fix discovered bugs, execute business mutations, or deploy. Writing the requested documentation and its navigation links to Basic Memory Cloud is part of the task.

## Destination and starting context

- Basic Memory Cloud workspace: **Midtown Tech**.
- Project: **wintergreen**.
- Project ID: **b64bc763-699b-473d-9585-fb04a0a1768d**.
- Pass `project_id: "b64bc763-699b-473d-9585-fb04a0a1768d"` explicitly on every project-scoped memory operation. If a tool only accepts `project`, pass this ID there. Never rely on a default or use getting-started. Do not create a replacement project.
- Discover the connected Cloud tools and inspect their current schemas. Use the Cloud plugin, not a local memory store or CLI login.
- Read `memory://wintergreen/index`, Wintergreen Architecture, the relevant app overview, linked organization guidance, and existing notes for the requested area. If a URI does not resolve, search within this project and use its returned identifier.
- Read **Evergreen Reporting - Index** and a representative page such as **Evergreen Reporting - Appointments** as depth and structure references. They are examples, not proof of current implementation.
- Discover existing folders, titles, and permalinks before choosing destinations. Current Reporting notes live under `midtown-tech/wintergreen/apps/evergreen/reporting`; follow the actual app's conventions.
- If Cloud access fails, continue source analysis and keep local drafts, but report that publishing and project verification are blocked. Never claim local drafts were saved to Cloud.

## Establish the scope and source basis

Locate the Wintergreen checkout from the current project context and verify its repository identity. If multiple checkouts or repositories make the source ambiguous, ask which to use. Record the remote, branch, full commit SHA, review date, and relevant uncommitted changes. Do not discard changes or imply that a commit link proves uncommitted behavior.

Build an inventory from the relevant navigation configuration, routes, and module entry points before drafting. Include nested/detail pages, hidden or flag-gated routes, and actions belonging to the requested features. Record route, navigation label, entry point, inclusion/exclusion, and planned note for each item. A backend-only feature can use a module or service entry point instead of a route.

Ask the user if the scope is ambiguous after this inspection; do not silently choose among materially different sections. Otherwise state the boundary and proceed without a confirmation step. Trace shared dependencies as needed without expanding the inventory into unrelated features. Keep the original inventory for the final coverage comparison.

## Trace implementation

Follow active imports, calls, configuration, controller selection, and data transformations end to end. Establish the active frontend-to-backend chain, then explain it from data sources through services/endpoints to the frontend. Search other callers of shared logic when needed to understand actual semantics.

Resolve app-versus-layer component overrides, auto-imports, aliases, and runtime/configuration selection. Treat `apps/evergreen/legacy-ref` as historical reference only, never proof of active or deployed behavior. Distinguish source-configured behavior from independently verified runtime/deployment facts. If an external backend or worker is inaccessible, document the known contract and the missing evidence.

For each page or feature, cover the following with concrete source evidence. Mark absent items as not applicable when useful; label unknowns rather than filling gaps by inference.

- Purpose, users, and reason for existence; explicitly label inferred rationale.
- Exact routes, navigation labels, visibility rules, and feature flags.
- Active pages, components, stores, composables, and transport/controller choices.
- Actual backend(s): Encore, Canopy, Evergreen Nitro, legacy tRPC, Convex, external services, or others found in the call chain.
- HTTP methods and full endpoint paths, socket events, request parameters and defaults, response shapes, and supporting lookup endpoints. Include meaningful validation and error contracts.
- Backend handlers, services, queries, database entities/relations, and background processes.
- Calculations and business rules, date boundaries and timezone semantics, filtering, sorting, pagination, caching, invalidation, and refresh behavior.
- Authentication, authorization, and branch scoping. Separate frontend restrictions from server enforcement, including exports and alternate endpoints.
- Exports, mutations, drill-downs, and downstream effects; describe these from source without executing them.
- Error handling, limitations, and discrepancies between stated intent and implementation. Document bugs without fixing them.
- Commit-linked source references and relevant existing tests. Distinguish tests located/read from tests actually run. Do not run tests that can trigger business side effects.

Use immutable links derived from the verified repository remote and reviewed SHA, with useful line anchors. Verify paths and anchors against that revision. Cite uncommitted differences separately; identify unavailable revisions, external source, and unverifiable deployment details explicitly. Do not include credentials or customer records in notes.

## Clean up stale documentation

Before saving, list every existing note in the section's folder, index, and typed relations, and match each to the current inventory. For each note with no match at the reviewed SHA, find out why with `git log --follow`, route/navigation history, and search:

- **Renamed or moved:** update that existing note to the new route, entry point, and source references (renaming or moving it if the title or folder no longer fits). Do not create a second note.
- **Removed from the code:** delete the note, remove its row from the section index and its relations from the app overview and other notes, and record the removal in the section index (feature, removing commit, date).
- **Not confirmed:** if the evidence can't show whether it was renamed or removed (for example the feature lives behind an inaccessible backend or another repository), keep the note, mark it `possibly stale` in the coverage table, and explain the missing evidence.

Also remove claims, endpoints, and source references inside notes you keep when they no longer match the code. List every deleted, moved, or stale-marked note in the final report.

## Save coherent, discoverable notes

Create or update one technical note per inventory page or feature under the relevant app folder. Avoid duplicate notes for route aliases of the same feature; link aliases in the inventory. Reuse existing note identities and permalinks. Search by title, route, and folder before creating a note.

Use the Reporting example's shape, adapting to the feature: documentation basis table; purpose and behavior; backend-to-frontend flow; endpoint contracts; frontend/state/failure behavior; permissions and business semantics; verification and limits; source trail; observations; typed relations. Preserve enough detail to explain implementation, not just list files.

Read existing notes before editing. Preserve unrelated content, review comments, and pending suggestions; follow the tool's structured-read/checksum requirements. On a revision conflict, reread and merge the intended documentation changes rather than overwriting newer work.

Save a section index containing the original boundary and a complete coverage table:

| Page/feature | Route or entry point | Technical note | Backend(s) | Coverage | Verification gaps |
|---|---|---|---|---|---|

Use honest statuses such as complete from source, partial, or blocked. A complete static trace does not imply runtime verification. Include every original inventory item and explain any discovered additions or exclusions.

Link the section index from the relevant app overview. Update `memory://wintergreen/index` with the documentation area, source revision/date, and accurate coverage status while preserving other areas.

Follow existing typed relation conventions using real note titles or unambiguous permalinks:
- Project index `contains [[App Overview]]`.
- App overview `part_of [[wintergreen]]` and `contains [[Section Index]]`.
- Section index `part_of [[App Overview]]` and `contains [[Feature Note]]` for each note.
- Feature note `part_of [[Section Index]]` and, where consistent, `part_of [[App Overview]]`.

Resolve relation targets to existing or newly saved notes in this project; do not invent disconnected placeholder notes.

## Completion checks

Compare saved documentation with the original inventory; account for every page, feature, and action, and confirm that no note, index row, or relation still points to a removed feature. Verify all cited source paths and commit references. Read back **every** saved or edited note, including the section index, app overview, and project index; paginate until the full content has been checked. Check coverage rows, links, typed relations, and that the returned note identity/project metadata or app URL identifies the wintergreen project ID. Correct omissions and failed writes before reporting completion.

Finish with completed coverage, unresolved verification gaps, and the direct Cloud web link returned for the section index. If interrupted or blocked, report partial coverage accurately and retain a precise remaining-work list in the index when Cloud is available.
