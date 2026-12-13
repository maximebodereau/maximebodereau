# Verify a design system with Lean 4

Try changing the dark theme’s inverse color to the same primitive as its accent. A button label now disappears. Even before a screenshot exists, Lean will reject this model.

## Run from the repository root

Use Python 3.10+ and [Lean via elan](https://lean-lang.org/install/). The root lean-toolchain pins 4.19.0. No Python packages or mathlib required.

~~~sh
python3 verification/check.py
python3 verification/test_negative.py
python3 verification/check.py --emit /tmp/Product.lean
~~~

The first command checks the model and compares generated CSS and JS against committed artifacts. The second runs a valid baseline and eight rejected variants in a temporary directory. The third exports an assembled Lean file. Open it to inspect each theorem or run `lean /tmp/Product.lean`. Choose an unused path since the export overwrites it.

To change Folio, edit [system.json](../folio/system.json). Run `python3 verification/check.py --write` to regenerate the two artifacts only after the model checks pass. Review the diff, rerun the negative tests, then exercise the product in both themes. Rejection reports include the failing line of the assembled file. To find a contrast failure, narrow the list of pairs in a disposable copy until the failing pair is isolated.

## What changes hands

1. A human chooses roles, supported combinations and thresholds. A role points directly to a color primitive. This one-hop graph cannot express alias cycles.
2. [check.py](check.py) reads the manifest and generates a Lean module containing the concrete input data, [rules](Rules.lean) and optional [lending contract](Lending.lean.inc).
3. Lean checks the following nine propositions. The first five operate on any supported manifest. The other four require Folio actions.
4. Python derives CSS variables and the runtime action table from that same JSON. In ordinary check mode, manual changes to these files fail the comparison.

| Theorem | Claim for supplied inputs |
| --- | --- |
| channels_valid | Every 8-bit channel and its fixed-point linearization satisfy integer bounds. |
| aliases_resolve | Each theme defines the same roles as light. Each resolves to a primitive. |
| ratios_met | Every declared pair in each theme clears the specified conservative contrast test. |
| controls_valid | Each declared control has a height of at least 44 CSS pixels and a nonempty list of known roles. This is a project rule. |
| space_ordered | Spacing steps are positive and strictly increasing. |
| labels_match | All three lending labels match the chosen copy. |
| lending_contract | Borrow and Return are opposite steps. Unavailable has no action. |
| action_reversible | Every enabled transition has its inverse in the table. |
| no_clicks_can_unlock | Starting unavailable, any natural number of modeled clicks leaves the book unavailable. |

## Adapt it

Copy the manifest to a new directory. Drop the optional actions key for a foundation-only system. Remove any copied lending JS and references separately. Replace the palette, role names and pairs, then run `python3 verification/check.py --dir path/to/product --write`. Bind tokens.css variables in your components. Light is the default. Apply data-theme="dark" to the root for dark mode.

Use lowercase ASCII kebab names, opaque #RRGGBB colors, both light and dark aliases, nonempty pairs of [foreground role, background role, ratio] with ratios 3, 4.5 or 7, a nonempty integer space array and controls with height and roles. Include every combination that needs verification. For another workflow replace the actions branch in check.py, its runtime binding, the contract and negative tests together. Write expected safety properties independently of the generated table.

## Contrast and trust boundaries

The [WCAG relative luminance definition](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance) uses a piecewise conversion. Python proposes a millionth-resolution lower bound for each channel. Lean checks it by exact integer comparisons, raising both sides to the fifth power for the exponent 2.4. The weighted lower estimate uses coefficients 2126, 7152 and 722. The contrast comparison adds an entire unit of channel uncertainty to the denominator. This may conservatively reject colors extremely close to a threshold. The integer predicate itself is checked. Its derivation from real arithmetic is a modeling assumption.

The parser, translation, policy choices, CSS cascade and application code are outside the proof. Removing a pair or lowering its threshold can silently weaken coverage. Review contract changes separately from implementation changes. Inspect rendered colors, focus, actual target geometry, semantics, keyboard access and user comprehension. The flow models one book and confirmed local actions. A click in Lean represents a committed action attempt. Opening or dismissing the confirmation dialog needs a separate browser test. Network errors, race conditions, persistence, limits across multiple loans and full WCAG compliance are outside this model.
