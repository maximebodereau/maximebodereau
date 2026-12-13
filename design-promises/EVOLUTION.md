# Review a rule change

Freeze the old and proposed cards with their scopes. Evaluate each case under both. Keep unknown and out-of-scope results separate. Compare the sets of allowed outcomes on the shared domain.

| Old accepts, new rejects | New accepts, old rejects | Reading |
| --- | --- | --- |
| no | no | equivalent on the compared domain |
| yes | no | stricter |
| no | yes | looser |
| yes | yes | changed in both directions |

On a sample, report only observed differences. To establish a missing direction over a whole domain, prove the implication or exhaust that domain.

**Example migration** — Switching recovery A to B rejects R3. Every B recovery satisfies A by the Lean theorem recovery_refines. Existing Undo implementations need a role restoration check. Switching selection A to B changes both directions, witnessed by I3 and I4. Revisit row-index bindings even if screenshots match.

**Release record** — Save old and new IDs, scope changes, witnesses, affected consumers, migration steps, decision owner and rollback condition. When rules conflict, show the smallest shared situation, keep both references and ask the owner to resolve precedence. Retain the witness as a regression case.
