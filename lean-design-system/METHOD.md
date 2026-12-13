# From brief to proof

A **design system** is the shared vocabulary, decisions, reusable parts and examples that let a team build coherent products. Lean Design System adds one release practice. Pick the decisions whose violation would hurt someone. Express each as a property of the system you actually ship, and look for the smallest change that breaks it.

Start at the top for a new product. For an existing library inventory each layer, keeping any part that already passes the exit question. Each step may send you back to a design decision.

![Build five layers, formalize selected properties, check the product and revise](images/process.png)

## 1 · Set the boundary

List people, verbs and consequences. Draw the shortest useful journey and the first thing that can go wrong. Agree on the supported environments and decide what belongs outside the library. Fill the [brief](templates/brief.md).

**Folio** serves a reader browsing a small collection on a phone or desktop. The reader can find, borrow and return a book. A reader must never accidentally borrow a copy already on loan to another person. Accounts, concurrent users and real reservations are excluded. This is a local teaching example.

**Exit question** — Can the team name a case that would block release?

## 2 · Establish a visual language

Design one dense screen and one sparse state before extracting variables. Compare real titles in both themes. Make a scale only where repetition justifies one. Record body and display type, line lengths, responsive layout, control sizing, focus, motion, icons and image treatment.

Folio gives the books expressive covers and uses quiet controls. Try removing the covers. Can you still find the title, availability and next action? A failure here calls for a hierarchy change even if contrast passes.

**Exit question** — Can a second designer reconstruct the hierarchy without sampling a screenshot?

## 3 · Give values meaning

Separate physical values, roles and consumers. Sketch dependency arrows in one direction. For each theme, list all foreground and surface pairs actually used, including hover and focus. Set a minimum before testing. Record exclusions such as decorative artwork.

| Layer | Folio light | Folio dark |
|---|---|---|
| Primitive | cobalt #2D3CC5 | periwinkle #B5BBFF |
| Role | accent → cobalt | accent → periwinkle |
| Component | button consumes accent | same role |
| Constraint | inverse on accent ≥ 4.5:1 | same bound |

The [manifest](folio/system.json) allows role-to-primitive references only. If your system uses chains, resolve them with cycle detection before adapting the checker. Keep a mapping back to every original token.

**Exit question** — Can a theme change reach every consumer from one edited source?

## 4 · Define components by responsibility

Start from actions and information in the journey. Separate a variant (a chosen presentation) from a state (what is happening). Write [one contract per family](templates/component.md). Prefer native controls. Document which combinations are impossible and demonstrate them in the catalogue.

For a book action the label, availability and next state belong together. Three independent switches would allow a disabled “Return” on a book never borrowed. Derive the operation from one lending state instead. A button's height alone cannot establish that its label fits at 200% zoom.

**Exit question** — Can someone misuse the component in a way that its API could prevent?

## 5 · Compose complete journeys

Combine components into a recurring pattern. Compose patterns into a responsive page. Trace the same action across all views. Exercise empty results, recovery, rapid repeated input, keyboard and theme changes. Use actual long content.

In Folio, borrow from the catalogue, locate the same book among loans and return it. Check the original list. A button can update correctly while the list still lies. This is a composition failure.

**Exit question** — Does a change propagate through the whole journey?

## 6 · Formalize a design decision

Use [Design Promises](https://github.com/maximebodereau/maximebodereau/tree/main/design-promises) to challenge a sentence before encoding it. “Unavailable books cannot be borrowed” could mean a grey button or an impossible transition. A keyboard activation that still changes the state separates those readings.

Write the invariant, its domain, its source fields and an independent policy. For Folio the unavailable state must remain unavailable after any number of modeled activations. Read the [Lean rules](verification/Rules.lean) and [lending model](verification/Lending.lean.inc). The manifest supplies candidate values. The rules define what must hold. Never derive the required threshold solely from the candidate being tested.

**Exit question** — Which realistic failure would a weaker definition miss?

## 7 · Verify and maintain

Check the generated model and artifact drift. Then deliberately break a copy. Finally test the browser and ask a reader to explain what happened. Record each result in the [evidence table](templates/evidence.md).

| Question | Appropriate evidence |
|---|---|
| Do declared pairs satisfy their bounds? | Checked arithmetic on encoded inputs |
| Do generated files match the source? | Reproduction and equality check |
| Does the actual control use those colors? | Browser inspection in every state |
| Does a reader understand the loan? | Task observation with a reader |

For a release freeze the previous fixtures. Compare newly rejected and newly accepted cases. When a role disappears publish a migration mapping. For an intentional policy change record the decision and add a witness that distinguishes old and new. Revert manifest and generated outputs together if acceptance fails.

## Transfer exercise · Travel booking

Replace the book with a seat. Keep the distinction between physical values and roles. Replace the lending state machine with available, held, expired and confirmed. A hold that expires between review and payment challenges the claim “selected means reserved”. Model time and revalidation explicitly. Until that work is done the Folio proof says nothing about a booking. Use a server integration test for simultaneous claims.
