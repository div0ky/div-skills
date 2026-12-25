---
name: remove-feature-flag
description: "Remove a specified feature flag from a codebase after the feature is generally available. Use when the user asks to retire, delete, clean up, inline, or remove a named feature flag or feature gate, including config flags, experiment toggles, rollout gates, permission gates, environment variables, database-backed flags, and UI/backend checks. The feature stays: this keeps the generally available behavior and deletes only the flag, its disabled/legacy path, and its plumbing. Not for deleting a feature itself (use sunset-feature). Requires the user to specify the exact feature flag or an unambiguous flag identifier before work begins."
---

# Remove Feature Flag

## Contract

Require an explicit feature flag identifier before doing repository edits. If the user does not name the flag, ask for it and stop.

Treat the task as a goal: remove the flag so completely that the generally available behavior reads as the only behavior the codebase ever had. Continue until three separate verification passes agree that the flag, its disabled path, and its operational surfaces are gone.

## Workflow

1. Confirm the target flag.
   - Record the exact identifier from the user.
   - Derive likely variants: camelCase, PascalCase, snake_case, kebab-case, SCREAMING_SNAKE_CASE, env var spellings, database keys, config keys, translation keys, route names, CSS/test IDs, and user-facing labels.
   - Identify the intended permanent behavior when the flag is removed. If unclear, infer from the enabled/GA branch and verify by reading nearby tests, docs, or call sites before editing.
   - Distinguish the retired flag from durable product names, route names, analytics values, and user-facing copy that should remain because they describe the GA behavior rather than the rollout control.

2. Build the first inventory.
   - Use `rg` first. Search for the exact flag and every plausible variant.
   - Search feature-flag frameworks and local helpers, such as `feature`, `flag`, `toggle`, `experiment`, `rollout`, `gate`, `LaunchDarkly`, `Statsig`, `Split`, `Unleash`, `Flipper`, `ConfigCat`, `PostHog`, `GrowthBook`, environment variables, seeded flag tables, and config files.
   - Include adjacent files, not only direct matches: tests next to touched files, config/schema/seed/migration files, generated type declarations, fixtures, docs, analytics events, telemetry dashboards-as-code, permissions, API contracts, and frontend/backend call pairs.
   - Save a concise inventory in the working notes or plan: each match, why it matters, and whether it should be removed, inlined, renamed, or left as an unrelated false positive.

3. Remove the flag.
   - Inline the GA/enabled behavior.
   - Delete the disabled/dead branch, flag reads, flag definitions, rollout config, seed data, stale types, tests for disabled behavior, and docs instructing operators to use the flag.
   - Update tests to assert the always-on behavior without mentioning the retired flag.
   - Preserve unrelated behavior and local code style. Do not perform broad refactors unless they are required to eliminate the flag cleanly.

4. Verification pass one: direct residue.
   - Re-run exact and variant searches.
   - Confirm no remaining code, test, config, docs, migrations, fixtures, or generated artifacts reference the retired flag.
   - Any remaining match must be explained as a true false positive. Otherwise, edit and restart this pass.

5. Verification pass two: adjacent behavior.
   - Re-read every touched file with its immediate neighbors and call sites.
   - Follow the request path across boundaries: UI to API, API to worker, backend to database/config, tests to fixtures.
   - Check for inverted logic, default-value changes, removed imports, unreachable code, missing telemetry, deleted permissions, type drift, and stale test assumptions.
   - Run the narrowest meaningful tests, type checks, linters, or build commands for the touched areas.
   - Fix any issue and restart this pass.

6. Verification pass three: independent clean-room search.
   - Search again using broader conceptual terms, not just the known flag name: the feature name, old disabled behavior, rollout provider names, config namespaces, env prefixes, and removed branch labels.
   - Classify broad conceptual matches as removed rollout residue, permanent GA terminology, or unrelated false positives before editing further.
   - Inspect `git diff` as if reviewing someone else's cleanup. Look for accidental scope creep, half-removed code, silent behavior changes, and missing tests.
   - If practical, run a second verification command set from a different angle, such as full test suite after focused tests, static type check after unit tests, or browser/runtime smoke after backend checks.
   - Only consider the goal complete when this pass finds no unexplained residue or regressions.

## Search Guidance

Use repository-specific commands when available. Good defaults:

```bash
rg -n "exactFlagName|EXACT_FLAG_NAME|exact-flag-name|exact_flag_name"
rg -n "feature|flag|toggle|experiment|rollout|gate"
rg -n "LaunchDarkly|Statsig|Split|Unleash|Flipper|ConfigCat|PostHog|GrowthBook"
git diff --check
git diff --stat
git diff
```

Prefer structured project tools over ad hoc text edits when the repo provides them, such as codemods, migrations, generated type commands, route generators, or schema tooling.

## Completion Standard

Do not report completion until:

- the user-specified flag and all variants are absent or explicitly justified as false positives;
- the GA path is now unconditional;
- the disabled path and flag plumbing are removed;
- adjacent tests/config/docs/fixtures are updated;
- focused verification commands pass, or any inability to run them is stated clearly;
- three separate passes have been performed and summarized.

Use the phrase "three-pass cleanup complete" only when all completion criteria are satisfied.
