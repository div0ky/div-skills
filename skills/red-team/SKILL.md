---
name: red-team
description: Use when the user asks to "red team", "try to red team it", or even just "red team it".
---

# Red Team

Attack the changes before trusting them, then fix what actually breaks. Do not
defend an implementation just because you already built it.

Split the work into two phases: a strictly read-only red-team pass, followed by
targeted fixes for confirmed findings.

## 1. Scope

Establish the exact target before reviewing:

- Honor an explicit PR, branch, commit, or file scope first.
- Otherwise review the current branch diff against its base
  (`git merge-base HEAD origin/<base>`, or `HEAD` for uncommitted changes only
  or when there is no remote), including staged, unstaged, and untracked files
  that belong to the change.
- Run `git status --short`. Do not stash, discard, or pull in unrelated local
  edits.

State the change's intent and claimed guarantees in 1–2 sentences so you know
what you are trying to falsify.

## 2. Red-team pass (read-only)

Keep the entire review pass strictly read-only. Do not edit files, apply
speculative patches, commit, or push while auditing. Adopt this posture:

> Red team the changes. Adopt an adversarial mindset. Assume the implementation
> is flawed until demonstrated otherwise. Actively attempt to falsify its
> correctness, security, reliability, and stated guarantees. Provide evidence
> and reproducible failure scenarios for your findings. Remain read-only.

Read the full diff along with surrounding callers, callees, schemas, and tests.
Actively try to break the change across:

- **Correctness:** wrong conditions, broken callers, state drift, edge cases,
  data loss, or mismatches with stated intent.
- **Security:** auth, permissions, tenant boundaries, injection, untrusted
  input, secret leaks, or privilege escalation.
- **Reliability:** races, retries, partial failures, timeouts, error handling,
  cleanup, or recovery paths.
- **Stated guarantees:** invariants, contracts, backwards compatibility, or
  claims made in the prompt, PR, comments, or types.

Every finding needs:

- Exact `file:line` evidence from inspected code.
- A concrete, reproducible failure scenario (inputs, state, sequence of events,
  and expected versus actual outcome).
- Severity: `blocker` (intended behavior or security/data boundary broken),
  `should` (real defect reachable in practice), or `nit` (minor or
  out-of-scope).

Treat suspicious code as a hypothesis until traced end to end. Check existing
guards, callers, and runtime behavior to confirm reachability. Keep unverified
hypotheses separate from confirmed findings. Zero findings is a valid
result—do not manufacture bugs.

## 3. Fix confirmed findings

If the user explicitly asked for a review only, stop here and report without
editing.

Otherwise, leave read-only mode and fix only confirmed `blocker` and `should`
findings:

- Make the smallest fix that eliminates the root cause. Prefer deleting or
  narrowing code over adding speculative guards, flags, or abstractions.
- Decline style nits, theoretical edge cases, and out-of-scope suggestions in
  one line with a reason; list worthwhile follow-ups separately.
- Add one focused test that fails without the fix when the behavior lacks
  coverage and the repo has a test setup.
- Run covering checks (tests, typecheck, lint) and verify the reproducible
  failure scenario no longer triggers.
- Re-check your own fixes with the same adversarial mindset so a fix does not
  open a new hole.

Do not let red-teaming turn into scope creep. Do not push unless asked.

## 4. Report

Keep the report direct and evidence-backed:

- **Target:** branch, PR, or base reviewed and the stated guarantees tested.
- **Fixed findings:** severity, `file:line`, failure scenario, and the fix.
- **Dismissed or deferred:** disproved candidates, declined nits, or
  out-of-scope follow-ups, with one-line reasons.
- **Verification:** checks and reproductions run, with results.
- **Unverified / residual risks:** anything you could not verify directly,
  instead of manufacturing confidence.
