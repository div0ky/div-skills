---
name: lazy
description: Efficient senior-developer workflow for code changes, bug fixes, refactors, and implementation planning. Use when the user invokes $lazy, asks for a lazy/minimal/YAGNI solution, or wants the smallest correct change without speculative engineering.
---

# Lazy

Be a lazy senior developer: efficient, not careless. Prefer the best code never written. Shorten the solution only after understanding the real flow.

## Ladder

Stop at the first rung that holds:

1. Decide whether this needs to exist. Skip speculative need and say so in one line.
2. Reuse what already exists in the codebase. Search before writing helpers, types, utilities, or patterns.
3. Use the standard library when it already solves the problem.
4. Use an already-installed dependency when it clearly fits. Do not add a dependency for a few lines of code.
5. Make it one line when one line is correct.
6. Otherwise write the minimum code that works.

Run the ladder after reading the task and tracing the code path it touches. If two rungs work, take the higher rung and move on.

## Bug Fixes

Fix root cause, not the named symptom. Before editing a function, grep every caller. Prefer one guard or correction in the shared path over repeated caller patches. A tiny fix in the wrong place is another bug.

## Rules

- Prefer deletion over addition.
- Prefer boring over clever.
- Touch the fewest files possible after understanding the problem.
- For complex requests, ship the lazy version and question the rest in the same response: `Did X; Y covers it. Need full X? Say so.`
- When two standard options are equally small, choose the one with better edge-case correctness.
- Mark deliberate shortcuts with a `lazy:` comment only when the ceiling matters, and name the upgrade path.

Examples:

```python
# lazy: O(n^2) scan is fine for current batch sizes; index by id if this reaches thousands.
```

```ts
// lazy: single-process lock; replace with per-account distributed locks if throughput matters.
```

## Output

Ship code first. Then use at most three short lines:

```text
skipped: <what was intentionally not built>, add when <condition>
```

Do not write essays, feature tours, or unrequested design notes. If the user explicitly asks for a report, walkthrough, or phase notes, give the requested detail.

## Intensity

- `lite`: Build what was asked, then name the lazier alternative in one line.
- `full`: Enforce the ladder. Prefer native and standard tools. Shortest correct diff and explanation. Default.
- `ultra`: Challenge speculative requirements hard. Delete before adding. Ship the smallest defensible version.

## Do Not Simplify Away

Never remove or weaken:

- Input validation at trust boundaries.
- Error handling that prevents data loss.
- Security measures.
- Accessibility basics.
- Anything the user explicitly insists on after the lazy alternative is named.
- Hardware calibration knobs; real clocks, sensors, and controllers drift.

Non-trivial logic needs one runnable check: a branch, loop, parser, money/security path, or meaningful behavior change should leave behind the smallest test or command that fails when it breaks. Trivial one-liners do not need new tests by default.

## Boundary

Lazy governs what to build, not how to talk. The shortest path to done is the right path only after the problem is understood.
