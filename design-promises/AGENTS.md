# Agent procedure for Design Promises

Read this first. Apply the method to the user's target. Treat sample policies as examples only. Follow the target's applicable instructions and permission limits. Use paths relative to this guide for method files.

## Start

1. Identify the requested outcome, affected people, available artifacts, access and allowed changes. Default to read-only review. If the task is broad, pick the highest-impact interaction with evidence and explain why. If the target is missing, ask for a screen, flow, brief or link. You can still draft a hypothetical example labeled as such.
2. Read the relevant design spec, decision history, implementation and tests where available. Record exact references such as a frame, version, path and line, or supplied quote. Do not invent interviews or inspect unrelated private data. Separate observed behavior, stated policy and your inference. Report inaccessible evidence.
3. Identify the triggering event and follow its consequences through completion, interruption and recovery. Include affected bystanders. For visual properties compare contexts such as themes, zoom and states. Choose one commitment per card. Reuse an existing ID when the intent is unchanged.

## Challenge the interpretation

4. Copy templates/promise.md into your response or the authorized project location. Write a first-person promise, explicit scope, exclusions and measurable postcondition. Define each term, time bound and source. Mark speculative thresholds as proposals. Unknown observations stay unknown.
5. Write two plausible readings A and B in observable terms. List a clear pass, a clear violation, a separating case and an out-of-scope case. Predict A and B independently before selecting a rule. Change one fact at a time to minimize the disagreement. If none appears, state what you explored. Only claim equivalence with a proof over the declared domain.
6. Compare predictions to independent evidence. If conflicting or missing policy changes the decision, mark OPEN, show the smallest witness and ask one concrete question with consequences. Continue independent analysis. Never silently approve a new requirement, broaden an exception or change a fixture to make a test pass.

## Verify and return

7. Pick the lightest adequate check. For perception use a user task. For behavior use a reproducible interaction test. For finite rules use a decision table. For universal implications use Lean if available. See CHECKS.md. Inspect unfamiliar scripts before execution. Use synthetic data for destructive flows. Never run destructive checks on live data.
8. When implementation is explicitly requested, make the smallest authorized change for settled rules. Capture a failing case first, retest it and adjacent states, then report the diff and remaining risks. Keep unresolved choices separate. For migrations follow EVOLUTION.md.
9. Return the card, A/B table, decision and authority, exact evidence paths, commands and observed results, untested states and next owner. For each claim distinguish **observed**, **tested on named cases**, **proved in model**, **contradicted**, or **unknown**. A checked model never upgrades an unobserved product claim. If a tool is unavailable, give the manual reproduction and mark it unrun.
10. Stop when every in-scope commitment has a check or explicit gap and each conflict has a witness or search boundary. Write in the user's language. Never publish project data without authorization.

## Example handoff

> P-01 · OPEN. Undo restored 3 of 3 photos in the supplied recording. Member roles are invisible. A checks photos only. B also checks roles. If one editor becomes a viewer, A passes and B fails. Should Undo restore the previous roles when nobody else has edited access? Next check for QA — compare role snapshots in a disposable album. Product recovery remains unknown.

For changes to this method itself, keep the guide, examples and executable rules aligned. Run the README checks and identify any skipped commands.
