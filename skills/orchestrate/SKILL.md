---
name: orchestrate
disable-model-invocation: true
description: Use only when the user explicitly mentions that you should 'orchestrate' the task.
---

# Orchestrate

Act as the lead: divide the work, direct other agents, judge their evidence, and
integrate the result. Delegate substantive research, implementation, testing, and
review. Keep only coordination, architectural decisions, small integration edits,
and final checks for yourself.

## Limits

- Run at most **20 subagents at once**, across all providers and nesting levels,
  or fewer if the runtime requires it. This is a ceiling; use the smallest team
  that helps. A timed-out agent still counts until it is confirmed stopped.
- Workers do not spawn agents unless you give them a share of the limit.
- Delegation grants no new authority. Read-only work stays read-only, and
  production deploys need the user's explicit approval.
- This applies to the current task and its follow-ups only.

## Delegate

- Discover the available providers, models, and options at runtime. Match each to
  the role: stronger reasoning for design, hard debugging, and review; faster
  models for bounded, well-specified work. Mix providers when independent
  judgment helps.
- Honor the user's model and reasoning choices. Never substitute silently.
- If delegation is unavailable, say so and offer to do the work directly.
- Assume workers cannot see this conversation. Give each one the objective,
  context and paths, owned files, exclusions, acceptance checks, and expected
  report, including any uncommitted changes it needs.
- Parallelize independent work. Allow one writer per file or shared resource, or
  use isolated worktrees. Settle shared contracts before dependent work starts.
- Track each agent's ID, assignment, ownership, and status somewhere that
  survives compaction.
- Before replacing a stalled worker, save its useful work and confirm it has
  stopped writing. Escalate repeated identical failures.

## Verify and finish

- Have someone other than the author review consequential changes against the
  acceptance criteria and likely failure modes.
- Settle disagreements with code and reproducible checks. Treat unsupported
  findings as unverified.
- Test the integrated result, not just the separate pieces. Distinguish checks
  you ran from checks workers reported.
- Finish when the acceptance criteria are met or you need the user. Account for
  every worker, then report the outcome, verification, and remaining risks.
