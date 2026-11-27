Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

You are a skeptical independent referee. (A) GD-DEG4.md claims Gillibert's Geodesic Deletion conjecture (statement: stmt-334.lean) holds for every connected Cayley graph of a finite abelian group of degree 4 (generating set {±a, ±b}). Check every step of the proof (case analysis, any use of the lattice/torus structure, degenerate cases such as a = ±b, 2a = 0, small orders), and say whether the computer checks described suffice for the finite steps. (B) GDProduct-statements.lean and FTProduct-statements.lean contain Lean theorem statements (proofs omitted): check that geodesicDeletion_boxProd / gd_boxProd faithfully state 'if G1 is connected and G2 is connected and satisfies Geodesic Deletion (as in stmt-334.lean) then the box product does', and that ft_boxProd faithfully states 'Fair Traversal (as in stmt-339.lean) for finite vertex-transitive G and H with >= 2 vertices implies it for G box H'. Flag any weakening (extra hypotheses, changed definitions). Verdict per item: CORRECT / FIXABLE GAP / WRONG. Is the degree-4 result known? References only if sure.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE work/reviews/gd4/GD-DEG4.md =====
# Geodesic Deletion for 4-regular Cayley graphs of finite abelian groups (Lane D, 27 Nov 2026, draft)

Separate from `FT-ABELIAN.md` (under independent review; not edited). Uses Theorem 2 of that note
(GD is closed under Cartesian products), which is now proved in Lean (`lean/GDProduct.lean`).

**Theorem 4.** Let G = Cay(A, S) be a connected 4-regular Cayley graph of a finite abelian group A. Then for every
geodesic P of G (one-vertex geodesics included), G − V(P) is connected and nonempty.

Credit: the contact/collar proof of type (i) and the type (ii) reduction were proposed by Fable (claude-fable-5-2) in the
Lane D brainstorm (rule 8); Gemini 4 Neon independently proposed a different proof (halo + ray argument, own proof of
4-connectivity). Every step below was re-derived and checked by Lane D, and the finite lemmas were checked by computer
(see "Checks").

## Types

S = −S, 0 ∉ S, |S| = 4, so the number of involutions in S is 0, 2 or 4:
(i) S = {±a, ±b} with a, b, 2a, 2b, a ± b ≠ 0; (ii) S = {±a, b, c}, 2a ≠ 0, b ≠ c involutions; (iii) four involutions.

## Type (i)

Let Λ = ker(Z² → A, (x, y) ↦ xa + yb). Then G ≅ Z²/Λ with the grid adjacency, and the hypotheses say exactly that
Λ has no nonzero vector of ℓ¹-norm ≤ 2. Also d_G(πx, πy) = min_{λ∈Λ} ‖x − y + λ‖₁.

Let P = (π s_0, …, π s_L) be a geodesic, lifted step by step to s_0, …, s_L ∈ Z². Then ‖s_L − s_0‖₁ ≥ d_G = L, so the lift is
monotone; reflecting coordinates (which maps Λ to another lattice with the same property and gives an isomorphic graph)
we may assume a north-east staircase (steps H = e₁, V = e₂). Geodesicity of every sub-path gives

(★) ‖(s_j − s_i) − λ‖₁ ≥ j − i for all i < j and all λ ∈ Λ.

**Contacts.** λ ∈ Λ \ {0} is a contact if s_i + δ = s_j + λ for some i, j and ‖δ‖_∞ = 1. Then d_G(πs_i, πs_j) ≤ ‖δ‖₁ ≤ 2,
so |i − j| ≤ 2. (i, j, δ, λ) is a contact iff (j, i, −δ, −λ) is.
- Axis δ: |i − j| ≤ 1 and ‖λ‖₁ = ‖s_i − s_j + δ‖₁ ≤ 2, impossible.
- δ = (1, 1): λ = s_i − s_j + (1, 1) is 0 (j = i+2 after HV/VH; not a contact by definition) or of norm ≤ 2 unless j = i − 1 (λ = (2,1) after an H step, (1,2) after a V step) or
  j = i − 2 (λ = (3,1), (2,2), (1,3) after HH, HV/VH, VV). By (★) applied to ±λ: (2,1) ∈ Λ forbids the windows HH, HV,
  VH, so the H step of the contact has no neighbouring step: L = 1; (1,2) likewise. (3,1) ∈ Λ forbids the length-3
  windows of difference (3,0) and (2,1) (‖d − λ‖₁ = 1 < 3), so the HH of the contact has no neighbouring step: L = 2;
  (2,2) forbids every mixed length-3 window (difference (2,1) or (1,2)), so L = 2; (1,3) is symmetric.
