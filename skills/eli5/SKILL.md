---
name: eli5
description: "Give three end-user-friendly explain-like-I-am-five explanations in plain language: high-level, low-level, and blended, plus a concise before-and-after changelog. Use when the user invokes $eli5, asks for an ELI5 explanation, needs copy for an Evergreen change notice, or wants clear nontechnical product copy for people who use the product rather than build it."
---

# ELI5

All three versions and the changelog are end-user-facing copy, ready to share with the person who uses the product. “Low-level” means more specific user actions, behavior, limits, and caveats—not implementation details or an engineering explanation.

Describe the effect, not the cause. Every bullet should answer what the user can do, sees differently, or no longer has to deal with. Do not translate implementation jargon into slightly simpler implementation explanations: omit update loops, watchers, caching, queries, CDNs, database work, and values passed between components. A term belongs only when users operate that concept in the product or need it to understand an action or limit. Technical notices for developers and helpdesk use a separate technical writing mode, not this skill.

For example, write "Fixed a problem that could freeze your browser tab when changing dates" rather than "Fixed the date-range update loop." Omit unchanged behavior such as "Dates are still saved" unless it is essential to understanding a changed action or limit. Describe only the supported effect; a CDN change does not establish a promise of no buffering everywhere.

View the change in a vacuum: write a standalone notice for a reader who has not seen this conversation, earlier drafts, related changes, or the development history. Use that context to verify facts, but include only the context needed to understand this change on its own. Compare its verified before-and-after behavior without importing unrelated work, internal rationale, or broader product claims.

Return one `Domain: topic` heading, then exactly three separate fenced Markdown blocks—one for each version—followed by the changelog sentence:

## <Domain>: <topic of the change>

```markdown
### High-level version

- <verified user-visible change or behavior>
- <optional direct, qualified consequence>
```

```markdown
### Low-level version

- <concrete user-visible behavior, action, limit, or caveat>
- <optional direct, qualified consequence for the user>
```

```markdown
### Blended version

- <plain-language summary of the verified change and important detail>
- <optional direct, qualified consequence or affected action>
```

ELI5 changelog: <one short plain-language sentence summarizing what changed>

Use bullets instead of paragraphs. Keep every section brief; omit a bullet when it would only repeat another point.

For a changelog, write the delta, not a description of the current state. Before drafting, identify the prior behavior, the new behavior, and the observable or mechanical difference. Use the concrete comparison in the changelog and, where useful, the low-level or blended version.

- Prefer “Rep scores now give the last 30 days more weight, so older results count less” over “Rep scores reflect recent performance.”
- Use words such as “now,” “more,” “less,” “instead,” “no longer,” “first,” or “only” when the source supports that exact direction or limit.
- State the actual scope of the difference; do not turn “recent” into a specific time window, or imply a previous behavior, unless the change details establish it.
- When the source does not establish a factual comparison, ask for the prior behavior if a changelog is required; otherwise describe only the supported new behavior without pretending to know the difference.

Keep claims evidence-bounded. Base every statement on the supplied change details, code, tests, benchmarks, or an explicitly stated requirement.

- State verified product behavior in end-user language; do not infer its goal, correctness, business value, or real-world impact.
- Allow “should” or “may” only for a direct, falsifiable consequence relevant to the end user; qualification does not justify an unsupported benefit.
- Do not claim that a scoring change is more accurate, better reflects performance, improves decisions, or helps users unless the evidence explicitly establishes that result.
- Do not turn an implementation detail into a user experience claim. “Queries were simplified” does not by itself prove pages load faster; say so only when the change directly removes work or measurement supports it.
- Omit a benefit or outcome bullet when it would require inference. A short factual explanation is better than an ungrounded “why it helps.”

For the heading, use `Domain: topic`:

- Domain: the product area, page, or feature the change lives in, named as end users see it, in its usual capitalization. Examples: “Everphone,” “Contact Details,” “Lead Score Leaderboard.”
- Topic: a short, lowercase-first phrase stating the verified change in that domain, usually 2–6 words. Examples: “Everphone: refreshed contact details,” “Lead Score Leaderboard: reps now load faster,” “Contact Details: design has been refreshed.”
- The topic follows the same evidence rules as everything else: “load faster” only when the change directly removes work or measurement supports it.
- Keep the whole heading well below 120 characters, free of hype, with no trailing period. Avoid vague topics such as “update,” “improvements,” or “what’s new,” and do not merely repeat the changelog line.

For all three versions and the changelog:

- Keep the language easy for a non-expert to understand.
- Avoid jargon and implementation details. Define any necessary product term simply.
- Describe only what the user can do or notice when the evidence establishes it. If the change is internal and no user-facing difference is established, say that plainly rather than filling the notice with implementation details or inventing an effect.
- Preserve important user actions, limits, and caveats when they affect how the change works.
- Make the high-level version a concise factual description; make the low-level version about concrete behavior; make the blended version useful on its own without adding inferred benefits.
- Omit internal delivery language such as branch names, `main`, commits, pull requests, tickets, merges, code names, file names, and release-pipeline status.
- Do not turn an internal milestone into a claim that a change is already available. If availability is uncertain, describe the improvement without saying it is live, or say it will arrive in a future update when that is known.
- Use an analogy only when it makes the idea clearer.
- End with the changelog as exactly one short sentence suitable for copying into a change notice.

If the request does not describe a literal change, use the heading's topic for the subject and make the changelog state the key factual takeaway rather than inventing a change.

Translate internal summaries into user-visible behavior only when the source establishes it. For example, “Survey tabs fixed and live on main” does not establish the former failure mode; use “Survey tabs have been fixed” if available, rather than inventing a claim that they now “open reliably.”
