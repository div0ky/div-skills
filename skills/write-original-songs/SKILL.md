---
name: write-original-songs
description: Write original songs, lyrics, and song drafts from a user-provided story, background, theme, or emotional premise. Use when the user asks to create, rewrite, expand, structure, or polish an original song, including lyrics with sections such as [Verse 01], [Chorus], [Bridge], [Intro], [Outro], instrumental/performance directions, genre/vibe/instrumentation guidance, or sung/spoken hooks.
---

# Write Original Songs

## Core Workflow

Use this skill to help write original songs. Always ground the song in the user's explanation of the song's background: what happened, who or what it is about, the emotional angle, and any images, phrases, memories, or scenes they want included.

Before drafting, check whether the request includes:

- Song background or explanation
- Vibe or emotional palette
- Genre or reference lane
- Instruments, production style, or arrangement preferences
- Point of view, narrator, tense, and any must-use or avoid phrases

If the background/explanation is missing, ask for it before writing. If vibe, genre, instruments, or arrangement are missing, ask concise follow-up questions before writing unless the user explicitly asks you to choose. Ask only for the missing items that materially affect the song.

## Originality Rules

Write original lyrics and melodies-in-words. Do not copy existing lyrics or closely imitate a specific living artist's exact style. If the user names artists, songs, eras, or scenes as references, translate them into broad musical traits such as tempo, density, attitude, instrumentation, vocal delivery, or lyrical perspective.

Keep the result usable as a song, not as analysis. Favor concrete images, singable lines, recurring hooks, and emotional development over abstract explanation.

## Required Song Format

Use bracketed section headings, not Markdown headings, for the song body.

Required heading style:

```text
[Intro]
[Verse 01]
[Pre-Chorus]
[Chorus]
[Verse 02]
[Bridge]
[Final Chorus]
[Outro]
```

Use two-digit verse numbers: `[Verse 01]`, `[Verse 02]`, `[Verse 03]`. Use bracketed variants when helpful, such as `[Intro - Whispered Sample + Static]`, `[Post-Chorus]`, `[Breakdown]`, `[Instrumental]`, `[Spoken Interlude]`, or `[Outro - Choir Fades]`.

Put stage, vocal, sample, texture, and production notes inside brackets or parentheses, not prose paragraphs. Keep directions short and performable.

Examples:

```text
[Intro - Muted Choir Loop + Static Crackle]
(sample: "it's falling apart...") [whispered, looped softly in background]
[Baby voice] ("i had a dream but it bit me back")
(--click, click, click--) [footsteps in an empty hall]
```

For more production-direction patterns, read `references/formatting-examples.md`.

## Drafting Guidance

When writing from a complete prompt:

1. Summarize the creative target in one short sentence only if it helps confirm interpretation.
2. Produce the song in bracketed sections.
3. Include optional performance or production notes inline where they make the song stronger.
4. End with a compact "Revision knobs" line only when useful, such as tempo, intensity, darkness, simplicity, or hook density.

When revising:

- Preserve any user-approved lines unless asked to rewrite freely.
- Keep section headings in bracket format.
- Make changes directly; do not over-explain.
- If the user asks for a different genre or vibe, preserve the story while changing diction, rhythm, arrangement, and hook shape.

## Follow-Up Questions

Ask follow-up questions in a short list when required. Use questions like:

- What is the song about, and what is the background behind it?
- What vibe should it have: tender, angry, eerie, euphoric, numb, playful, cinematic, or something else?
- What genre or lane should it sit in?
- What instruments, vocal textures, or production details should be present?

If the user provides enough context but omits one dimension, ask just that dimension. If they say "choose for me," choose a coherent direction and write the song.
