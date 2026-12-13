-- Each Boolean stands for an observation that must be established separately.
-- Only in-scope cases with complete evidence enter this model.
structure Recovery where
  photos : Bool
  roles : Bool

def recoveryA (r : Recovery) : Prop := r.photos = true
def recoveryB (r : Recovery) : Prop := recoveryA r ∧ r.roles = true

theorem recovery_refines (r : Recovery) : recoveryB r → recoveryA r :=
  fun h => h.1

theorem lost_editor : recoveryA ⟨true, false⟩ ∧ ¬ recoveryB ⟨true, false⟩ := by
  simp [recoveryA, recoveryB]

-- An indicator can differ in hue, have a non-color cue, or both.
structure Status where
  color : Bool
  cue : Bool

def statusA (s : Status) : Prop := s.color = true ∨ s.cue = true
def statusB (s : Status) : Prop := s.cue = true

theorem status_refines (s : Status) : statusB s → statusA s :=
  fun h => Or.inr h

theorem hue_only : statusA ⟨true, false⟩ ∧ ¬ statusB ⟨true, false⟩ := by
  simp [statusA, statusB]

-- Index of the selected result before and after a sort, plus identity.
structure Selection where
  before : Nat
  after : Nat
  sameId : Bool

def selectionA (s : Selection) : Prop := s.before = s.after
def selectionB (s : Selection) : Prop := s.sameId = true

theorem swapped : selectionA ⟨0, 0, false⟩ ∧ ¬ selectionB ⟨0, 0, false⟩ := by
  simp [selectionA, selectionB]

theorem moved : selectionB ⟨0, 1, true⟩ ∧ ¬ selectionA ⟨0, 1, true⟩ := by
  simp [selectionA, selectionB]
