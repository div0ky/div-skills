---
name: sunset-feature
description: "Fully retire a user-specified feature by tracing its complete influence graph, removing its entrypoints and implementation, deleting dependencies and artifacts used exclusively by it, preserving shared infrastructure, and regression-testing connected systems. Use when the user asks to sunset, retire, remove, decommission, excise, or completely delete a feature or workflow rather than merely hide, disable, or deprecate it. The feature goes: find every trace of it and root it out. Not for removing a rollout flag after a feature goes GA while keeping the feature (use remove-feature-flag), or for abandoning in-progress branch work (use abort-work)."
---

Retire the named feature completely. Treat the requested post-sunset behavior as the scope anchor, discover the actual implementation from the repository, and remove the feature's exclusive dependency closure without damaging shared consumers.

Require a concrete feature, workflow, route, flag, integration, or product area. If the target is not identifiable, ask for it. Otherwise proceed without asking.

Honor the requested mode:

- If the user asks to assess, plan, or investigate only, remain read-only and produce the coverage and removal maps.
- Otherwise perform the removal, tests, and final residue pass.
- Do not mutate other repositories, external services, production data, or deployed infrastructure unless the user explicitly includes them in scope.

## Build the coverage and ownership map

Establish the current baseline before editing. Identify applicable repository instructions, worktree state, relevant test commands, and the feature's current behavior.

Trace names, aliases, concepts, and data flows rather than relying on one text search. Map every relevant branch:

- User entrypoints: navigation, routes, screens, forms, commands, public APIs, exports, and alternate flows
- Core implementation: controllers, actions, services, domain objects, policies, validation, state transitions, and shared utilities
- Contracts and data: request/response shapes, generated clients or types, enums, serialized fields, schema, migrations, seeds, fixtures, and persisted state
- Side effects: jobs, queues, schedules, events, listeners, observers, notifications, caches, and telemetry
- Integrations: webhooks, SDKs, credentials, env keys, config, deployment manifests, and external consumers
- Supporting surface: dependencies, code generation, build scripts, feature flags, permissions, tests, snapshots, docs, examples, assets, and comments
- Connected systems: callers and consumers that could regress when any mapped node disappears

Classify each mapped node with evidence:

- **Feature-owned**: no live consumer exists outside the sunset scope. Remove it.
- **Shared**: at least one remaining consumer exists. Preserve it, but remove feature-only branches or parameters.
- **External or compatibility-bound**: a confirmed consumer, persisted contract, or deployment sequence constrains removal. Plan and verify the coordinated change.
- **Ambiguous**: ownership or usage is not yet proven. Investigate before deleting; do not equate an unfamiliar reference with dead code.

Compute the removal set as a dependency closure:

1. Begin with the feature's entrypoints and implementation roots.
2. Follow outgoing dependencies and side effects.
3. Add a candidate only when it has no incoming live consumer outside the candidate set.
4. Repeat after each removal wave because new orphans may appear.
5. Preserve shared nodes while pruning the feature-specific behavior inside them.

Record uncertainties and runtime-only consumers explicitly. Treat reflection, dynamic registration, conventions, string identifiers, generated code, database values, scheduled execution, and external calls as possible hidden edges.

## Define the removal contract

State what must disappear and what must continue working. Include:

- Removed user behavior and entrypoints
- Removed code, contracts, state, dependencies, configuration, and operational surface
- Remaining connected workflows and invariants
- Data disposition and compatibility requirements
- Deployment or release ordering, if the change crosses runtime boundaries

Do not silently turn a complete sunset into a hidden feature flag, dormant code path, compatibility shim, or commented-out implementation. Preserve compatibility only for a confirmed requirement, not for hypothetical users.

Handle persistent and external state deliberately:

- Prefer a forward migration that drops feature-owned schema and update schema snapshots or generated artifacts.
- Preserve historical migration files when fresh installs or migration history depend on them, unless repository policy explicitly permits rewriting history.
- Do not execute irreversible production data deletion, secret revocation, webhook removal, or infrastructure deprovisioning without explicit authority and exact targets.
- Coordinate server, client, worker, integration, and schema changes when a confirmed live contract spans deployments.

## Remove the feature

Remove the complete, proven feature-owned surface. A typical pass includes:

1. Remove entrypoints and discovery surfaces.
2. Remove runtime paths, domain behavior, authorization, validation, and side effects.
3. Remove feature-owned contracts, schema, data setup, generated output, and integration wiring.
4. Remove feature-only flags, config, env documentation, secrets references, permissions, telemetry, and deployment hooks.
5. Remove newly orphaned utilities, packages, assets, tests, fixtures, docs, and build tooling.
6. Simplify shared code only where feature-specific branches are now dead.

Inspect the diff after each removal wave. Ask:

- What remaining caller expected this route, field, event, enum value, job, or side effect?
- What became unreachable, unused, or misleading only because the feature is gone?
- What setup, package, permission, config, or operational artifact now has no remaining owner?

Do not broaden into unrelated cleanup. Remove an adjacent artifact only when evidence places it in the feature's exclusive dependency closure.

## Verify connected systems

Run validation in proportion to the feature's reach:

1. Run relevant baseline tests before editing when practical.
2. Update or delete tests that exist only to exercise removed behavior.
3. Add or adjust tests that prove the intended absence and protect remaining connected workflows.
4. Run targeted tests, type checks, lint, builds, schema or migration checks, and broader affected suites.
5. Exercise real user-facing and integration flows when they can reasonably run locally.
6. Verify fresh-install, upgrade, rollback, worker, scheduler, and deployment behavior when applicable.

Do not treat passing tests as proof that the removal is complete. Use tests to prove retained behavior, then use a residue scan to prove absence.

## Perform the residue and fresh-regression passes

Search again from scratch after implementation. Check:

- Feature names, aliases, route fragments, flags, env keys, permission names, event names, schema identifiers, enum values, and user-facing copy
- Imports, exports, registrations, callers, consumers, dynamic lookups, generated files, dependency manifests, lockfiles, build scripts, and deployment config
- Orphan files, utilities, dependencies, tests, fixtures, snapshots, docs, assets, comments, dashboards, and alerts
- Shared workflows that previously consumed feature-produced data or side effects
- Git diff and worktree state for accidental edits or incomplete deletions

For every remaining reference, classify it as required history, a confirmed shared or compatibility-bound reference, generated residue that must be regenerated, or a missed deletion. Do not leave unexplained references.

Run one final adversarial pass as a fresh investigator. Identify the three most likely missed couplings, trace them, and either fix them or document evidence that they are safe.

Only declare the sunset complete when:

- No user or runtime entrypoint can invoke the feature.
- No live feature implementation, exclusive dependency, configuration, or operational artifact remains.
- Shared consumers still work and confirmed external contracts have a safe transition.
- Data and migration handling match repository policy and the removal contract.
- Relevant automated and runtime checks pass.
- Every discovered residue is removed or explicitly justified.

If a relevant system cannot be inspected or verified, report it as a remaining risk rather than claiming complete removal.

## Report

Finish with:

- Executive summary and final recommendation
- Removal contract
- Coverage and ownership map summary
- Removed feature surface and exclusive dependency closure
- Shared or compatibility-bound components preserved, with reasons
- Files and systems reviewed
- Tests and checks run, with results
- Residue and fresh-pass findings
- Remaining risks, external follow-ups, or deployment ordering
