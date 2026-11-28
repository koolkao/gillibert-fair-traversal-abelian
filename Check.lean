import FTAbelian
import GDProduct
import FTProduct
import GDAbelian
import FTDihedral
import FTPower
import FTGP
import FTGPNeg
import FTGP102
import FTGPCert
import FTGPFam

/-!
# Independent check: Fair Traversal and Geodesic Deletion for Cayley graphs of finite abelian groups, and the
  product theorems

This file restates, without using any definition from `FTAbelian.lean`, `GDProduct.lean`,
`FTProduct.lean`, `GDAbelian.lean`, `FTDihedral.lean`, `FTPower.lean`, `FTGP.lean`, `FTGPNeg.lean`, `FTGP102.lean`, `FTGPCert.lean` or `FTGPFam.lean`, what the proofs establish (three
exceptions: the hypercube example in section 4 uses `GDProduct.hammingGraph`, `main_339_with_dih_labelling` in
section 7 uses the group `FTDih.Dih A`, and section 8 uses the group `FTDih.Pw A k z`; these definitions are
displayed there), and prints the axioms of every main theorem.
Sections 1–3: Theorem 1 against statement #339. Section 4: Theorem 2 against statement #334.
Section 5: Theorem 3 against statement #339. Section 6 (new in v1.2): Theorems 5 and 6 against statement #334.
Section 7 (new in v1.3): Theorem 7 against statement #339. Section 8 (new in v1.3.1): Theorem 8 against
statement #339. Section 9 (new in v1.4.0; extended in v1.5.0, v1.6.0 and v1.7.0): Theorem 9 in full, against statement #339.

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
proves that its conclusion passes from a connected graph `H` to `G □ H` for every connected `G`, and
section 6 proves it for the graphs that carry an abelian labelling (rechecked for v1.2 against upstream
`main` at commit 00f030ca8b5dbed7adba2e297b38ca66c49fece4: unchanged).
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

/-! ## 6. Theorems 5 and 6: Geodesic Deletion for abelian Cayley graphs (statement #334, new in v1.2)

`GDAbelian.lean` has its own copy of #334's `IsVertexTransitive` (the same text); the elaborator
accepts the copy above in its place below because the two definitions unfold to the same term. -/

/-- **Theorem 5 in the form of #334**: #334's statement with all of its hypotheses kept (connected,
vertex-transitive, at least three vertices) and the abelian labelling added; the conclusion is #334's,
verbatim. Any degree. -/
theorem main_334_with_abelian_labelling :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      HasAbelianLabelling G → GeodesicDeletion G := by
  intro V _ G hc hvt hn hlab
  obtain ⟨A, _, _, _, e, S, hG⟩ := hlab
  exact GDAbelian.main_abelian_cayley G hc hvt hn ⟨A, inferInstance, inferInstance, e, S, hG⟩

/-- `GDAbelian.main_abelian_cayley` has exactly this type: #334's `main` (copied from the header
above) with one added antecedent, the abelian labelling (checked by the elaborator). -/
example :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected :=
  @GDAbelian.main_abelian_cayley

/-- **Theorem 5** in the paper's form: for a finite abelian group `A` with `|A| ≥ 3` and `S` with
`0 ∉ S`, `S = -S`, every connected `Cay(A, S)` (written out from scratch in section 2) satisfies the
conclusion of #334. -/
theorem theorem5 (A : Type) [AddCommGroup A] [Fintype A] [DecidableEq A] (S : Finset A)
    (h0 : (0 : A) ∉ S) (hneg : ∀ s ∈ S, -s ∈ S) (hc : (cay A S h0 hneg).Connected)
    (hn : 3 ≤ Fintype.card A) :
    GeodesicDeletion (cay A S h0 hneg) :=
  GDAbelian.gd_abelian S (cay A S h0 hneg) (fun _ _ => Iff.rfl) hc hn

/-- **Theorem 6** (degree at least 6, any abelian group, finite or not): every connected
`Cay(A, S)` with `|S| ≥ 6` satisfies the conclusion of #334. No finiteness is assumed. -/
theorem theorem6 (A : Type) [AddCommGroup A] [DecidableEq A] (S : Finset A)
    (h0 : (0 : A) ∉ S) (hneg : ∀ s ∈ S, -s ∈ S) (hc : (cay A S h0 hneg).Connected)
    (h6 : 6 ≤ S.card) :
    GeodesicDeletion (cay A S h0 hneg) :=
  GDAbelian.gd_abelian_card_ge_six S (cay A S h0 hneg) (fun _ _ => Iff.rfl) hc h6

/-- A graph with a Hamiltonian walk is connected. -/
lemma connected_of_isHamiltonian {V : Type} [DecidableEq V] {G : SimpleGraph V} {a b : V}
    (P : G.Walk a b) (hP : P.IsHamiltonian) : G.Connected := by
  have hr : ∀ x, G.Reachable a x := fun x => ⟨P.takeUntil x (hP.mem_support x)⟩
  exact (connected_iff_exists_forall_reachable G).2 ⟨a, hr⟩