- δ = (1, −1): λ = s_i − s_j + (1, −1) is of norm ≤ 2 except λ = (1,−2) (j = i+1, step V), (1,−3) (j = i+2, VV),
  (2,−1) (j = i−1, step H), (3,−1) (j = i−2, HH). With −λ = (−1, 2): a window with two V's and k H's has difference
  (k, 2) and ‖(k,2) − (−1,2)‖₁ = k + 1 < k + 2, so (1,−2) ∈ Λ forces S = H^p V H^q; similarly (1,−3) ⇒ S = H^p VV H^q,
  (2,−1) ⇒ S = V^p H V^q, (3,−1) ⇒ S = V^p HH V^q.

**Case I: no contact.** For a translate T = S + μ (μ ∈ Λ) let N(T) = {x ∉ T : ‖x − t‖_∞ = 1 for some t ∈ T}.
N(T) = (T + (−1,1)) ∪ (T + (1,−1)) ∪ two 5-point caps around t_0 (south-west) and t_L (north-east): T ± (−1,1) is
disjoint from T (a difference ±(−1,1) cannot occur along a monotone staircase), the caps avoid T, and each of t_i + (1,0),
(0,1), (1,1) (and symmetrically (−1,0), (0,−1), (−1,−1)) lies in T, in a diagonal translate, or in a cap. Each piece is a
grid path and consecutive pieces share endpoints, so N(T) is grid-connected (a closed grid walk around T). N(T) misses S + Λ: x = s_i + μ + δ = s_j + λ' with
λ' ≠ μ would be a contact, and λ' = μ means x ∈ T. Rerouting: take a grid path between two points of Z² \ (S + Λ); if it
meets a translate T, replace the piece from the point just before its first entry into T to the point just after its last
exit by a path inside N(T) (both points are 4-adjacent to T, outside T, hence in N(T)). The number of translates met drops
and no point of S + Λ is added. So Z² \ (S + Λ) is grid-connected; its image under π is G − V(P), which is therefore
connected; it is nonempty since it contains π(N(S)).

**Case II: a contact exists.**
- L ≤ 2: at most 3 vertices are deleted, and a connected vertex-transitive 4-regular graph is 4-connected (Watkins 1970:
  κ ≥ 2(d+1)/3 = 10/3), with |A| ≥ 5 (the ℓ¹-ball of radius 1 injects into A).
- L ≥ 3: by the table the contact is ±(1,−2), ±(1,−3) or (after swapping a, b) ±(2,−1), ±(3,−1); so a = kb with k ∈ {2, 3},
  A = ⟨b⟩ ≅ Z_n, G = C_n(1, k) with b = 1, and the positions of P (as integers, start 0) are: p steps +k, then k − 1 steps
  +1, then q steps +k, ending at m = kp + (k−1) + kq; gaps are ≤ k.
  * m ≤ n − 2: otherwise the first position x_t ≥ n − 1 satisfies x_t ≤ n − 2 + k ≤ n + 1, so π(x_t) ∈ {−1, 0, 1} is at
    distance ≤ 1 from π(0); geodesicity gives t ≤ 1, so n − 1 ≤ x_t ≤ k ≤ 3, contradicting n ≥ 5.
  * Hence J = {m+1, …, n−1} is a nonempty arc (connected by ±1).
  * k = 2: the undeleted vertices of [0, m] are 1, 3, …, 2p−1 (chained by +2; 1 ~ −1 ∈ J) and 2p+2, 2p+4, …, m−1
    (chained by +2; m−1 ~ m+1 ∈ J).
  * k = 3: they are the pairs {3j+1, 3j+2}, j < p, and {3p+3+3j, 3p+4+3j}, j < q (each pair adjacent; consecutive pairs
    linked by +3; 2 ~ −1 ∈ J and m−2 ~ m+1 ∈ J).
  So G − V(P) is connected.

