---
name: eli5
description: "Give two explain-like-I-am-five summaries of a change: a technical version for developers (high-level technical summary) and an end-user version in completely plain, user-friendly language, plus a concise before-and-after changelog for end users. Use when the user invokes $eli5, asks for an ELI5 explanation, needs copy for an Evergreen change notice, or wants clear product copy for both the people who build the product and the people who use it."
---

# ELI5

Write two separate versions of the same change, each for a different reader:

- **Technical version** — for developers. A tight, high-level summary of what changed and how: the components, behavior, and approach involved, without walking through the code line by line.
- **End-user version** — for people who use the product. Completely user-friendly: what they can do, see differently, or no longer have to deal with. No implementation jargon; use a product term only when users need it, explained simply.

The two versions must not bleed into each other. The technical version may name systems and mechanisms; the end-user version never names implementation mechanisms.

View the change in a vacuum: write for a reader who has not seen this conversation, earlier drafts, related changes, or the development history. Use that context to verify facts, but include only what is needed to understand this change on its own.

Return one `Domain: topic` heading, then exactly two separate fenced Markdown blocks, followed by the changelog sentence:

## <Domain>: <topic of the change>

```markdown
### Technical version

- <what changed, at a high level, in developer terms>
- <key mechanism, component, or approach involved>
- <optional notable caveat, risk, or follow-up for developers>
```

```markdown
### End-user version

- <Subject> now <new behavior>. <optional: Before, <old behavior>.>
- <the problem this fixes or the effect, with one concrete example>
- <optional edge case, limit, or required action>
```

ELI5 changelog: <one short plain-language sentence for end users summarizing what changed>

Use bullets instead of paragraphs. Keep each block brief; omit a bullet when it would only repeat another point.

## Technical version

- Summarize, don't narrate. Name the affected area, what changed, and the approach in a few bullets. Think of a good PR summary a teammate can read in 20 seconds.
- Technical terms, component names, and mechanisms are fine; skip line-level detail, file-by-file lists, and code.
- Include caveats, risks, or follow-ups only when they matter to someone maintaining or supporting the change.
- Omit internal delivery noise such as branch names, commit hashes, ticket numbers, and release-pipeline status.

## End-user version

Describe the effect, not the cause. Every bullet should answer what the user can do, sees differently, or no longer has to deal with. Do not translate implementation jargon into slightly simpler implementation explanations: omit update loops, watchers, caching, queries, CDNs, database work, and values passed between components. A term belongs only when users operate that concept in the product or need it to understand an action or limit.

For example, write "Fixed a problem that could freeze your browser tab when changing dates" rather than "Fixed the date-range update loop." Omit unchanged behavior such as "Dates are still saved" unless it is essential to understanding a changed action or limit. Describe only the supported effect; a CDN change does not establish a promise of no buffering everywhere.

Order the bullets as an inverted pyramid, most important first, one idea per bullet:

1. **The change.** "<Subject> now <new behavior>." Add a short "Before, <old behavior>." when it helps. Open with the subject and verb; never open the first bullet with "If" or "When".
2. **Why it matters.** The problem it fixes or the effect, with one concrete example when there is one.
3. **Secondary details.** Edge cases, limits, and required actions. Conditions belong here, not in bullet 1.

Do not pack a condition, the new behavior, the old behavior, and the consequence into one bullet.

- Keep the language easy for a non-expert to understand. Define any necessary product term simply.
- If the change is internal and no user-facing difference is established, say that plainly rather than filling the block with implementation details or inventing an effect.
- Preserve user actions, limits, and caveats when they affect how the change works.
- Omit internal delivery language such as branch names, `main`, commits, pull requests, tickets, merges, code names, file names, and release-pipeline status.
- Do not turn an internal milestone into a claim that a change is already available. If availability is uncertain, describe the improvement without saying it is live, or say it will arrive in a future update when that is known.
- Use an analogy only when it makes the idea clearer.

Translate internal summaries into user-visible behavior only when the source establishes it. For example, “Survey tabs fixed and live on main” does not establish the former failure mode; use “Survey tabs have been fixed” rather than inventing a claim that they now “open reliably.”

