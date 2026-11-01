---
name: mobile-audit
description: Audit and rework one page, route, or file so it works well on phones, tablets, and desktops, then verify it at 320–1440px and show labeled screenshots in chat. Use when the user invokes $mobile-audit or /mobile-audit, or asks to make a page mobile-friendly, responsive, or usable on phones/tablets. Requires a target page name, route, or file path.
---

# Mobile Audit

Make the target page work well on phones, tablets, and desktops without changing what it does.

The target is the page name, route, or file path the user gave. If none was given, ask for one; don't guess.

## 1. Map the page

- Find the route file and every component it renders. Read them; don't skim.
- List what's on the page: navigation, headers, tabs, filters, forms, cards, tables, charts, dialogs/drawers, primary actions.
- List its states: loading, empty, error, populated (short and long data), and any permission or role variations that show or hide UI.
- Note the established responsive patterns and components already in the app (breakpoint utilities, mobile card lists, drawers, sheets, overflow menus). Reuse them. In Wintergreen, see the "one responsive Evergreen" rule: one store, per-width presentation; swap components where reflow hurts usability; never hide fields by breakpoint without a mobile alternative.

## 2. Audit before editing

Render the page (see §4) at 320, 390, 768, and 1280px and write down each problem: clipping, overlap, unwanted horizontal scroll, cramped or sub-44px tap targets, wrong grid spans, unreadable text, actions pushed off-screen, tables wider than the viewport, dialogs taller or wider than the screen.

## 3. Rework

- Choose breakpoints where the content becomes cramped, not by shrinking the desktop layout. Check intermediate widths (e.g. 640, 1024) for awkward in-between layouts.
- Stack, wrap, resize, or rearrange as appropriate. Typical moves:
  - Header actions → wrap below the title, or collapse secondary actions into an overflow menu.
  - Tabs → horizontally scrollable strip or a select.
  - Filter bars → a filter sheet/drawer behind one button, with an active-filter count.
  - Wide tables → a card list at mobile widths (desktop table hidden there, cards hidden on desktop), or a scroll container with the key column pinned when cards don't fit the data.
  - Multi-column forms → one column; full-width inputs and buttons.
  - Dialogs → full-screen or bottom sheet on phones, with the primary action reachable.
  - Charts → full width, fewer ticks/labels, legend below.
- If a desktop element doesn't work on mobile, hide it at mobile breakpoints and provide a suitable mobile alternative. Essential information and actions must stay reachable at every width.
- Preserve functionality, permissions, data loading, and behavior. Both the desktop and mobile variants must call the same handlers and respect the same permission checks.
- Keep the diff focused on this page. No unrelated redesigns, renames, or refactors.

## 4. Verify the rendered page

Run the app locally. For Evergreen, follow the `verify-evergreen` skill (`apps/evergreen/.claude/skills/verify-evergreen/SKILL.md`) for fake-login launch and feature flags.

Check every width: **320, 390, 640, 768, 1024, 1280, 1440px**. At each, inspect for clipping, overlap, horizontal scroll (`document.documentElement.scrollWidth > innerWidth`), cramped controls, incorrect grid spans, and unreadable text. Exercise the main interactions at a phone width and a desktop width: open/close dialogs and drawers, apply a filter, submit or start a form, switch tabs, trigger the primary action.

Cover the states from §1. Where real data can't produce a state (empty, error, a role), force it temporarily (dev flag, mocked response, devtools) and say how in the report. Never commit those hacks.

## 5. Screenshots

Capture at least phone (390), tablet (768), and desktop (1280) for the populated state, plus any width/state that changed meaningfully. Use full-page PNGs.

The bundled script captures a URL at several widths and reports horizontal overflow. Run it from a directory where `playwright` resolves (e.g. `apps/evergreen`):

```bash
node ~/.agents/skills/mobile-audit/scripts/capture.mjs <url> <out-dir> [widths=320,390,640,768,1024,1280,1440]
```

Save to a fresh directory such as `/tmp/mobile-audit-<page>-<timestamp>/`, named `<page>-<width>-<state>.png`. Browser preview tools (resize + snapshot) are fine instead when the page needs interactive setup first.

**Show them in chat**: embed each image inline with Markdown image syntax and an absolute path, each under its own label, e.g.

```markdown
**Phone — 390px, populated**
![Phone 390px populated](/tmp/mobile-audit-jobs-20261029/jobs-390-populated.png)
```

Show several labeled screenshots, not just a download link or a gallery with one selected image. Also list the original PNG paths (or the folder) so the user can open the originals.

## 6. Checks and report

Run the smallest relevant checks for the touched app (typecheck, lint on changed files, the page's existing tests). Don't add tests for pure layout changes.

Report, briefly:

- **Changed**: what moved, stacked, or got a mobile alternative, and at which breakpoint.
- **Verified**: widths, states, roles, and interactions actually exercised; check results.
- **Screenshots**: inline, labeled, plus the PNG paths.
- **Limitations**: states or roles not verified and why, known rough edges, anything deliberately left out.