## Type (ii)

I = ⟨a⟩ ∩ ⟨b, c⟩ has order ≤ 2 (a cyclic group has at most one involution).
- I = 0: A = ⟨a⟩ × ⟨b, c⟩ and G = C_m □ C_4 (m = ord a ≥ 3): Theorem 2 (C_4 = Q_2 has GD).
- I = {0, b} (or {0, c}): ord a = 2m, b = ma, c ∉ ⟨a⟩, A = ⟨a⟩ × ⟨c⟩, G = M □ K_2 with M = Cay(Z_{2m}, {±1, m}).
  M = K_4 if m = 2 (geodesics of K_4 have ≤ 2 vertices, so GD holds). For m ≥ 3, M is the Möbius ladder. In an abelian
  Cayley graph a geodesic word contains no generator together with its inverse and each involution at most once (commute
  and cancel), so a geodesic of M uses the chord at most once and its rim steps go in one direction: V(P) = [0, p] or
  [0, p] ∪ [p+m, p+m+q]. Distances: d(0, x) = min(x, m + 1 − x) for 0 ≤ x ≤ m, so diam M = ⌊(m+1)/2⌋ ≤ m − 1.
  In the first case p ≤ m − 1 and the rest is a nonempty rim arc. In the second, p + q + 1 ≤ diam M gives p + q ≤ m − 2, and
  the rest is the two nonempty arcs (p+1 … p+m−1) and (p+m+q+1 … 2m−1), joined by the chord p+q+1 ~ p+q+1+m.
  Then Theorem 2 (M has GD; K_2 is only the connected factor).
- I = {0, b + c}: ord a = 2m, b + c = ma. The map f(x, y) = xa + ⌈y/2⌉b + ⌊y/2⌋c is a graph covering Z² → G (vertical steps
  alternate b, c; both are involutions), constant on cosets of Λ = ⟨(2m, 0), (m, 2)⟩. Here |A| = |⟨a⟩|·|⟨b,c⟩|/|I| =
  2m·4/2 = 4m = [Z² : Λ], and f is surjective since S generates A, so the induced map Z²/Λ → A is a bijection: the fibres
  are exactly the cosets and adjacency pulls back. Hence G ≅ Cay(Z²/Λ, {±e₁, ±e₂}) as graphs (Z²/Λ need not be isomorphic
  to A as a group; the type (i) proof uses only Λ). Λ = {((2u+v)m, 2v)} has no nonzero vector of norm ≤ 2 (m ≥ 2), so this
  is a type (i) graph.

## Type (iii)

A = F_2^r, r ∈ {3, 4}. r = 4: Q_4 = C_4 □ C_4 (Theorem 2). r = 3: the three missing nonzero vectors are a line (S = a coset of
a plane: K_{4,4}, diameter 2 and 4-connected) or independent (S = {u, v, u+v, w}: K_4 □ K_2, Theorem 2).

## Where "geodesic" is used

Monotone lift; |i − j| ≤ 2 for contacts; (★) for the contact table; the bound m ≤ n − 2; in M: one chord, rim steps in
one direction, and p + q + 1 ≤ diam M.

## Checks (work/vt-check/deg4/)

- `gen4.py` lists every connected 4-regular abelian Cayley graph of order n (type (i) by Hermite normal forms of Λ, one per
  orbit of the 8 symmetries of Z²; types (ii), (iii) by the classification above). `brute4.py` (independent: all abelian
  groups by invariant factors, all symmetric generating 4-sets, pynauty certificates) gives the same isomorphism classes
  for every n = 5 … 32.
