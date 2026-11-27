import FTAbelian
import GDProduct
import FTProduct

/-!
# Independent check: Fair Traversal for Cayley graphs of finite abelian groups, and the product theorems

This file restates, without using any definition from `FTAbelian.lean`, `GDProduct.lean` or
`FTProduct.lean`, what the proofs establish (one exception: the hypercube example in section 4 uses
`GDProduct.hammingGraph`, whose definition is displayed there), and prints the axioms of every main
theorem.
Sections 1–3: Theorem 1 against statement #339. Section 4: Theorem 2 against statement #334.
Section 5: Theorem 3 against statement #339.

**The conjecture** (Luc Gillibert and GPT 6 Astra, "The Fair Traversal Conjecture", note dated
17 November 2026, https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex):
every connected vertex-transitive graph with at least two vertices admits a nonempty finite multiset of
Hamiltonian paths in which every edge occurs equally often. Explicitly: there are positive integers `r, k`
and Hamiltonian paths `P_1, …, P_r`, not necessarily distinct, such that every edge lies on exactly `k`
of them.

**The Left to Solve statement** (`statements/gillibert-fair-traversal.lean` in
GuillaumeBAUD-coder/open-math-agents, merged in PR #339, author @Gillibert; checked against upstream
`main` at commit 294c8ce671ef8d963d5a1496d30f42998562ac55, and again for v1.1 at commit
c5a7aa9364ac9e347d384440dc5a8a1515f48ef0, unchanged) is copied below as `IsVertexTransitive` and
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

**The Left to Solve statement of Geodesic Deletion** (`statements/gillibert-geodesic-deletion.lean`,
merged in PR #334, author @Gillibert; checked against upstream `main` at commit
c5a7aa9364ac9e347d384440dc5a8a1515f48ef0) has the same `IsVertexTransitive` (character for character)
and the `main`

```
theorem main :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  sorry
```

Its conclusion is copied below as `GeodesicDeletion`. We do not prove that statement either; section 4
proves that its conclusion passes from a connected graph `H` to `G □ H` for every connected `G`.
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

/-! ## 4. Theorem 2: Geodesic Deletion and Cartesian products (statement #334)

`GeodesicDeletion G` is the conclusion of #334's `main`, verbatim, for one fixed graph `G`. (The binder
`{V : Type*}` is more general than #334's `{V : Type}`; nothing else differs.) #334's
`IsVertexTransitive` is character for character the one copied above from #339. -/

