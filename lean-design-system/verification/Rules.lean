-- No external libraries or proof placeholders. The checker appends the actual
-- product declarations to a temporary copy of this module.
namespace Design

abbrev Scale := 1000000

structure Channel where
  code : Nat
  lo : Nat

-- Check the floor of a linear-light channel with exact integer inequalities.
-- sRGB codes 0..10 use c/12.92, larger codes use ((c+.055)/1.055)^(12/5).
def Channel.valid (c : Channel) : Bool :=
  let linear := c.code ≤ 10
  let k := if linear then 1 else 5
  let num := if linear then c.code * 100 else (1000 * c.code + 55 * 255)^12
  let den := if linear then 255 * 1292 else (1055 * 255)^12
  c.code ≤ 255 && c.lo^k * den ≤ num * Scale^k &&
    num * Scale^k < (c.lo+1)^k * den

structure Paint where
  key : String
  r : Channel
  g : Channel
  b : Channel

def Paint.valid (p : Paint) : Bool := p.r.valid && p.g.valid && p.b.valid

def Paint.lower (p : Paint) := 2126 * p.r.lo + 7152 * p.g.lo + 722 * p.b.lo

-- Weights sum to 10000. Charge a full unit of error to each darker channel.
def passes (a b : Paint) (tenths : Nat) : Bool :=
  let offset := 500 * Scale
  10 * (max a.lower b.lower + offset) ≥
    tenths * (min a.lower b.lower + 10000 + offset)

abbrev Aliases := List (String × String)

def resolve (paints : List Paint) (theme : Aliases) (role : String) : Option Paint := do
  let key ← theme.lookup role
  paints.find? (fun p => p.key == key)

def complete (paints : List Paint) (roles : List String) (theme : Aliases) : Bool :=
  roles.length == theme.length && roles.all (fun r => (resolve paints theme r).isSome)

def contrast (paints : List Paint) (theme : Aliases) (pair : String × String × Nat) : Bool :=
  match resolve paints theme pair.1, resolve paints theme pair.2.1 with
  | some a, some b => pair.2.2 ≥ 30 && passes a b pair.2.2
  | _, _ => false

def control (roles : List String) (item : String × Nat × List String) : Bool :=
  item.2.1 ≥ 44 && !item.2.2.isEmpty && item.2.2.all (fun r => roles.contains r)

def ascending : List Nat → Bool
  | [] => true
  | a :: xs => a > 0 && xs.all (fun b => a < b) && ascending xs

end Design
