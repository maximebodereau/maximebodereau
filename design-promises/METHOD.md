# A critique in 30 minutes

Bring a screen, a second state and someone who can decide what the product owes its users. A paper sketch works. Give one participant the role of finding a counterexample. An agent can play this role.

## 0–5 min · Promise

Cover the interface. Ask each participant to finish “Even if the interface changes, I can still …”. Read the answers aloud. If two people name different outcomes, keep two cards. “Show a blue checkmark” describes a solution. “I can tell which files will be sent” describes something to protect.

## 5–10 min · Scope

Draw a line from trigger to outcome. Mark who acts and who else is affected. Name the states where the commitment applies. For a file picker, decide whether it spans filtering, pagination and reopening. Put unresolved states in a margin marked unknown. An exception needs a reason and a reviewer.

## 10–15 min · Rule

Specify what a second observer would compare. For a selection, compare sets of file IDs before and after a sort. For a perceptual goal, attach a task such as “point to every file that will be sent”. Keep those checks separate. Correct IDs cannot establish that the person understood the selection.

## 15–22 min · Challenge

Draw two files, Ada and Ben. Select Ada. Reverse the order. Have each participant independently circle the row that should stay selected.

| Before | Keep the position | Keep the file |
| --- | --- | --- |
| ☑ Ada | ☑ Ben | ☐ Ben |
| ☐ Ben | ☐ Ada | ☑ Ada |

![Sorting puts Ben first. Preserving identity keeps Ada selected in second place.](images/selection.png)

One swap reveals the difference. Ask who would receive the wrong file if the current choice shipped. Try removing a condition from the example. If the disagreement remains, keep the smaller example.

## 22–30 min · Evidence

Ask the decision owner to choose a reading, provide a source or leave it open. Record the rejected reading and the separating example. Assign a check, an owner and a revisit trigger. Save the [card](templates/promise.md) with the design. Reuse it when changing platforms or replacing a component.

## Composing promises

A picker keeps selected IDs during filtering. A toolbar says “Send all selected”. A hidden selection can satisfy both specifications while surprising someone who sees one visible file. Add a flow-level promise that the confirmation identifies all recipients and files, including hidden ones. Check the combined flow with a hidden selection. A local pass alone says nothing about that boundary.
