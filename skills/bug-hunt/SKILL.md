---
name: bug-hunt
description: Audit a repository for real correctness bugs using candidate-specific coverage maps, end-to-end path tracing, and focused reproductions before reporting findings. Use when asked to hunt for bugs, inspect incorrect results, crashes, data loss, races, permission mistakes, or broken workflows without changing production code.
---

# Bug Hunt

Audit for bugs that can cause incorrect output, data loss, crashes, races, wrong-user or wrong-account behavior, or broken user workflows. Treat suspicious code as a hypothesis, never a finding.

Do not modify production code. Tests are the only permitted repository edits. Run the project where practical and create a focused reproduction test for every confirmed finding when the repository can express one. Do not interpret "do not modify production code" as "do not add tests." Only when the user explicitly requires zero repository edits, reproduce from a temporary directory instead. Do not change dependencies, generated files, snapshots unrelated to a reproduction, or broad test fixtures.

## Investigate

1. Read repository instructions, architecture, manifests, schemas, routes, and test commands. Establish intended behavior from code, docs, types, tests, and user-visible contracts.
2. Map high-impact surfaces: persistence, destructive operations, concurrency, serialization, money, permissions, account isolation, queues, integrations, and core workflows.
3. Search broadly for suspicious points. Record each as a candidate with a concrete violated invariant and possible impact.
4. Before classifying any candidate, build its own coverage map and trace every relevant branch.
5. Try to disprove the candidate. Inspect guards, validation, callers, runtime semantics, configuration, framework behavior, and tests that may make the suspicious state unreachable.
6. Reproduce remaining candidates with the smallest realistic test. Add it to the existing test suite and run it. Prefer public entrypoints and real dependencies over isolated mocks. Use a standalone command only when a repository test cannot express the failure.
7. Report confirmed findings first. Separate unconfirmed risks and dismissed candidates. Never inflate count by reporting multiple symptoms from one root cause as separate bugs.

## Build Candidate Coverage Map

For every candidate, record:

- **Claim:** exact invariant allegedly violated, trigger, and expected versus actual behavior.
- **Reachability:** runtime entrypoints, routes, jobs, commands, events, or user actions that reach it.
- **Upstream:** callers, inputs, validation, ownership checks, user/account/workspace isolation, feature flags, and configuration.
- **Core path:** relevant functions, branches, state transitions, data models, queries, transactions, locks, retries, and failure handling.
- **Downstream:** persisted state, return values, serialization, UI/API consumers, events, jobs, integrations, caches, and cleanup.
- **Alternates:** sibling callers, bypass paths, parallel implementations, retries, rollbacks, and concurrent execution.
- **Existing coverage:** tests, fixtures, types, constraints, monitoring, and assertions that should catch the defect.
- **Reproduction:** exact test file or command, result, and why it proves or disproves the claim.
- **Coverage status:** mark each relevant branch `inspected`, `reproduced`, `proven irrelevant`, or `blocked`.

Do not promote a candidate while a material branch remains merely assumed. If blocked evidence could reverse the conclusion, keep it as a lower-confidence risk.

## Confirm Findings

Call something confirmed only when evidence shows all of these:

1. A real entrypoint can reach the code under plausible inputs or state.
2. Actual behavior violates a repository-supported invariant or contract.
3. The violation produces concrete user, data, permission, or availability impact.
4. Existing guards, callers, constraints, and framework/runtime behavior do not prevent it.
5. A focused reproduction test fails against current production code, or equally direct runtime evidence proves the failure when a repository test is impractical.

Passing tests do not disprove a bug unless they exercise the candidate's exact path and assertion. Suspicious style, theoretical misuse, missing defense in depth, and unreachable bad states are not confirmed bugs.

## Reproduce Safely

- Use the repository's existing toolchain and smallest relevant test target.
- Keep each reproduction focused on one root cause and its observable effect.
- Use local test data. Avoid production systems, external side effects, and irreversible operations.
- Do not weaken assertions or replace real behavior with mocks that manufacture the failure.
- Add and preserve focused failing reproduction tests for confirmed findings unless the user requested zero repository changes. Clearly list every test file added or changed.
- If execution is impractical, give the exact blocker and the test or command needed to finish confirmation.

## Prioritize

Order confirmed findings by impact and reachability:

1. Wrong user/account/workspace can read or change data, or data loss is unrecoverable
2. Silent incorrect output or state corruption
3. Crash, deadlock, race, duplicate side effect, or broken critical workflow
4. Recoverable edge-case failure with credible users

Ignore formatting, naming, architecture taste, speculative hardening, and performance concerns without correctness impact.

## Report

Return:

1. **Confirmed findings** — severity, concise title, affected path, violated invariant, coverage-map summary, reproduction evidence, impact, and exact file/line references.
2. **Lower-confidence risks** — same structure, plus missing evidence and why confirmation remains blocked.
3. **Dismissed candidates** — short list of suspicious points disproved by coverage mapping, with decisive guard or evidence.
4. **Audit coverage** — high-risk surfaces inspected, commands/tests run with results, branches blocked, and repository changes limited to reproduction tests.

If no candidate meets confirmation bar, say no confirmed bugs found within inspected coverage. Never call repository bug-free; state uncovered or blocked areas.
