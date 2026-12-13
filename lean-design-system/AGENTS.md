# Build a design system, then verify it

Read METHOD.md and the target's instructions. Treat this folder as a reference. Use the user's language. Produce the working system in the authorized target, separate from the reference. For this toolkit's own maintenance preserve the working Folio example and run its checks.

## 0. Establish the job

- Identify build, migration or audit mode. Audit stays read-only. In build mode deliver files and working UI. If no target is specified use a new local directory. Never publish without authorization.
- Inventory supplied briefs, screenshots, code, existing components, token files and platform constraints. Cite exact sources. Record missing inputs. Ask only when a consequential choice cannot be reversed. Label defaults provisional.
- Run the scaffold command from README for a new project or reuse the target's equivalents. Fill the three templates. Define the user journeys that count as complete. Keep a trace from each requirement to evidence.

## 1–5. Make the system

1. Write a brief. Identify users, tasks, harms, locales, platforms, brand qualities, edge cases and exclusions. Translate each quality into a visible or behavioral decision. Give requirements stable IDs.
2. Design a representative screen at narrow and wide sizes. Choose typography, contrast, density, spacing, grid, radius, elevation, iconography and motion. Demonstrate hierarchy on real content. Include reduced motion, long strings and a focus treatment.
3. Build one source of truth for primitives, role aliases and component mappings. Declare units, allowed references, required themes and all used foreground/background pairs. Generate platform variables. Reject duplicate keys, missing aliases, cycles and stale outputs. Scope exemptions such as illustrations explicitly.
4. Derive a component inventory from the journeys. Implement components with real accessible semantics. For each family record anatomy, API, allowed combinations, states, keyboard, copy, tokens and misuse. Exercise failure, pending and disabled where relevant. Include a usage example and a failing example.
5. Compose reusable patterns into working screens. Connect navigation, state, cancellation and recovery. Exercise every scoped journey using keyboard and pointer. Check narrow, wide, zoom, both themes and failure cases. Record unavailable checks. Do not copy Folio's brand or lending policy into another product.

## 6–7. Challenge and prove

6. Take a critical rule. Write two plausible interpretations and a witness where they disagree. Record the decision owner. Map actual inputs and states to predicates. Adapt verification/ to the target schema and regenerate artifacts. Replace domain-specific theorems when changing domains. Keep the intended policy independent from the candidate implementation. Never weaken a bound to obtain a pass.
7. Run Lean, reject unfinished proofs, then mutate a disposable fixture to violate each important class of rule. Record the failing command and reason. Compare the rendered product to the model. Retest after each fix. If tooling is missing, deliver the source and mark the check unrun.

## Handoff

Return a runnable entry point, file map, decisions, coverage table, commands with results, screenshots or reproducible interactions, remaining risks and owner. Distinguish model proof, automated test, human observation and unknown. Report any gaps against the original brief, including platform integration. Never declare a whole interface accessible or correct from a model. On subsequent edits compare old and new accepted cases before release.
