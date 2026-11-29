import Std

/-! The row-history certificate for mex sequences. A predicate represents a
set of forbidden values. `Aligned p s t` describes the full set equality
used to start the infinite induction. -/

namespace PassMex

abbrev Values := Nat → Prop

def IsMex (s : Values) (x : Nat) : Prop :=
  (¬ s x) ∧ ∀ y, y < x → s y

structure Aligned (p : Nat) (earlier later : Values) : Prop where
  below : ∀ z, z < p → later z
  above : ∀ z, later (z + p) ↔ earlier z

def insert (s : Values) (x : Nat) : Values := fun z => s z ∨ z = x

theorem mex_unique {s : Values} {x y : Nat} (hx : IsMex s x) (hy : IsMex s y) :
    x = y := by
  by_cases h : x < y
  · exact False.elim (hx.1 (hy.2 x h))
  · by_cases h' : y < x
    · exact False.elim (hy.1 (hx.2 y h'))
    · omega

theorem mex_shift {p x : Nat} {s t : Values} (h : Aligned p s t)
    (hx : IsMex s x) : IsMex t (x + p) := by
  constructor
  · intro ht
    exact hx.1 ((h.above x).mp ht)
  · intro y hy
    by_cases small : y < p
    · exact h.below y small
    · have lt : y - p < x := by omega
      have eq : y - p + p = y := by omega
      have ht := (h.above (y-p)).mpr (hx.2 (y-p) lt)
      rw [eq] at ht
      exact ht

theorem aligned_insert {p : Nat} {s t : Values} (h : Aligned p s t) (x : Nat) :
    Aligned p (insert s x) (insert t (x+p)) := by
  constructor
  · intro y hy
    exact Or.inl (h.below y hy)
  · intro y
    change (t (y+p) ∨ y+p = x+p) ↔ (s y ∨ y = x)
    constructor
    · rintro (ht | he)
      · exact Or.inl ((h.above y).mp ht)
      · exact Or.inr (by omega)
    · rintro (hs | he)
      · exact Or.inl ((h.above y).mpr hs)
      · exact Or.inr (by omega)

theorem aligned_union {p : Nat} {s t e f : Values} (h : Aligned p s t)
    (externalTail : ∀ z, f (z+p) ↔ e z) :
    Aligned p (fun z => s z ∨ e z) (fun z => t z ∨ f z) := by
  constructor
  · intro y hy
    exact Or.inl (h.below y hy)
  · intro y
    change (t (y+p) ∨ f (y+p)) ↔ (s y ∨ e y)
    rw [h.above y, externalTail y]

/-- Index 0 represents the chosen positive boundary B. The row history at
this index already contains the values from the physical columns before B.
The external exclusions are the lower rows and the ordinary Nim partner. -/
theorem certified_period
    (p : Nat) (value : Nat → Nat) (history external : Nat → Values)
    (rowMex : ∀ n, IsMex (fun z => history n z ∨ external n z) (value n))
    (addValue : ∀ n, history (n+1) = insert (history n) (value n))
    (externalTail : ∀ n z, external (n+p) (z+p) ↔ external n z)
    (seed : Aligned p (history 0) (history p)) :
    ∀ n, value (n+p) = value n + p := by
  have current : ∀ n, Aligned p (history n) (history (n+p)) →
      value (n+p) = value n + p := by
    intro n h
    exact mex_unique (rowMex (n+p)) (mex_shift (aligned_union h (externalTail n)) (rowMex n))
  have histories : ∀ n, Aligned p (history n) (history (n+p)) := by
    intro n
    induction n with
    | zero => simpa using seed
    | succ n ih =>
      change Aligned p (history (n+1)) (history ((n+1)+p))
      have reposition : (n+1)+p = (n+p)+1 := by omega
      rw [reposition, addValue n, addValue (n+p), current n ih]
      exact aligned_insert ih (value n)
  intro n
  exact current n (histories n)

end PassMex