- `geobig4` (= cvt/geobig.c) over all of them: n = 5 … 60: 785 graphs, 839,149 geodesics from 0, 0 violations;
  n = 61 … 200: 7,720 graphs, 7,630 checked completely (8.69·10^9 geodesics from 0), 0 violations, 90 skipped
  (more than 10^9 geodesics from 0; `r61_200.txt`).
- `check_lemmas.py`: for every lattice and every geodesic from 0, (1) the lift is monotone, (2) every contact has diagonal δ
  and |i − j| ≤ 2, (3) for L ≥ 3 every contact is one of ±(1,−2), ±(1,−3), ±(2,−1), ±(3,−1) with the stated shape of S,
  (4) without contact the collar is grid-connected and misses S + Λ. n = 5 … 40: 0 failures (50,413 geodesics in total,
  2,444 with a contact); n = 41 … 64 (`lemmas41_64.txt`): 0 failures, 1,489,516 geodesics, 6,654 with a contact.

## Status

Paper proof, not in Lean (would need the Z² lift and Watkins' bound). Lane-internal referee (Fable, fresh context, note
only): CORRECT, 8 minor expository gaps, all fixed above (scratchpad ref_fable/out.md). Independent Astra/Gemini review
not yet done.

===== FILE work/reviews/gd4/GDProduct-statements.lean =====
216-/-- **Theorem 2.** Geodesic Deletion (in the form `GDPlus`) passes from `G₂` to `G₁ □ G₂` for every
217-connected `G₁`. -/
218:theorem gdPlus_boxProd (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) :
219-    GDPlus (G₁ □ G₂) := by
220-  classical
221-  intro x y p _hpath hp
222-  -- a row `α × {b*}` that misses `p`
223-  obtain ⟨bs, hbs⟩ : ∃ b, ∀ z ∈ p.support, z.2 ≠ b := by
224-    have hlen := Walk.length_boxProd p
225-    have hd := dist_boxProd h₁ h₂ x y
226-    have l1 := dist_le p.ofBoxProdLeft
227-    have l2 := dist_le p.ofBoxProdRight
228-    have hp2 : p.ofBoxProdRight.length = G₂.dist x.2 y.2 := by omega
229-    obtain ⟨⟨b, hb⟩⟩ := (hgd _ _ _ (p.ofBoxProdRight.isPath_of_length_eq_dist hp2) hp2).nonempty
230-    exact ⟨b, fun z hz h => hb (h ▸ snd_mem_support_ofBoxProdRight p hz)⟩
231-  have hrow : ∀ a : α, (a, bs) ∉ p.support := fun a h => hbs _ h rfl
232-  obtain ⟨a₀⟩ := h₁.nonempty
--
315-
316-/-- Theorem 2 with the roles of the factors exchanged. -/
317:theorem gdPlus_boxProd_left (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₁) :
318-    GDPlus (G₁ □ G₂) :=
319-  (gdPlus_boxProd h₂ h₁ hgd).of_iso (boxProdComm G₂ G₁)
320-
321-/-- `GD G ∧ GD H → GD (G □ H)` for connected factors (only one factor needs `GD`). -/
322:theorem gdPlus_boxProd_of_both (h₁ : G₁.Connected) (h₂ : G₂.Connected)
323-    (hgd : GDPlus G₁ ∧ GDPlus G₂) : GDPlus (G₁ □ G₂) :=
324-  gdPlus_boxProd h₁ h₂ hgd.2
325-
326-/-! ### Link with the Left to Solve statement #334 -/
327-
328-/-- Same definition as in statement #334 (`OMA.S_gillibert_geodesic_deletion.IsVertexTransitive`). -/
329-def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
330-  ∀ u v : V, ∃ φ : G ≃g G, φ u = v
331-
332-/-- The Cartesian product of vertex-transitive graphs is vertex-transitive. -/
333-theorem isVertexTransitive_boxProd (h₁ : IsVertexTransitive G₁) (h₂ : IsVertexTransitive G₂) :
334-    IsVertexTransitive (G₁ □ G₂) := by
335-  rintro ⟨a, b⟩ ⟨a', b'⟩
336-  obtain ⟨φ, hφ⟩ := h₁ a a'
--
352-vertex-transitive graphs, `H` has at least three vertices and satisfies the conclusion of #334, then
353-`G □ H` satisfies all hypotheses of #334 and its conclusion. -/
354:theorem geodesicDeletion_boxProd {V W : Type} [Fintype V] [Fintype W]
355-    (G : SimpleGraph V) (H : SimpleGraph W) (hG : G.Connected) (hGt : IsVertexTransitive G)
356-    (hH : H.Connected) (hHt : IsVertexTransitive H) (hW : 3 ≤ Fintype.card W)
357-    (hgd : ∀ (u v : W) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
358-      (H.induce {x | x ∉ p.support}).Connected) :
359-    (G □ H).Connected ∧ IsVertexTransitive (G □ H) ∧ 3 ≤ Fintype.card (V × W) ∧
360-      ∀ (u v : V × W) (p : (G □ H).Walk u v), p.IsPath → p.length = (G □ H).dist u v →
361-        ((G □ H).induce {x | x ∉ p.support}).Connected := by
362-  refine ⟨hG.boxProd hH, isVertexTransitive_boxProd hGt hHt, ?_, gdPlus_boxProd hG hH hgd⟩
363-  have : 1 ≤ Fintype.card V := Fintype.card_pos_iff.2 hG.nonempty
364-  rw [Fintype.card_prod]
365-  nlinarith
366-
367-/-- `GD G ∧ GD H → GD (G □ H)` in the sense of statement #334, for finite connected vertex-transitive
368-factors one of which has at least three vertices. (Two-vertex factors: `K₂ □ K₂ = Q₂`, see
369-`gdPlus_Q2` and `gdPlus_hypercube`.) -/
370:theorem gd_boxProd {V W : Type} [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W)
371-    (hG : G.Connected) (hGt : IsVertexTransitive G) (hH : H.Connected) (hHt : IsVertexTransitive H)
372-    (hcard : 3 ≤ Fintype.card V ∨ 3 ≤ Fintype.card W) (hgd : GD G ∧ GD H) : GD (G □ H) := by
373-  intro _ _ _
374-  rcases hcard with hV | hW
375-  · exact gdPlus_boxProd_left hG hH (hgd.1 hG hGt hV)
376-  · exact gdPlus_boxProd hG hH (hgd.2 hH hHt hW)
377-
378-/-! ### Base cases: complete graphs and the 4-cycle -/
379-
380-/-- Complete graphs on at least three vertices satisfy `GDPlus`. -/
381-theorem gdPlus_top {V : Type*} [Fintype V] (hV : 3 ≤ Fintype.card V) :
382-    GDPlus (⊤ : SimpleGraph V) := by
383-  classical
384-  intro u v p hpath hp

