Do NOT use any tools or run any commands; answer purely from reasoning on the attached text.

PRE-PUBLICATION REVIEW OF A RELEASE DELTA (v1.3.0 -> v1.3.1) of github.com/koolkao/gillibert-fair-traversal-abelian
(partial results on Luc Gillibert's Fair Traversal and Geodesic Deletion conjectures, Lean 4 / Mathlib, Lean v4.33.1,
Mathlib 0df444a). You are an independent, skeptical referee. Another referee (Astra 6.2) reviewed the same delta
separately; its fixes are already in (REVIEW-RESPONSES round 9). Review independently.

v1.3.1 adds a Lean proof of Theorem 8 (Fair Traversal for Cayley graphs of Gamma(A,k,z) = A u A tau,
tau a tau^-1 = ka, tau^2 = z, k^2 = 1 on A, kz = z, condition (O)) in FTPower.lean (imports FTDihedral.lean, the
v1.3.0 Theorem 7 development), Check.lean section 8 (#339-form restatements, incl. Corollary 7' for Dic(A,z) via
k = -1), NOTE.md section 8.8, and README/CHANGELOG/CITATION/.zenodo.json updates. Theorem 9 must stay labelled
preliminary and paper only.

Questions (cite file and line/section):
1. Faithfulness: does FTDih.main_pow_cayley state Theorem 8 faithfully? Is the Lean (O) ("exists eps = +-1, forall a,
   Odd (addOrderOf a) -> k a = eps a") equivalent to "k = +-1 mod the odd part of exp A"? Is Pw A k z really
   Gamma(A,k,z)? Is Pw A (-1) z with z + z = 0 really the generalized dicyclic group Dic(A, z)? Are the semidihedral
   and modular models right? Is the conclusion #339's word for word?
2. Vacuity / junk values: any unsatisfiable or trivialising hypotheses?
3. Soundness hygiene in FTPower.lean (attached: declaration list and main theorems) and Check.lean section 8.
4. Paper claims vs code: anything overstated in NOTE.md 8.8, README, CHANGELOG, metadata? Version/DOI consistency.
5. Anything else.
Output: numbered findings with severity (blocker / should-fix / minor / ok), then one line: "OK to publish",
"OK after fixes" or "Do not publish".

===== git diff --stat v1.3.0 HEAD =====
 .zenodo.json                       |    9 +-
 BUILD-LOG.txt                      |  408 ++++++++--
 CHANGELOG.md                       |   37 +
 CITATION.cff                       |   11 +-
 Check.lean                         |  122 ++-
 FTPower.lean                       | 1524 ++++++++++++++++++++++++++++++++++++
 NOTE.md                            |  104 ++-
 README.md                          |   89 ++-
 REVIEW-RESPONSES.md                |   22 +-
 lakefile.toml                      |    5 +-
 reviews/prepub-v1.3.1-astra-6.2.md |   36 +
 11 files changed, 2245 insertions(+), 122 deletions(-)
===== DIFF of docs and Check.lean (v1.3.0 -> v1.3.1), excluding FTPower.lean and BUILD-LOG.txt =====
diff --git a/CHANGELOG.md b/CHANGELOG.md
new file mode 100644
index 0000000..4978706
--- /dev/null
+++ b/CHANGELOG.md
@@ -0,0 +1,37 @@
+# Changelog
+
+Zenodo concept DOI (all versions): [10.5281/zenodo.24605477](https://doi.org/10.5281/zenodo.24605477).
+
+## v1.3.1 (28 November 2026)
+
+- **Theorem 8 is Lean-checked** (`FTPower.lean`, 1,524 lines, imports `FTDihedral.lean`): Fair Traversal for every
+  connected Cayley graph of every Γ(A, k, z) (A finite abelian, k² ≡ 1 on A, kz = z) under condition (O)
+  (`FTDih.main_pow_cayley`, `FTDih.ft_pow`), and for explicit models of the semidihedral and modular groups of
+  order 2^(n+3), n ≥ 1 (`main_semidihedral_cayley`, `main_modular_cayley`; n = 0 gives ℤ_4 × ℤ_2 and D_8). With
+  k = −1: the generalized dicyclic groups Dic(A, z) for every finite abelian A (Corollary 7′; `main_339_with_dic_labelling`). Conclusion: #339's, word for word. Axioms:
+  `propext`, `Classical.choice`, `Quot.sound`.
+- `Check.lean` §8: #339-form restatements, an elaborator check of the main type, the multiplication and inverse of
+  `Pw A k z` checked by `rfl`, and the defining relations of the SD₃₂ model checked by `decide`.
+- `NOTE.md` §8.8 (the formalisation), status tables, §11 and credits updated; README, CITATION.cff and .zenodo.json
+  updated; this changelog added. Pre-publication review: Astra 6.2 (`reviews/prepub-v1.3.1-astra-6.2.md`, responses
+  in `REVIEW-RESPONSES.md` round 9).
+- **Unchanged and still preliminary, paper only:** the sharper form of Theorem 8 (§8.7), Corollary 8′ for abstract
+  groups, and Theorem 9 (generalized Petersen graphs, §9; not formalised; k² ≡ −1 with m odd open in general, with nine computer-settled exceptions).
+
+## v1.3.0 (28 November 2026), doi:10.5281/zenodo.24614389
+
+Theorem 7 Lean-checked (`FTDihedral.lean`: generalized dihedral groups, Mathlib's dihedral and dicyclic groups);
+sharper form of Theorem 8 (preliminary); Theorem 9, generalized Petersen graphs (preliminary).
+
+## v1.2.0 (28 November 2026), doi:10.5281/zenodo.24613935
+
+Theorem 5 (Geodesic Deletion for all finite abelian Cayley graphs) and Theorem 6, Lean-checked; Theorem 5′;
+Theorem 7 (paper); Theorem 8 (preliminary, paper).
+
+## v1.1.0 (27 November 2026), doi:10.5281/zenodo.24612979
+
+Lean proofs of Theorems 2 and 3; Theorem 4 (Geodesic Deletion in degree 4, paper).
+
+## v1.0.0 (27 November 2026), doi:10.5281/zenodo.24605478
+
+Theorem 1 (Fair Traversal for abelian Cayley graphs, Lean-checked); Theorems 2 and 3 (paper).
diff --git a/CITATION.cff b/CITATION.cff
index 0011277..36c2392 100644
--- a/CITATION.cff
+++ b/CITATION.cff
@@ -11,7 +11,8 @@ abstract: >-
   Traversal (at least two vertices): the graph has a nonempty finite multiset of Hamiltonian paths covering every edge
   equally often. Geodesic Deletion (at least three vertices): deleting the vertices of any geodesic leaves a connected
   graph.
-  Version 1.3.0 adds: Theorem 7 is now Lean-checked (Lean 4 / Mathlib, FTDihedral.lean) for every generalized
+  Version 1.3.1 adds: Theorem 8 is now Lean-checked (Lean 4 / Mathlib, FTPower.lean): Fair Traversal for every connected Cayley graph of every group Gamma(A, k, z) = A u A tau (A finite abelian, tau a tau^-1 = ka, tau^2 = z, k^2 = 1 mod the exponent of A, kz = z) under condition (O), k = +-1 modulo the odd part of the exponent, with corollaries for explicit models of the semidihedral and modular 2-groups and, with k = -1, for the generalized dicyclic groups Dic(A, z) for every finite abelian A (Corollary 7'); the Lean theorem is the Left to Solve statement of Fair Traversal (PR #339) with a group labelling in place of vertex-transitivity and the same conclusion word for word. Still paper only and PRELIMINARY: the sharper form of Theorem 8, Corollary 8' for abstract groups, and Theorem 9 (generalized Petersen graphs). 
+  Version 1.3.0 added: Theorem 7 is now Lean-checked (Lean 4 / Mathlib, FTDihedral.lean) for every generalized
   dihedral group Dih(A), A finite abelian, and for Mathlib's dicyclic groups (QuaternionGroup n, including the
   generalized quaternion groups); the Lean theorems are the Left to Solve statement of Fair Traversal (PR #339) with
   a group labelling in place of vertex-transitivity and the same conclusion word for word; the generalized dicyclic
@@ -41,7 +42,7 @@ abstract: >-
   complete graphs, elementary abelian 2- and 3-groups and a product rule; the product rule is our Theorem 2, public
   earlier that day in v1.0.0, and #13005 appears to be independent work) and PR #14143 (amcolex, 23:16 UTC: a Lean
   proof of the finite abelian case by a different method, independent of and concurrent with our Theorem 5, whose Lean
-  proof compiled at about 23:15 UTC but was not public until this release; #14143 is the earliest public claim of that
+  proof compiled at about 23:15 UTC but was not public until v1.2.0; #14143 is the earliest public claim of that
   case we located, its CI pending when we checked). Credits for v1.2: Witte 1982 (Hamiltonian paths in Cayley graphs
   of these groups; not read, cited from Miraftab-Stavropoulos 2022), Zhou, Xu, Cui, Feng and Ding 2020 (even valency
   on Dih(Z_p) of order 2p follows from their Hamilton decompositions), Morris-Spiga-Verret 2015 (the dicyclic-to-dihedral
@@ -65,12 +66,12 @@ abstract: >-
   al. 1987, Zerovnik-Pisanski 1993, Rosenfeld 1974, Kong-Rosenfeld 1989, Watkins 1970, Boesch-Tindell 1984).
   Gillibert's own notes contain the cases of cycles and complete graphs. Written by Claude Code agents directed by the
   author, who is responsible for the work; Gemini 4 Neon and Fable contributed in brainstorms and refereeing, and
-  Astra 6.2 and Gemini 4 Neon reviewed the mathematics and each release independently.
-version: 1.3.0
+  Astra 6.2 and Gemini 4 Neon reviewed the mathematics and releases v1.0.0-v1.2.0 independently; v1.3.1 was reviewed by Astra 6.2.
+version: 1.3.1
 date-released: 2026-11-28
 license: Apache-2.0
 repository-code: "https://github.com/koolkao/gillibert-fair-traversal-abelian"
-keywords: [vertex-transitive graphs, generalized Petersen graphs, generalized dihedral groups, dicyclic groups, Cayley graphs, circulant graphs, Hamiltonian paths, Lovász conjecture, geodesics, Cartesian product, Weber set, Lean 4]
+keywords: [vertex-transitive graphs, generalized Petersen graphs, semidihedral groups, generalized dihedral groups, dicyclic groups, Cayley graphs, circulant graphs, Hamiltonian paths, Lovász conjecture, geodesics, Cartesian product, Weber set, Lean 4]
 references:
   - type: generic
     title: "The Fair Traversal Conjecture; The Geodesic Deletion Conjecture"
diff --git a/Check.lean b/Check.lean
index 548fafc..47bda36 100644
--- a/Check.lean
+++ b/Check.lean
@@ -3,18 +3,21 @@ import GDProduct
 import FTProduct
 import GDAbelian
 import FTDihedral
+import FTPower
 
 /-!
 # Independent check: Fair Traversal and Geodesic Deletion for Cayley graphs of finite abelian groups, and the
   product theorems
 
 This file restates, without using any definition from `FTAbelian.lean`, `GDProduct.lean`,
-`FTProduct.lean`, `GDAbelian.lean` or `FTDihedral.lean`, what the proofs establish (two exceptions: the hypercube
-example in section 4 uses `GDProduct.hammingGraph`, and `main_339_with_dih_labelling` in section 7 uses the group
-`FTDih.Dih A`; both definitions are displayed there), and prints the axioms of every main theorem.
+`FTProduct.lean`, `GDAbelian.lean`, `FTDihedral.lean` or `FTPower.lean`, what the proofs establish (three
+exceptions: the hypercube example in section 4 uses `GDProduct.hammingGraph`, `main_339_with_dih_labelling` in
+section 7 uses the group `FTDih.Dih A`, and section 8 uses the group `FTDih.Pw A k z`; these definitions are
+displayed there), and prints the axioms of every main theorem.
 Sections 1–3: Theorem 1 against statement #339. Section 4: Theorem 2 against statement #334.
 Section 5: Theorem 3 against statement #339. Section 6 (new in v1.2): Theorems 5 and 6 against statement #334.
-Section 7 (new in v1.3): Theorem 7 against statement #339.
+Section 7 (new in v1.3): Theorem 7 against statement #339. Section 8 (new in v1.3.1): Theorem 8 against
+statement #339.
 
 **The conjecture** (Luc Gillibert and GPT 6 Astra, "The Fair Traversal Conjecture", note dated
 17 November 2026, https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex):
@@ -410,6 +413,107 @@ theorem isVertexTransitive_of_group_labelling {V : Type} (G : SimpleGraph V) (Γ
     IsVertexTransitive G :=
   FTDih.isVertexTransitive_of_group_labelling G Γ e S hG
 
+/-! ## 8. Theorem 8: index-2 extensions by a power map (statement #339, new in v1.3.1)
+
+`FTDih.Pw A k z` is the group `Γ(A, k, z) = A ∪ Aτ` (`τ a τ⁻¹ = k a`, `τ² = z`) of `FTPower.lean`; its
+multiplication and inverse are displayed (and checked by `rfl`) below. They are defined for all `k, z`; the
+group axioms hold under `k • k • a = a` and `k • z = z`, which `main_339_with_pow_labelling` assumes. With
+`k = −1` it is the generalized dicyclic group Dic(A, z) (`main_339_with_dic_labelling`, Corollary 7′ for every
+finite abelian `A`). Not covered in Lean: the sharper form (NOTE.md §8.7) and Corollary 8′ for abstract groups
+(the identification of an abstract group with some `Pw C k z`). -/
+
+/-- The multiplication of `FTDih.Pw A k z`: `⟨a, i⟩ ⟨b, j⟩ = ⟨a + (k^i) b + (z if i ∧ j), i xor j⟩`. -/
+example (A : Type) [AddCommGroup A] (k : ℤ) (z : A) (a b : A) (i j : Bool) :
+    (⟨a, i⟩ : FTDih.Pw A k z) * ⟨b, j⟩ =
+      ⟨a + (if i then k • b else b) + (if i && j then z else 0), xor i j⟩ := by
+  cases i <;> cases j <;> rfl
+
+/-- The inverse of `FTDih.Pw A k z`: `⟨a, 0⟩⁻¹ = ⟨-a, 0⟩`, `⟨b, 1⟩⁻¹ = ⟨-(k b) - z, 1⟩`. -/
+example (A : Type) [AddCommGroup A] (k : ℤ) (z : A) (a : A) :
+    (⟨a, false⟩ : FTDih.Pw A k z)⁻¹ = ⟨-a, false⟩ ∧
+      (⟨a, true⟩ : FTDih.Pw A k z)⁻¹ = ⟨-(k • a) - z, true⟩ := ⟨rfl, rfl⟩
+
+/-- **Theorem 8** in the form of #339: all of #339's hypotheses kept, a labelling by some `Γ(A, k, z)`
+satisfying `k • k • a = a`, `k • z = z` and condition (O) added. -/
+theorem main_339_with_pow_labelling :
+    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
+      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
+      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
+        (∀ a : A, k • k • a = a) ∧ k • z = z ∧
+        (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
+        ∃ (e : V ≃ FTDih.Pw A k z) (S : Finset (FTDih.Pw A k z)),
+          ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
+  fun G hc _ hn hlab => FTDih.main_pow_cayley G hc hlab hn
+
+/-- `FTDih.main_pow_cayley` has exactly this type (checked by the elaborator). -/
+example :
+    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
+      G.Connected →
+      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
+        (∀ a : A, k • k • a = a) ∧ k • z = z ∧
+        (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
+        ∃ (e : V ≃ FTDih.Pw A k z) (S : Finset (FTDih.Pw A k z)),
+          ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
+      2 ≤ Fintype.card V → FairFamily G :=
+  @FTDih.main_pow_cayley
+
+/-- **Theorem 8 for the semidihedral groups** `Γ(ℤ/2^(n+2), 2^(n+1) − 1, 0)` of order `2^(n+3)`, #339 form
+(the semidihedral group for `n ≥ 1`, e.g. SD₁₆ for `n = 1`; `C₄ × C₂` for `n = 0`). -/
+theorem main_339_with_semidihedral_labelling (n : ℕ) :
+    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
+      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
+      (∃ (e : V ≃ FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) - 1) 0)
+        (S : Finset (FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) - 1) 0)),
+        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
+  fun G hc _ hn hlab => FTDih.main_semidihedral_cayley n G hc hlab hn
+
+/-- **Theorem 8 for the modular groups** `Γ(ℤ/2^(n+2), 2^(n+1) + 1, 0)` of order `2^(n+3)`, #339 form
+(the modular group for `n ≥ 1`, e.g. M₁₆ for `n = 1`; the dihedral group of order 8 for `n = 0`). -/
+theorem main_339_with_modular_labelling (n : ℕ) :
+    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
+      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
+      (∃ (e : V ≃ FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) + 1) 0)
+        (S : Finset (FTDih.Pw (ZMod (2 ^ (n + 2))) (2 ^ (n + 1) + 1) 0)),
+        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G :=
+  fun G hc _ hn hlab => FTDih.main_modular_cayley n G hc hlab hn
+
+/-- **Corollary 7′ (generalized dicyclic groups), via Theorem 8 with k = −1**, #339 form: `Pw A (-1) z` with
+`z + z = 0` is `Dic(A, z) = ⟨A, τ⟩`, `τ² = z`, `τ a τ⁻¹ = −a` (for `z = 0` the generalized dihedral group);
+(O) holds with ε = −1. -/
+theorem main_339_with_dic_labelling :
+    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
+      G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V →
+      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (z : A), z + z = 0 ∧
+        ∃ (e : V ≃ FTDih.Pw A (-1) z) (S : Finset (FTDih.Pw A (-1) z)),
+          ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) → FairFamily G := by
+  intro V _ _ G hc _ hn hlab
+  obtain ⟨A, i1, i2, i3, z, hz, e, S, hG⟩ := hlab
+  exact FTDih.main_pow_cayley G hc ⟨A, i1, i2, i3, -1, z, fun a => by simp [neg_one_zsmul],
+    by rw [neg_one_zsmul]; exact neg_eq_of_add_eq_zero_left hz,
+    ⟨-1, Or.inr rfl, fun _ _ => rfl⟩, e, S, hG⟩ hn
+
+/-- Group axioms for the SD₃₂ model below (`7 · 7 = 49 ≡ 1 mod 16`). -/
+instance fact_sd32_k : Fact (∀ a : ZMod 16, (7 : ℤ) • (7 : ℤ) • a = a) :=
+  ⟨fun a => by
+    rw [smul_smul, zsmul_eq_mul]
+    have h : (((7 : ℤ) * 7 : ℤ) : ZMod 16) = 1 := by decide
+    rw [h, one_mul]⟩
+
+instance fact_sd32_z : Fact ((7 : ℤ) • (0 : ZMod 16) = 0) := ⟨smul_zero _⟩
+
+/-- The models satisfy the presentations: in `Γ(ℤ/16, 7, 0)` (SD₃₂), `ρ = ⟨1, 0⟩` has `ρ^16 = 1` and
+`ρ^8 ≠ 1` (order 16), `τ = ⟨0, 1⟩` has `τ² = 1`, and `τ ρ τ⁻¹ = ρ^7`. -/
+example : (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) ^ 16 = 1 ∧
+    (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) ^ 8 ≠ 1 ∧
+    (⟨0, true⟩ : FTDih.Pw (ZMod 16) 7 0) * ⟨0, true⟩ = 1 ∧
+    (⟨0, true⟩ : FTDih.Pw (ZMod 16) 7 0) * ⟨1, false⟩ * (⟨0, true⟩ : FTDih.Pw (ZMod 16) 7 0)⁻¹ =
+      (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) ^ 7 := by
+  have hp := FTDih.prot_pow (A := ZMod 16) (k := 7) (z := 0) 1
+  refine ⟨?_, ?_, rfl, ?_⟩
+  · exact (hp 16).trans (by decide)
+  · rw [show (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) = FTDih.prot 1 from rfl, hp 8]; decide
+  · rw [show (⟨1, false⟩ : FTDih.Pw (ZMod 16) 7 0) = FTDih.prot 1 from rfl, hp 7]; decide
+
 end FTCheck
 
 /-! ## Axioms -/
@@ -452,3 +556,13 @@ end FTCheck
 #print axioms FTDih.main_dihedralGroup_cayley
 #print axioms FTDih.main_quaternionGroup_cayley
 #print axioms FTDih.ft_dih
+#print axioms FTCheck.main_339_with_pow_labelling
+#print axioms FTCheck.main_339_with_semidihedral_labelling
+#print axioms FTCheck.main_339_with_modular_labelling
+#print axioms FTCheck.main_339_with_dic_labelling
+#print axioms FTDih.main_pow_cayley
+#print axioms FTDih.ft_pow
+#print axioms FTDih.main_semidihedral_cayley
+#print axioms FTDih.main_modular_cayley
+#print axioms FTDih.pw_relations
+#print axioms FTDih.isVertexTransitive_of_pow_labelling
diff --git a/NOTE.md b/NOTE.md
index 915867c..304855a 100644
--- a/NOTE.md
+++ b/NOTE.md
@@ -1,7 +1,13 @@
 # Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)
 
-Ming-Chih Kao (Stanford University). Version 1.3.0, 28 November 2026 (v1.0.0 and v1.1.0: 27 November 2026; v1.2.0:
-28 November 2026).
+Ming-Chih Kao (Stanford University). Version 1.3.1, 28 November 2026 (v1.0.0 and v1.1.0: 27 November 2026; v1.2.0 and
+v1.3.0: 28 November 2026).
+
+**New in v1.3.1:** Theorem 8 is now **Lean-checked** (`FTPower.lean`, restated in `Check.lean` §8 against #339) for
+every group Γ(A, k, z) satisfying (O), including explicit models of the semidihedral and modular 2-groups (§8.8); its
+label "preliminary" is lifted for the statement of Theorem 8 itself. Still paper only and **preliminary**: the sharper
+form of §8.7, Corollary 8′ for abstract groups (the identification Γ ≅ Γ(C, k, z) is not formalised), and Theorem 9
+(§9, unchanged, not formalised).
 
 **New in v1.3.0:** Theorem 7 is now **Lean-checked** for every generalized dihedral group Dih(A) and for Mathlib's
 dicyclic groups (`FTDihedral.lean`, restated in `Check.lean` against #339; the generalized dicyclic groups Dic(A, z)
@@ -38,8 +44,8 @@ Status of each result:
 | **Theorem 5.** Geodesic Deletion (as GD+) holds for every connected Cayley graph of a finite abelian group with at least three vertices | **Lean-checked** (`GDAbelian.main_abelian_cayley`; `Check.lean`: `main_334_with_abelian_labelling`, `theorem5`) and proved here (§6, new in v1.2) |
 | **Theorem 6.** GD+ for every connected Cayley graph Cay(A, S), S finite with \|S\| ≥ 6, of any abelian group A, finite or infinite; degree 5 needs finiteness (ℤ × ℤ_2) | degree ≥ 6 **Lean-checked** (`gd_abelian_card_ge_six`; `Check.lean`: `theorem6`); the degree-5 statements paper only (§6) |
 | **Theorem 5′.** GD+ for Cay(Γ, S), Γ any group, S conjugation-closed with \|S\| ≥ 8 | paper only (§6.5) |
-| **Theorem 7** and **Corollary 7′.** Fair Traversal for every connected Cayley graph of a generalized dihedral or generalized dicyclic group | proved here (§7; proof due to Gemini 4 Neon); **Lean-checked in v1.3** for every Dih(A) and for Mathlib's dicyclic groups `QuaternionGroup n` (`FTDih.main_dih_cayley`, `main_dihedralGroup_cayley`, `main_quaternionGroup_cayley`; `Check.lean` §7); Dic(A, z) with A not cyclic: paper only |
-| **Theorem 8** and **Corollary 8′.** Fair Traversal for index-2 extensions A ∪ Aτ with τaτ⁻¹ = ka (condition (O)); every group of order 2^a·p^b with a cyclic subgroup of index 2 | **preliminary**: paper only; one independent referee (Fable) before the release review, then checked by Astra 6.2 and Gemini 4 Neon in that review (§8). The sharper form of §8.7 (new in v1.3): **preliminary**, paper only |
+| **Theorem 7** and **Corollary 7′.** Fair Traversal for every connected Cayley graph of a generalized dihedral or generalized dicyclic group | proved here (§7; proof due to Gemini 4 Neon); **Lean-checked in v1.3** for every Dih(A) and for Mathlib's dicyclic groups `QuaternionGroup n` (`FTDih.main_dih_cayley`, `main_dihedralGroup_cayley`, `main_quaternionGroup_cayley`; `Check.lean` §7); Dic(A, z) for every finite abelian A: **Lean-checked in v1.3.1** for the explicit model Γ(A, −1, z) of Theorem 8 (`Check.lean`: `main_339_with_dic_labelling`; §8.8) |
+| **Theorem 8** and **Corollary 8′.** Fair Traversal for index-2 extensions A ∪ Aτ with τaτ⁻¹ = ka (condition (O)); every group of order 2^a·p^b with a cyclic subgroup of index 2 | Theorem 8: **Lean-checked in v1.3.1** (`FTDih.main_pow_cayley`, `ft_pow`; `Check.lean` §8; §8.8) and proved here (§8; refereed by Fable, then by Astra 6.2 and Gemini 4 Neon in the v1.2 release review). Corollary 8′: Lean-checked for the explicit models Γ(ℤ_{2^n}, k, 0) of the semidihedral and modular groups; for abstract groups, paper only. The sharper form of §8.7 (new in v1.3): **preliminary**, paper only |
 | **Theorem 9.** Fair Traversal for the generalized Petersen graphs GP(m, k) with k² ≡ 1 (mod m) (all Cayley ones), with k² ≡ −1 (mod m) and m even, and for GP(10, 2) | **preliminary** (new in v1.3): paper only, with computer checks; one independent referee (Fable) before the release review (§9) |
 
 None of these settles either conjecture. Both remain open.
@@ -845,7 +851,7 @@ vertex-transitivity hypothesis is redundant but kept, as in #334. The file also
 ≥ 4, 5, 6, 8 (`main_abelian_cayley_ge_four` etc.; these carry #334's `[Fintype V]`, so the infinite case is only in
 `gd_abelian_card_ge_six`).
 
-## 7. Theorem 7: Fair Traversal for generalized dihedral and generalized dicyclic groups (new in v1.2; Lean-checked in v1.3 except Dic(A, z) for non-cyclic A)
+## 7. Theorem 7: Fair Traversal for generalized dihedral and generalized dicyclic groups (new in v1.2; Lean-checked in v1.3, and in v1.3.1 for Dic(A, z), §8.8)
 
 Theorem 1′ needs ⟨s⟩ ⊴ Γ for every generator s. A reflection of a dihedral group generates a non-normal subgroup, and
 some greedy vectors are then not realisable by Hamiltonian paths (a parity obstruction). This section handles every
@@ -866,7 +872,7 @@ Dic(A, z) = ⟨A, τ⟩ with τ² = z and τaτ⁻¹ = −a. Every connected Cay
 
 So Fair Traversal holds for every connected Cayley graph of every finite group that has an abelian subgroup A of
 index 2 and an element outside A acting on A by inversion (such an element τ has z = τ² ∈ A with z = τzτ⁻¹ = −z, so
-the group is Dih(A) or Dic(A, z)). Theorem 8 (§8, preliminary) extends this to τ acting by suitable power maps.
+the group is Dih(A) or Dic(A, z)). Theorem 8 (§8) extends this to τ acting by suitable power maps.
 
 ### 7.1 Model and reduction
 
@@ -1086,13 +1092,18 @@ elaborator checks that the three `FTDih` theorems have exactly the displayed typ
 graphs of D_3 and Q_8. All report only `propext`, `Classical.choice` and `Quot.sound` (`isVertexTransitive_of_group_labelling`:
 `propext` and `Quot.sound`; `BUILD-LOG.txt`).
 
-**Not covered in Lean:** the generalized dicyclic groups Dic(A, z) for A not cyclic (Corollary 7′ in that generality
-is paper only, §7.5), and Theorems 8 and 9. The Lean proof was written by a Claude Code agent; it was first compiled
+**Not covered in Lean (v1.3.0):** the generalized dicyclic groups Dic(A, z) for A not cyclic, and Theorem 9. In
+v1.3.1 the explicit model Γ(A, −1, z) = Dic(A, z) (z + z = 0) is covered for every finite abelian A by the Lean proof
+of Theorem 8 (`Check.lean`: `main_339_with_dic_labelling`, §8.8); the vertex-bijection argument of §7.5 is not needed
+there. Theorem 9 is not formalised. The Lean proof was written by a Claude Code agent; it was first compiled
 as a single 3,584-line file containing a verbatim copy of `FTAbelian.lean`, which is replaced here by an import.
 
-## 8. Theorem 8 (preliminary): Fair Traversal for index-2 extensions by a power map (paper only, new in v1.2)
+## 8. Theorem 8: Fair Traversal for index-2 extensions by a power map (new in v1.2; Lean-checked in v1.3.1)
+
+**Status in v1.3.1.** Theorem 8 as stated below is now **Lean-checked** (§8.8). The sharper form (§8.7) and
+Corollary 8′ for abstract groups remain paper only and preliminary. The status paragraph below is that of v1.2.
 
-**Status, stated plainly.** Paper proof (Claude Code agents) plus computer checks. **One** independent referee so far:
+**Status, stated plainly (v1.2).** Paper proof (Claude Code agents) plus computer checks. **One** independent referee so far:
 Fable (Anthropic), in a fresh context, found it **correct** with ten presentation issues; issues 1–9 are fixed in the
 text below, and issue 10 (a missing sub-case of the case f = 1 in Lemma 7.3) is fixed in §7.4 (report:
 `reviews/ftpow-r1-fable.md`). It had not been refereed
@@ -1283,7 +1294,7 @@ left translates. (R = ∅: Family 1 alone, as in §7.4; m = 1: K_2.) ∎
   stopped with an error while constructing a later group) and `t2b.log` (ℤ_24, ℤ_8 × ℤ_2,
   ℤ_12 × ℤ_2, ℤ_21). (Paths in its traceback are shortened.)
 
-*Credit.* The proof of Theorem 8 is ours (Claude Code agents); Fable refereed it (above). Lean: not started.
+*Credit.* The proof of Theorem 8 is ours (Claude Code agents); Fable refereed it (above). Lean: §8.8 (v1.3.1).
 
 ### 8.7 A sharper form (new in v1.3; preliminary)
 
@@ -1311,6 +1322,61 @@ generalized Petersen graphs of §9: there F = {0}, so ⟨F − F⟩ = 0 and (O_S
 a new construction, and the computer checks of §8.6 do not test it separately. It is labelled preliminary with the
 rest of Theorem 8.
 
+### 8.8 The Lean formalisation of Theorem 8 (new in v1.3.1)
+
+`FTPower.lean` (1,524 lines; it imports `FTDihedral.lean`, and through it `FTAbelian.lean`) proves Theorem 8 for the
+explicit groups Γ(A, k, z):
+
+```lean
+theorem FTDih.main_pow_cayley :
+    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
+      G.Connected →
+      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
+        (∀ a : A, k • k • a = a) ∧ k • z = z ∧
+        (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
+        ∃ (e : V ≃ Pw A k z) (S : Finset (Pw A k z)), ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
+      2 ≤ Fintype.card V →
+      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
+        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
+          (∀ i, (P i).IsHamiltonian) ∧
+          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
+```
+
+The conclusion is #339's, word for word. `Pw A k z` is our structure on A × Bool with
+⟨a, 0⟩⟨b, j⟩ = ⟨a + b, j⟩, ⟨a, 1⟩⟨b, 0⟩ = ⟨a + kb, 1⟩, ⟨a, 1⟩⟨b, 1⟩ = ⟨a + kb + z, 0⟩, that is Γ(A, k, z) with
+τ = ⟨0, 1⟩; its multiplication and inverse are defined for all k and z, and form a group when kka = a for all a (k² ≡ 1
+modulo the exponent) and kz = z, the two hypotheses stated. The third hypothesis is (O): there is ε = ±1 with ka = εa
+for every element a of odd order, i.e. k ≡ ε modulo the odd part of the exponent. As in §7.8, the vertex-transitivity
+hypothesis of #339 is replaced by the labelling, and `isVertexTransitive_of_pow_labelling` shows that the labelling
+implies #339's `IsVertexTransitive`. Corollaries: `main_semidihedral_cayley n` and `main_modular_cayley n` for
+Γ(ℤ_{2^(n+2)}, 2^(n+1) ∓ 1, 0), of order 2^(n+3), where (O) is automatic (`O_of_two_group`); for n ≥ 1 these are the
+semidihedral and modular groups (n = 1: SD₁₆ and M₁₆), and for n = 0 they are ℤ_4 × ℤ_2 and the dihedral group of
+order 8; `pw_relations` checks that the defining relations hold in these models. With k = −1 the model is the
+generalized dicyclic group Dic(A, z) (z + z = 0; z = 0 gives Dih(A)) and (O) holds with ε = −1, so Corollary 7′ is
+Lean-checked for every finite abelian A (`Check.lean`: `main_339_with_dic_labelling`).
+
+The route is that of §§8.1–8.4 with the bookkeeping of §7.8: the data bijection `toD : Pw A k z ≃ Dih A` transports
+the dihedral game, the type sets and the inequalities of `FTDihedral.lean` unchanged (power maps fix every
+subgroup, Lemma 8.0); Family 1's second block and Family 2's alternating snake (Lemma 8.A, with the explicit super-block
+formula c_t = j(h(k + 1) − 2) + i(k + 1) + pk for q even; the Lean lemma assumes q | k² − 1, which holds throughout
+Theorem 8, in place of the paper's gcd(k, q) = 1) are built in Γ itself; Weber's lemma is applied in the
+Dih model and the greedy vectors are pulled back along `toD`.
+
+`Check.lean` §8 restates the results with #339's definitions: `main_339_with_pow_labelling`,
+`main_339_with_semidihedral_labelling` and `main_339_with_modular_labelling` (#339 with all of its hypotheses kept and
+the labelling added), an elaborator check that `FTDih.main_pow_cayley` has exactly the displayed type, the
+multiplication and inverse of `Pw A k z` displayed and checked by `rfl`, and the presentation of the model
+Γ(ℤ_16, 7, 0) of SD₃₂ (ρ of order 16, τ² = 1, τρτ⁻¹ = ρ⁷: the defining relations, checked by `decide`), and
+`main_339_with_dic_labelling` (Dic(A, z) = Γ(A, −1, z)). There is no end-to-end graph example in Lean for this section. All main theorems report only
+`propext`, `Classical.choice` and `Quot.sound` (`pw_relations` and `isVertexTransitive_of_pow_labelling`: `propext`
+and `Quot.sound`; `BUILD-LOG.txt`).
+
+**Not covered in Lean:** the sharper form of §8.7, and Corollary 8′ for abstract groups (that every finite group
+with a cyclic subgroup of index 2 and order 2^a p^b is isomorphic to some Γ(C, k, z) with (O) is not formalised;
+only the explicit models are). The Lean proof was written by a Claude Code agent; it was first compiled as a single
+4,894-line file containing verbatim copies of `FTAbelian.lean` and of the Theorem 7 modules, which are replaced here
+by an import.
+
 ## 9. Theorem 9 (preliminary): Fair Traversal for generalized Petersen graphs (paper only, new in v1.3)
 
 **Status, stated plainly.** Paper proof (Claude Code agents) with computer checks. **One** independent referee so
@@ -1471,7 +1537,7 @@ the graphs GP(53, 23), GP(65, 8), GP(65, 18), GP(73, 27), GP(85, 38), GP(89, 34)
   this is Lemma 2 for an ordering of S that puts s and −s next to each other. The scripts are a sanity check, not part
   of the proof. `code/nonnormal_witness.py` is the exhaustive search for the two examples after Theorem 1′.
 
-## 11. The Lean formalisation (Theorems 1–7)
+## 11. The Lean formalisation (Theorems 1–8)
 
 `FTAbelian.lean` (928 lines; Lean v4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, the version Left to
 Solve CI uses) proves
@@ -1550,7 +1616,10 @@ on the infinite graph Cay(ℤ, {±1, ±2, ±3}) (`int123_geodesicDeletion`). All
 `FTDihedral.lean` (2,677 lines, new in v1.3) proves Theorem 7 for every Dih(A) and Corollary 7′ for Mathlib's
 dicyclic groups; its statements and its `Check.lean` restatements are in §7.8.
 
-Theorems 1′, 5′, 8 and 9, Corollary 7′ for Dic(A, z) with A not cyclic, the degree-5 statements of Theorem 6,
+`FTPower.lean` (1,524 lines, new in v1.3.1) proves Theorem 8 for every Γ(A, k, z) with (O); its statements and its
+`Check.lean` restatements are in §8.8.
+
+Theorems 1′, 5′ and 9, the sharper form of Theorem 8 (§8.7), Corollary 8′ for abstract groups, the infinite degree-5 statements of Theorem 6,
 Corollary 2.2 and the lattice proof of Theorem 4 are not formalised.
 
 This is not a Left to Solve submission: the Left to Solve statements are the full conjectures, which remain open.
@@ -1589,7 +1658,7 @@ Theorem 4 we read the relevant parts of the Bermond–Comellas–Hsu survey (§3
 | Theorem 5′ (conjugation-closed S, \|S\| ≥ 8) | **new as far as we searched** |
 | Theorem 7 | **new as far as we searched**. Hamiltonian paths in these Cayley graphs are known (Witte 1982†, Theorem 5.1, quoted from Miraftab–Stavropoulos 2022; **we have not read Witte's paper**). The even-valency case on Dih(ℤ_p), of order 2p, follows from the Hamilton decompositions of Zhou, Xu, Cui, Feng and Ding (2020). Lemma 7.1 is the classical coset construction (Witte–Gallian 1984†). The two families, the λ-blend and Lemmas 7.3–7.4 were found nowhere. |
 | Corollary 7′ | as an FT statement **new as far as we searched**; the reduction to Dih(A) is **known in substance** (implicit in Godsil 1981† and Morris–Spiga–Verret 2015, Lemma 3.2). |
-| Theorem 8 (preliminary) | recency check only (no prior Fair Traversal result for these groups on Left to Solve, Zenodo, GitHub, ProofAtlas or arXiv as of 27 November 2026); Hamiltonian paths are again covered by Witte (1982). The sharper form (§8.7, v1.3) is a reading of the same proof. |
+| Theorem 8 (Lean-checked in v1.3.1; sharper form preliminary) | recency check only (no prior Fair Traversal result for these groups on Left to Solve, Zenodo, GitHub, ProofAtlas or arXiv as of 27 November 2026); Hamiltonian paths are again covered by Witte (1982). The sharper form (§8.7, v1.3) is a reading of the same proof. |
 | Theorem 9 (preliminary, v1.3) | recency check only (Left to Solve PRs, GitHub, Zenodo, 28 November 2026: no Fair Traversal result for generalized Petersen graphs). The vertex-transitive and Cayley classifications are Frucht–Graver–Watkins (1971) and Nedela–Škoviera (1995); Hamiltonicity is Alspach (1983)†. The reduction to a spoke count (§9.1) and the band paths with their spoke counts (§9.2) were found nowhere. |
 
 **Concurrent work on Left to Solve (27 November 2026).** Two pull requests to the Left to Solve repository
@@ -1606,7 +1675,7 @@ Theorem 4 we read the relevant parts of the Bermond–Comellas–Hsu survey (§3
   Watkins' connectivity bound for short geodesics and a minimal-counterexample analysis), together with a reduction of
   the general conjecture to non-abelian Cayley graphs and non-Cayley vertex-transitive graphs. It is independent of
   and concurrent with our Theorem 5: our `GDAbelian.lean` first compiled at about 23:15 UTC the same day, but it was
-  not public until this release, so #14143 is the earliest public claim of the finite abelian case that we located. Our release adds the
+  not public until v1.2.0, so #14143 is the earliest public claim of the finite abelian case that we located. Our release adds the
   peeling proof, the infinite-group Theorem 6 with the ℤ × ℤ_2 example, and Theorem 5′.
 
 **Authorship and AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code
@@ -1615,7 +1684,8 @@ Gemini 4 Neon (Google). Fable (Anthropic) wrote out Theorem 3, suggested the Z_9
 Theorems 1–3, proposed the contact and collar argument and the type (ii) reduction for Theorem 4, and suggested the
 counting form of Theorem 3 used in Lean; Gemini 4 Neon independently proposed another proof of Theorem 4. Astra 6.2
 (OpenAI) and Gemini 4 Neon refereed the mathematics of v1.0, and later Theorem 4 and the Lean statements of Theorems 2
-and 3, independently, and reviewed each release separately before publication; they also suggested the two examples
+and 3, independently, and reviewed releases v1.0.0–v1.2.0 separately before publication (v1.3.0 was published after
+one referee, Fable, under our publish-early rule; v1.3.1 was reviewed by Astra 6.2, `reviews/prepub-v1.3.1-astra-6.2.md`); they also suggested the two examples
 after Theorem 1′ and the proof for Petersen □ C_m (`reviews/`, `REVIEW-RESPONSES.md`). For v1.2: the peeling proof of
 Theorems 4–6 and 5′ and the proof of Theorem 8 are ours; the proof of Theorem 7 (the two path families, the λ-blend
 and Lemmas 7.3–7.4) was proposed by Gemini 4 Neon in a brainstorm and checked and written out by us; Fable refereed
@@ -1623,7 +1693,7 @@ and Lemmas 7.3–7.4) was proposed by Gemini 4 Neon in a brainstorm and checked
 independently and reviewed this release separately before publication. For v1.3: the Lean proof of Theorem 7
 (`FTDihedral.lean`) was written by a Claude Code agent; Fable proposed the band construction of §9.2 (for odd m and
 k² ≡ 1) and the observation of §8.7 in brainstorms, and refereed Theorem 9 in a fresh context; the rest of §9 is ours.
-The author directed the work and is responsible for it.
+For v1.3.1: the Lean proof of Theorem 8 (`FTPower.lean`) was written by a Claude Code agent. The author directed the work and is responsible for it.
 
 ## References
 
diff --git a/README.md b/README.md
index 6e26003..5176a8d 100644
--- a/README.md
+++ b/README.md
@@ -3,7 +3,18 @@
 Partial results on two open conjectures of Luc Gillibert about vertex-transitive graphs, **Fair Traversal** and
 **Geodesic Deletion**. Both conjectures remain open. The mathematics is in [`NOTE.md`](NOTE.md).
 
-**Version 1.3.0** adds:
+**Version 1.3.1** adds:
+- **Theorem 8, now Lean-checked** (`FTPower.lean`): Fair Traversal for every connected Cayley graph of every group
+  Γ(A, k, z) = A ∪ Aτ (A finite abelian, τaτ⁻¹ = ka, τ² = z, k² ≡ 1 modulo the exponent of A, kz = z) under condition
+  (O), k ≡ ±1 modulo the odd part of the exponent; corollaries for explicit models of the semidihedral and modular
+  2-groups (SD₁₆ and M₁₆ and all larger ones); and, with k = −1, the generalized dicyclic groups Dic(A, z) for
+  every finite abelian A (Corollary 7′, until now paper only for A not cyclic). The conclusion is #339's, word for
+  word (`Check.lean` §8).
+  **Still paper only and preliminary:** the sharper form of Theorem 8 (`NOTE.md` §8.7), Corollary 8′ for abstract
+  groups (the identification with some Γ(C, k, z) is not formalised), and **Theorem 9** (generalized Petersen graphs;
+  unchanged, not formalised). See `CHANGELOG.md`.
+
+**Version 1.3.0** added:
 - **Theorem 7, now Lean-checked** (`FTDihedral.lean`): Fair Traversal for every connected Cayley graph of every
   generalized dihedral group Dih(A) (A finite abelian), and of Mathlib's dicyclic groups `QuaternionGroup n` (the
   dicyclic and generalized quaternion groups). The conclusion is #339's, word for word. **Not covered in Lean:** the
@@ -32,7 +43,8 @@ Partial results on two open conjectures of Luc Gillibert about vertex-transitive
 Version 1.1.0 added Lean proofs of Theorems 2 and 3, and Theorem 4 (Geodesic Deletion in degree 4, paper proof).
 Versions: v1.0.0 doi:[10.5281/zenodo.24605478](https://doi.org/10.5281/zenodo.24605478), v1.1.0
 doi:[10.5281/zenodo.24612979](https://doi.org/10.5281/zenodo.24612979), v1.2.0
-doi:[10.5281/zenodo.24613935](https://doi.org/10.5281/zenodo.24613935); all versions (concept DOI)
+doi:[10.5281/zenodo.24613935](https://doi.org/10.5281/zenodo.24613935), v1.3.0
+doi:[10.5281/zenodo.24614389](https://doi.org/10.5281/zenodo.24614389); all versions (concept DOI)
 doi:[10.5281/zenodo.24605477](https://doi.org/10.5281/zenodo.24605477).
 
 ## 1. The conjectures
@@ -69,11 +81,11 @@ independent checks so far, to be read as less certain.
 | Theorem 3 (FT under □) | yes | yes | |
 | Theorem 4 (GD, 4-regular abelian) | yes | yes | |
 | Theorem 5 (GD, all finite abelian Cayley graphs) | yes | yes | |
-| Theorem 6 (GD+, any abelian group, \|S\| ≥ 6) | yes (degree-5 statements: paper) | yes | |
+| Theorem 6 (GD+, any abelian group, \|S\| ≥ 6) | yes (finite degree 5 included; infinite degree-5 statements: paper) | yes | |
 | Theorem 5′ (GD+, conjugation-closed S, \|S\| ≥ 8) | | yes | |
-| Theorem 7 (FT, generalized dihedral) and Corollary 7′ (dicyclic) | **yes, new in v1.3** (Dic(A, z) with A not cyclic: paper) | yes | |
-| Theorem 8, Corollary 8′ (FT, power-map extensions) | | yes | **yes** (sharper form §8.7: new in v1.3) |
-| Theorem 9 (FT, generalized Petersen graphs) | | yes | **yes, new in v1.3** |
+| Theorem 7 (FT, generalized dihedral) and Corollary 7′ (dicyclic) | **yes, new in v1.3** (Dic(A, z) for every A: v1.3.1, via Theorem 8 with k = −1) | yes | |
+| Theorem 8, Corollary 8′ (FT, power-map extensions) | **Theorem 8: yes, new in v1.3.1** (Corollary 8′: explicit semidihedral and modular models only) | yes | sharper form §8.7 and Corollary 8′ for abstract groups: **yes** |
+| Theorem 9 (FT, generalized Petersen graphs) | no (paper only) | yes | **yes, new in v1.3** |
 
 GD+ means: deleting the vertices of any geodesic (one-vertex geodesics included) leaves a connected, nonempty graph.
 For connected vertex-transitive graphs with at least 3 vertices it is the same as Geodesic Deletion (`NOTE.md` §3).
@@ -90,9 +102,9 @@ For connected vertex-transitive graphs with at least 3 vertices it is the same a
 | **Theorem 5** | Every connected Cayley graph of a finite abelian group with at least 3 vertices has GD+, so satisfies Geodesic Deletion (all degrees). | **checked** (new in v1.2): `GDAbelian.main_abelian_cayley`; `Check.lean`: `main_334_with_abelian_labelling`, `theorem5` | §6 |
 | **Theorem 6** | GD+ for every connected Cayley graph Cay(A, S) of any abelian group A, finite or infinite, with S finite and \|S\| ≥ 6. Degree 5 needs finiteness (ℤ × ℤ_2 is the only exception). | degree ≥ 6 **checked**: `GDAbelian.gd_abelian_card_ge_six`; `Check.lean`: `theorem6`, `int123_geodesicDeletion`; the finite degree-5 case is `gd_abelian_card_ge_five`; the infinite degree-5 statements and the ℤ × ℤ_2 example are paper only | §6 |
 | **Theorem 5′** | GD+ for Cay(Γ, S), Γ any group, S closed under conjugation with \|S\| ≥ 8 (e.g. Cay(S_n, transpositions), n ≥ 5). | — | §6.5 |
-| **Theorem 7**, **Corollary 7′** | Fair Traversal for every connected Cayley graph of a generalized dihedral group Dih(A) or a generalized dicyclic group Dic(A, z), A finite abelian (all dihedral groups Dih(ℤ_m), of order 2m, and the dicyclic and generalized quaternion groups). | **checked** (new in v1.3) for every Dih(A) and for Mathlib's `DihedralGroup n` and `QuaternionGroup n`: `FTDih.main_dih_cayley`, `main_dihedralGroup_cayley`, `main_quaternionGroup_cayley`; `Check.lean`: `main_339_with_dih_labelling`, `main_339_with_dihedralGroup_labelling`, `main_339_with_quaternionGroup_labelling`. Dic(A, z) with A not cyclic: not formalised | §7 (Lean: §7.8) |
-| **Theorem 8**, **Corollary 8′** (**preliminary**) | Fair Traversal for every connected Cayley graph of Γ = A ∪ Aτ, A finite abelian, with τaτ⁻¹ = ka, τ² = z, kz = z, k² ≡ 1 modulo the exponent of A and k ≡ ±1 modulo its odd part (condition (O)); so for every finite group of order 2^a·p^b with a cyclic subgroup of index 2. One independent referee (Fable) before the release review; checked again in that review. **Sharper form** (new in v1.3, preliminary): (O) only modulo the odd part of the exponent of A/⟨F − F⟩. | — | §8 (sharper form: §8.7) |
-| **Theorem 9** (**preliminary**, new in v1.3) | Fair Traversal for the generalized Petersen graphs GP(m, k) with k² ≡ 1 (mod m) (all Cayley GP graphs), with k² ≡ −1 (mod m) and m even, and for GP(10, 2). Open here: k² ≡ −1 with m odd, except nine graphs settled by computer (GP(5, 2), GP(13, 5), GP(17, 4), GP(25, 7), GP(29, 12), GP(37, 6), GP(41, 9), GP(61, 11), GP(85, 13)). One independent referee (Fable) before the release review. | — | §9 |
+| **Theorem 7**, **Corollary 7′** | Fair Traversal for every connected Cayley graph of a generalized dihedral group Dih(A) or a generalized dicyclic group Dic(A, z), A finite abelian (all dihedral groups Dih(ℤ_m), of order 2m, and the dicyclic and generalized quaternion groups). | **checked** (new in v1.3) for every Dih(A) and for Mathlib's `DihedralGroup n` and `QuaternionGroup n`: `FTDih.main_dih_cayley`, `main_dihedralGroup_cayley`, `main_quaternionGroup_cayley`; `Check.lean`: `main_339_with_dih_labelling`, `main_339_with_dihedralGroup_labelling`, `main_339_with_quaternionGroup_labelling`. Dic(A, z) for every finite abelian A (new in v1.3.1): the model Γ(A, −1, z) of Theorem 8, `Check.lean`: `main_339_with_dic_labelling` | §7 (Lean: §7.8, §8.8) |
+| **Theorem 8**, **Corollary 8′** | Fair Traversal for every connected Cayley graph of Γ = A ∪ Aτ, A finite abelian, with τaτ⁻¹ = ka, τ² = z, kz = z, k² ≡ 1 modulo the exponent of A and k ≡ ±1 modulo its odd part (condition (O)); so for every finite group of order 2^a·p^b with a cyclic subgroup of index 2. Refereed by Fable, then by Astra 6.2 and Gemini 4 Neon in the v1.2 release review. **Sharper form** (v1.3, **preliminary**, paper): (O) only modulo the odd part of the exponent of A/⟨F − F⟩. | Theorem 8 **checked** (new in v1.3.1): `FTDih.main_pow_cayley`, `ft_pow`; corollaries `main_semidihedral_cayley`, `main_modular_cayley` (explicit models Γ(ℤ_{2^(n+2)}, 2^(n+1) ∓ 1, 0)); `Check.lean`: `main_339_with_pow_labelling`, `main_339_with_semidihedral_labelling`, `main_339_with_modular_labelling`. Not formalised: the sharper form, Corollary 8′ for abstract groups | §8 (sharper form: §8.7; Lean: §8.8) |
+| **Theorem 9** (**preliminary, paper only**, new in v1.3) | Fair Traversal for the generalized Petersen graphs GP(m, k) with k² ≡ 1 (mod m) (all Cayley GP graphs), with k² ≡ −1 (mod m) and m even, and for GP(10, 2). Open here: k² ≡ −1 with m odd, except nine graphs settled by computer (GP(5, 2), GP(13, 5), GP(17, 4), GP(25, 7), GP(29, 12), GP(37, 6), GP(41, 9), GP(61, 11), GP(85, 13)). One independent referee (Fable) before the release review. | — | §9 |
 
 The Lean theorems of Theorems 1–3, 5 and 6 are restated in `Check.lean` with Gillibert's own Left to Solve
 definitions (#334 and #339), copied verbatim. `GDProduct.lean` also contains two #334-shaped versions of Theorem 2,
@@ -125,8 +137,8 @@ runs the same argument with side 1 carrying k·R, using "alternating snakes" thr
 vertex-transitive group of automorphisms with two edge orbits, rim edges and spokes. Averaging over it, a mixture of
 Hamiltonian paths is fair iff its mean number of spokes is (2m − 1)/3; a path with one spoke exists, so it suffices to
 find one Hamiltonian path with at least (2m − 1)/3 spokes. With d = gcd(k + 1, m) ≥ 2 (replace k by −k if needed),
-rows x mod d split the graph into "bands" of two rows (and one of three if d is odd), each traversed by a cycle in
-which every other edge is a spoke; chaining the bands gives a Hamiltonian path with m or (d − 1)m/d ≥ 2m/3 spokes.
+rows x mod d split the graph into "bands" of two rows (and one of three if d is odd), each traversed by a cycle
+(every other edge a spoke in the two-row bands; 2p spokes among 6p edges in the three-row band); chaining the bands gives a Hamiltonian path with m or (d − 1)m/d ≥ 2m/3 spokes.
 GP(10, 2) is edge-transitive. For k² ≡ −1 and m odd no band exists.
 
 **Proof idea for Theorem 4.** A 4-regular abelian Cayley graph without involutions in S is ℤ²/Λ with the grid
@@ -154,7 +166,7 @@ product rule; the product rule is our Theorem 2, public earlier the same day in
 20:49 UTC), and #13005 appears to be independent work. Left to Solve PR #14143 (@amcolex, opened 23:16 UTC; CI queued when we checked) gives a Lean
 proof of Geodesic Deletion for all finite abelian Cayley graphs by a different method, with a reduction of the
 general conjecture to the remaining cases. It is independent of and concurrent with our Theorem 5, whose Lean proof
-first compiled at about 23:15 UTC but was not public until this release; #14143 is the earliest public claim of that
+first compiled at about 23:15 UTC but was not public until v1.2.0; #14143 is the earliest public claim of that
 case that we located. Details in `NOTE.md` §12.
 
 ## 3. How to check
@@ -165,11 +177,12 @@ Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4
 
 ```
 lake exe cache get   # downloads the compiled Mathlib (several GB)
-lake build           # builds FTAbelian.lean, GDProduct.lean, FTProduct.lean, GDAbelian.lean, FTDihedral.lean and Check.lean
+lake build           # builds FTAbelian.lean, GDProduct.lean, FTProduct.lean, GDAbelian.lean, FTDihedral.lean,
+                     # FTPower.lean and Check.lean
 ```
 
 The build prints `#print axioms` for each main theorem; each must report only
-`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of the five proof modules and `Check.lean`, and a
+`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of the six proof modules and `Check.lean`, and a
 scan for `sorry`, `admit`, `axiom`, `native_decide` and similar escape hatches (no active occurrence in any build
 target; the textual matches are inside comments).
 
@@ -194,7 +207,7 @@ arithmetic (`exp6.py`) and the dicyclic edge-set identity (`exp8.py`); for Theor
 families and the blend for random power-map extensions (`run_t8.py`, `blend_t8.py`) and nested realisability
 (`test1.py`, `test2.py`). The commands and outputs are listed in `NOTE.md` §7.6 and §8.6. All are sanity checks,
 not part of the proofs. (Run them from inside their directories.) For Theorem 9, `code/gp/gp_band.py 400` builds
-and checks the band path for all 1,742 pairs (m, k) with 3 ≤ m < 400 in the proved cases (`gp_band.out`), and
+and checks the band path for all 1,742 pairs (m, k) with 3 ≤ m < 400 in the two congruence families of the proof (`gp_band.out`; GP(10, 2) is handled by edge-transitivity), and
 `code/gp/gp_odd.py` finds and checks the paths that settle the nine graphs with k² ≡ −1 and m odd (`gp_odd.out`);
 both take seconds and need only the Python standard library (`NOTE.md` §9.5).
 
@@ -269,9 +282,31 @@ both take seconds and need only the Python standard library (`NOTE.md` §9.5).
 
   `Dih A` is A ⋊ ⟨τ⟩ (τaτ = −a) on A × Bool; `main_dihedralGroup_cayley n` and `main_quaternionGroup_cayley n` state
   the same with a labelling by Mathlib's `DihedralGroup n` or `QuaternionGroup n`. It imports `FTAbelian.lean` for
-  Weber's lemma. The generalized dicyclic groups Dic(A, z) with A not cyclic are not covered.
-- **`Check.lean`** restates the results without using the definitions of the proof files (two displayed
-  exceptions: `GDProduct.hammingGraph` and `FTDih.Dih`). It copies #339's
+  Weber's lemma. The generalized dicyclic groups Dic(A, z) with A not cyclic are not covered by this file (they are
+  by `FTPower.lean`, below).
+- **`FTPower.lean`** (1,524 lines, new in v1.3.1) proves Theorem 8 (`NOTE.md` §8.8):
+
+  ```lean
+  theorem FTDih.main_pow_cayley :
+      ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
+        G.Connected →
+        (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
+          (∀ a : A, k • k • a = a) ∧ k • z = z ∧
+          (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
+          ∃ (e : V ≃ Pw A k z) (S : Finset (Pw A k z)), ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
+        2 ≤ Fintype.card V →
+        ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
+          ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
+            (∀ i, (P i).IsHamiltonian) ∧
+            ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
+  ```
+
+  `Pw A k z` is Γ(A, k, z) on A × Bool (τ = ⟨0, 1⟩); the three hypotheses are k² ≡ 1 on A, kz = z and (O).
+  `main_semidihedral_cayley n` and `main_modular_cayley n` cover the models of order 2^(n+3) (the semidihedral and
+  modular groups for n ≥ 1; ℤ_4 × ℤ_2 and D_8 for n = 0); with k = −1 the model is Dic(A, z).
+  It imports `FTDihedral.lean`. The sharper form (§8.7) and Corollary 8′ for abstract groups are not covered.
+- **`Check.lean`** restates the results without using the definitions of the proof files (three displayed
+  exceptions: `GDProduct.hammingGraph`, `FTDih.Dih` and `FTDih.Pw`, whose multiplications are displayed). It copies #339's
   `IsVertexTransitive` and conclusion (`FairFamily`) and #334's conclusion (`GeodesicDeletion`) verbatim, checks by
   `Iff.rfl` that `GDPlus` and `FTConcl` are these definitions, and proves
   - `main_339_with_abelian_labelling`: #339's statement with all of its hypotheses kept and the labelling added;
@@ -290,9 +325,13 @@ both take seconds and need only the Python standard library (`NOTE.md` §9.5).
     `main_339_with_dih_labelling` (new in v1.3): #339's statement with all of its hypotheses kept and a labelling by
     `DihedralGroup n`, `QuaternionGroup n` or `Dih A` added, elaborator checks of the `FTDih` types, and non-vacuity on
     the complete graphs of D_3 and Q_8;
+  - `main_339_with_pow_labelling`, `main_339_with_semidihedral_labelling` and `main_339_with_modular_labelling` (new
+    in v1.3.1): #339's statement with all of its hypotheses kept and a labelling by `Pw A k z` (with (O)) or by the
+    semidihedral or modular model added, `main_339_with_dic_labelling` for Dic(A, z), an elaborator check of `FTDih.main_pow_cayley`'s type, the multiplication
+    and inverse of `Pw A k z` checked by `rfl`, and the defining relations of the SD₃₂ model checked by `decide`;
   - and it prints the axioms of every main theorem.
 
-**Not formalised:** Theorems 1′, 5′, 8 and 9, Corollary 7′ for Dic(A, z) with A not cyclic, the degree-5 statements
+**Not formalised:** Theorems 1′, 5′ and 9, the sharper form of Theorem 8, Corollary 8′ for abstract groups, the infinite degree-5 statements
 of Theorem 6, Corollary 2.2, and the lattice proof of Theorem 4 (paper proofs in `NOTE.md`). This is not a Left to Solve submission, because the Left to Solve
 statements are the full conjectures.
 
@@ -312,7 +351,7 @@ the groups of Theorems 7 and 8 are known, Witte 1982, and the dicyclic-to-dihedr
 Theorem 8 has had only a recency check.
 
 For v1.3 (28 November 2026): Theorem 9 and the sharper form of Theorem 8 have had only a recency check (Left to Solve
-PRs, GitHub, Zenodo); the vertex-transitive and Cayley classifications of generalized Petersen graphs are known
+PRs, GitHub, Zenodo; repeated for v1.3.1 on 28 November 2026); the vertex-transitive and Cayley classifications of generalized Petersen graphs are known
 (Frucht–Graver–Watkins 1971, Nedela–Škoviera 1995) and are cited, not reproved.
 
 ## 6. Contents
@@ -325,6 +364,8 @@ PRs, GitHub, Zenodo); the vertex-transitive and Cayley classifications of genera
 | `FTProduct.lean` | the Lean proof of Theorem 3 |
 | `GDAbelian.lean` | the Lean proof of Theorems 4 (second proof), 5 and 6 (degree ≥ 6) |
 | `FTDihedral.lean` | the Lean proof of Theorem 7 (generalized dihedral groups; dihedral and dicyclic groups of Mathlib) |
+| `FTPower.lean` | the Lean proof of Theorem 8 (power-map extensions Γ(A, k, z); semidihedral and modular models) |
+| `CHANGELOG.md` | what changed in each version |
 | `Check.lean` | the independent restatement and the axiom report |
 | `BUILD-LOG.txt` | a from-scratch build on the pinned toolchain |
 | `code/` | exact-arithmetic checks of Theorem 1's construction, and the search behind the non-normal examples (not needed for the proofs) |
@@ -344,14 +385,16 @@ PRs, GitHub, Zenodo); the vertex-transitive and Cayley classifications of genera
   and 5′ and the proof of Theorem 8 are ours; the proof of Theorem 7 was proposed by Gemini 4 Neon in a brainstorm
   and checked and written out by us; Fable refereed Theorems 5–8 inside the project and found the ℤ × ℤ_2 example.
   Astra 6.2 (OpenAI) and Gemini 4 Neon refereed the mathematics (v1.0, Theorem 4, and Theorems 5–7) independently, and reviewed
-  each release separately before publication (`reviews/`); in those reviews they also supplied the two non-normal examples and the proof for
+  releases v1.0.0–v1.2.0 separately before publication (`reviews/`; v1.3.0 had one referee, Fable; v1.3.1 was
+  reviewed by Astra 6.2); in those reviews they also supplied the two non-normal examples and the proof for
   Petersen □ C_m in `NOTE.md`. For v1.3, the Lean proof of Theorem 7 was written by a Claude Code agent; Fable proposed
   the band construction of Theorem 9 and the sharper form of Theorem 8 in brainstorms and refereed Theorem 9; the rest
-  of Theorem 9 is ours. The author directed the work and is responsible for it.
+  of Theorem 9 is ours. For v1.3.1, the Lean proof of Theorem 8 was written by a Claude Code agent. The author directed
+  the work and is responsible for it.
 - **Credit:** the conjectures and their Lean statements are Luc Gillibert's.
 - **License:** Apache License 2.0 (`LICENSE`) for the code and text in this repository. The conjecture statements
   quoted in `NOTE.md`, and the definitions and statement text copied from the Left to Solve statements into
-  `FTAbelian.lean`, `GDProduct.lean`, `FTProduct.lean`, `GDAbelian.lean`, `FTDihedral.lean` and `Check.lean`, are Gillibert's and are reproduced for
+  `FTAbelian.lean`, `GDProduct.lean`, `FTProduct.lean`, `GDAbelian.lean`, `FTDihedral.lean`, `FTPower.lean` and `Check.lean`, are Gillibert's and are reproduced for
   reference only; they are not covered by this license.
 
 To cite, see `CITATION.cff`.
diff --git a/REVIEW-RESPONSES.md b/REVIEW-RESPONSES.md
index 706b88d..980da4f 100644
--- a/REVIEW-RESPONSES.md
+++ b/REVIEW-RESPONSES.md
@@ -258,4 +258,24 @@ as stated, with seven minor or cosmetic issues and a list of computational claim
 | 8.7 | Notation (k used twice) and scope of the credit line. | Multiplicity renamed μ; the end of §9.3 says that Fair Traversal follows from the band path only with the group of §9.1, i.e. for k² ≡ ±1; "used by neither" dropped. |
 | 8.8 | Computational claims unverified by the referee. | `code/gp/gp_band.py 400` rerun for v1.3 (1,742 pairs, all pass); `code/gp/gp_odd.py` written for v1.3 and run (nine certificates, each re-checked independently in the script). The non-existence of alternating sequences for (17, 4), (29, 12), (37, 6), (53, 23) rests on our exhaustive searches and is not used. |
 
-The Astra 6.2 and Gemini 4 Neon reviews of Theorem 9 and of the sharper form of Theorem 8 (§8.7) follow in round 9.
+Independent Astra 6.2 and Gemini 4 Neon reviews of Theorem 9 and of the sharper form of Theorem 8 (§8.7) had not been
+obtained when v1.3.0 was published (publish-early rule, one referee); both remain labelled preliminary. Round 9 is the
+review of v1.3.1, which does not change them.
+
+## Round 9: pre-publication review of v1.3.1 (Theorem 8 in Lean)
+
+Reviewer: Astra 6.2 (gpt-6.2-astra, read-only, reasoning effort high), on the v1.3.0 → v1.3.1 delta in a local clone
+(`reviews/prepub-v1.3.1-astra-6.2.md`). **Verdict: OK after fixes**; no soundness blocker. Items 1–3, 5, 7, 8 and 10
+were "ok" (statement faithful, (O) equivalent to the paper's congruence, `Pw` is Γ(A, k, z), hypotheses satisfiable,
+no escape hatch, fresh build verified against the hashes). A Gemini 4 Neon review of v1.3.1 was not run.
+
+| # | Finding | Response |
+|---|---|---|
+| 9.4 | The semidihedral/modular names need n ≥ 1 (n = 0 gives ℤ_4 × ℤ_2 and D_8). | **Fixed** in `FTPower.lean` and `Check.lean` docstrings, NOTE.md §8.8, README, CHANGELOG; the Lean statements (all n) are unchanged. |
+| 9.6 | The SD₃₂ check verifies relations only; no end-to-end graph example; "presentation" overstated. | **Fixed (wording):** "defining relations" throughout; §8.8 says there is no end-to-end Lean graph example. Not added in Lean. |
+| 9.9 | Dic(A, z) for non-cyclic A is covered by `Pw A (-1) z`; "paper only" is now misleading. | **Fixed:** new `Check.lean` theorem `main_339_with_dic_labelling` (z + z = 0, ε = −1); status tables, §7.8, §8.8, §11, README, CHANGELOG and metadata updated. |
+| 9.10 | Stale "Theorem 8 (preliminary)" in §7; CHANGELOG wording for odd m. | **Fixed.** The v1.3.0 paragraphs are kept as history. |
+| 9.11 | `.zenodo.json` `isNewVersionOf` pointed at v1.2.0. | **Fixed** (10.5281/zenodo.24614389, v1.3.0). |
+| 9.12 | "Reviewed each release" exceeds the archived reviews; "not public until this release" should name v1.2.0. | **Fixed** in README, NOTE.md, CITATION.cff and `.zenodo.json`: reviews dated to v1.0.0–v1.2.0, v1.3.0 (Fable only) and v1.3.1 (Astra). The v1.3.1 recency check is author-reported (Left to Solve PRs, GitHub, Zenodo, 28 Nov 2026). |
+| 9.13 | Precision: header "each conclusion" includes `pw_relations`; Lean Lemma A assumes q ∣ k² − 1; "Lemma 0"; "two displayed exceptions"; degree-5 blanket; band summary; 1,742-pair scope. | **Fixed** (all seven). |
+
diff --git a/lakefile.toml b/lakefile.toml
index 8c90af6..169c10c 100644
--- a/lakefile.toml
+++ b/lakefile.toml
@@ -1,5 +1,5 @@
 name = "ftabelian"
-defaultTargets = ["FTAbelian", "GDProduct", "FTProduct", "GDAbelian", "FTDihedral", "Check"]
+defaultTargets = ["FTAbelian", "GDProduct", "FTProduct", "GDAbelian", "FTDihedral", "FTPower", "Check"]
 
 # Mathlib is pinned to one commit (the v4.33.1 release, the version used by Left to Solve CI);
 # lean-toolchain names the matching Lean.
@@ -23,5 +23,8 @@ name = "GDAbelian"
 [[lean_lib]]
 name = "FTDihedral"
 
+[[lean_lib]]
+name = "FTPower"
+
 [[lean_lib]]
 name = "Check"
===== .zenodo.json (new) =====
{
  "title": "Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)",
  "upload_type": "software",
  "version": "1.3.1",
  "creators": [
    {
      "name": "Kao, Ming-Chih",
      "affiliation": "Stanford University"
    }
  ],
  "description": "Partial results on two open conjectures of Luc Gillibert (with GPT 6 Astra, notes of 17 November 2026, github.com/Gillibert/ConjecturesGillibert) about finite connected vertex-transitive graphs. Fair Traversal: every such graph with at least two vertices has a nonempty finite multiset of Hamiltonian paths in which every edge occurs equally often. Geodesic Deletion: for such a graph with at least three vertices, deleting the vertex set of any geodesic leaves a connected graph. Version 1.3.1 adds: Theorem 8 is now Lean-checked (Lean 4 / Mathlib, FTPower.lean): Fair Traversal for every connected Cayley graph of every group Gamma(A, k, z) = A u A tau (A finite abelian, tau a tau^-1 = ka, tau^2 = z, k^2 = 1 mod the exponent of A, kz = z) under condition (O), k = +-1 modulo the odd part of the exponent, with corollaries for explicit models of the semidihedral and modular 2-groups and, with k = -1, for the generalized dicyclic groups Dic(A, z) for every finite abelian A (Corollary 7'); the Lean theorem is the Left to Solve statement of Fair Traversal (PR #339) with a group labelling in place of vertex-transitivity and the same conclusion word for word. Still paper only and PRELIMINARY: the sharper form of Theorem 8, Corollary 8' for abstract groups, and Theorem 9 (generalized Petersen graphs). Version 1.3.0 added: Theorem 7 is now Lean-checked (Lean 4 / Mathlib, FTDihedral.lean) for every generalized dihedral group Dih(A), A finite abelian, and for Mathlib's dicyclic groups (QuaternionGroup n, including the generalized quaternion groups); the Lean theorems are the Left to Solve statement of Fair Traversal (PR #339) with a group labelling in place of vertex-transitivity and the same conclusion word for word; the generalized dicyclic groups Dic(A, z) with A not cyclic remain paper only. A sharper form of Theorem 8 (PRELIMINARY, paper): condition (O) is needed only modulo the odd part of the exponent of A/<F - F>, where F tau is the set of generators outside A. Theorem 9 (PRELIMINARY, paper, one independent referee before the release review): Fair Traversal holds for the generalized Petersen graphs GP(m, k) with k^2 = 1 mod m (all Cayley generalized Petersen graphs, by Nedela-Skoviera 1995), with k^2 = -1 mod m and m even, and for GP(10, 2); the proof reduces fairness to a Hamiltonian path with at least (2m - 1)/3 spokes and builds one from 'band' cycles (construction due to Fable); the remaining vertex-transitive case (Frucht-Graver-Watkins 1971), k^2 = -1 mod m with m odd, is open here except for nine graphs settled by computer (GP(5,2), GP(13,5), GP(17,4), GP(25,7), GP(29,12), GP(37,6), GP(41,9), GP(61,11), GP(85,13)). A computer check builds the band path for all 1,742 pairs (m, k) with m < 400 in the proved cases. Version 1.2.0 added: Theorem 5 (Lean-checked): Geodesic Deletion holds for every connected Cayley graph of a finite abelian group with at least three vertices, all degrees; the Lean theorem is the Left to Solve statement of
  "license": "Apache-2.0",
  "related_identifiers": [
    {
      "identifier": "https://github.com/Gillibert/ConjecturesGillibert",
      "relation": "isSupplementTo",
      "scheme": "url"
    },
    {
      "identifier": "10.5281/zenodo.24598314",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1017/CBO9780511528446.008",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1007/BF01433466",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0095-8956(89)90040-3",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1109/12.42131",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1145/321832.321838",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1109/TC.1987.1676963",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1006/jagm.1993.1011",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0734-189X(89)90147-3",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/S0021-9800(70)80005-9",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1002/jgt.3190080406",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0012-365X(82)90174-1",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/j.amc.2019.124967",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/j.ejc.2014.07.003",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1007/BF02579330",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1002/jgt.20521",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.5281/zenodo.24605478",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.5281/zenodo.24612979",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/14143",
      "relation": "references",
      "scheme": "url"
    },
    {
      "identifier": "https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/13005",
      "relation": "references",
      "scheme": "url"
    },
    {
      "identifier": "10.5281/zenodo.24614389",
      "relation": "isNewVersionOf",
      "scheme": "doi"
    },
    {
      "identifier": "10.1017/S0305004100049811",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1002/jgt.3190190102",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0095-8956(83)90042-4",
      "relation": "references",
      "scheme": "doi"
    }
  ],
  "publication_date": "2026-11-28"
}
===== FTPower.lean: header (lines 1-40) =====
import Mathlib
import FTDihedral

/-!
# Theorem 8 (Lean): Fair Traversal for Cayley graphs of the index-2 extensions Γ(A, k, z)

New in v1.3.1. `Γ(A, k, z) = A ∪ Aτ` with `A` finite abelian, `τ a τ⁻¹ = k a`, `τ² = z`, where
`k • k • a = a` for all `a` and `k • z = z`; modelled as `FTDih.Pw A k z` (data `A × Bool`). Main theorems
(namespace `FTDih`); the conclusion of each Fair Traversal theorem below is the conclusion of the Left to Solve
statement of Fair Traversal (#339), word for word (up to the name of the bound multiplicity):

* `ft_pow`: Fair Traversal for every connected Cayley graph `Cay(Γ(A, k, z), S)` under condition (O):
  `∃ ε = ±1, ∀ a : A, Odd (addOrderOf a) → k • a = ε • a` (k ≡ ε modulo the odd part of exp A);
* `main_pow_cayley`: the #339 form (a labelling `V ≃ Pw A k z`, `u ~ v ↔ (e u)⁻¹ * e v ∈ S`);
* `main_semidihedral_cayley n`, `main_modular_cayley n`: the models `Γ(ℤ_{2^(n+2)}, 2^(n+1) ∓ 1, 0)` of order
  `2^(n+3)`, for which (O) is automatic (`O_of_two_group`); for `n ≥ 1` these are the semidihedral and modular
  groups (`n = 1`: SD₁₆, M₁₆); for `n = 0` they are `C₄ × C₂` and the dihedral group of order 8;
* `pw_relations` (an algebraic lemma, not a Fair Traversal theorem): the defining relations
  `ρ^(2^(n+2)) = 1`, `τ² = 1`, `τ ρ τ⁻¹ = ρ^k` hold in these models.

Not covered in Lean: the sharper form of Theorem 8 (NOTE.md §8.7) and Corollary 8′ for abstract groups
(it would need: every group of order 2^a p^b with a cyclic subgroup of index 2 is isomorphic to some
Γ(C, k, z)); only the explicit models are covered.

This file uses `FTDihedral.lean` (Theorem 7: the dihedral game `vD`, the inequalities, the realisation
steps) and, through it, `FTAbelian.lean` (Weber's lemma). In the authors' workspace it was compiled as one
4,894-line file (`FTPowerAll.lean`) containing verbatim copies of `FTAbelian.lean` and of the Theorem 7
modules except `DihExtra`; here those copies are replaced by `import FTDihedral`, and nothing else is changed.
-/
-- ===== FTPowerBase.lean =====

/-!
# Theorem 8 (FT-POWER.md): the groups Γ(A, k, z)

`Pw A k z = A × Bool` with `(a,0)(b,0) = (a+b,0)`, `(a,0)(b,1) = (a+b,1)`, `(a,1)(b,0) = (a+k•b,1)`,
`(a,1)(b,1) = (a+k•b+z,0)`; a group when `k•k•a = a` for all `a` and `k•z = z` (Fact instances).
`toD : Pw A k z ≃ Dih A` is the identity on the underlying data; vertex sets, the game `vD` and
the inequalities are taken from the Dih development through it.
-/

===== FTPower.lean: group definition (lines 41-125) =====
open Finset

namespace FTDih

@[ext] structure Pw (A : Type) (k : ℤ) (z : A) where
  r : A
  s : Bool
deriving DecidableEq

section PwGroup
variable {A : Type} [AddCommGroup A] {k : ℤ} {z : A}

/-- `tw false b = b`, `tw true b = k • b` -/
def tw (k : ℤ) : Bool → A → A
  | false, b => b
  | true, b => k • b

/-- the `z`-correction -/
def zc (z : A) : Bool → Bool → A
  | true, true => z
  | _, _ => 0

@[simp] lemma tw_false (b : A) : tw k false b = b := rfl
@[simp] lemma tw_true (b : A) : tw k true b = k • b := rfl
@[simp] lemma zc_tt : zc z true true = z := rfl
@[simp] lemma zc_f (j : Bool) : zc z false j = 0 := rfl
@[simp] lemma zc_tf : zc z true false = 0 := rfl

instance : Mul (Pw A k z) := ⟨fun x y => ⟨x.r + tw k x.s y.r + zc z x.s y.s, xor x.s y.s⟩⟩
instance : One (Pw A k z) := ⟨⟨0, false⟩⟩
/-- inverse -/
def pinv (k : ℤ) (z : A) : Pw A k z → Pw A k z
  | ⟨a, false⟩ => ⟨-a, false⟩
  | ⟨a, true⟩ => ⟨-(k • a) - z, true⟩

instance : _root_.Inv (Pw A k z) := ⟨pinv k z⟩

lemma pmk_mul (a b : A) (i j : Bool) :
    (⟨a, i⟩ : Pw A k z) * ⟨b, j⟩ = ⟨a + tw k i b + zc z i j, xor i j⟩ := rfl
@[simp] lemma pone_r : (1 : Pw A k z).r = 0 := rfl
@[simp] lemma pone_s : (1 : Pw A k z).s = false := rfl

variable [hk : Fact (∀ a : A, k • k • a = a)] [hz : Fact (k • z = z)]

include hk in
lemma kk (a : A) : k • k • a = a := hk.out a

include hz in
lemma kz : k • z = z := hz.out

instance : Group (Pw A k z) where
  mul := (· * ·)
  one := 1
  inv := (·⁻¹)
  mul_assoc x y w := by
    rcases x with ⟨a, i⟩; rcases y with ⟨b, j⟩; rcases w with ⟨c, l⟩
    show (⟨a, i⟩ * ⟨b, j⟩ : Pw A k z) * ⟨c, l⟩ = ⟨a, i⟩ * (⟨b, j⟩ * ⟨c, l⟩)
    simp only [pmk_mul]
    ext
    · cases i <;> cases j <;> cases l <;>
        simp [tw, zc, smul_add, kk, kz (z := z)] <;> abel
    · cases i <;> cases j <;> cases l <;> rfl
  one_mul x := by
    rcases x with ⟨a, i⟩
    show (⟨0, false⟩ * ⟨a, i⟩ : Pw A k z) = ⟨a, i⟩
    simp [pmk_mul]
  mul_one x := by
    rcases x with ⟨a, i⟩
    show (⟨a, i⟩ * ⟨0, false⟩ : Pw A k z) = ⟨a, i⟩
    cases i <;> simp [pmk_mul, tw, zc]
  inv_mul_cancel x := by
    rcases x with ⟨a, i⟩
    cases i
    · show (⟨-a, false⟩ * ⟨a, false⟩ : Pw A k z) = ⟨0, false⟩
      simp [pmk_mul]
    · show (⟨-(k • a) - z, true⟩ * ⟨a, true⟩ : Pw A k z) = ⟨0, false⟩
      simp only [pmk_mul, tw_true, zc_tt]
      ext
      · show -(k • a) - z + k • a + z = 0
        abel
      · rfl

/-- rotation -/
def prot (a : A) : Pw A k z := ⟨a, false⟩
/-- reflection -/
===== FTPower.lean: all declaration lines =====
54:def tw (k : ℤ) : Bool → A → A
59:def zc (z : A) : Bool → Bool → A
69:instance : Mul (Pw A k z) := ⟨fun x y => ⟨x.r + tw k x.s y.r + zc z x.s y.s, xor x.s y.s⟩⟩
70:instance : One (Pw A k z) := ⟨⟨0, false⟩⟩
72:def pinv (k : ℤ) (z : A) : Pw A k z → Pw A k z
76:instance : _root_.Inv (Pw A k z) := ⟨pinv k z⟩
78:lemma pmk_mul (a b : A) (i j : Bool) :
86:lemma kk (a : A) : k • k • a = a := hk.out a
89:lemma kz : k • z = z := hz.out
91:instance : Group (Pw A k z) where
124:def prot (a : A) : Pw A k z := ⟨a, false⟩
126:def pref (b : A) : Pw A k z := ⟨b, true⟩
137:lemma prot_mul_prot (a b : A) : (prot a : Pw A k z) * prot b = prot (a + b) := by
139:lemma prot_mul_pref (a b : A) : (prot a : Pw A k z) * pref b = pref (a + b) := by
141:lemma pref_mul_prot (a b : A) : (pref a : Pw A k z) * prot b = pref (a + k • b) := by
143:lemma pref_mul_pref (a b : A) : (pref a : Pw A k z) * pref b = prot (a + k • b + z) := by
145:lemma prot_inv (a : A) : (prot a : Pw A k z)⁻¹ = prot (-a) := rfl
146:lemma pref_inv (a : A) : (pref a : Pw A k z)⁻¹ = pref (-(k • a) - z) := rfl
148:lemma prot_injective : Function.Injective (prot : A → Pw A k z) := fun a b h => by
151:lemma peq_rot_or_ref (x : Pw A k z) : x = prot x.r ∨ x = pref x.r := by
155:lemma prot_pow (a : A) (n : ℕ) : (prot a : Pw A k z) ^ n = prot (n • a) := by
161:lemma pref_conj (w c : A) : (pref w : Pw A k z) * prot c * (pref w)⁻¹ = prot (k • c) := by
167:lemma pref_mul_pref_inv (w b : A) : (pref w : Pw A k z) * (pref b)⁻¹ = prot (w - b) := by
173:lemma k_mem (K : AddSubgroup A) (a : A) (ha : a ∈ K) : k • a ∈ K := zsmul_mem ha k
176:lemma k_mem_iff (K : AddSubgroup A) (a : A) : k • a ∈ K ↔ a ∈ K := by
182:def toD : Pw A k z ≃ Dih A :=
199:lemma toD_rot_mul (c : A) (x : Pw A k z) : toD (prot c * x) = rot c * toD x := by
205:instance [Fintype A] : Fintype (Pw A k z) := Fintype.ofEquiv (Dih A) toD.symm
208:lemma card_pw [Fintype A] : Fintype.card (Pw A k z) = Fintype.card (Dih A) :=
216:lemma pc_single_g (d s : Γ) : (pc d [s] : ℚ) =
230:def gsn (ds : List Γ) (jn : ℕ → Γ) : ℕ → List Γ
235:def gbase (e : Γ) (jn : ℕ → Γ) : ℕ → Γ
239:lemma gsn_spec (ds : List Γ) (jn : ℕ → Γ) (t : ℕ) :
278:lemma pc_gsn (d : Γ) (ds : List Γ) (jn : ℕ → Γ) (c : Γ) (hc : ∀ t, pc d [jn t] = pc d [c])
288:lemma mem_gsn {S : Finset Γ} (hinv : ∀ s ∈ S, s⁻¹ ∈ S) (ds : List Γ) (hds : ∀ d ∈ ds, d ∈ S)
319:def IsAlt (k : ℤ) (q : ℕ) (c : ℕ → ℤ) : Prop :=
324:lemma eq_of_dvd_sub_lt (q t t' : ℕ) (ht : t < q) (ht' : t' < q)
329:lemma even_succ_div (m : ℕ) : (m + m + 1) / 2 = m ∧ (m + m + 1) % 2 = 1 ∧ (m + m) / 2 = m ∧
332:lemma odd_succ_div (m : ℕ) : (2 * m + 1 + 1) / 2 = m + 1 ∧ (2 * m + 1 + 1) % 2 = 0 ∧
336:def cA (k ε : ℤ) (t : ℕ) : ℤ := ((t / 2 : ℕ) : ℤ) * (ε * k + 1) + ((t % 2 : ℕ) : ℤ) * (ε * k)
338:lemma lemmaA_a (k ε : ℤ) (hε : ε = 1 ∨ ε = -1) (q : ℕ) (hq : (q : ℤ) ∣ k - ε) :
374:def cB (k : ℤ) (h : ℕ) (t : ℕ) : ℤ :=
378:lemma div_mod_succ (s h : ℕ) (hh : 0 < h) :
391:set_option maxHeartbeats 1000000 in
392:lemma lemmaA_b (k : ℤ) (q : ℕ) (hq0 : 0 < q) (hq : Even q) (hk : (q : ℤ) ∣ k * k - 1) :
538:lemma lemmaA (k : ℤ) (q : ℕ) (hq0 : 0 < q)
563:def Hq (k : ℤ) (q : ℕ) : Prop :=
570:lemma blocksC (hb : Bool) (K : AddSubgroup A) (b₁ δ : A) (c : ℕ → ℤ)
682:lemma blocksP (hb : Bool) (K : AddSubgroup A) (b₁ δ : A) (c : ℕ → ℤ)
710:def InvP (T : Finset (Dih A)) (b₁ : A) (ds : List (Pw A k z)) (γ : Dih A → ℚ) : Prop :=
715:lemma vD_eqP (T : Finset (Dih A)) (b₁ : A) (V : List (Pw A k z)) (hV : V.Nodup)
724:lemma single_toD (s : Dih A) (d : Pw A k z) (c : ℚ) :
729:lemma inv_updateP (T : Finset (Dih A)) (b₁ : A) (ds : List (Pw A k z)) (γ : Dih A → ℚ)
768:lemma prod_memP (ds : List (Pw A k z)) : ds.prod ∈ verts 1 ds := by
772:lemma peq_rot (x : Pw A k z) (h : x.s = false) : x = prot x.r := by
778:lemma peq_ref (x : Pw A k z) (h : x.s = true) : x = pref x.r := by
783:lemma natc_inj (q : ℕ) : ∀ t t', t < q → t' < q → (q : ℤ) ∣ ((t : ℤ)) - (t' : ℤ) → t = t' :=
787:lemma stepS3P (T : Finset (Dih A)) (b₁ : A) (ds : List (Pw A k z)) (γ : Dih A → ℚ)
821:lemma stepS2P (T : Finset (Dih A)) (b₁ : A) (ds : List (Pw A k z)) (γ : Dih A → ℚ)
857:lemma stepS1P (T : Finset (Dih A)) (b₁ : A) (ds : List (Pw A k z)) (γ : Dih A → ℚ)
917:lemma stepS4P (T : Finset (Dih A)) (b₁ : A) (ds : List (Pw A k z)) (γ : Dih A → ℚ)
1024:def SD : Finset (Dih A) := S.map (toD : Pw A k z ≃ Dih A).toEmbedding
1027:lemma mem_SD (x : Dih A) : x ∈ SD S ↔ toD.symm x ∈ S := by
1030:lemma inv_initP (b₁ : A) : InvP S ∅ b₁ [] 0 := by
1037:lemma phaseR1P (b₁ : A) : ∀ (L : List (Dih A)), (∀ x ∈ L, x ∈ SD S ∧ x.s = false) →
1059:lemma phaseFP (b₁ : A) : ∀ (L : List (Dih A)), (∀ x ∈ L, x ∈ SD S ∧ x.s = true) →
1082:lemma phaseR2P (hH : ∀ (K : AddSubgroup A) (r : A), Hq k (addOrderOf ((r : A ⧸ K))))
1108:lemma real_of_invP (b₁ : A) (ds : List (Pw A k z)) (γ : Dih A → ℚ) (h : InvP S (SD S) b₁ ds γ)
1126:lemma lR_specP (L : List (Dih A)) (hL : L.toFinset = SD S) :
1128:lemma lF_specP (L : List (Dih A)) (hL : L.toFinset = SD S) :
1133:theorem real1P (L : List (Dih A)) (hL : L.toFinset = SD S) (hF : ∃ x ∈ SD S, x.s = true)
1162:theorem real2P (hH : ∀ (K : AddSubgroup A) (r : A), Hq k (addOrderOf ((r : A ⧸ K))))
1198:lemma hH_of_O (hk : ∀ a : A, k • k • a = a)
1234:lemma O_of_two_group (n : ℕ) (hA : Fintype.card A = 2 ^ n) :
1252:lemma pt_closedP (S : Finset (Pw A k z)) (hinv : ∀ s ∈ S, s⁻¹ ∈ S) (b₁ : A)
1277:theorem ft_pow (hO : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a)
1409:theorem main_pow_cayley :
1428:lemma isVertexTransitive_of_pow_labelling {V : Type} (G : SimpleGraph V) (A : Type)
1453:instance neZero_two_pow (n : ℕ) : NeZero (2 ^ (n + 2)) := ⟨by positivity⟩
1456:def kSD (n : ℕ) : ℤ := 2 ^ (n + 1) - 1
1458:def kM (n : ℕ) : ℤ := 2 ^ (n + 1) + 1
1460:lemma kk_zmod (n : ℕ) (k : ℤ) (hk : ∃ c : ℤ, k * k = 1 + ((2 ^ (n + 2) : ℕ) : ℤ) * c)
1467:lemma kk_SD (n : ℕ) (a : ZMod (2 ^ (n + 2))) : kSD n • kSD n • a = a :=
1470:lemma kk_M (n : ℕ) (a : ZMod (2 ^ (n + 2))) : kM n • kM n • a = a :=
1474:lemma pw_relations (n : ℕ) (k : ℤ) [Fact (∀ a : ZMod (2 ^ (n + 2)), k • k • a = a)]
1488:theorem main_semidihedral_cayley (n : ℕ) :
1505:theorem main_modular_cayley (n : ℕ) :
===== FTPower.lean: lines 1190-1524 (O-lemmas, ft_pow, main theorems, corollaries) =====
  exact real_of_invP S b₁ ds3 _ h3 (hall b₁ hb₁S)

end Phases

section HO
variable {A : Type} [AddCommGroup A] [Fintype A] {k : ℤ}

/-- (O) gives the hypothesis of Lemma A for every block count -/
lemma hH_of_O (hk : ∀ a : A, k • k • a = a)
    (hO : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a)
    (K : AddSubgroup A) (r : A) : Hq k (addOrderOf ((r : A ⧸ K))) := by
  set q := addOrderOf ((r : A ⧸ K)) with hq
  have hqr : q • (r : A ⧸ K) = 0 := addOrderOf_nsmul_eq_zero _
  by_cases hq2 : Even q
  · right
    refine ⟨hq2, ?_⟩
    apply (addOrderOf_dvd_iff_zsmul_eq_zero).2
    rw [← QuotientAddGroup.mk_zsmul, sub_smul, one_smul, ← smul_smul, hk, sub_self,
      QuotientAddGroup.mk_zero]
  · left
    obtain ⟨ε, hε, hOε⟩ := hO
    refine ⟨ε, hε, ?_⟩
    have hqodd : Odd q := Nat.not_even_iff_odd.1 hq2
    obtain ⟨s, m', hm', hM⟩ := Nat.exists_eq_two_pow_mul_odd (addOrderOf_pos r).ne'
    have hodd : Odd (addOrderOf ((2 ^ s) • r)) := by
      apply Odd.of_dvd_nat hm'
      apply addOrderOf_dvd_of_nsmul_eq_zero
      rw [smul_smul, mul_comm, ← hM, addOrderOf_nsmul_eq_zero]
    have h1 := hOε _ hodd
    -- y = (k - ε) • r̄ has order dividing 2^s and q
    set y : A ⧸ K := (k - ε) • (r : A ⧸ K) with hy
    have hy1 : (2 ^ s) • y = 0 := by
      rw [hy, smul_comm, ← QuotientAddGroup.mk_nsmul, ← QuotientAddGroup.mk_zsmul, sub_smul, h1,
        sub_self, QuotientAddGroup.mk_zero]
    have hy2 : q • y = 0 := by rw [hy, smul_comm, hqr, smul_zero]
    have hd1 := addOrderOf_dvd_of_nsmul_eq_zero hy1
    have hd2 := addOrderOf_dvd_of_nsmul_eq_zero hy2
    have hcop : Nat.Coprime (2 ^ s) q := (Nat.coprime_two_left.2 hqodd).pow_left s
    have h3 : addOrderOf y ∣ 1 := by
      rw [← hcop.gcd_eq_one]; exact Nat.dvd_gcd hd1 hd2
    have hy0 : y = 0 := AddMonoid.addOrderOf_eq_one_iff.1 (Nat.dvd_one.1 h3)
    exact (addOrderOf_dvd_iff_zsmul_eq_zero).2 hy0

/-- (O) holds for 2-groups (with `ε = 1`) -/
lemma O_of_two_group (n : ℕ) (hA : Fintype.card A = 2 ^ n) :
    ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a := by
  refine ⟨1, Or.inl rfl, fun a ha => ?_⟩
  have h1 : addOrderOf a ∣ 2 ^ n := hA ▸ addOrderOf_dvd_card
  obtain ⟨i, -, hi⟩ := (Nat.dvd_prime_pow Nat.prime_two).1 h1
  have hi0 : i = 0 := by
    by_contra h0
    rw [hi] at ha
    exact (Nat.not_even_iff_odd.2 ha) ((Nat.even_pow' h0).2 even_two)
  rw [hi0, pow_zero] at hi
  rw [AddMonoid.addOrderOf_eq_one_iff.1 hi, smul_zero, smul_zero]

end HO

section Main
variable {A : Type} [AddCommGroup A] [Fintype A] [DecidableEq A] {k : ℤ} {z : A}
  [Fact (∀ a : A, k • k • a = a)] [Fact (k • z = z)]

lemma pt_closedP (S : Finset (Pw A k z)) (hinv : ∀ s ∈ S, s⁻¹ ∈ S) (b₁ : A)
    (hb₁ : ref b₁ ∈ SD S) (x s : Pw A k z) (hx : PT (SD S) b₁ (toD x)) (hs : s ∈ S) :
    PT (SD S) b₁ (toD (x * s)) := by
  have hR : hasRef (SD S) = true := hasRef_of_mem _ b₁ hb₁
  have hrot : ∀ c, prot c ∈ S → c ∈ KT (SD S) := fun c hc =>
    AddSubgroup.subset_closure (Or.inl (show rot c ∈ SD S by rw [mem_SD]; exact hc))
  have href : ∀ c, pref c ∈ S → c - b₁ ∈ KT (SD S) := fun c hc =>
    AddSubgroup.subset_closure (Or.inr ⟨c, (show ref c ∈ SD S by rw [mem_SD]; exact hc), b₁,
      hb₁, rfl⟩)
  rcases peq_rot_or_ref x with hx' | hx' <;> rcases peq_rot_or_ref s with hs' | hs' <;>
    rw [hx'] at hx <;> rw [hs'] at hs <;> rw [hx', hs']
  · rw [prot_mul_prot, toD_prot, pt_rot]; rw [toD_prot, pt_rot] at hx
    exact add_mem hx (hrot _ hs)
  · rw [prot_mul_pref, toD_pref, pt_ref]; rw [toD_prot, pt_rot] at hx
    exact ⟨hR, by rw [add_sub_assoc]; exact add_mem hx (href _ hs)⟩
  · rw [pref_mul_prot, toD_pref, pt_ref]; rw [toD_pref, pt_ref] at hx
    exact ⟨hR, by
      rw [show x.r + k • s.r - b₁ = (x.r - b₁) + k • s.r by abel]
      exact add_mem hx.2 (k_mem _ _ (hrot _ hs))⟩
  · rw [pref_mul_pref, toD_prot, pt_rot]; rw [toD_pref, pt_ref] at hx
    have hi := href _ (by have := hinv _ hs; rwa [pref_inv] at this)
    rw [show x.r + k • s.r + z = (x.r - b₁) - ((-(k • s.r) - z) - b₁) by abel]
    exact sub_mem hx.2 hi

/-- **Theorem 8.** Fair Traversal for every connected Cayley graph of `Γ(A, k, z)` under (O). -/
theorem ft_pow (hO : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a)
    (S : Finset (Pw A k z)) (G : SimpleGraph (Pw A k z))
    (hG : ∀ x y, G.Adj x y ↔ x⁻¹ * y ∈ S) (hc : G.Connected) :
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → Pw A k z) (P : ∀ i, G.Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' := by
  classical
  have hinv := inv_mem_of S G hG
  have hS1 := one_not_mem_of S G hG
  have hH : ∀ (K : AddSubgroup A) (r : A), Hq k (addOrderOf ((r : A ⧸ K))) :=
    hH_of_O (fun a => kk a) hO
  -- the Dih image
  have hS1D : (1 : Dih A) ∉ SD S := by
    rw [mem_SD]; exact hS1
  have hinvD : ∀ s ∈ SD S, s⁻¹ ∈ SD S := by
    intro s hs
    rcases eq_rot_or_ref s with h | h <;> rw [h] at hs ⊢
    · rw [rot_inv, mem_SD, toD_symm_rot]
      rw [mem_SD, toD_symm_rot] at hs
      have := hinv _ hs; rwa [prot_inv] at this
    · rw [ref_inv]; exact hs
  have hF : ∃ x ∈ SD S, x.s = true := by
    by_contra hno
    push_neg at hno
    have := all_of_connected S G hG hc (fun g => g.s = false) rfl (fun x s hx hs => by
      have := hno (toD s) (by rw [mem_SD]; simpa using hs)
      simp only [Bool.not_eq_true, toD_s] at this
      show (x * s).s = false
      rcases peq_rot_or_ref x with h1 | h1 <;> rcases peq_rot_or_ref s with h2 | h2
      · rw [h1, h2, prot_mul_prot]; rfl
      · rw [h2] at this; simp at this
      · rw [h1] at hx; simp at hx
      · rw [h2] at this; simp at this) (pref 0)
    simp at this
  obtain ⟨x0, hx0S, hx0s⟩ := hF
  have hx0 : x0 = ref x0.r := by
    rcases eq_rot_or_ref x0 with h | h
    · rw [h] at hx0s; exact absurd hx0s (by simp)
    · exact h
  set b₁ := x0.r
  have hb₁ : ref b₁ ∈ SD S := hx0 ▸ hx0S
  have hall : ∀ b, ref b ∈ SD S → ∀ g : Pw A k z, PT (SD S) b (toD g) := fun b hb =>
    all_of_connected S G hG hc (fun g => PT (SD S) b (toD g))
      (by show PT (SD S) b (rot 0); rw [pt_rot]; exact zero_mem _)
      (fun x s hx hs => pt_closedP S hinv b hb x s hx hs)
  have hKS : KT (SD S) = ⊤ := by
    rw [eq_top_iff]
    intro a _
    have := hall b₁ hb₁ (prot a)
    rwa [toD_prot, pt_rot] at this
  have hFne : (Fs (SD S)).Nonempty := ⟨x0, Finset.mem_filter.2 ⟨hx0S, hx0s⟩⟩
  have Fa := facts (SD S) hS1D hFne
  set SS := SD S with hSS
  -- the blending weight
  set t := lam SS with ht
  have ht01 : 0 ≤ t ∧ t ≤ 1 := by
    by_cases hr : (Rs SS).card = 0
    · rw [ht, lam, if_pos hr]; norm_num
    · have hr1 : (1 : ℚ) ≤ pr SS := by rw [pr]; exact_mod_cast Nat.one_le_iff_ne_zero.2 hr
      have hNl := Nl_pos (pm (A := A)) (pr SS) (pf SS) (pa SS) (pb SS) (cl (Fs SS)) hr1 Fa.hf1
        Fa.hb Fa.hF1 Fa.hbhF Fa.hfF
      have hNb := Nb_nonneg (pm (A := A)) (pr SS) (pf SS) (pa SS) (cl (Rs SS)) (by linarith)
        (by linarith [Fa.hrR]) Fa.hf1 Fa.ha Fa.hahR
      have hD : 0 < pNl SS + pNb SS := by rw [pNl, pNb]; linarith
      rw [ht, lam, if_neg hr]
      refine ⟨div_nonneg (by rw [pNl]; linarith) hD.le, ?_⟩
      rw [div_le_one hD]; rw [pNl, pNb] at *; linarith
  -- the target and the blended game (Dih model)
  set x : Dih A → ℚ := fun s => if s ∈ SS then tgt SS else 0 with hxdef
  set vl : Finset (Dih A) → ℚ := fun X => t * v1 SS X + (1 - t) * v2 SS X with hvl
  have hv0 : vD (∅ : Finset (Dih A)) = 0 := by rw [vD_rot ∅ (by simp), cl_empty]; simp
  have hvl0 : vl ∅ = 0 := by simp [hvl, v1, v2, hv0]
  have hSR : SS.filter (fun x => x.s = false) = Rs SS := rfl
  have hSF : SS.filter (fun x => ¬ x.s = false) = Fs SS := by
    apply Finset.filter_congr; intro x _; cases x.s <;> simp
  have hvS : vD SS = 2 * pm (A := A) - 1 := vD_S SS hKS ⟨x0, hx0S, hx0s⟩
  have hadm : FTAbelian.Adm vl ∅ SS x := by
    refine ⟨fun j hj => by simp [hxdef, hj], fun U hU => ?_, ?_⟩
    · rw [Finset.empty_union, hvl0, sub_zero,
        Finset.sum_congr rfl (fun j hj => if_pos (hU hj)), Finset.sum_const, nsmul_eq_mul]
      have hUR : U.filter (fun x => x.s = false) ⊆ Rs SS := by
        intro y hy; rw [Finset.mem_filter] at hy; exact Finset.mem_filter.2 ⟨hU hy.1, hy.2⟩
      have hUF : U.filter (fun x => ¬ x.s = false) ⊆ Fs SS := by
        intro y hy; rw [Finset.mem_filter] at hy
        exact Finset.mem_filter.2 ⟨hU hy.1, by simpa using hy.2⟩
      have h1 := ineqR SS hS1D hinvD hKS hFne _ hUR
      have h2 := ineqF SS hS1D hKS hFne _ hUF
      have hc : (U.card : ℚ) = (U.filter (fun x => x.s = false)).card +
          (U.filter (fun x => ¬ x.s = false)).card := by
        exact_mod_cast (Finset.card_filter_add_card_filter_not _).symm
      simp only [hvl, v1, v2]
      rw [hc]
      rw [← ht] at h1 h2
      nlinarith
    · rw [Finset.empty_union, hvl0, sub_zero,
        Finset.sum_congr rfl (fun j hj => if_pos hj), Finset.sum_const, nsmul_eq_mul]
      simp only [hvl, v1, v2, hSR, hSF]
      rw [Finset.union_comm (Rs SS) (Fs SS), Fs_union_Rs, hvS, tgt]
      have : (SS.card : ℚ) ≠ 0 := by rw [Fa.hcard]; linarith [Fa.hf1, pr_nonneg SS]
      field_simp
      ring
  have hx := FTAbelian.weber vl SS.card SS rfl ∅ x hadm
  -- pull back along toD
  let Φ : (Dih A → ℚ) →ₗ[ℚ] (Pw A k z → ℚ) := LinearMap.funLeft ℚ ℚ (toD : Pw A k z → Dih A)
  have hsub : FTAbelian.Gset vl ∅ SS ⊆ Φ ⁻¹' convexHull ℚ (Real S) := by
    rintro y ⟨L, -, hLS, rfl⟩
    show Φ (FTAbelian.greedy vl ∅ L) ∈ convexHull ℚ (Real S)
    rw [hvl, greedy_lin, greedy_v1 SS L hLS, greedy_v2 SS L hLS, map_add, map_smul, map_smul]
    exact convex_convexHull ℚ _
      (subset_convexHull ℚ _ (real1P S hinv L hLS ⟨x0, hx0S, hx0s⟩ hall))
      (subset_convexHull ℚ _ (real2P S hinv hH L hLS ⟨x0, hx0S, hx0s⟩ hall))
      ht01.1 (by linarith [ht01.2]) (by ring)
  have hx' : Φ x ∈ convexHull ℚ (Real S) :=
    convexHull_min hsub ((convex_convexHull ℚ _).linear_preimage Φ) hx
  have htgt : 0 < tgt SS := by
    rw [tgt]
    apply div_pos
    · linarith [Fa.hm, show (1 : ℚ) ≤ pm (A := A) by rw [pm]; exact_mod_cast Fintype.card_pos]
    · rw [Fa.hcard]; linarith [Fa.hf1, pr_nonneg SS]
  refine assemble S G hG (Φ x) hx' (2 * tgt SS) (by linarith) (fun s hs => ?_) (pref b₁)
    (by rw [mem_SD, toD_symm_ref] at hb₁; exact hb₁)
  have h1 : toD s ∈ SS := by rw [hSS, mem_SD]; simpa using hs
  have h2 : toD s⁻¹ ∈ SS := by rw [hSS, mem_SD]; simpa using hinv s hs
  show x (toD s) + x (toD s⁻¹) = 2 * tgt SS
  simp only [hxdef, if_pos h1, if_pos h2]
  ring

end Main

/-- **Theorem 8, #339 form**: every connected graph with a labelling by some `Γ(A, k, z)`
satisfying the hypotheses (`k • k • a = a`, `k • z = z`, (O)) satisfies the #339 conclusion. -/
theorem main_pow_cayley :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
        (∀ a : A, k • k • a = a) ∧ k • z = z ∧
        (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
        ∃ (e : V ≃ Pw A k z) (S : Finset (Pw A k z)), ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
      2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  intro V _ _ G hc hcay _
  obtain ⟨A, _, _, _, k, z, hk, hz, hO, e, S, hG⟩ := hcay
  haveI : Fact (∀ a : A, k • k • a = a) := ⟨hk⟩
  haveI : Fact (k • z = z) := ⟨hz⟩
  exact transfer G e S hG (fun G' hG' hc' => ft_pow hO S G' hG' hc') hc

/-- the class of `main_pow_cayley` is vertex-transitive -/
lemma isVertexTransitive_of_pow_labelling {V : Type} (G : SimpleGraph V) (A : Type)
    [AddCommGroup A] (k : ℤ) (z : A) (hk : ∀ a : A, k • k • a = a) (hz : k • z = z)
    (e : V ≃ Pw A k z) (S : Set (Pw A k z)) (hG : ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) :
    IsVertexTransitive G := by
  haveI : Fact (∀ a : A, k • k • a = a) := ⟨hk⟩
  haveI : Fact (k • z = z) := ⟨hz⟩
  exact isVertexTransitive_of_group_labelling G (Pw A k z) e S hG

end FTDih

#print axioms FTDih.main_pow_cayley
#print axioms FTDih.isVertexTransitive_of_pow_labelling

-- ===== FTPowerExtra.lean =====

/-!
# Corollaries of Theorem 8: semidihedral and modular 2-groups

`SD_{2^(n+3)} = Γ(Z_{2^(n+2)}, 2^(n+1) - 1, 0)` and `M_{2^(n+3)} = Γ(Z_{2^(n+2)}, 2^(n+1) + 1, 0)`
(ρ = `prot 1`, τ = `pref 0`: `ρ^(2^(n+2)) = 1`, `τ² = 1`, `τρτ⁻¹ = ρ^k`). (O) is automatic for
2-groups (`O_of_two_group`). E.g. `n = 1`: SD₁₆ (k = 3) and M₁₆ (k = 5).
-/

namespace FTDih

instance neZero_two_pow (n : ℕ) : NeZero (2 ^ (n + 2)) := ⟨by positivity⟩

/-- `k` for the semidihedral group of order `2^(n+3)` -/
def kSD (n : ℕ) : ℤ := 2 ^ (n + 1) - 1
/-- `k` for the modular group of order `2^(n+3)` -/
def kM (n : ℕ) : ℤ := 2 ^ (n + 1) + 1

lemma kk_zmod (n : ℕ) (k : ℤ) (hk : ∃ c : ℤ, k * k = 1 + ((2 ^ (n + 2) : ℕ) : ℤ) * c)
    (a : ZMod (2 ^ (n + 2))) : k • k • a = a := by
  obtain ⟨c, hc⟩ := hk
  rw [smul_smul, zsmul_eq_mul, hc]
  simp only [Int.cast_add, Int.cast_one, Int.cast_mul, Int.cast_natCast, ZMod.natCast_self,
    zero_mul, add_zero, one_mul]

lemma kk_SD (n : ℕ) (a : ZMod (2 ^ (n + 2))) : kSD n • kSD n • a = a :=
  kk_zmod n _ ⟨2 ^ n - 1, by rw [kSD]; push_cast; ring⟩ a

lemma kk_M (n : ℕ) (a : ZMod (2 ^ (n + 2))) : kM n • kM n • a = a :=
  kk_zmod n _ ⟨2 ^ n + 1, by rw [kM]; push_cast; ring⟩ a

/-- the presentation of `Γ(Z_{2^(n+2)}, k, 0)` -/
lemma pw_relations (n : ℕ) (k : ℤ) [Fact (∀ a : ZMod (2 ^ (n + 2)), k • k • a = a)]
    [Fact (k • (0 : ZMod (2 ^ (n + 2))) = 0)] :
    (prot 1 : Pw (ZMod (2 ^ (n + 2))) k 0) ^ (2 ^ (n + 2)) = 1 ∧
    (pref 0 : Pw (ZMod (2 ^ (n + 2))) k 0) ^ 2 = 1 ∧
    (pref 0 : Pw (ZMod (2 ^ (n + 2))) k 0) * prot 1 * (pref 0)⁻¹ = prot (k • 1) := by
  refine ⟨?_, ?_, pref_conj 0 1⟩
  · rw [prot_pow]
    have : ((2 ^ (n + 2) : ℕ) • (1 : ZMod (2 ^ (n + 2)))) = 0 := by
      rw [nsmul_eq_mul, mul_one, ZMod.natCast_self]
    rw [this]; rfl
  · rw [sq, pref_mul_pref]; simp; rfl

/-- **Fair Traversal for every connected Cayley graph of the semidihedral group of order
`2^(n+3)`** (`n = 1`: SD₁₆). -/
theorem main_semidihedral_cayley (n : ℕ) :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (e : V ≃ Pw (ZMod (2 ^ (n + 2))) (kSD n) 0) (S : Finset (Pw (ZMod (2 ^ (n + 2))) (kSD n) 0)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
      2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  intro V _ _ G hc hcay hn
  obtain ⟨e, S, hG⟩ := hcay
  exact main_pow_cayley G hc ⟨ZMod (2 ^ (n + 2)), inferInstance, inferInstance, inferInstance,
    kSD n, 0, kk_SD n, smul_zero _, O_of_two_group (n + 2) (ZMod.card _), e, S, hG⟩ hn

/-- **Fair Traversal for every connected Cayley graph of the modular group of order `2^(n+3)`**
(`n = 1`: M₁₆). -/
theorem main_modular_cayley (n : ℕ) :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (e : V ≃ Pw (ZMod (2 ^ (n + 2))) (kM n) 0) (S : Finset (Pw (ZMod (2 ^ (n + 2))) (kM n) 0)),
        ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
      2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by
  intro V _ _ G hc hcay hn
  obtain ⟨e, S, hG⟩ := hcay
  exact main_pow_cayley G hc ⟨ZMod (2 ^ (n + 2)), inferInstance, inferInstance, inferInstance,
    kM n, 0, kk_M n, smul_zero _, O_of_two_group (n + 2) (ZMod.card _), e, S, hG⟩ hn

end FTDih

#print axioms FTDih.main_semidihedral_cayley
#print axioms FTDih.main_modular_cayley
#print axioms FTDih.pw_relations
===== BUILD-LOG.txt: axiom lines and summary =====
Build log: Lean v4.33.1 / Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 (the Left to Solve CI pin), from-scratch build
of this package's seven modules (fresh git clone, so no .lake/build; Mathlib already compiled), started 2026-11-28T02:07:56Z,
in a fresh clone whose .lake/packages are symlinks to an existing checkout of the same pinned Mathlib (no downloads).
Exit code 0. The lake output below is unedited. The 199 warnings are linter notices (unused simp arguments, section
variables included but unused, deprecated lemma or tactic names, style); none is a proof warning. There is no
`declaration uses 'sorry'` line.

$ lake build
6:`declaration uses 'sorry'` line.
104:⚠ [8710/8719] Built FTAbelian (39s)
219:info: FTAbelian.lean:927:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
220:info: FTAbelian.lean:928:0: 'FTAbelian.isVertexTransitive_of_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
408:⚠ [8714/8719] Built FTDihedral (77s)
927:info: FTDihedral.lean:2490:0: 'FTDih.main_dih_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
928:info: FTDihedral.lean:2491:0: 'FTDih.isVertexTransitive_of_group_labelling' depends on axioms: [propext, Quot.sound]
945:info: FTDihedral.lean:2676:0: 'FTDih.main_dihedralGroup_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
946:info: FTDihedral.lean:2677:0: 'FTDih.main_quaternionGroup_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
947:⚠ [8716/8719] Built FTPower (69s)
1202:info: FTPower.lean:1438:0: 'FTDih.main_pow_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1203:info: FTPower.lean:1439:0: 'FTDih.isVertexTransitive_of_pow_labelling' depends on axioms: [propext, Quot.sound]
1204:info: FTPower.lean:1522:0: 'FTDih.main_semidihedral_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1205:info: FTPower.lean:1523:0: 'FTDih.main_modular_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1206:info: FTPower.lean:1524:0: 'FTDih.pw_relations' depends on axioms: [propext, Quot.sound]
1207:⚠ [8718/8719] Built Check (17s)
1215:info: Check.lean:521:0: 'FTCheck.main_339_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1216:info: Check.lean:522:0: 'FTCheck.isVertexTransitive_of_hasAbelianLabelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1217:info: Check.lean:523:0: 'FTCheck.theorem1' depends on axioms: [propext, Classical.choice, Quot.sound]
1218:info: Check.lean:524:0: 'FTCheck.cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
1219:info: Check.lean:525:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1220:info: Check.lean:526:0: 'FTAbelian.fair_traversal_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1221:info: Check.lean:527:0: 'FTAbelian.weber' depends on axioms: [propext, Classical.choice, Quot.sound]
1222:info: Check.lean:528:0: 'FTCheck.theorem2' depends on axioms: [propext, Classical.choice, Quot.sound]
1223:info: Check.lean:529:0: 'FTCheck.main_334_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
1224:info: Check.lean:530:0: 'FTCheck.rook33_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
1225:info: Check.lean:531:0: 'FTCheck.theorem3' depends on axioms: [propext, Classical.choice, Quot.sound]
1226:info: Check.lean:532:0: 'FTCheck.main_339_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
1227:info: Check.lean:533:0: 'FTCheck.cycle5_box_cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
1234:info: Check.lean:540:0: 'FTCheck.main_334_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1235:info: Check.lean:541:0: 'FTCheck.theorem5' depends on axioms: [propext, Classical.choice, Quot.sound]
1236:info: Check.lean:542:0: 'FTCheck.theorem6' depends on axioms: [propext, Classical.choice, Quot.sound]
1237:info: Check.lean:543:0: 'FTCheck.cycle5_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
1238:info: Check.lean:544:0: 'FTCheck.int123_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
1243:info: Check.lean:549:0: 'FTCheck.main_339_with_dihedralGroup_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1244:info: Check.lean:550:0: 'FTCheck.main_339_with_quaternionGroup_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1245:info: Check.lean:551:0: 'FTCheck.dihedral3_complete_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
1246:info: Check.lean:552:0: 'FTCheck.quaternion8_complete_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
1247:info: Check.lean:553:0: 'FTCheck.main_339_with_dih_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1248:info: Check.lean:554:0: 'FTCheck.isVertexTransitive_of_group_labelling' depends on axioms: [propext, Quot.sound]
1249:info: Check.lean:555:0: 'FTDih.main_dih_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1250:info: Check.lean:556:0: 'FTDih.main_dihedralGroup_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1251:info: Check.lean:557:0: 'FTDih.main_quaternionGroup_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1252:info: Check.lean:558:0: 'FTDih.ft_dih' depends on axioms: [propext, Classical.choice, Quot.sound]
1253:info: Check.lean:559:0: 'FTCheck.main_339_with_pow_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1254:info: Check.lean:560:0: 'FTCheck.main_339_with_semidihedral_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1255:info: Check.lean:561:0: 'FTCheck.main_339_with_modular_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1256:info: Check.lean:562:0: 'FTCheck.main_339_with_dic_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
1257:info: Check.lean:563:0: 'FTDih.main_pow_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1258:info: Check.lean:564:0: 'FTDih.ft_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
1259:info: Check.lean:565:0: 'FTDih.main_semidihedral_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1260:info: Check.lean:566:0: 'FTDih.main_modular_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
1261:info: Check.lean:567:0: 'FTDih.pw_relations' depends on axioms: [propext, Quot.sound]
1262:info: Check.lean:568:0: 'FTDih.isVertexTransitive_of_pow_labelling' depends on axioms: [propext, Quot.sound]
1263:Build completed successfully (8719 jobs).
1265:$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" *.lean
1266:Check.lean:43:  sorry
1267:Check.lean:61:  sorry
1273: docstring quoting the upstream Left to Solve statements #339 and #334, whose proofs are 'sorry' because the
