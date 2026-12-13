
theorem labels_match :
    label available = "Borrow" ∧ label borrowed = "Return" ∧
    label unavailable = "Unavailable" := by decide

theorem lending_contract :
    step available = some borrowed ∧ step borrowed = some available ∧
    step unavailable = none := by decide

theorem action_reversible (source target : Book) (h : step source = some target) :
    step target = some source := by
  cases source <;> cases target <;> revert h <;> decide

def click (b : Book) := (step b).getD b

theorem no_clicks_can_unlock (count : Nat) :
    Nat.repeat click count unavailable = unavailable := by
  induction count with
  | zero => rfl
  | succ n ih => simp [Nat.repeat, ih, click, step]