===== FILE work/reviews/gd4/FTProduct-statements.lean =====
798-/-- **Theorem 3.** Fair Traversal (the conclusion of statement #339) passes to Cartesian products of
799-vertex-transitive graphs with at least two vertices. -/
800:theorem ft_boxProd {W : Type} [Fintype W] [DecidableEq W] (G : SimpleGraph V) (H : SimpleGraph W)
801-    (hGv : IsVertexTransitive G) (hHv : IsVertexTransitive H) (hV : 2 ≤ Fintype.card V)
802-    (hW : 2 ≤ Fintype.card W) (hG : FTConcl G) (hH : FTConcl H) : FTConcl (G □ H) := by
803-  classical
804-  have : Nonempty V := Fintype.card_pos_iff.1 (by omega)
805-  have : Nonempty W := Fintype.card_pos_iff.1 (by omega)
806-  obtain ⟨r₁, k₁, hr₁, hk₁, L₁, hL₁, hf₁⟩ := toLists hG
807-  obtain ⟨r₂, k₂, hr₂, hk₂, L₂, hL₂, hf₂⟩ := toLists hH
808-  have : Nonempty (Fin r₁) := ⟨⟨0, hr₁⟩⟩
809-  have : Nonempty (Fin r₂) := ⟨⟨0, hr₂⟩⟩
810-  let x₀ : V := Classical.arbitrary V
811-  let y₀ : W := Classical.arbitrary W
812-  set c₁ := (Finset.univ.filter fun σ : AutG G => σ.1 x₀ = x₀).card
813-  set c₂ := (Finset.univ.filter fun σ : AutG H => σ.1 y₀ = y₀).card
814-  set M₁ := balancedFam G L₁

===== FILE work/reviews/gd4/stmt-334.lean =====
import Mathlib

/-!
# Geodesic deletion conjecture (vertex-transitive graphs)

Source: https://github.com/Gillibert/ConjecturesGillibert/blob/main/geodesic_deletion_conjecture.tex
Credit: @Gillibert

Let `G` be a finite connected vertex-transitive graph with at least three vertices.
For every geodesic `P` of `G`, the induced subgraph `G - V(P)` is connected.

Translation notes:
* A geodesic is a walk `p : G.Walk u v` that is a path and has length `G.dist u v`.
  The source does not exclude the one-vertex geodesic (`u = v`), so it is included. This does
  not change the conjecture: a connected vertex-transitive graph on at least 3 vertices has
  vertex connectivity at least 2 (Watkins 1970: at least 2(d+1)/3 for degree d ≥ 2), so deleting
  a single vertex never disconnects it.
* `G - V(P)` is `G.induce {x | x ∉ p.support}`: every vertex of `P`, endpoints included,
  is deleted.
* Mathlib's `Connected` requires a nonempty vertex type. Under the hypotheses the remaining
  set is never empty: a geodesic through all `n` vertices forces `G` to be the path on `n`
  vertices, which is not vertex-transitive for `n ≥ 3`.
* `IsVertexTransitive` is the same definition as `LovaszConjecture.IsVertexTransitive`
  in formal-conjectures.
-/

namespace OMA.S_gillibert_geodesic_deletion

open SimpleGraph

/-- A graph is vertex-transitive if any vertex can be mapped to any other by an automorphism. -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

theorem main :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  sorry

end OMA.S_gillibert_geodesic_deletion

===== FILE work/reviews/gd4/stmt-339.lean =====
import Mathlib

/-!
# Fair traversal conjecture (Hamiltonian paths in vertex-transitive graphs)

Source: https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex
Credit: @Gillibert

Every finite connected vertex-transitive graph with at least two vertices admits a nonempty
finite multiset of Hamiltonian paths in which every edge occurs equally often.

Explicit form used here (from the source): there are positive integers `r, k` and Hamiltonian
paths `P 0, …, P (r - 1)`, not necessarily distinct, such that every edge `e` of `G` lies on
exactly `k` of them.

Translation notes:
* The multiset is an indexed family `P : ∀ i : Fin r, G.Walk (a i) (b i)`; repetitions are
  allowed, so this is exactly a finite multiset of Hamiltonian paths.
* `Walk.IsHamiltonian` (Mathlib) means every vertex occurs exactly once in the walk.
* A path and its reverse have the same edges, so orienting each path changes nothing.
* `IsVertexTransitive` is the same definition as `LovaszConjecture.IsVertexTransitive`
  in formal-conjectures. Taking `P 0` recovers `LovaszConjecture.HasHamiltonianPath`.
-/

namespace OMA.S_gillibert_fair_traversal

open SimpleGraph

/-- A graph is vertex-transitive if any vertex can be mapped to any other by an automorphism. -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

theorem main :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  sorry

end OMA.S_gillibert_fair_traversal

