---
name: modernize-conflux
description: >-
  Modernize a Wintergreen feature, page, or workflow onto Conflux (the Effect 4
  backend) and its consumer BFFs for Evergreen web, Cypress mobile, and MCP:
  screen-shaped RPCs, registered permissions, server-enforced branch scope, and
  native Effect clients and UI. Use when asked to modernize or make something
  Effect- or Conflux-native. Not for rebasing PRs (use modernize).
---

# Modernize Conflux

Take the named feature, page, or workflow and move it onto Conflux's newest
patterns—backend behavior, permissions, data scope, consumer interface, and
UI. If the user did not name a target, ask before editing.

Conflux is the Effect 4 backend in `apps/conflux`. Evergreen (Vue web), Cypress
(mobile), and MCP clients each reach it through their own backend-for-frontend.

## Learn the repo's patterns first

Read `apps/conflux/AGENTS.md` before touching code. It is the source of truth
for layers, file placement, and required wiring, and it wins over this skill
when they disagree. Also read what it links to,
`apps/conflux/eslint.config.mjs`, `apps/conflux/src/domain/auth/Permissions.ts`,
and the backend migration registry, then trace a few recently modernized
features end to end (contract, handler, Evergreen page). Inspect the newest
Effect and Conflux modules directly so you target current primitives instead of
deprecated wrappers.

## Respect the BFF boundary

Conflux's rule is "centralize business behavior, specialize consumer
interfaces." Hold to these invariants:

- Put each piece in its layer: consumer-specific shaping in that consumer's
  interface (`web`, `mobile`, `mcp`), behavior shared by more than one consumer
  in `application`, pure rules and typed errors in `domain`, SQL and external
  clients in `infra`. Don't add pass-through `application` wrappers for a read
  only one surface uses, and never let one consumer interface import another.
- Shape web RPCs around a screen or workflow: one typed call that returns what
  the page needs as clean domain schemas, with independent reads fanned out on
  the server. Never mirror a legacy REST endpoint one-to-one or return raw ORM
  rows.
- Keep client-safe files (contracts and domain schemas) free of server, SQL,
  and Node imports, `import type` included. They ship to the client with
  `server/` folders stripped.
- Live change-watch streams (`Watch…`) send lightweight signals, not row
  payloads. The client re-reads through the authorized RPC, and the stream
  re-checks access when membership or permissions change. Progress and export
  streams are a different thing and may carry data.
- User-visible writes record an `EventJournal` entry in the same transaction,
  and new MCP tools go through the MCP journal.
- Finish the move: register the RPC, delete superseded Nitro, Ragnarok, Encore,
  or Convex endpoints once nothing calls them, and update the migration
  registry. Everphone keeps Convex beside Conflux on purpose; leave it alone.

## Permissions and data scope

These are two separate checks. Both must pass on the server.

**Feature permissions.** Gate the feature with a key registered in
`conflux/permissions`: `<feature>:access` by default, with finer
`<feature>:<action>` keys only when a real role needs splitting, rolled up
through `impliedBy` to the area and `system:all` umbrellas. Enforce it on the
server with `authorization.require`: in the shared `application` service when
more than one consumer uses the workflow, so they can't drift, and otherwise in
the handler. Point Evergreen's page guards, action controls, nav, and admin
links at the same key. UI gates are UX only; Conflux is the enforcement
boundary. Map new typed errors in `confluxErrorMessage`.

Two traps:

- `legacyFallback` is a migration bridge, not a shim. Existing user groups rely
  on it until their grants are backfilled. Keep it, or seed the new grants in a
  Conflux migration, so nobody loses access on deploy.
- Never put a child permission in `:access`'s `impliedBy` when that child has a
  different or broader `legacyFallback`: `:access` would inherit the child's
  legacy grant and escalate privileges. Require both keys explicitly instead.
  Opt-in permissions intentionally have no umbrella.

**Data scope.** No feature permission, not even `system:all`, bypasses branch
scope. Resolve `BranchScope` on the server and enforce it in SQL with the
shared branch predicates, failing closed and excluding `DEV`. Keep any
non-branch rule the feature has too, such as team or record membership,
self-only views, or impersonation and passkey restrictions.

## Make everything native

Everything in scope should be Effect- and Conflux-native: backend behavior as
Effect services in the right layer, and Evergreen data, state, errors, and live
updates through the Conflux RPC client and `@effect/atom-vue`. Restructure
components, composables, stores, and services as needed instead of wrapping
legacy code in shims, and delete exclusive legacy helpers once replaced.

Look for performance wins that Effect makes possible over whatever the code came
from—such as structured concurrency, batching, caching, streaming, or canceling
stale work—and capture them during the migration instead of putting them off for
later.

No exceptions unless you can make a genuinely strong technical case—such as an
unavoidable third-party or runtime boundary. Isolate any exception to the
thinnest edge possible and justify it in your report.

## User experience

Keep the user experience materially the same by default, while adding native
animations, feedback, loading, or progress indicators wherever they fit the page
and work naturally with Effect and Conflux.

If going fully native or adopting better Conflux primitives will materially
change the UX, and it brings a notable improvement to correctness, performance,
or native design, go ahead and make the change. Tell the user what you changed
and why.

## Verify

Audit your diff for leftover legacy permission checks (intentional
`legacyFallback` aside), queries missing branch scope, client-safe files that
import server code, superseded endpoints still in place, and shims or non-native
code that slipped through. Run `pnpm conflux:lint`, the relevant typechecks,
and tests for the touched area. When you can, exercise the feature locally as a
branch-scoped user and as a member of an existing legacy group. Be honest about
anything you could not verify.

## Report

Write your final reply in friendly, flowing, simple sentences using simple
words. Prioritize clarity above all else, and follow an inverted pyramid
structure with the most important details first:

- Start with the bottom line: what you modernized, whether everything is fully
  Effect- and Conflux-native, and whether checks passed.
- Put any material UX changes right near the top, explaining what changed for
  the user and why it is better.
- Put any non-native exceptions right near the top, explaining the case for
  keeping them.
- Put any access or rollout change right near the top: permission keys added
  or changed, whether existing groups keep access through `legacyFallback` or
  seeded grants, and any legacy endpoints retired, since all of these affect
  deploy order.
- Follow with a plain summary of what changed under the hood (BFF shape,
  permissions, data scope, structure, performance, and native polish) and what
  you verified or left unverified.
