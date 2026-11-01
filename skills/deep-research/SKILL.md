---
name: deep-research
description: Deeply investigate a user-specified feature, workflow, subsystem, architecture, behavior, or technical question; build a coverage map, trace real implementation and runtime paths, reconcile evidence, and return a layered report without modifying the subject. Use when the user asks for deep research, a deep dive, an end-to-end explanation, an architecture or implementation trace, a system-understanding report, or a rigorous answer to how or why something works.
---

# Deep Research

Investigate the named subject deeply enough to explain how it actually works, not merely how it appears to work from one file or entrypoint. Treat the user's description as the scope anchor, then discover the real implementation, runtime behavior, history, and influence graph from available evidence.

## Research boundary

Operate read-only. Do not edit source files, fix issues, create migrations, update tests, change configuration, or mutate external systems. Run safe read-only inspections and, when useful, tests or local runtime checks that verify understanding without changing durable state. If a valuable check would be destructive or materially state-changing, describe it as a follow-up instead of performing it unless the user separately authorizes that action.

Require enough context to identify the research target. Ask for the feature, workflow, route, subsystem, repository area, or question only when the target cannot be inferred safely. Otherwise, proceed without asking.

Keep the investigation bounded by relevance, not convenience. Follow every branch that can materially affect the subject until it is inspected, proven irrelevant, or recorded as an unresolved gap. Do not wander into unrelated cleanup or general architecture commentary.

## Build the coverage map first

Map the investigation before drawing conclusions:

* User-provided scope, questions, and expected behavior
* Runtime entrypoints and user or system actors
* Core code paths, state transitions, data models, and side effects
* Upstream inputs and dependencies
* Downstream consumers of data, fields, events, APIs, UI state, jobs, config, migrations, or integration calls
* Alternate workflows, bypasses, fallbacks, and parallel implementations
* Auth, authorization, validation, tenancy, and trust boundaries
* Persistence, queues, events, observers, scheduled work, retries, and failure paths
* External services, webhooks, environment assumptions, deployment concerns, and feature flags
* Tests, fixtures, schemas, generated types, documentation, and version history that reveal intended behavior
* Runtime, browser, or manual checks that would distinguish competing explanations
* Weakly evidenced edges and areas that cannot be inspected

Use the map as a working closure checklist. Give each material branch one status: inspected, irrelevant with reason, or unresolved with reason.

## Research workflow

1. Restate the target as concrete questions the report must answer.
2. Inventory likely entrypoints, callers, consumers, shared state, shared utilities, alternate paths, and evidence sources.
3. Trace the end-to-end execution and influence graph from primary evidence. Do not stop at obvious files.
4. Inspect the subject from separate lenses when applicable:
   * Intended purpose and user-facing behavior
   * Runtime control flow and state transitions
   * UI states, forms, redirects, validation, loading, errors, and accessibility
   * Data contracts, serialization, API/resource/UI compatibility, enums, and backward compatibility
   * Auth, authorization, validation, tenant or user boundaries, and trust assumptions
   * Persistence, migrations, transactions, idempotency, queues, retries, events, observers, and scheduled jobs
   * Integrations, webhooks, config and environment assumptions, deployment order, and feature flags
   * Performance, query behavior, pagination, caching, concurrency, races, and partial failures
   * Tests, fixtures, generated artifacts, documentation, and historical intent
5. Use focused searches, tests, static checks, git history, browser inspection, or local runtime probes when they can confirm or falsify an explanation. Record commands and outcomes that materially support the report.
6. Reconcile contradictions. Prefer executing code, schemas, tests, and observed runtime behavior over comments or stale documentation. Explain meaningful disagreement instead of silently choosing a source.
7. Classify important claims as:
   * **Verified** — directly supported by inspected evidence or an observed check
   * **Inferred** — the strongest explanation from multiple facts, but not directly observed
   * **Unknown** — material evidence is unavailable, inaccessible, or contradictory
8. Perform one fresh completeness pass. Look specifically for missed entrypoints, hidden coupling, alternate workflows, downstream consumers, and assumptions that rest on only one source.
9. Stop when the coverage map is closed or its remaining gaps are explicit. The goal is a trustworthy model of the subject, not a clean bill of health.

For current or external facts, use authoritative primary sources and cite them near the relevant claim. For repository claims, cite exact files, symbols, line locations, commands, tests, or runtime observations whenever possible.

## Use visuals when they clarify the model

When a visual materially improves understanding, use the runtime's visual tool (Codex: the Visualize plugin's `visualize` skill; Claude Code: an inline widget or an Artifact) and follow its output contract; otherwise use Mermaid. Prefer the smallest useful visual:

* A flow diagram for execution, data movement, or request lifecycles
* A sequence or timeline for ordered interactions and async work
* A state diagram for lifecycle transitions and failure paths
* A dependency or influence graph for upstream and downstream coupling
* A table or chart for exact comparisons, coverage, volume, or performance evidence
* An interactive explainer only when adjustable inputs or step-through behavior adds real value

Use Mermaid for static labeled relationships when sufficient. Do not create a visual for a single fact, a short list, or decoration. Introduce each visual with the specific question it helps answer, and do not repeat all of its content in prose.

## Report requirements

Make the final report answer-first, evidence-backed, and understandable at multiple depths. Use this structure, adapting only when a section is genuinely inapplicable:

1. **TL;DR** — the direct answer, key mechanism, and most important caveat in a few bullets or short paragraphs
2. **Investigation target** — scope, questions answered, and explicit exclusions
3. **Coverage map** — inspected entrypoints and influence branches, plus unresolved gaps
4. **How it works** — the end-to-end mental model, with a visual where useful
5. **Deep findings** — important mechanics, contracts, coupling, edge cases, tradeoffs, contradictions, and failure behavior
6. **Evidence** — pivotal files and symbols, tests, commands, runtime observations, history, and external sources
7. **Confidence and unknowns** — verified facts, material inferences, unresolved questions, and why they remain unresolved
8. **ELI5** — a faithful plain-language analogy or explanation that removes jargon without changing the conclusion
9. **Vibes** — a short, playful Gen Z translation of the same conclusion; keep it accurate, non-derogatory, and clearly less formal than the report

Do not turn the report into a bug-fix plan unless the user asks. It is fine to identify surprising behavior, risks, or apparent defects, but distinguish observation from recommendation and do not modify the subject.

Do not claim comprehensive understanding when a material branch remains uninspected. State the limitation plainly and explain what evidence would close it.