## Changelog

The changelog is end-user copy: exactly one short plain-language sentence suitable for a change notice. Write the delta, not a description of the current state. Before drafting, identify the prior behavior, the new behavior, and the observable difference.

- Prefer “Rep scores now give the last 30 days more weight, so older results count less” over “Rep scores reflect recent performance.”
- Use words such as “now,” “more,” “less,” “instead,” “no longer,” “first,” or “only” when the source supports that exact direction or limit. “No longer” and “instead” belong in the body and changelog only, never in the heading (see Heading).
- State the actual scope of the difference; do not turn “recent” into a specific time window, or imply a previous behavior, unless the change details establish it.
- When the source does not establish a factual comparison, ask for the prior behavior if a changelog is required; otherwise describe only the supported new behavior.
- If the request does not describe a literal change, make the changelog state the key factual takeaway rather than inventing a change.

## Evidence rules (both versions)

Base every statement on the supplied change details, code, tests, benchmarks, or an explicitly stated requirement.

- Do not infer goals, correctness, business value, or real-world impact.
- Allow “should” or “may” only for a direct, falsifiable consequence; qualification does not justify an unsupported benefit.
- Do not claim that a scoring change is more accurate, better reflects performance, improves decisions, or helps users unless the evidence explicitly establishes that result.
- Do not turn an implementation detail into a user experience claim. “Queries were simplified” does not by itself prove pages load faster; say so only when the change directly removes work or measurement supports it.
- Omit a benefit bullet when it would require inference. A short factual summary beats an ungrounded “why it helps.”

## Heading

Use `Domain: topic`:

- Domain: the product area, page, or feature the change lives in, named as end users see it, in its usual capitalization. Examples: “Everphone,” “Contact Details,” “Lead Score Leaderboard.”
- Topic: a short, lowercase-first phrase stating the verified change, usually 2–6 words. Examples: “Everphone: refreshed contact details,” “Lead Score Leaderboard: reps now load faster,” “Contact Details: design has been refreshed.”
- Write for a cold reader: the topic must make sense to someone who never knew a problem existed. State the new behavior in positive terms. Avoid “no longer X,” “now correctly X,” and “fixed X”; they presume the reader knew about X. “Eva rewrites overnight replies before sending them” works; “Eva no longer calls the visit day ‘tomorrow’” does not.
- The topic follows the evidence rules: “load faster” only when the change directly removes work or measurement supports it.
- Keep the heading well below 120 characters, free of hype, with no trailing period. Avoid vague topics such as “update,” “improvements,” or “what’s new,” and do not merely repeat the changelog line.

## Self-check before returning

Check the end-user version and heading. Fix anything that fails before returning.

- Would a user who never saw the old behavior understand the heading?
- Is the change in the first clause of the first bullet?
- Does each bullet hold one idea?
- Does any bullet describe how the change works, or claim something nobody verified? Cut it; do not reword it.

## Example: a fix

Rejected. The heading assumes the reader knew about the bug. The first bullet opens with a condition and buries the change. The last bullet explains the mechanism and claims an unverified result.

> **Everphone: Eva no longer calls the visit day "tomorrow" in morning texts**
>
> - If Eva writes a reply after texting hours that would go out the next morning, she now rewrites it at 9 AM instead of sending last night's wording. A "see you tomorrow" written at night no longer arrives on the day of the visit.
> - If the customer texts again before 9 AM and Eva answers, last night's reply is dropped, so they don't get two texts.
> - Eva also now knows what day each earlier text was sent, so she no longer mistakes a "tomorrow" from yesterday's text for tomorrow.

Accepted:

> **Everphone: Eva rewrites overnight replies before sending them**
>
> - Eva now rewrites replies she writes after 8 PM before sending them at 9 AM the next morning. Before, she sent them word for word.
> - This fixes wrong dates in those texts. For example, "see you tomorrow" written Monday night arrived Tuesday morning, the day of the visit.
> - If the customer texts before 9 AM and Eva answers, she drops the overnight reply instead of sending both.
