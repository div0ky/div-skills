---
name: check-work
description: Check the current task's work by running the host's native code review at medium effort (`/code-review medium` in Claude Code, `codex review` in Codex) against it (defaulting to the PR linked to this thread/task), then present the findings with a fix-or-skip recommendation for each. Use when the user invokes $check-work or /check-work, or asks to "check my work", "check the work", or review what was just built before shipping.
---

# Check Work

Run a medium-effort code review of this task's work and turn the result into something the user can act on.

## 1. Pick the target

Use the first that exists:

1. A PR linked to this thread: call `list_thread_pull_requests` (t3-code MCP) when available.
2. The open PR for the current branch: `gh pr view --json number,url,title,body`.
3. The local diff against `origin/main` (committed + uncommitted). Pass no target; code-review reviews the current diff by default.

If the user named a PR, branch, or path, use that instead.

## 2. Gather context

Before invoking the review, pull together what the reviewer needs to judge intent, and state it briefly in the turn:

- PR title and body, and the linked Linear issue (title, acceptance criteria) if there is one.
- What this session set out to do and any constraints the user stated (rollout, expand/contract, things deliberately left out).

## 3. Run the review

Use the review mode native to the runtime you're in.

**Claude Code** (the `code-review` skill is listed): invoke it with args `medium <target>` (e.g. `medium 1502`, or just `medium` for the local diff). Keep args to the level and target; free text there is parsed as a target. The context from step 2 is already in the turn, so the review sees it.

**Codex** (no `code-review` skill; `codex` is on PATH): run `codex review` from the repo root with `-c model_reasoning_effort="medium"`. It runs a separate review session that can't see this turn, and `--base`/`--uncommitted`/`--commit` can't be combined with a prompt, so:

- Local diff, or a PR whose head is the current branch: `codex review -c model_reasoning_effort="medium" --base origin/main` (use the PR's base branch if it isn't `main`). Add `--uncommitted` instead if there are no commits yet. Apply the step 2 context yourself in step 4.
- PR not checked out here: `codex review -c model_reasoning_effort="medium" "Review PR #<N>: get the diff with gh pr diff <N>. Intent: <step 2 context>."` Don't check out the branch.

It can take several minutes; give it a long timeout. Treat its output as candidate findings to verify, not a final list.

**Neither available:** do the review yourself at the same bar: correctness bugs first, then reuse/simplification/efficiency, each finding verified against the code with a concrete failure scenario.

## 4. Report

**Native path.** If the `ReportFindings` tool is available *and* the host renders it (Claude Code CLI, desktop, IDE), follow code-review's own instructions and report through `ReportFindings`. Don't also print the findings.

**Formatted path.** Otherwise, including T3 Code, Codex, or any host where findings would show up as a raw JSON dump, don't call `ReportFindings` and don't echo JSON. Write a markdown report instead:

```markdown
## Check Work: <PR #/title or "local diff"> (<N> findings)

### Fix
1. **<short_summary>** (`path/to/file.ts:42`, <category>, <verdict>)
   <summary>
   *Breaks when:* <failure_scenario>
   *Fix:* <one line: the change you would make>

### Skip
1. **<short_summary>** (`path:line`)
   *Why skip:* <false positive / out of scope / intentional tradeoff / not worth the churn>

### Verdict
<one or two lines: ship as-is, ship after the Fix list, or rethink X>
```

Rules for the report:

- Order by severity within each section. Show `file:line` so it's clickable.
- Recommend **Fix** for real correctness, data-loss, security, or regression issues, and for cheap cleanups squarely in the diff. Recommend **Skip** for speculative edge cases, style nits, findings that contradict a stated constraint, or anything you checked and believe is wrong. Say why in one line.
- Before recommending a fix, check the code yourself; don't relay a finding you haven't confirmed.
- Zero findings: say so in one line plus the verdict.
- Don't apply fixes. End by offering to apply the Fix list.
