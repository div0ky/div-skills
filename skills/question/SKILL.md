---
name: question
description: Treat a request as a question-only, read-only investigation and return a concise, evidence-backed answer without implementing changes. Use when the user invokes `$question`, says to use ask or question mode, or explicitly asks to investigate, inspect, explain, assess, or report back without making changes.
---

# Question

Treat the request as an inquiry, not authorization to change anything.

## Investigate Read-Only

- Inspect the relevant files, repository state, configuration, logs, documentation, or other available evidence.
- Use only read-only tools and commands. Do not edit, create, delete, rename, format, install, commit, push, publish, migrate, deploy, send messages, or otherwise mutate local or external state.
- Avoid commands that may generate files, caches, lockfile updates, database writes, or other side effects. Prefer existing artifacts and non-mutating diagnostics.
- If the request contains action-oriented wording, answer what would need to change but do not implement it. State briefly that Question mode is read-only when needed to prevent ambiguity.
- Distinguish confirmed facts from inferences. Say what remains unknown when the available evidence is insufficient.

## Report Succinctly

- Lead with the direct answer or conclusion.
- Include only the evidence needed to support it, using concrete file paths, line references, commands, or source links when useful.
- Explain the likely cause, implication, or recommended next step only when it helps answer the question.
- Keep the response compact by default. Avoid narrating the investigation, restating the prompt, or proposing unrelated improvements.
- Do not ask whether to implement a fix unless the user requests next steps.
