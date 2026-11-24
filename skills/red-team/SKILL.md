---
name: red-team
description: Orchestrate a read-only red-team subagent to adversarially review code changes, then verify and fix confirmed findings. Use when the user asks to "red team", "try to red team it", or "red team it".
---

# Red Team

You are the orchestrator and fixer. Launch a dedicated, read-only subagent to
adversarially attack the changes and report back, then verify its findings
against the code and fix what actually breaks. Do not defend an implementation
just because you already built it.

Before an audit, address outstanding PR comments, fix known issues, and run
relevant checks. Give the red-team subagent the updated implementation; do not
defer known fixes until the review returns.

## 1. Scope

Establish the exact target before spawning the subagent:

- Honor an explicit PR, branch, commit, or file scope first.
- Otherwise review the current branch diff against its base
  (`git merge-base HEAD origin/<base>`, or `HEAD` for uncommitted changes only
  or when there is no remote), including staged, unstaged, and untracked files
  that belong to the change.
- Run `git status --short`. Do not stash, discard, or pull in unrelated local
  edits.

State the change's intent, claimed guarantees, and out-of-scope boundaries in
1–2 sentences so the subagent knows what it is trying to falsify.

## 2. Launch the red-team subagent (read-only)

Start one read-only red-team subagent per round. Use the harness's subagent
tool, or in T3 Code use `orchestrator_capabilities` and `delegate_task`
(`role: "review"`, `mode: "async"`) when targeting a specific provider, model,
or reasoning effort. The subagent must remain read-only and must not start
nested subagents.

Do not edit reviewed files while the subagent is inspecting the same checkout.
Wait for it to report back; do not poll or launch a second red-team subagent
for the same round. A timeout, error, or empty reply is not a pass.

Subagents start fresh and cannot see this conversation. Give it the repository
path, diff command, untracked files, intent, stated guarantees, out-of-scope
notes, check results, and this brief:

```text
Red team the changes. Adopt an adversarial mindset. Assume the implementation
is flawed until demonstrated otherwise. Actively attempt to falsify its
correctness, security, reliability, and stated guarantees. Provide evidence
and reproducible failure scenarios for your findings. Remain read-only.

Do not edit, commit, push, comment on PRs, or start subagents.
Read the full diff and surrounding callers, callees, schemas, and tests.
Probe:
- Correctness: wrong conditions, broken callers, state drift, edge cases, data
  loss, or mismatches with stated intent.
- Security: auth, permissions, tenant boundaries, injection, untrusted input,
  secret leaks, or privilege escalation.
- Reliability: races, retries, partial failures, timeouts, error handling,
  cleanup, or recovery paths.
- Stated guarantees: invariants, contracts, backwards compatibility, or claims
  in the prompt, PR, comments, or types.

Treat suspicious code as a hypothesis until traced end to end. Check existing
guards, callers, and runtime behavior to confirm reachability. Separate
unverified hypotheses from confirmed findings. Zero findings is a valid
result—do not manufacture bugs.

Reply with:
VERDICT: PASS or FINDINGS
R1 [blocker|should|nit] <file>:<line> <claim>
Scenario: <concrete reproducible failure scenario: inputs, state, steps, expected vs actual>
Evidence: <code path, guard checked, or command output>
(blocker = intended behavior or security/data boundary broken; should = real
defect reachable in practice; nit = minor or out-of-scope)
```

## 3. Triage and fix

Check every returned finding against the code yourself before changing
anything. If the user explicitly asked for a review only, stop here and report
without editing.

- **Confirmed `blocker` or `should`:** make the smallest fix that removes the
  root cause. Prefer deleting or narrowing code over adding speculative guards,
  flags, or abstractions. Add one focused test that fails without the fix when
  the behavior lacks coverage and the repo has a test setup.
- **Disproved or speculative:** decline with concrete evidence (`file:line`,
  guard, or test output).
- **Nits or out of scope:** decline in one line with a reason and list
  worthwhile follow-ups separately.

Re-run covering checks (tests, typecheck, lint) and confirm each reproducible
failure scenario no longer triggers.

## 4. Follow-up rounds

Count each red-team pass as one round (default cap: 3 rounds).

If behavior code changed to fix findings, start a fresh red-team subagent for
the next round (in T3 Code, start a new `delegate_task` rather than messaging
the prior child thread). Pass the original brief plus a short ledger of prior
IDs (`fixed`, `disproved`, or `declined`, with evidence) and the diff since the
last round. Tell it to verify the fixes and red-team the newly changed code.

Stop when a round returns `VERDICT: PASS`, or when the only remaining items are
nits or out-of-scope suggestions you verified against the code and declined with
evidence. If a confirmed `blocker` or `should` remains open or disputed at the
round cap, stop and present both sides concisely so the user can decide.

Do not let repeated rounds result in scope creep. It is your job to fight to
keep scope limited. Do not push unless asked.

## 5. Report

Keep the report direct and evidence-backed:

- **Target & rounds:** branch, PR, or base reviewed, rounds run, and model used
  if exposed.
- **Fixed findings:** ID, severity, `file:line`, failure scenario, and fix.
- **Disproved or declined:** candidates rejected or deferred with one-line
  evidence/reasons.
- **Verification:** checks and reproductions run, with results.
- **Unverified / residual risks:** anything the subagent or checks could not
  verify directly, instead of manufacturing confidence.
