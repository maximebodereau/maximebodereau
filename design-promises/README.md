# Design Promises

Design Promises is an open UX design method by [Maxime Bodereau](https://github.com/maximebodereau) for designers and AI agents. It turns design system guidelines into testable rules using counterexamples, scenario tests and optional Lean 4 proofs.

![An orange thread connects three cards through a changing composition](images/thread.jpg)

**What should still be true when the interface changes?**

[Give this to an agent](AGENTS.md) · [Guide en français](FR.md) · [Workshop](METHOD.md) · [Try the examples](#run-the-examples) · [Copy a card](templates/promise.md)

> Read AGENTS.md in Design Promises. Apply the procedure to one interaction in my project. Use available evidence, show me the smallest case where two reasonable readings disagree, and return a promise card with a verification plan. Start in review mode. Do not edit my product.

A team replaces a confirmation dialog with an Undo toast. The button, toast and typography all follow the design system. A user deletes a shared album. Undo restores the photos, but everyone loses access.

**Did Undo work?** Count the photos and the answer is yes. Ask the collaborators and the answer changes.

A design promise names what a person can count on across components, screens and time. It gives a designer and an agent a shared way to decide whether two interfaces keep the same commitment.

## Five moves
 
![Five questions about promise, scope, rule, counterexample and evidence](images/method.png)

| Move | Question | Shared album |
| --- | --- | --- |
| 1. Promise | What can someone count on? | I can undo deletion without disrupting my collaborators after recovery. |
| 2. Scope | For whom, when, until when? | Owner uses Undo within the offered window, with no concurrent changes. |
| 3. Rule | What would we observe? | After recovery, photo IDs and member roles equal the original sets. |
| 4. Challenge | Which case separates plausible readings? | Same photos, one missing editor. |
| 5. Evidence | How do we know? | Compare two snapshots and have the editor reopen the album. |

The reusable unit is **one card per commitment**. A component can carry several promises. A single promise can span a flow, including a backend operation. Keep cards next to the relevant design decisions and link them from component specs.

## Pick an entry point

- **Designer** — [Run a 30-minute critique](METHOD.md) with two sketches and a counterexample. No software required.
- **Agent** — [Follow the procedure](AGENTS.md) or install [the skill](SKILL.md) with the entire folder in a skill-aware client.
- **Design system team** — [Compare three patterns](examples/README.md) and [review a migration](EVOLUTION.md).
- **Engineer** — [Inspect the Lean model](Promises.lean) and [adapt the scenario checker](CHECKS.md).

## Run the examples

With Python 3.10+ and no packages, run these from the repository root.

~~~sh
python3 check.py examples/cases.json
python3 -m unittest -v
~~~

The first command compares rival rules against **illustrative decisions**. It succeeds when the selected rules match all fixtures, including intentional violations. It does not inspect your product.

With Lean 4.19.0 installed through elan, run the following command.

~~~sh
lean Promises.lean
~~~

Lean checks implications and counterexamples for the defined models. A designer still decides which reading serves users. A product test still has to connect the model to reality.

## Origins and reuse

[Atomic Design](https://atomicdesign.bradfrost.com/) describes how interfaces are composed. Design Promises asks what those compositions preserve. The use of competing interpretations takes inspiration from [Richardson’s account of Semantica](https://x.com/richardsondx/status/2131833901609816303). See also [Lean](https://lean-lang.org/) and [specification by example](https://martinfowler.com/bliki/SpecificationByExample.html).

Independent proposal, v0.1.0. [Contribute an example](CONTRIBUTING.md) · [Licensing](LICENSE.md).
