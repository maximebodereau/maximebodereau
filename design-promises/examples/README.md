# Three worked cards

All decisions below are fictional workshop decisions for v1. The exercise chooses B in each case. The [fixtures](cases.json) encode in-scope observations only. No live product has been assessed.

## R · Undo a shared album deletion

> When I undo a deletion, my collaborators get their original access back.

**Scope** — Owner invokes Undo during the offered window. Compare immediately before deletion with recovery completion. Concurrent permission changes are outside the contract. Blindly restoring a revoked role could grant unwanted access.

**A** compares photo ID sets. **B** also compares the set of (member ID, role) pairs. The workshop owner chooses B to preserve collaboration.

| Case | A | B |
| --- | --- | --- |
| R1 · Both sets restored | pass | pass |
| R2 · One photo lost | fail | fail |
| R3 · Editor becomes viewer, photos intact | pass | fail |
| R4 · Both sets differ | fail | fail |

**Check** — QA creates a disposable album, records both sets, deletes and immediately undoes, then compares sets and tries editing as the collaborator. The model omits link sharing and interruption during recovery. Revisit when adding public links.

## S · Read a status without hue

> I can distinguish overdue and paid invoices without relying on color.

**Scope** — Compact invoice row in each supported theme, at rest. Outside scope here are announcements after a live update. **A** accepts differing colors or a distinct visible non-color cue. **B** requires the cue. The workshop owner chooses B because some people cannot distinguish the colors.

| Case | A | B |
| --- | --- | --- |
| S1 · Red “Overdue” and green “Paid” | pass | pass |
| S2 · Identical dots | fail | fail |
| S3 · Red and green dots alone | pass | fail |
| S4 · Same ink, distinct visible labels | pass | pass |

**Check** — Designer hides color differences and checks whether the labels survive narrow layouts and translation. Ask participants to identify overdue invoices. A cue can exist and still confuse people. This exercise cannot certify [WCAG conformance](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html). Revisit on density changes.

## I · Preserve selection during sorting

> When I sort a list, the file I selected stays selected.

**Scope** — One selected item, stable unique IDs, same result set. Removal of the selected file needs another decision. **A** compares zero-based row indices. **B** compares selected IDs. The workshop owner chooses B because the next operation acts on the file.

| Case | A | B |
| --- | --- | --- |
| I1 · Same row, same file | pass | pass |
| I2 · New row, different file | fail | fail |
| I3 · Same row, different file | pass | fail |
| I4 · New row, same file | fail | pass |

**Check** — Engineer selects Ada, reverses Ada and Ben, compares the selected ID, then inspects the pending action target without submitting. The model omits focus and screen reader feedback. Revisit on virtualization or multi-select.
