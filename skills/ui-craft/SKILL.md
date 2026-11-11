---
name: ui-craft
description: Build or review product UI so it matches the rest of the app, works by keyboard and screen reader, and is complete in its states, then verify it in the rendered app. Use when the user invokes $ui-craft or /ui-craft, or asks to polish UI, make a screen feel more designed or professional, or review UI for craft, UX, or accessibility. For reworking a whole page across screen sizes, use mobile-audit instead.
---

# UI Craft

Make the UI you touch consistent with the rest of the app, usable by everyone, and complete in its states. This skill does not pick a visual style; the project's design system does.

## 1. Scope

- The target is the screen, component, or diff the user named. For a review with no target, use the branch diff.
- Apply the rules below to what the change touches. Problems you notice in untouched UI go in the report, not the diff.
- Match effort to the change. A button tweak does not need a new empty state.
- Stay in the UI layer. If a rule would need backend or schema work (undo, soft delete, a new endpoint), don't build it; put it in the report.

## 2. Find the style source

Look in this order and use the first that exists: a design doc (`docs/design.md` or similar), the theme config or CSS custom properties, the component library, then the two or three existing screens most like this one.

Read those screens either way. Match their density, spacing rhythm, component choices, and wording.

- Every color, font size, weight, spacing, radius, and shadow comes from the style source. No raw hex values or one-off pixel sizes.
- Reuse an existing component before writing a new one.
- If no token fits, use the closest one and list the gap in the report. Don't add tokens unasked.

## 3. Build or review

**Hierarchy**

- Decide what the view is for. Give it one primary action that is visually dominant; make the others quieter.
- De-emphasize with color or weight before shrinking text.
- Group related things by spacing. Add a border or card only when spacing isn't enough.
- Density follows the surface: a data table stays as dense as its siblings; onboarding and marketing get more room.

**States**

- Data views you touch have loading, empty, error, and populated states. Empty says what belongs here and offers the next step. Error says what happened and how to recover, with a retry where one makes sense.
- Loading placeholders hold the final layout's dimensions so nothing jumps.
- Interactive elements have hover, focus-visible, active, disabled, and a pending state for async actions. The app's components usually have these already; check before rebuilding.
- Async actions acknowledge the click at once and can't be submitted twice.

**Forms**

- Every input has a visible label tied to it. A placeholder is not a label.
- Set the right `type`, `inputmode`, and `autocomplete`.
- Validate on blur and on submit, not on every keystroke, and leave the submit button enabled. If the app's forms already work differently, follow the app.
- Put each error next to its field, link it with `aria-describedby`, and focus the first invalid field on submit.
- Follow the app's form layout; default to one column. Never block paste.

**Accessibility (WCAG 2.2 AA)**

- Use native elements (`button`, `a`, `label`, `nav`, `main`) before ARIA.
- Everything works by keyboard in a sensible order. Dialogs trap focus, close on Escape, and return focus to the trigger.
- Focus is always visible. Never remove an outline without a replacement.
- Contrast: 4.5:1 for text (3:1 at 24px, or 18.66px bold); 3:1 for control boundaries, icons, and focus rings.
- Color is never the only signal. Icon-only buttons have an accessible name.
- Targets are at least 24×24 CSS px. Aim for 44×44 for primary actions on touch; that is platform guidance, beyond AA.
- Nothing essential is hover-only. Dragging has a non-drag alternative.
- No page-level horizontal scroll at 320px wide. Wide tables may scroll inside their own container.

**Motion**

- Add motion only where it explains a change. Reuse the app's durations and easings; without any, stay between 100 and 300 ms.
- Prefer `transform` and `opacity`. Avoid animating layout properties on large or repeated elements.
- Under `prefers-reduced-motion: reduce`, drop the movement and keep the state change.

**Wording**

- Use plain language and the app's existing terms. Buttons name the action ("Delete invoice", not "OK").

## 4. Verify

Run the app and look at what you built. Every claim in the report comes from something you did.

- Render the target and screenshot the populated state plus each state you added. Force states temporarily where real data can't produce them; revert that before you report, and say how you forced each one.
- Tab through it. Operate each control and open and close each dialog by keyboard.
- Compute the contrast ratio from the resolved colors for each text or control pair you introduced or changed. Don't eyeball it.
- Check 320px for horizontal scroll (`document.documentElement.scrollWidth > innerWidth`).
- If you added motion, check it with reduced motion on.
- Run the smallest relevant checks for the code you touched (typecheck, lint, existing tests).

If the app can't be run, say so and list these as unverified. Don't report them as passing.

## 5. Report

- **Changed**: what you built or altered.
- **Verified**: the checks you ran and their results, with screenshots shown inline.
- **Not verified**: what you couldn't check and why.
- **Flagged**: token gaps, problems outside the scope, and anything that needs backend work.

For a review, list findings by user impact, each with `file:line`, what's wrong, and the fix. Report what a user would notice or what stops someone using the UI; leave out the rest.
