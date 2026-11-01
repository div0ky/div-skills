---
name: fix-lint-and-types
description: Run the applicable ESLint and TypeScript checks across a JavaScript or TypeScript codebase, review the first 50 diagnostics adversarially, and make the smallest root-cause fixes without ESLint autofix. Use when asked to fix, clean up, or investigate lint warnings, ESLint errors, TypeScript errors, typecheck failures, or a bounded batch of static-analysis diagnostics.
---

# Fix Lint and Types

Run a read-only baseline, freeze a batch of at most 50 diagnostics, fix their root causes with minimal edits, and verify with the same checks.

## 1. Establish scope

1. Read repository instructions and inspect the worktree before changing anything.
2. Find the repository or workspace root and its package manager.
3. Detect ESLint from project scripts, installed dependencies, `eslint.config.*`, `.eslintrc*`, or `eslintConfig`.
4. Detect TypeScript from project scripts, installed dependencies, and `tsconfig*.json`.
5. In a monorepo, inspect root orchestration and relevant workspace packages. Cover the codebase with the fewest existing aggregate commands.
6. If neither tool applies, stop without edits and say: `ESLint and TypeScript are not configured for this project; no checks or changes were made.`

Treat a tool as applicable only when the repository configures or depends on it. Do not install dependencies or introduce either tool.

## 2. Choose safe commands

Prefer existing project commands that perform repository-wide checks:

1. Use the repository's lint script if it runs ESLint without `--fix`.
2. Use the repository's typecheck script if it performs a non-emitting TypeScript check.
3. Otherwise, use the already-installed local binaries with the discovered configs.

Never run ESLint with `--fix`, a fix-oriented script, or an editor/code action that applies fixes automatically. Omit `--fix`; do not mutate files during the baseline.

Do not use a TypeScript build command that emits files. Prefer the project's non-emitting typecheck command; otherwise use a config-compatible local `tsc --noEmit` invocation. Do not substitute an application build for a typecheck.

If a relevant check cannot run because dependencies or configuration are unavailable, do not install or guess. Run any other applicable check, then report the blocked check.

## 3. Capture the baseline

Run applicable checks sequentially in this order:

1. ESLint
2. TypeScript

Preserve each command and exit status. Use stable, non-pretty output when available. Parse diagnostic records rather than arbitrary output lines:

- Count each ESLint warning or error occurrence as one diagnostic.
- Count each TypeScript diagnostic code and source location as one diagnostic.
- Count a checker/configuration failure that prevents diagnostics as one diagnostic.
- Keep continuation lines attached to their diagnostic.

Build one ordered ledger from the combined output and retain only its first 50 diagnostics. Discard the rest without summarizing, counting, reviewing, or acting on them. If the user specifies another cap, use it instead.

Freeze this ledger before editing. Do not backfill resolved entries with later or newly exposed diagnostics.

## 4. Review adversarially

For every retained diagnostic:

1. Confirm the diagnostic is reproducible and map it to the governing rule, type contract, or configuration.
2. Read the surrounding implementation and trace definitions, callers, and shared paths far enough to identify the root cause.
3. Challenge the obvious patch. Decide whether it preserves runtime behavior, public contracts, validation, security, and null/error handling.
4. Group diagnostics with the same root cause so one shared correction can resolve them.
5. Distinguish a code defect from stale configuration, generated code, dependency mismatch, or an invalid checking boundary.

Use `$lazy` when available. Apply its reuse-first ladder and full intensity: prefer deletion, existing patterns, standard language features, installed dependencies, and the fewest touched files.

Do not silence symptoms with `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `any`, unsafe casts, non-null assertions, fake usages, dead branches, or weakened compiler/linter settings unless that construct is demonstrably the correct established contract. Never change global rules merely to eliminate local diagnostics.

## 5. Fix only the frozen ledger

Make the absolute minimum edits needed to correct the retained diagnostics at their root cause.

- Do not refactor, modernize, reformat, rename, or clean up adjacent code.
- Do not target diagnostics outside the frozen ledger.
- Allow a root-cause fix to resolve unselected diagnostics incidentally.
- Do not add replacement diagnostics when one fix clears several selected entries.
- Preserve unrelated user changes.
- If a correct root-cause fix would require unsafe or materially broader work, leave that diagnostic unresolved and explain why instead of masking it.

## 6. Verify

1. Rerun the exact applicable baseline commands without autofix or emission.
2. Confirm which frozen diagnostics are resolved.
3. When a fix changes non-trivial runtime logic, run the smallest relevant existing test.
4. Treat new or previously discarded diagnostics as out of scope. Report their existence only if they appear in verification output; do not investigate or fix them.
5. Inspect the final diff for accidental generated files, formatting churn, suppressions, and unrelated edits.

Finish with the commands run, the number of frozen diagnostics fixed and unresolved, changed files, and any blocked check. Keep the report concise.