/-- Non-vacuity of Theorem 5: the 5-cycle `Cay(ℤ/5, {1, 4})` (connected, as it carries the
Hamiltonian paths of `cycle5_fair`). -/
theorem cycle5_geodesicDeletion :
    GeodesicDeletion (cay (ZMod 5) {1, 4} (by decide) (by decide)) := by
  obtain ⟨r, _, hr, _, _, _, P, hP, _⟩ := cycle5_fair
  exact theorem5 (ZMod 5) {1, 4} (by decide) (by decide)
    (connected_of_isHamiltonian (P ⟨0, hr⟩) (hP ⟨0, hr⟩)) (by simp)

/-- `Cay(ℤ, S)` is connected when `1 ∈ S`. -/
lemma cay_int_connected (S : Finset ℤ) (h0 : (0 : ℤ) ∉ S) (hneg : ∀ s ∈ S, -s ∈ S)
    (h1 : (1 : ℤ) ∈ S) : (cay ℤ S h0 hneg).Connected := by
  refine (connected_iff_exists_forall_reachable _).2 ⟨0, fun n => ?_⟩
  refine Int.induction_on n (Reachable.refl _) (fun i ih => ?_) (fun i ih => ?_)
  · refine ih.trans (Adj.reachable ?_)
    show ((i : ℤ) + 1) - i ∈ S
    rw [add_sub_cancel_left]
    exact h1
  · refine ih.trans (Adj.reachable ?_)
    show (-(i : ℤ) - 1) - -(i : ℤ) ∈ S
    rw [show (-(i : ℤ) - 1) - -(i : ℤ) = -1 by ring]
    exact hneg 1 h1

/-- Non-vacuity of Theorem 6 on an infinite group: `Cay(ℤ, {±1, ±2, ±3})`. -/
theorem int123_geodesicDeletion :
    GeodesicDeletion (cay ℤ {1, 2, 3, -1, -2, -3} (by decide) (by decide)) :=
  theorem6 ℤ _ _ _ (cay_int_connected _ _ _ (by decide)) (by decide)

/-! ## 7. Theorem 7: generalized dihedral and dicyclic groups (statement #339, new in v1.3)

The dihedral and dicyclic statements use only Mathlib's `DihedralGroup n` and `QuaternionGroup n` (no
definition from `FTDihedral.lean`). `main_339_with_dih_labelling` uses `FTDih.Dih A`, the generalized dihedral
group `A ⋊ ⟨τ⟩` of `FTDihedral.lean`, whose multiplication is displayed (and checked by `rfl`) below. For cyclic `A`,
`FTDih.dihZMod n : Dih (ZMod n) ≃* DihedralGroup n` matches it with Mathlib. Not covered in Lean: the
generalized dicyclic groups `Dic(A, z)` for non-cyclic `A` (NOTE.md §7, paper only). -/

