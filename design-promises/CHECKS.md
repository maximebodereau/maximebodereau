# From a card to a check

1. Decide scope before encoding. Leave incomplete observations on the card. Never map missing evidence to false.
2. Copy examples/cases.json. Keep one matching kind. Record an independent expected verdict for B from the approved card. Use true for a conforming situation and false for a violation. Each row has a unique ID.
3. Run `python3 check.py my-cases.json`. DIFFER marks rival readings. MISMATCH means B differs from the declared expectation. Exit codes are 0 for agreement, 1 for disagreement and 2 for invalid input.
4. To add a rule, register its fields in FIELDS, add an explicit branch before the selection fallback in evaluate, and add positive, negative and separating tests. Keep the two interpretations independent of expected.
5. For a formal comparison define a Lean structure for the observation, predicates A and B, then attempt both A → B and B → A. A failed proof attempt is inconclusive. Exhibit a value satisfying one predicate and violating the other. Run `lean Promises.lean` and reject proof placeholders.
6. Connect facts to a product test. For I4 record the selected ID and index before and after sorting. Compute sameId by equality. If the ID is inaccessible, leave the claim unknown. Attach the test output and product revision to the card.

The checker and Lean are separate hand-written models. Lean does not verify the Python implementation, the observations or the adequacy of the chosen definitions. Review both when a rule changes.
