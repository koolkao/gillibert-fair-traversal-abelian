import FTAbelian

/-!
# Independent check: Fair Traversal for Cayley graphs of finite abelian groups

This file restates, without using any definition from `FTAbelian.lean`, what the proof establishes,
and prints the axioms of every main theorem.

**The conjecture** (Luc Gillibert and GPT 6 Astra, "The Fair Traversal Conjecture", note dated
17 November 2026, https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex):
every connected vertex-transitive graph with at least two vertices admits a nonempty finite multiset of
Hamiltonian paths in which every edge occurs equally often. Explicitly: there are positive integers `r, k`
and Hamiltonian paths `P_1, …, P_r`, not necessarily distinct, such that every edge lies on exactly `k`
of them.

**The Left to Solve statement** (`statements/gillibert-fair-traversal.lean` in
GuillaumeBAUD-coder/open-math-agents, merged in PR #339, author @Gillibert; checked against upstream
`main` at commit 294c8ce671ef8d963d5a1496d30f42998562ac55) is copied below as `IsVertexTransitive` and
`FairFamily`, character for character except that the conclusion is given a name. Its `main` is

```
theorem main :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  sorry
```

We do **not** prove that statement. We prove it for the graphs that carry an abelian labelling
(equivalently: the Cayley graphs of finite abelian groups; equivalently: the connected graphs with a
vertex-transitive abelian group of automorphisms, see NOTE.md §1).
-/

namespace FTCheck

open SimpleGraph

/-- Copied verbatim from the Left to Solve statement (#339). -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

/-- The conclusion of the Left to Solve statement (#339), verbatim, for a fixed graph `G`. -/
def FairFamily {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) : Prop :=
  ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
    ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
      (∀ i, (P i).IsHamiltonian) ∧
      ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k

/-- The extra hypothesis: the vertices can be labelled by a finite abelian group `A` so that
`u ~ v` iff the label difference lies in a fixed set `S`. -/
def HasAbelianLabelling {V : Type} (G : SimpleGraph V) : Prop :=
  ∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
    (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S

/-! ## 1. The Left to Solve statement, restricted to graphs with an abelian labelling

The hypotheses of #339 are all kept (connected, vertex-transitive, at least two vertices); the
abelian labelling is added. The conclusion is #339's, verbatim. -/

theorem main_339_with_abelian_labelling :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      HasAbelianLabelling G → FairFamily G :=
  fun G hc _ hn hlab => FTAbelian.main_abelian_cayley G hc hlab hn

/-- The vertex-transitivity hypothesis of #339 is redundant here: an abelian labelling already gives
vertex-transitivity (by translations). So the restricted class is a subclass of #339's class. -/
theorem isVertexTransitive_of_hasAbelianLabelling {V : Type} (G : SimpleGraph V)
    (h : HasAbelianLabelling G) : IsVertexTransitive G := by
  obtain ⟨A, _, _, _, e, S, hG⟩ := h
  exact FTAbelian.isVertexTransitive_of_labelling G A e S hG

/-- `FTAbelian.main_abelian_cayley` has exactly this type (checked by the elaborator). -/
example :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → HasAbelianLabelling G → 2 ≤ Fintype.card V → FairFamily G :=
  @FTAbelian.main_abelian_cayley

/-! ## 2. Theorem 1 in the paper's form: `Cay(A, S)` for a finite abelian group

`A` a finite abelian group with `|A| ≥ 2`, `S ⊆ A` with `0 ∉ S`, `S = -S` and `⟨S⟩ = A`. The Cayley
graph `Cay(A, S)` (`a ~ b` iff `b - a ∈ S`) is written out here from scratch. -/

/-- The Cayley graph `Cay(A, S)`. -/
def cay (A : Type) [AddCommGroup A] (S : Finset A) (h0 : (0 : A) ∉ S)
    (hneg : ∀ s ∈ S, -s ∈ S) : SimpleGraph A where
  Adj a b := b - a ∈ S
  symm := ⟨fun a b h => by simpa [neg_sub] using hneg _ h⟩
  loopless := ⟨fun a h => h0 (by simpa using h)⟩

theorem theorem1 (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (S : Finset A)
    (h0 : (0 : A) ∉ S) (hneg : ∀ s ∈ S, -s ∈ S)
    (hgen : AddSubgroup.closure (S : Set A) = ⊤) (hn : 2 ≤ Fintype.card A) :
    FairFamily (cay A S h0 hneg) :=
  FTAbelian.fair_traversal_cayley S (cay A S h0 hneg) (fun _ _ => Iff.rfl) hgen hn

/-! ## 3. Non-vacuity: a concrete instance

The 5-cycle `Cay(ℤ/5, {1, 4})` satisfies every hypothesis, so the theorems are not vacuous. -/

theorem cycle5_fair :
    FairFamily (cay (ZMod 5) {1, 4} (by decide) (by decide)) := by
  refine theorem1 (ZMod 5) {1, 4} (by decide) (by decide) ?_ (by simp)
  rw [eq_top_iff]
  intro x _
  have h1 : (1 : ZMod 5) ∈ AddSubgroup.closure ((({1, 4} : Finset (ZMod 5)) : Set (ZMod 5))) :=
    AddSubgroup.subset_closure (by simp)
  have := AddSubgroup.nsmul_mem _ h1 x.val
  rwa [nsmul_eq_mul, mul_one, ZMod.natCast_zmod_val] at this

end FTCheck

/-! ## Axioms -/

#print axioms FTCheck.main_339_with_abelian_labelling
#print axioms FTCheck.isVertexTransitive_of_hasAbelianLabelling
#print axioms FTCheck.theorem1
#print axioms FTCheck.cycle5_fair
#print axioms FTAbelian.main_abelian_cayley
#print axioms FTAbelian.fair_traversal_cayley
#print axioms FTAbelian.weber