/-- **Theorem 7 for the dihedral groups (order `2n`)**, in the form of #339: all of #339's hypotheses
kept, a labelling by Mathlib's `DihedralGroup n` added (`u ~ v ↔ (e u)⁻¹ * e v ∈ S`, any `S`). -/
theorem main_339_with_dihedralGroup_labelling (n : ℕ) [NeZero n] :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      (∃ (e : V ≃ DihedralGroup n) (S : Finset (DihedralGroup n)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
  fun G hc _ hn hlab => FTDih.main_dihedralGroup_cayley n G hc hlab hn

/-- **Theorem 7 for the dicyclic groups `QuaternionGroup n` (order `4n`; the generalized quaternion
groups when `n` is a power of 2)**, in the form of #339 (Corollary 7′). -/
theorem main_339_with_quaternionGroup_labelling (n : ℕ) [NeZero n] :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      (∃ (e : V ≃ QuaternionGroup n) (S : Finset (QuaternionGroup n)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
  fun G hc _ hn hlab => FTDih.main_quaternionGroup_cayley n G hc hlab hn

/-- `FTDih.main_dihedralGroup_cayley` has exactly this type (checked by the elaborator). -/
example (n : ℕ) [NeZero n] :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (e : V ≃ DihedralGroup n) (S : Finset (DihedralGroup n)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
      2 ≤ Fintype.card V → FairFamily G :=
  @FTDih.main_dihedralGroup_cayley n _

/-- `FTDih.main_quaternionGroup_cayley` has exactly this type (checked by the elaborator). -/
example (n : ℕ) [NeZero n] :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (e : V ≃ QuaternionGroup n) (S : Finset (QuaternionGroup n)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
      2 ≤ Fintype.card V → FairFamily G :=
  @FTDih.main_quaternionGroup_cayley n _

/-- Non-vacuity: the complete graph on `DihedralGroup 3` (order 6) is `Cay(D_3, D_3 ∖ {1})`. -/
theorem dihedral3_complete_fair : FairFamily (⊤ : SimpleGraph (DihedralGroup 3)) := by
  refine FTDih.main_dihedralGroup_cayley 3 ⊤ SimpleGraph.connected_top
    ⟨Equiv.refl _, Finset.univ.erase 1, fun u v => ?_⟩ (by simp [DihedralGroup.card])
  simp [Finset.mem_erase, inv_mul_eq_one]

/-- Non-vacuity: the complete graph on `QuaternionGroup 2` (the quaternion group `Q_8`). -/
theorem quaternion8_complete_fair : FairFamily (⊤ : SimpleGraph (QuaternionGroup 2)) := by
  refine FTDih.main_quaternionGroup_cayley 2 ⊤ SimpleGraph.connected_top
    ⟨Equiv.refl _, Finset.univ.erase 1, fun u v => ?_⟩ (by simp [QuaternionGroup.card])
  simp [Finset.mem_erase, inv_mul_eq_one]

/-- The multiplication of `FTDih.Dih A`: `⟨a, i⟩ ⟨b, j⟩ = ⟨a ± b, i xor j⟩`, with `-b` iff `i`
(so `Dih A = A ⋊ ⟨τ⟩`, `τ = ⟨0, true⟩`, `τ ⟨a, false⟩ τ = ⟨-a, false⟩`). -/
example (A : Type) [AddCommGroup A] (a b : A) (i j : Bool) :
    (⟨a, i⟩ : FTDih.Dih A) * ⟨b, j⟩ = ⟨a + (if i then -b else b), xor i j⟩ := by
  cases i <;> rfl

/-- **Theorem 7 (generalized dihedral groups)** in the form of #339: all of #339's hypotheses kept, a
labelling by `Dih A` (`A` any finite abelian group) added. -/
theorem main_339_with_dih_labelling :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A)
        (e : V ≃ FTDih.Dih A) (S : Finset (FTDih.Dih A)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
  fun G hc _ hn hlab => FTDih.main_dih_cayley G hc hlab hn

/-- `FTDih.main_dih_cayley` has exactly this type (checked by the elaborator). -/
example :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A)
        (e : V ≃ FTDih.Dih A) (S : Finset (FTDih.Dih A)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
      2 ≤ Fintype.card V → FairFamily G :=
  @FTDih.main_dih_cayley

/-- A group labelling gives vertex-transitivity in #339's sense, so these classes are subclasses of
#339's class. -/
theorem isVertexTransitive_of_group_labelling {V : Type} (G : SimpleGraph V) (Γ : Type) [Group Γ]
    (e : V ≃ Γ) (S : Set Γ) (hG : ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) :
    IsVertexTransitive G :=
  FTDih.isVertexTransitive_of_group_labelling G Γ e S hG

/-! ## 8. Theorem 8: index-2 extensions by a power map (statement #339, new in v1.3.1)

`FTDih.Pw A k z` is the group `Γ(A, k, z) = A ∪ Aτ` (`τ a τ⁻¹ = k a`, `τ² = z`) of `FTPower.lean`; its
multiplication and inverse are displayed (and checked by `rfl`) below. They are defined for all `k, z`; the
group axioms hold under `k • k • a = a` and `k • z = z`, which `main_339_with_pow_labelling` assumes. With
`k = −1` it is the generalized dicyclic group Dic(A, z) (`main_339_with_dic_labelling`, Corollary 7′ for every
finite abelian `A`). Not covered in Lean: the sharper form (NOTE.md §8.7) and Corollary 8′ for abstract groups
(the identification of an abstract group with some `Pw C k z`). -/

/-- The multiplication of `FTDih.Pw A k z`: `⟨a, i⟩ ⟨b, j⟩ = ⟨a + (k^i) b + (z if i ∧ j), i xor j⟩`. -/
example (A : Type) [AddCommGroup A] (k : ℤ) (z : A) (a b : A) (i j : Bool) :
    (⟨a, i⟩ : FTDih.Pw A k z) * ⟨b, j⟩ =
      ⟨a + (if i then k • b else b) + (if i && j then z else 0), xor i j⟩ := by
  cases i <;> cases j <;> rfl

/-- The inverse of `FTDih.Pw A k z`: `⟨a, 0⟩⁻¹ = ⟨-a, 0⟩`, `⟨b, 1⟩⁻¹ = ⟨-(k b) - z, 1⟩`. -/
example (A : Type) [AddCommGroup A] (k : ℤ) (z : A) (a : A) :
    (⟨a, false⟩ : FTDih.Pw A k z)⁻¹ = ⟨-a, false⟩ ∧
      (⟨a, true⟩ : FTDih.Pw A k z)⁻¹ = ⟨-(k • a) - z, true⟩ := ⟨rfl, rfl⟩

/-- **Theorem 8** in the form of #339: all of #339's hypotheses kept, a labelling by some `Γ(A, k, z)`
satisfying `k • k • a = a`, `k • z = z` and condition (O) added. -/
theorem main_339_with_pow_labelling :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
        (∀ a : A, k • k • a = a) ∧ k • z = z ∧
        (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
        ∃ (e : V ≃ FTDih.Pw A k z) (S : Finset (FTDih.Pw A k z)),
          ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
  fun G hc _ hn hlab => FTDih.main_pow_cayley G hc hlab hn

/-- `FTDih.main_pow_cayley` has exactly this type (checked by the elaborator). -/
example :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
        (∀ a : A, k • k • a = a) ∧ k • z = z ∧
        (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
        ∃ (e : V ≃ FTDih.Pw A k z) (S : Finset (FTDih.Pw A k z)),
          ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
      2 ≤ Fintype.card V → FairFamily G :=
  @FTDih.main_pow_cayley

/-- **Theorem 8 for the semidihedral groups** `Γ(ℤ/2^(n+2), 2^(n+1) − 1, 0)` of order `2^(n+3)`, #339 form
(the semidihedral group for `n ≥ 1`, e.g. SD₁₆ for `n = 1`; `C₄ × C₂` for `n = 0`). -/
theorem main_339_with_semidihedral_labelling (n : ℕ) :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      (∃ (e : V ≃ FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) - 1) 0)
        (S : Finset (FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) - 1) 0)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
  fun G hc _ hn hlab => FTDih.main_semidihedral_cayley n G hc hlab hn

/-- **Theorem 8 for the modular groups** `Γ(ℤ/2^(n+2), 2^(n+1) + 1, 0)` of order `2^(n+3)`, #339 form
(the modular group for `n ≥ 1`, e.g. M₁₆ for `n = 1`; the dihedral group of order 8 for `n = 0`). -/
theorem main_339_with_modular_labelling (n : ℕ) :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      (∃ (e : V ≃ FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) + 1) 0)
        (S : Finset (FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) + 1) 0)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
  fun G hc _ hn hlab => FTDih.main_modular_cayley n G hc hlab hn

/-- **Corollary 7′ (generalized dicyclic groups), via Theorem 8 with k = −1**, #339 form: `Pw A (-1) z` with
`z + z = 0` is `Dic(A, z) = ⟨A, τ⟩`, `τ² = z`, `τ a τ⁻¹ = −a` (for `z = 0` the generalized dihedral group);
(O) holds with ε = −1. -/
theorem main_339_with_dic_labelling :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (z : A), z + z = 0 ∧
        ∃ (e : V ≃ FTDih.Pw A (-1) z) (S : Finset (FTDih.Pw A (-1) z)),
          ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G := by
  intro V _ _ G hc _ hn hlab
  obtain ⟨A, i1, i2, i3, z, hz, e, S, hG⟩ := hlab
  exact FTDih.main_pow_cayley G hc ⟨A, i1, i2, i3, -1, z, fun a => by simp [neg_one_zsmul],
    by rw [neg_one_zsmul]; exact neg_eq_of_add_eq_zero_left hz,
    ⟨-1, Or.inr rfl, fun _ _ => rfl⟩, e, S, hG⟩ hn

/-- Non-vacuity (end to end): the complete graph on the SD₁₆ model `Γ(ℤ/8, 3, 0)` (`n = 1`). -/
instance fact_sd16_k : Fact (∀ a : ZMod (2 ^ (1 + 2)), FTDih.kSD 1 • FTDih.kSD 1 • a = a) :=
  ⟨FTDih.kk_SD 1⟩

instance fact_sd16_z : Fact (FTDih.kSD 1 • (0 : ZMod (2 ^ (1 + 2))) = 0) := ⟨smul_zero _⟩

theorem sd16_complete_fair :
    FairFamily (⊤ : SimpleGraph (FTDih.Pw (ZMod (2 ^ (1 + 2))) (FTDih.kSD 1) 0)) := by
  refine FTDih.main_semidihedral_cayley 1 ⊤ SimpleGraph.connected_top
    ⟨Equiv.refl _, Finset.univ.erase 1, fun u v => ?_⟩ ?_
  · simp only [Finset.mem_erase, Finset.mem_univ, and_true, SimpleGraph.top_adj, ne_eq]
    exact not_congr inv_mul_eq_one.symm
  · rw [FTDih.card_pw, FTDih.card_dih, ZMod.card]; norm_num

/-- Group axioms for the SD₃₂ model below (`7 · 7 = 49 ≡ 1 mod 16`). -/
instance fact_sd32_k : Fact (∀ a : ZMod 16, (7 : ℤ) • (7 : ℤ) • a = a) :=
  ⟨fun a => by
    rw [smul_smul, zsmul_eq_mul]
    have h : (((7 : ℤ) * 7 : ℤ) : ZMod 16) = 1 := by decide
    rw [h, one_mul]⟩

instance fact_sd32_z : Fact ((7 : ℤ) • (0 : ZMod 16) = 0) := ⟨smul_zero _⟩

/-- The models satisfy the defining relations: in `Γ(ℤ/16, 7, 0)` (SD₃₂), `ρ = ⟨1, 0⟩` has `ρ^16 = 1` and
`ρ^8 ≠ 1` (order 16), `τ = ⟨0, 1⟩` has `τ² = 1`, and `τ ρ τ⁻¹ = ρ^7`. -/
example : (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) ^ 16 = 1 ∧
    (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) ^ 8 ≠ 1 ∧
    (⟨0, true⟩ : FTDih.Pw (ZMod 16) 7 0) * ⟨0, true⟩ = 1 ∧
    (⟨0, true⟩ : FTDih.Pw (ZMod 16) 7 0) * ⟨1, false⟩ * (⟨0, true⟩ : FTDih.Pw (ZMod 16) 7 0)⁻¹ =
      (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) ^ 7 := by
  have hp := FTDih.prot_pow (A := ZMod 16) (k := 7) (z := 0) 1
  refine ⟨?_, ?_, rfl, ?_⟩
  · exact (hp 16).trans (by decide)
  · rw [show (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) = FTDih.prot 1 from rfl, hp 8]; decide
  · rw [show (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) = FTDih.prot 1 from rfl, hp 7]; decide

/-! ## 9. Theorem 9 in full, and certificates in the open case: generalized Petersen graphs (statement #339; v1.4.0–v1.8.0)

`gpGraph m k` is the generalized Petersen graph GP(m, k), written out here from scratch on `ZMod m × Bool`
(`(x, false)` = outer vertex O_x, `(x, true)` = inner vertex I_x): outer rim O_x O_{x+1}, inner rim I_x I_{x+k},
spokes O_x I_x. `gpGraph_eq` identifies it with `FTGP.gp` (FTGP.lean). Lean-checked: every m ≥ 3 with
m ∣ k² − 1 (`theorem9_even`, `theorem9_odd`, `theorem9_cayley`), i.e. every Cayley generalized Petersen graph.
k² ≡ −1 with m even (m ≡ 2 mod 4) is Lean-checked since v1.6.0 (`theorem9_neg_even`; not a Cayley graph).
GP(10, 2) is Lean-checked since v1.7.0 (`theorem9_gp_10_2`), so Theorem 9 is Lean-checked in full.
NOT Lean-checked (paper only, NOTE.md §9): Propositions 9.4 and 9.5 as families; their instances and all other graphs
with k² ≡ −1, m odd and m < 150 are Lean-checked by explicit certificates (`FTGPCert.lean`, v1.8.0). The case
k² ≡ −1 with m odd is open in general. -/

/-- GP(m, k) from scratch. -/
def gpGraph (m : ℕ) (k : ℤ) : SimpleGraph (ZMod m × Bool) where
  Adj u v := u ≠ v ∧
    ((u.2 = false ∧ v.2 = false ∧ (v.1 = u.1 + 1 ∨ u.1 = v.1 + 1)) ∨
      (u.2 = true ∧ v.2 = true ∧ (v.1 = u.1 + k ∨ u.1 = v.1 + k)) ∨
      (u.1 = v.1 ∧ u.2 ≠ v.2))
  symm := ⟨fun u v ⟨h, h'⟩ => ⟨h.symm, by
    rcases h' with ⟨a, b, c | c⟩ | ⟨a, b, c | c⟩ | ⟨a, b⟩
    · exact Or.inl ⟨b, a, Or.inr c⟩
    · exact Or.inl ⟨b, a, Or.inl c⟩
    · exact Or.inr (Or.inl ⟨b, a, Or.inr c⟩)
    · exact Or.inr (Or.inl ⟨b, a, Or.inl c⟩)
    · exact Or.inr (Or.inr ⟨a.symm, Ne.symm b⟩)⟩⟩
  loopless := ⟨fun u h => h.1 rfl⟩

/-- The from-scratch graph is `FTGP.gp`. -/
theorem gpGraph_eq (m : ℕ) (k : ℤ) : gpGraph m k = FTGP.gp m k := by
  ext ⟨x, i⟩ ⟨y, j⟩
  simp only [gpGraph, FTGP.gp, SimpleGraph.fromRel_adj, FTGP.gpRel]
  cases i <;> cases j <;> simp [eq_comm]

/-- **Theorem 9, case m even, k² ≡ 1 (mod m)**, in the form of #339's conclusion. -/
theorem theorem9_even (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (he : Even m) (hk : (m : ℤ) ∣ k * k - 1) :
    FairFamily (gpGraph m k) := by
  rw [gpGraph_eq]; exact FTGP.ft_gp_even m k hm he hk

/-- **Theorem 9, case m odd, k² ≡ 1 (mod m)** (new in v1.5.0), in the form of #339's conclusion. -/
theorem theorem9_odd (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (ho : Odd m) (hk : (m : ℤ) ∣ k * k - 1) :
    FairFamily (gpGraph m k) := by
  rw [gpGraph_eq]; exact FTGP.ft_gp_odd m k hm ho hk

/-- **Theorem 9 for every Cayley generalized Petersen graph** (k² ≡ 1 (mod m), m ≥ 3; new in v1.5.0). -/
theorem theorem9_cayley (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (hk : (m : ℤ) ∣ k * k - 1) :
    FairFamily (gpGraph m k) := by
  rw [gpGraph_eq]; exact FTGP.ft_gp_cayley m k hm hk

/-- `FTGP.ft_gp_cayley` has exactly this type (checked by the elaborator). -/
example : ∀ (m : ℕ) [NeZero m] (k : ℤ), 3 ≤ m → (m : ℤ) ∣ k * k - 1 →
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (FTGP.gp m k).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (FTGP.gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' :=
  @FTGP.ft_gp_cayley

/-- `FTGP.ft_gp_even` has exactly this type (checked by the elaborator). -/
example : ∀ (m : ℕ) [NeZero m] (k : ℤ), 3 ≤ m → Even m → (m : ℤ) ∣ k * k - 1 →
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (FTGP.gp m k).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (FTGP.gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' :=
  @FTGP.ft_gp_even

/-- These graphs are in #339's class: GP(m, k) with k² ≡ 1 is a Cayley graph of `Γ(ℤ_m, k, 0)`
(`FTGP.adj_iff`), hence vertex-transitive. -/
theorem gpGraph_isVertexTransitive (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (hk : (m : ℤ) ∣ k * k - 1) :
    IsVertexTransitive (gpGraph m k) := by
  haveI : Fact (∀ a : ZMod m, k • k • a = a) := ⟨fun a => by
    rw [smul_smul, zsmul_eq_mul]
    have : ((k * k : ℤ) : ZMod m) = 1 := by
      have h := (ZMod.intCast_zmod_eq_zero_iff_dvd (k * k - 1) m).2 hk
      push_cast at h ⊢; linear_combination h
    rw [this, one_mul]⟩
  rw [gpGraph_eq]
  exact FTDih.isVertexTransitive_of_group_labelling (FTGP.gp m k) _ (FTGP.lab m k)
    (FTGP.Sg m k : Set (FTGP.Γ m k)) (fun u v => by rw [FTGP.adj_iff m k hm]; rfl)

/-- Non-vacuity: the cube GP(4, 1) and the Möbius–Kantor graph GP(8, 3). -/
theorem gp_4_1_fair : FairFamily (gpGraph 4 1) := theorem9_even 4 1 (by norm_num) (by decide) (by norm_num)

theorem gp_8_3_fair : FairFamily (gpGraph 8 3) := theorem9_even 8 3 (by norm_num) (by decide) (by norm_num)

theorem gp_8_3_isVertexTransitive : IsVertexTransitive (gpGraph 8 3) :=
  gpGraph_isVertexTransitive 8 3 (by norm_num) (by norm_num)

/-- Non-vacuity of the odd case (new in v1.5.0): the pentagonal prism GP(5, 1) (k ≡ 1, Lemma 8.A (a)) and
GP(15, 4) (k ≢ ±1: d = gcd(5, 15) = 5, one square band and one hexagon band; Γ ≅ ℤ_3 × Dih(ℤ_5), outside Theorem 8). -/
theorem gp_5_1_fair : FairFamily (gpGraph 5 1) := theorem9_odd 5 1 (by norm_num) (by decide) (by norm_num)

theorem gp_15_4_fair : FairFamily (gpGraph 15 4) :=
  theorem9_odd 15 4 (by norm_num) (by decide) (by norm_num)

theorem gp_15_4_isVertexTransitive : IsVertexTransitive (gpGraph 15 4) :=
  gpGraph_isVertexTransitive 15 4 (by norm_num) (by norm_num)

/-- **Theorem 9, case k² ≡ −1 (mod m), m even** (new in v1.6.0; not a Cayley graph), in the form of #339's
conclusion. -/
theorem theorem9_neg_even (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (he : Even m) (hk : (m : ℤ) ∣ k * k + 1) :
    FairFamily (gpGraph m k) := by
  rw [gpGraph_eq]; exact FTGPN.ft_gp_neg_even m k hm he hk

/-- `FTGPN.ft_gp_neg_even` has exactly this type (checked by the elaborator). -/
example : ∀ (m : ℕ) [NeZero m] (k : ℤ), 3 ≤ m → Even m → (m : ℤ) ∣ k * k + 1 →
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (FTGP.gp m k).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (FTGP.gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' :=
  @FTGPN.ft_gp_neg_even

/-- These graphs are in #339's class: for k² ≡ −1, the maps `(x, s) ↦ (c x + t, s xor p)` are automorphisms
(`FTGPN.aut`) acting transitively. -/
theorem gpGraph_isVertexTransitive_neg (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (hk : (m : ℤ) ∣ k * k + 1) :
    IsVertexTransitive (gpGraph m k) := by
  have hkk : (k : ZMod m) * k = -1 := by
    have h := (ZMod.intCast_zmod_eq_zero_iff_dvd (k * k + 1) m).2 hk
    push_cast at h; linear_combination h
  rw [gpGraph_eq]
  intro u v
  refine ⟨FTGPN.aut hkk hm (v.1 - FTGPN.cf m k (xor u.2 v.2) false * u.1, xor u.2 v.2, false), ?_⟩
  rw [FTGPN.aut_apply]
  obtain ⟨x, s⟩ := u
  obtain ⟨y, s'⟩ := v
  simp only [FTGPN.act, Prod.mk.injEq]
  constructor
  · ring
  · cases s <;> cases s' <;> rfl

/-- Non-vacuity of the case k² ≡ −1, m even (new in v1.6.0): GP(10, 3) and GP(26, 5). -/
theorem gp_10_3_fair : FairFamily (gpGraph 10 3) :=
  theorem9_neg_even 10 3 (by norm_num) (by decide) (by norm_num)

theorem gp_26_5_fair : FairFamily (gpGraph 26 5) :=
  theorem9_neg_even 26 5 (by norm_num) (by decide) (by norm_num)

theorem gp_10_3_isVertexTransitive : IsVertexTransitive (gpGraph 10 3) :=
  gpGraph_isVertexTransitive_neg 10 3 (by norm_num) (by norm_num)

/-- **Theorem 9, case GP(10, 2)** (the dodecahedron; new in v1.7.0), in the form of #339's conclusion: an explicit
family of 60 Hamiltonian paths (a perfect 1-factorization, `FTGP102`), each edge on exactly 38 of them. -/
theorem theorem9_gp_10_2 : FairFamily (gpGraph 10 2) := by
  rw [gpGraph_eq]; exact FTGP102.ft_gp_10_2

/-- **Theorem 9 in full** (new in v1.7.0): GP(m, k) with m ≥ 3 satisfies #339's conclusion whenever k² ≡ 1 (mod m), or
k² ≡ −1 (mod m) with m even, or m = 10 and k ≡ ±2 (mod 10). -/
theorem theorem9 (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m)
    (H : (m : ℤ) ∣ k * k - 1 ∨ (Even m ∧ (m : ℤ) ∣ k * k + 1) ∨
      (m = 10 ∧ (((k : ℤ) : ZMod m) = 2 ∨ ((k : ℤ) : ZMod m) = -2))) :
    FairFamily (gpGraph m k) := by
  rw [gpGraph_eq]; exact FTGP102.ft_gp_all m k hm H

/-- `FTGP102.ft_gp_all` has exactly this type (checked by the elaborator). -/
example : ∀ (m : ℕ) [NeZero m] (k : ℤ), 3 ≤ m →
    ((m : ℤ) ∣ k * k - 1 ∨ (Even m ∧ (m : ℤ) ∣ k * k + 1) ∨
      (m = 10 ∧ (((k : ℤ) : ZMod m) = 2 ∨ ((k : ℤ) : ZMod m) = -2))) →
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (FTGP.gp m k).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (FTGP.gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' :=
  @FTGP102.ft_gp_all

/-- **Open case k² ≡ −1, m odd: Lean-checked certificates** (new in v1.8.0). Example: GP(17, 4), which has no
all-spoke Hamiltonian path; `FTGPC.ft_of_path` and 24 certificates `FTGPC.ft_gp_m_k` (all such graphs with m < 150)
are in `FTGPCert.lean`. -/
theorem gp_17_4_fair : FairFamily (gpGraph 17 4) := by
  rw [gpGraph_eq]; exact FTGPC.ft_gp_17_4

theorem gp_5_2_fair : FairFamily (gpGraph 5 2) := by
  rw [gpGraph_eq, FTGP102.gp_neg 5 3 2 (by decide)]; exact FTGPC.ft_gp_5_3


/-- **Proposition 9.4, Lean-checked for every k** (new in v1.10.0): GP(k² + 1, k), k even ≥ 4 (open case k² ≡ −1,
m odd; `FTGPF.ft_b1`). -/
theorem prop9_4 (m : ℕ) [NeZero m] (k : ℕ) (hk : 4 ≤ k) (he : Even k) (hm : m = k ^ 2 + 1) :
    FairFamily (gpGraph m k) := by
  obtain ⟨r, hr⟩ := he
  obtain ⟨n, rfl⟩ : ∃ n, k = 2 * n + 4 := ⟨r - 2, by omega⟩
  rw [gpGraph_eq, show (((2 * n + 4 : ℕ)) : ℤ) = 2 * (n : ℤ) + 4 by push_cast; ring]
  exact FTGPF.ft_b1 n (by rw [hm]; ring)

/-- **Proposition 9.6, Lean-checked for every a** (new in v1.10.0): GP(a² + 4, a·((a − 1)/2) + 2), a odd ≥ 5; here
k = a(a − 1)/2 + 2 ≡ −a/2 (mod m) (`FTGPF.ft_b2_A`, `FTGPF.ft_b2_B`). -/
theorem prop9_6 (m : ℕ) [NeZero m] (a : ℕ) (ha : 5 ≤ a) (hodd : Odd a) (hm : m = a ^ 2 + 4) :
    FairFamily (gpGraph m ((a * ((a - 1) / 2) + 2 : ℕ) : ℤ)) := by
  obtain ⟨r, hr⟩ := hodd
  rw [gpGraph_eq]
  rcases Nat.even_or_odd r with ⟨u, hu⟩ | ⟨u, hu⟩
  · -- a = 4u + 1, u ≥ 1: a = 4s + 5
    obtain ⟨s, rfl⟩ : ∃ s, a = 4 * s + 5 := ⟨u - 1, by omega⟩
    rw [show ((((4 * s + 5) * ((4 * s + 5 - 1) / 2) + 2 : ℕ)) : ℤ) = (4 * (s : ℤ) + 5) * (2 * (s : ℤ) + 2) + 2 by
      rw [show (4 * s + 5 - 1) / 2 = 2 * s + 2 by omega]; push_cast; ring]
    exact FTGPF.ft_b2_B s hm
  · -- a = 4u + 3, u ≥ 1: a = 4s + 7
    obtain ⟨s, rfl⟩ : ∃ s, a = 4 * s + 7 := ⟨u - 1, by omega⟩
    rw [show ((((4 * s + 7) * ((4 * s + 7 - 1) / 2) + 2 : ℕ)) : ℤ) = (4 * (s : ℤ) + 7) * (2 * (s : ℤ) + 3) + 2 by
      rw [show (4 * s + 7 - 1) / 2 = 2 * s + 3 by omega]; push_cast; ring]
    exact FTGPF.ft_b2_A s hm

/-- k = a(a − 1)/2 + 2 is −a/2 modulo m = a² + 4 (a odd): 2k + a = m. -/
example (a : ℕ) (hodd : Odd a) : 2 * (a * ((a - 1) / 2) + 2) + a = a ^ 2 + 4 := by
  obtain ⟨r, rfl⟩ := hodd
  rw [show (2 * r + 1 - 1) / 2 = r by omega]; ring

/-- non-vacuity: the smallest members, GP(17, 4) (Prop. 9.4) and GP(29, 12) (Prop. 9.6, a = 5). -/
example : FairFamily (gpGraph 17 4) := by simpa using prop9_4 17 4 le_rfl ⟨2, rfl⟩ rfl
example : FairFamily (gpGraph 29 12) := by simpa using prop9_6 29 5 le_rfl ⟨2, rfl⟩ rfl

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
#print axioms FTCheck.main_334_with_abelian_labelling
#print axioms FTCheck.theorem5
#print axioms FTCheck.theorem6
#print axioms FTCheck.cycle5_geodesicDeletion
#print axioms FTCheck.int123_geodesicDeletion
#print axioms GDAbelian.main_abelian_cayley
#print axioms GDAbelian.gd_abelian
#print axioms GDAbelian.gd_abelian_card_ge_six
#print axioms GDAbelian.gd_abelian_card_four
#print axioms FTCheck.main_339_with_dihedralGroup_labelling
#print axioms FTCheck.main_339_with_quaternionGroup_labelling
#print axioms FTCheck.dihedral3_complete_fair
#print axioms FTCheck.quaternion8_complete_fair
#print axioms FTCheck.main_339_with_dih_labelling
#print axioms FTCheck.isVertexTransitive_of_group_labelling
#print axioms FTDih.main_dih_cayley
#print axioms FTDih.main_dihedralGroup_cayley
#print axioms FTDih.main_quaternionGroup_cayley
#print axioms FTDih.ft_dih
#print axioms FTCheck.main_339_with_pow_labelling
#print axioms FTCheck.main_339_with_semidihedral_labelling
#print axioms FTCheck.main_339_with_modular_labelling
#print axioms FTCheck.main_339_with_dic_labelling
#print axioms FTCheck.sd16_complete_fair
#print axioms FTDih.main_pow_cayley
#print axioms FTDih.ft_pow
#print axioms FTDih.main_semidihedral_cayley
#print axioms FTDih.main_modular_cayley
#print axioms FTDih.pw_relations
#print axioms FTDih.isVertexTransitive_of_pow_labelling
#print axioms FTCheck.gpGraph_eq
#print axioms FTCheck.theorem9_even
#print axioms FTCheck.gpGraph_isVertexTransitive
#print axioms FTCheck.gp_4_1_fair
#print axioms FTCheck.gp_8_3_fair
#print axioms FTCheck.gp_8_3_isVertexTransitive
#print axioms FTGP.ft_gp_even
#print axioms FTCheck.theorem9_odd
#print axioms FTCheck.theorem9_cayley
#print axioms FTCheck.gp_5_1_fair
#print axioms FTCheck.gp_15_4_fair
#print axioms FTCheck.gp_15_4_isVertexTransitive
#print axioms FTGP.ft_gp_odd
#print axioms FTGP.ft_gp_cayley
#print axioms FTCheck.theorem9_neg_even
#print axioms FTCheck.gpGraph_isVertexTransitive_neg
#print axioms FTCheck.gp_10_3_fair
#print axioms FTCheck.gp_26_5_fair
#print axioms FTCheck.gp_10_3_isVertexTransitive
#print axioms FTGPN.ft_gp_neg_even
#print axioms FTCheck.theorem9_gp_10_2
#print axioms FTCheck.theorem9
#print axioms FTGP102.ft_gp_10_2
#print axioms FTGP102.ft_gp_all
#print axioms FTCheck.gp_17_4_fair
#print axioms FTCheck.gp_5_2_fair
#print axioms FTGPC.ft_of_path
#print axioms FTCheck.prop9_4
#print axioms FTCheck.prop9_6
#print axioms FTGPF.ft_b1
#print axioms FTGPF.ft_b2_A
#print axioms FTGPF.ft_b2_B
