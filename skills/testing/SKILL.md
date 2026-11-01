---
name: testing
description: >
  How and when to write tests. Use when adding, changing,
  reviewing, or deciding whether to write tests. Optimize for confidence,
  not coverage: one runnable viability check, not a suite per function.
---

# Testing

Optimize for confidence, not coverage.

During review, violations of this guidance are findings. This includes
missing critical tests as well as redundant, overly narrow, or low-value
tests that add maintenance cost without materially increasing confidence.
Recommend removing or consolidating those tests.

Non-trivial work must be covered by one runnable check exercising the
smallest critical path that proves the feature is viable. An existing
check may satisfy this requirement.

Do not add a test merely because a function contains logic. Test the
behavior or integration point whose failure would mean the feature
fundamentally does not work. Do not separately test internal helpers or
secondary branches unless they contain unusually risky logic or protect
against a known regression.

Trivial changes do not require tests. Examples include straightforward
wiring, configuration, copy changes, simple mappings, and behavior
already demonstrated by an existing higher-level check.

Prefer one meaningful feature-level smoke test over several narrow unit
tests. Add more tests only for materially distinct failure modes that
the viability check cannot reasonably cover.

"One runnable check" is a budget and a default—not a requirement to find
something to test in every changed function.

## Decision

- If this breaks, does the feature become nonviable? Test it.
- Is it already exercised by the viability check? Do not test it again.
- Is it trivial or declarative? Do not test it.
- Is it a secondary edge case without a known risk? Do not test it by default.
- Is it complex, dangerous, or a previous regression? Add a focused test if needed.