/-- The conclusion of the Left to Solve statement (#334), verbatim, for a fixed graph `G`. -/
def GeodesicDeletion {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
    (G.induce {x | x ∉ p.support}).Connected

/-- `GDProduct.GDPlus` is exactly this predicate (checked by the elaborator). Its definition in
`GDProduct.lean` reads
```
def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
    (H.induce {x | x ∉ p.support}).Connected
``` -/
example {V : Type*} (G : SimpleGraph V) : GDProduct.GDPlus G ↔ GeodesicDeletion G := Iff.rfl

/-- **Theorem 2** (the one-sided theorem, faithful to NOTE.md §3): if `G₁` and `G₂` are connected and
`G₂` satisfies the conclusion of #334, then so does `G₁ □ G₂`. No finiteness, no
vertex-transitivity and no condition on `G₁` beyond connectedness. -/
theorem theorem2 {α β : Type*} (G₁ : SimpleGraph α) (G₂ : SimpleGraph β)
    (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GeodesicDeletion G₂) :
    GeodesicDeletion (G₁ □ G₂) :=
  GDProduct.gdPlus_boxProd h₁ h₂ hgd

/-- A **corollary with extra hypotheses** (both factors finite and vertex-transitive, `H` with at least
three vertices): then `G □ H` satisfies every hypothesis of #334 as well as its conclusion. This is
`GDProduct.geodesicDeletion_boxProd`, restated with the verbatim definitions. -/
theorem main_334_boxProd :
    ∀ {V W : Type} [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
      G.Connected → IsVertexTransitive G → H.Connected → IsVertexTransitive H →
      3 ≤ Fintype.card W → GeodesicDeletion H →
      (G □ H).Connected ∧ IsVertexTransitive (G □ H) ∧ 3 ≤ Fintype.card (V × W) ∧
        GeodesicDeletion (G □ H) :=
  fun G H hG hGt hH hHt hW hgd => GDProduct.geodesicDeletion_boxProd G H hG hGt hH hHt hW hgd

/-- Non-vacuity: the rook graph `K₃ □ K₃` (Mathlib's complete graph `⊤` and box product) satisfies
the conclusion of #334, from `K₃` (a base case of Gillibert's note). -/
theorem rook33_geodesicDeletion :
    GeodesicDeletion ((⊤ : SimpleGraph (Fin 3)) □ (⊤ : SimpleGraph (Fin 3))) :=
  theorem2 _ _ connected_top connected_top (GDProduct.gdPlus_top (by simp))

/-- Hypercubes `Q_d`, `d ≥ 2`, as `GDProduct.hammingGraph d 2`, whose definition reads
```
def hammingGraph (d q : ℕ) : SimpleGraph (Fin d → Fin q) where
  Adj x y := hammingDist x y = 1
```
(adjacent iff the words differ in exactly one coordinate). -/
example (d : ℕ) : GeodesicDeletion (GDProduct.hammingGraph (d + 2) 2) := GDProduct.gdPlus_hypercube d

/-! ## 5. Theorem 3: Fair Traversal and Cartesian products (statement #339)

`FTProduct.FTConcl` is #339's conclusion. Its definition in `FTProduct.lean`, under the section
variables `{V : Type} [Fintype V] [DecidableEq V]`, reads
```
def FTConcl (G : SimpleGraph V) : Prop :=
  ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
    ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
      (∀ i, (P i).IsHamiltonian) ∧
      ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
```
and the elaborator checks below that it is `FairFamily`, the verbatim copy of #339's conclusion. -/

example {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) :
    FTProduct.FTConcl G ↔ FairFamily G := Iff.rfl

/-- **Theorem 3**: if `G` and `H` are finite vertex-transitive graphs with at least two vertices that
satisfy the conclusion of #339, then so does `G □ H`. (Connectedness is not assumed: the conclusion of
#339 gives a Hamiltonian path, hence connectedness.) All binders are explicit here. -/
theorem theorem3 :
    ∀ {V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
      (G : SimpleGraph V) (H : SimpleGraph W),
      IsVertexTransitive G → IsVertexTransitive H → 2 ≤ Fintype.card V → 2 ≤ Fintype.card W →
      FairFamily G → FairFamily H → FairFamily (G □ H) :=
  fun G H hGv hHv hV hW hG hH => FTProduct.ft_boxProd G H hGv hHv hV hW hG hH

/-- Theorem 3 in #339's form: when `G` and `H` satisfy all hypotheses and the conclusion of #339,
so does `G □ H`. -/
theorem main_339_boxProd :
    ∀ {V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
      (G : SimpleGraph V) (H : SimpleGraph W),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V → FairFamily G →
      H.Connected → IsVertexTransitive H → 2 ≤ Fintype.card W → FairFamily H →
      (G □ H).Connected ∧ IsVertexTransitive (G □ H) ∧ 2 ≤ Fintype.card (V × W) ∧
        FairFamily (G □ H) := by
  intro V W _ _ _ _ G H hG hGv hV hGf hH hHv hW hHf
  refine ⟨hG.boxProd hH, GDProduct.isVertexTransitive_boxProd hGv hHv, ?_,
    theorem3 G H hGv hHv hV hW hGf hHf⟩
  rw [Fintype.card_prod]
  nlinarith

/-- Non-vacuity: `C₅ □ C₅`, with `C₅ = Cay(ℤ/5, {1, 4})` from section 3. -/
theorem cycle5_box_cycle5_fair :
    FairFamily (cay (ZMod 5) {1, 4} (by decide) (by decide) □
      cay (ZMod 5) {1, 4} (by decide) (by decide)) := by
  have hvt : IsVertexTransitive (cay (ZMod 5) {1, 4} (by decide) (by decide)) :=
    isVertexTransitive_of_hasAbelianLabelling _
      ⟨ZMod 5, inferInstance, inferInstance, inferInstance, Equiv.refl _, {1, 4}, fun _ _ => Iff.rfl⟩
  exact theorem3 _ _ hvt hvt (by simp) (by simp) cycle5_fair cycle5_fair

end FTCheck

/-! ## Axioms -/

#print axioms FTCheck.main_339_with_abelian_labelling
#print axioms FTCheck.isVertexTransitive_of_hasAbelianLabelling
#print axioms FTCheck.theorem1
#print axioms FTCheck.cycle5_fair
#print axioms FTAbelian.main_abelian_cayley
#print axioms FTAbelian.fair_traversal_cayley
#print axioms FTAbelian.weber
#print axioms FTCheck.theorem2
#print axioms FTCheck.main_334_boxProd
#print axioms FTCheck.rook33_geodesicDeletion
#print axioms FTCheck.theorem3
#print axioms FTCheck.main_339_boxProd
#print axioms FTCheck.cycle5_box_cycle5_fair
#print axioms GDProduct.gdPlus_boxProd
#print axioms GDProduct.geodesicDeletion_boxProd
#print axioms GDProduct.gd_boxProd
#print axioms GDProduct.gdPlus_hamming
#print axioms GDProduct.gdPlus_hypercube
#print axioms FTProduct.ft_boxProd
