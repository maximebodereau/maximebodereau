# Folio · a lending library design system

Open [index.html](index.html) from the downloaded folder. No build, account or network is required. Choose **Design system** to inspect live tokens and test isolated states. Choose **Library** to use the same controls in context. Try both themes. Reload to restore the fictional records.

## 1 · Product brief

A reader scans six titles, borrows a copy and locates it again to return it. Each title has exactly one copy. A change affects only that copy. The prototype models a single session with no server. Authentication, due dates, concurrent borrowers, multi-copy inventory, holds and offline recovery are outside this edition.

**Design principle.** Readers can tell which books they can borrow and which are already theirs, even without color. The interface names the current state and the action separately.

**Decision.** “On loan” could mean “I can return it” or “another reader has it”. Compare two identical books with different borrowers. Giving both a Return button lets someone release another reader’s book. Folio distinguishes **On your shelf** from **On loan**. In a real library the server must enforce ownership on every change.

## 2 · Foundations and references

| Element | Implementation | Use |
| --- | --- | --- |
| Color | [system.json](system.json) → [tokens.css](tokens.css) | Palette values → light and dark aliases → applied roles |
| Text | Georgia with serif fallback for titles, Arial with sans-serif fallback for UI, monospace for labels | Fluid display from 3 to 6.6 rem, 1.75 rem book titles, 1 rem body, 0.8125 rem labels |
| Space | 4, 8, 12, 16, 24, 32, 48, 64 CSS px | From tight status gaps to section margins |
| Shape | 14 px card and dialog corners, 7 px illustration corners, pill controls | Containers, artwork and actions get distinct silhouettes |
| Layout | 1 column through 700 px, 2 through 980 px, 3 above, max page 1340 px | Preserve reading order when wrapping |
| Depth and motion | Small shadow on cards, native top layer for modal, 140 ms hover transition | Reduced motion removes transitions and press displacement |
| Artwork | Six original decorative SVG plates in [app.js](app.js) | Fixed print colors independent of theme, hidden from assistive technology |

Example chain for the primary action in light mode: cobalt → accent → button background. White → inverse → button label. The dark theme changes both roles. See [style.css](style.css) for unmodeled typographic, layout and decorative properties.

## 3 · Component contracts

| Component and API | Anatomy | States and use |
| --- | --- | --- |
| Button · button, .outline | Verb, optional object in accessible name | Primary Borrow, secondary Return or Cancel, dashed disabled Unavailable. Focus ring, hover outline and press displacement. Minimum height 44 px. |
| Search · .find and #query | Decorative magnifier, named search input | Empty, focused, text, clear. Filter title or author by case-insensitive substring. Minimum height 48 px. |
| View or filter · aria-pressed buttons | Group, visible labels, pressed marker | One pressed button per group. Standard Tab, Enter and Space controls. Minimum height 44 px. |
| Status · .status | Explicit text and state attribute | Available, On your shelf or On loan. Never infer ownership from color. |
| Book card · article | Plate, title, author, status, action | One action per copy. The card itself is not a second click target. |
| Confirmation · #confirmDialog | Native dialog, named title, consequence, Cancel and primary verb | Cancel gets initial focus. Escape and Cancel preserve state. Confirm applies the pending transition. |
| Feedback · #message and #count | Polite status regions | Brief confirmation plus persistent visible status or updated filter count. |
| Empty result · #empty | Heading, explanation, Show all | Reset both filters and focus search. |

## 4 · Patterns and template

The page shell combines a brand, view switch, theme toggle, main view and footer. The discovery pattern combines search, a single status filter, live count and a responsive card grid. An empty result replaces the grid. The loan pattern reuses a single confirmation dialog for both actions.

| Current state | Label | Confirmed next state |
| --- | --- | --- |
| available | Borrow | borrowed |
| borrowed | Return | available |
| unavailable | Unavailable | No transition |

When a changed item no longer matches the filter, move focus to the selected filter. Otherwise restore it to the updated action. State samples in the catalogue use separate book objects, so trying a sample never changes library records.

## 5 · Verification and maintenance

The [generated action table](actions.js) supplies runtime labels and next states. The generated stylesheet supplies semantic colors, spacing and minimum heights. Edit the manifest first. From the repository root run `python3 verification/check.py --write`, then follow the repository verification instructions. Keep the catalogue and its scale in sync when changing the set of tokens. A new state also needs status copy, a decision about filtering, dialog behavior, model coverage and tests.

**Browser checks.** With Python Playwright and Chromium installed, run `python3 folio/browser_test.py` from the repository root. This serves only the example folder on loopback. Tests cover both themes at 320, 768 and 1280 px, modal cancellation, return and borrow, filtered focus, empty state reset, isolated samples, disabled action and horizontal overflow.

**Review separately.** Inspect contrast in the rendered page, zoom to 200%, walk all controls with a keyboard and listen to screen reader announcements. Ask a reader to distinguish the two loan states without acting. A proof about token data cannot confirm those outcomes. Production extensions must add loading, conflict and error handling before connecting to a lending service.
