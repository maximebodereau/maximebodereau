# Lean Design System
### From brief to proof

**Lean Design System is an open method for designers and AI agents to build a design system from scratch, then verify selected rules with Lean 4.** Created by [Maxime Bodereau](https://github.com/maximebodereau). Version 0.1.0.

[Guide français](FR.md) · [Agent procedure](AGENTS.md) · [Seven steps](METHOD.md) · [Folio](folio/) · [Proofs](verification/README.md)

![A wooden tray organizes shapes, measures and a blue check mark](images/tray.jpg)

## What could an AI agent break when it redesigns a button?

You ask for a denser toolbar. The agent trims a button from 44 to 43 px. You might miss that pixel in a design review. Folio sets a minimum height of 44 px, so the change fails a check as soon as it enters the manifest.

| Question | How to answer it |
| --- | --- |
| What should the button look like? | Design the hierarchy and shape in Figma. |
| What does a reader see during loading or after an error? | Compare states in a component catalogue such as Storybook. |
| What happens when someone presses Enter twice? | Replay the sequence in a browser test. |
| Can repeated attempts unlock an unavailable book? | Lean 4 proves that the book stays unavailable for any number of attempts in Folio’s model. |

Figma and Storybook are optional examples. Folio ships with its own HTML catalogue.

### Three ways to break Folio

With the prerequisites below, run `python3 verification/test_negative.py`. It changes disposable copies and checks that each change fails at the expected theorem. Here are three of the eight cases.

| Change | Why it fails | What to check in the browser |
| --- | --- | --- |
| Set button height to 43 px | `controls_valid` requires at least 44 px in Folio’s manifest. | Measure the actual target in the compact toolbar. |
| Give dark mode’s `inverse` the same color as `accent` | `ratios_met` rejects 1:1 contrast for a pair that requires 4.5:1. | Switch themes and read the label. |
| Let an unavailable book become borrowed | `lending_contract` forbids this transition. | Try mouse and keyboard. Can readers tell why they have to wait? |

### Two examples to model in your own product

**Payments without overdrafts.** A €50 balance covers €50. Reject €50.01. Model amounts in cents with no fees and require every accepted debit to leave a nonnegative balance. Separately test simultaneous submissions on the server.

**Editorial approval.** An editor approves version 7. A headline change creates version 8. If approval belongs to a specific revision, only version 7 can go live. Try publishing version 8 with the earlier approval. Check that the interface explains why another review is needed.

Both examples need their own models and tests. The kit ships with [Folio’s proofs](verification/README.md).

**Try this with an AI agent**

> Make Folio’s toolbar more compact. Show why a 43 px button fails on a disposable copy. Keep the 44 px minimum and adjust surrounding space. Rerun the checks and measure the rendered button in both themes. Report anything you could not verify.

## Give this to your agent

> Read AGENTS.md in Lean Design System. Build a working design system for [product] covering [journeys] on [platforms]. Start from the supplied brief, document assumptions, implement the foundations, themes, components and screens, then adapt the Lean checks to our actual data. Show a deliberate failure and a fix. Return a runnable demo and separate proof results from browser tests and unknowns.

Use the whole folder, including [SKILL.md](SKILL.md). For an existing project ask for an inventory first. For a fresh project run this optional scaffold from here. It creates empty working directories and editable templates. The designer or agent supplies the design.

~~~sh
python3 start.py ../my-system
~~~

## Learn by building

1. **Intent** — define users, scope and release blockers.
2. **Foundations** — choose typography, color, space, layout and motion.
3. **Tokens** — map primitive values to roles and consumers in each theme.
4. **Components** — implement states, behavior and accessible controls.
5. **Composition** — connect patterns into complete user journeys.
6. **Formalization** — turn a consequential decision into a precise property.
7. **Verification** — run Lean, break a fixture and test the rendered product.

[Follow the worked method](METHOD.md) or inspect the [source manifest](folio/system.json).

## Try Folio

[Download the complete kit](https://raw.githubusercontent.com/maximebodereau/maximebodereau/main/lean-design-system.zip) · The included GitHub workflow runs when you place this folder’s contents at your repository root.

Open **folio/index.html** from the extracted folder in a browser. Borrow a book, switch themes, then return it. Try a book already on loan to another reader. The demo uses local data.

![Folio library interface](images/folio.jpg)

With Python 3.10+ and Lean 4.19.0 on PATH, run from this directory.

~~~sh
python3 verification/check.py --emit /tmp/Folio.lean
python3 verification/test_negative.py
~~~

The first command generates a Lean module from the same manifest used for CSS and lending actions. The second challenges the checks with invalid data. [Read the exact coverage and assumptions](verification/README.md). Passing proofs cannot certify the browser, usability or WCAG compliance.

## FAQ

**Do designers need Lean to begin?** No. Sketch, build and test the interaction first. Formalize a bounded rule when the team can explain what a violation looks like.

**How does this relate to Atomic Design?** [Brad Frost's Atomic Design](https://atomicdesign.bradfrost.com/) gives teams a vocabulary for composition. You can use those levels in steps 4 and 5. This method also asks which properties must survive composition and change.

**Why Lean?** [Lean 4](https://lean-lang.org/) checks proofs about explicit definitions. The name refers to the theorem prover. This is an independent project. The use of competing interpretations was inspired by [Semantica](https://x.com/richardsondx/status/2131833901609816303).

[Contribution guide](CONTRIBUTING.md) · [CC BY 4.0 for guides and MIT for code and templates](LICENSE.md)
