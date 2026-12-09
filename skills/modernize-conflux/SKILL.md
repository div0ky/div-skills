---
name: modernize-conflux
description: >-
  Modernize a feature, page, or component to the newest Effect and Conflux
  primitives (permissions, data scoping, state, and UI). Use when asked to
  modernize or make something Effect- or Conflux-native. Not for rebasing PRs
  (use modernize).
---

# Modernize Conflux

Take the named feature, page, or component and modernize it to the codebase's
newest Effect and Conflux patterns—permissions, data scoping, services, state,
and UI. If the user did not name a target, ask before editing.

## Learn the repo's patterns first

Before touching code, check the codebase for any guidance on how to use Effect
and Conflux properly: project instructions, local skills, docs, migration notes,
and lint rules. Inspect the newest Conflux and Effect modules directly in source
so you target current primitives instead of deprecated wrappers, and check a few
recently modernized examples that actually follow those rules. The repo's own
guidance takes precedence over generic habits.

## Make everything native

Everything in scope should be Effect- and Conflux-native. Upgrade permissions
(keeping UI gates and server enforcement aligned), data scoping, data fetching,
state, error handling, and side effects to the newest primitives. Restructure
components, hooks, stores, and services as needed instead of wrapping legacy
code in shims, and delete exclusive legacy helpers once replaced.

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

Audit your diff for any leftover legacy permission checks, unscoped queries,
shims, or non-native code that slipped through. Run the relevant typechecks,
lint rules, and tests for the touched area, and exercise the modernized feature
locally when you can. Be honest about anything you could not verify.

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
- Follow with a plain summary of what changed under the hood (permissions, data
  scoping, structure, performance, and native polish) and what you verified or
  left unverified.
