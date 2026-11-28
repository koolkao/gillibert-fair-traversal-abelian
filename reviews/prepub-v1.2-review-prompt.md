Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

PRE-PUBLICATION REVIEW OF A RELEASE DELTA (v1.1.0 -> v1.2.0). You are an independent, skeptical referee. The attached
files are the new or changed content of version 1.2.0 of a public GitHub repository (and Zenodo record),
github.com/koolkao/gillibert-fair-traversal-abelian: partial results on Luc Gillibert's Fair Traversal and Geodesic
Deletion conjectures for vertex-transitive graphs. v1.0.0 and v1.1.0 (Theorems 1-4) are public and were reviewed
before; v1.2.0 is NOT public yet. Another referee is reviewing the same delta separately; you will not see each
other's reports.

What v1.2.0 adds:
(a) Theorem 5 (NOTE.md section 6, Lean: GDAbelian.lean): Geodesic Deletion (as GD+) for every connected Cayley graph
of a finite abelian group, all degrees, by "peeling" (Lemmas 5.1-5.4), with a second proof of Theorem 4 (section 6.3,
also in Lean), degrees 2-3, Theorem 6 (degree >= 6, any abelian group incl. infinite, Lean gd_abelian_card_ge_six;
degree 5 needs finiteness: Z x Z_2) and Theorem 5' (any group, S conjugation-closed, |S| >= 8, paper). Check.lean
section 6 restates the Lean results against #334's definitions (copied verbatim), with an elaborator check that
GDAbelian.main_abelian_cayley is exactly #334's main plus one antecedent (an abelian labelling), non-vacuity
examples (C_5; the infinite Cay(Z, {+-1, +-2, +-3})) and #print axioms. The mathematics of sections 6 and 7 was
refereed before (round 5 of REVIEW-RESPONSES.md; both referees CORRECT); check that the fixes are in and that nothing
new is wrong.
(b) Theorem 7 and Corollary 7' (section 7, paper; proof proposed by Gemini 4 Neon): Fair Traversal for Cayley graphs
of generalized dihedral and generalized dicyclic groups. Check especially the fixed Weber-lemma wording (section 7.4),
the f = 1 case of Lemma 7.3 (newly expanded), Corollary 7' (finiteness, connectivity) and the description of the
computer checks in 7.6 against the attached outputs.
(c) Theorem 8 and Corollary 8' (section 8, paper, labelled PRELIMINARY): Fair Traversal for index-2 extensions
A u A tau with tau a tau^-1 = ka, tau^2 = z, k^2 = 1 mod exp(A), kz = z, and condition (O). Only ONE independent
referee (Fable) has checked it so far. Please referee it in full: the model and classes (8.1), Lemma 8.0, Lemma 8.A
(alternating snake, case (b) in detail), Lemma 8.B (both families, the label convention, per-element vs per-class
counts), the transfer of the blend from section 7 (8.4), Corollary 8' (is every group with a cyclic index-2 subgroup
of order 2^a p^b really a Gamma(C, k, z) with (O)?), and whether the "preliminary" labelling and the limits (8.5) are
stated honestly.
(d) Related work: Left to Solve PRs #13005 and #14143 (NOTE.md section 11, README). Are they described factually,
courteously and accurately given the attached internal notes (times, contents)? Is any priority claim overstated?
Credits: Witte 1982 (unread, cited from a secondary source; is that disclosed?), Zhou et al. 2020, Morris-Spiga-Verret
2015, Godsil 1981.
(e) Consistency of README (Lean vs paper table), NOTE.md status table, CITATION.cff, .zenodo.json (version 1.2.0,
new title), REVIEW-RESPONSES.md, BUILD-LOG.txt (from-scratch build), lakefile.toml.

Attached: the NOTE.md header and sections 6-11 with references (sections 1-5 are unchanged from v1.1.0 apart from
section references and one paragraph at the end of section 5), README.md, Check.lean, an excerpt of GDAbelian.lean
(header, all declaration lines, and the last ~700 lines with the main theorems in full), BUILD-LOG.txt,
lakefile.toml, CITATION.cff, .zenodo.json, the new rounds of REVIEW-RESPONSES.md, the round-5 referee reports, the
check scripts and outputs in code/dihedral/ and code/power/, and for reference (not shipped) the upstream Left to
Solve statement #334 and our internal novelty notes.

Please give a verdict per item (a)-(e) (OK / FIX / BLOCKER) with file and line, list every finding (numbered), and end
with an overall verdict: PUBLISH / PUBLISH AFTER FIXES / DO NOT PUBLISH.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE <attachment>/NOTE-part1-header-and-section6.md =====
(NOTE.md lines 1-36: title, version, status table)
# Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)

Ming-Chih Kao (Stanford University). Version 1.2.0, 28 November 2026 (v1.0.0 and v1.1.0: 27 November 2026).

**New in v1.2.0:** Theorem 5, Geodesic Deletion for every connected Cayley graph of a finite abelian group, all
degrees, **Lean-checked** (`GDAbelian.lean`, restated in `Check.lean` against the definitions of #334), with a new
peeling proof that also gives a second proof of Theorem 4 (now Lean-checked as well); Theorem 6 (degree ≥ 6 for any
abelian group, finite or not; Lean-checked; degree 5 needs finiteness) and Theorem 5′ (any group, conjugation-closed
S, |S| ≥ 8; paper); Theorem 7, Fair Traversal for every connected Cayley graph of a generalized dihedral or
generalized dicyclic group (paper; proof due to Gemini 4 Neon); and, **preliminary** (one referee so far), Theorem 8,
Fair Traversal for index-2 extensions by a power map, which covers every finite group of order 2^a·p^b with a cyclic
subgroup of index 2 (§8). §11 describes concurrent work on Left to Solve (PRs #13005 and #14143).

**New in v1.1.0:** Lean proofs of Theorems 2 and 3 (`GDProduct.lean`, `FTProduct.lean`, restated in `Check.lean`
against the Left to Solve definitions), and Theorem 4 (Geodesic Deletion for every connected 4-regular Cayley graph
of a finite abelian group; paper proof, §5).

Status of each result:

| Result | Status |
|---|---|
| **Theorem 1.** Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices | **Lean-checked** (`FTAbelian.lean`, `Check.lean`) and proved here on paper |
| **Theorem 1′.** The same for Cay(Γ, S) when every ⟨s⟩, s ∈ S, is normal in Γ (e.g. Dedekind groups) | paper only |
| **Theorem 2.** If G_1 and G_2 are connected and G_2 has GD+ (the strengthened form of Geodesic Deletion), then G_1 □ G_2 has GD+ | **Lean-checked** (`GDProduct.gdPlus_boxProd`; restated as `theorem2` in `Check.lean`) and proved here |
| **Corollary 2.1.** Geodesic Deletion holds for Hamming graphs, hypercubes, tori, rook graphs and prisms over GD graphs | Hamming graphs and hypercubes **Lean-checked** (`gdPlus_hamming`, `gdPlus_hypercube`); the rest paper only |
| **Corollary 2.2.** A smallest vertex-transitive counterexample to Geodesic Deletion is Cartesian-prime | paper only |
| **Theorem 3.** Fair Traversal is closed under Cartesian products of finite vertex-transitive graphs | **Lean-checked** (`FTProduct.ft_boxProd`; restated as `theorem3` in `Check.lean`) and proved here |
| **Theorem 4.** Geodesic Deletion (as GD+) holds for every connected 4-regular Cayley graph of a finite abelian group | paper (§5, v1.1); **Lean-checked in v1.2** by the second proof of §6.3 (`GDAbelian.gd_abelian_card_four`) |
| **Theorem 5.** Geodesic Deletion (as GD+) holds for every connected Cayley graph of a finite abelian group with at least three vertices | **Lean-checked** (`GDAbelian.main_abelian_cayley`; `Check.lean`: `main_334_with_abelian_labelling`, `theorem5`) and proved here (§6, new in v1.2) |
| **Theorem 6.** GD+ for every connected Cayley graph of degree ≥ 6 of any abelian group, finite or infinite; degree 5 needs finiteness (ℤ × ℤ_2) | degree ≥ 6 **Lean-checked** (`gd_abelian_card_ge_six`; `Check.lean`: `theorem6`); the degree-5 statements paper only (§6) |
| **Theorem 5′.** GD+ for Cay(Γ, S), Γ any group, S conjugation-closed with \|S\| ≥ 8 | paper only (§6.5) |
| **Theorem 7** and **Corollary 7′.** Fair Traversal for every connected Cayley graph of a generalized dihedral or generalized dicyclic group | paper only (§7; proof due to Gemini 4 Neon) |
| **Theorem 8** and **Corollary 8′.** Fair Traversal for index-2 extensions A ∪ Aτ with τaτ⁻¹ = ka (condition (O)); every group of order 2^a·p^b with a cyclic subgroup of index 2 | **preliminary**: paper only, one independent referee so far (§8) |

None of these settles either conjecture. Both remain open.


(NOTE.md: end of section 5, changed Lean paragraph)
545:**Lean (new in v1.2).** The lattice proof above is not formalised. Theorem 4 is Lean-checked in v1.2 by a
546-different, shorter proof (peeling; §6.3), as `GDAbelian.gd_abelian_card_four`.
547-

(NOTE.md lines 548-836: section 6)
## 6. Theorems 5, 5′ and 6: Geodesic Deletion for abelian Cayley graphs (Lean-checked, new in v1.2)

**Theorem 5.** Let A be a finite abelian group with |A| ≥ 3 and S ⊆ A ∖ {0} with S = −S and ⟨S⟩ = A. Then
G = Cay(A, S) has GD+: for every geodesic P of G (one-vertex geodesics included), G − V(P) is connected and
nonempty. So Gillibert's Geodesic Deletion conjecture holds for every connected Cayley graph of a finite abelian
group, equivalently for every connected graph with an abelian group of automorphisms acting transitively on the
vertices (§1).

**Lean:** `GDAbelian.main_abelian_cayley` (#334's statement with an abelian labelling added) and
`GDAbelian.gd_abelian`; restated in `Check.lean` as `main_334_with_abelian_labelling` and `theorem5` (§10).

**Theorem 6 (infinite abelian groups).** Let A be any abelian group (finite or infinite) and S ⊆ A ∖ {0} finite
with S = −S, ⟨S⟩ = A and d = |S| ≥ 6. Then Cay(A, S) has GD+ for every (finite) geodesic. For d = 5 finiteness is
needed: the proof below works for every A except A ≅ ℤ × ℤ_2 with S = {c, ±a, ±(a + c)}, and there GD fails (remark
after Lemma 5.4). **Lean** for d ≥ 6: `GDAbelian.gd_abelian_card_ge_six`, which assumes no finiteness; restated as
`theorem6` in `Check.lean`, with the instance Cay(ℤ, {±1, ±2, ±3}) (`int123_geodesicDeletion`). The statement for
d = 5 and the example are paper only.

For degree ≤ 4 the infinite case fails: Cay(ℤ, {±1}) (deleting one vertex) and Cay(ℤ × ℤ_2, {(±1, 0), (±1, 1)})
(deleting the geodesic (0, 0), (1, 0), (0, 1), which contains the whole column 0; Gemini 4 Neon's example in its
review).

**Theorem 5′ (conjugation-closed generating sets; paper only).** Let Γ be any group (finite or infinite),
S ⊆ Γ ∖ {1} finite with S = S⁻¹, ⟨S⟩ = Γ, gSg⁻¹ = S for all g ∈ Γ and |S| ≥ 8, and G = Cay(Γ, S) with g ~ gs. Then
G has GD+. Examples: Cay(S_n, all transpositions) for n ≥ 5 (degree n(n − 1)/2 ≥ 10), and Cayley graphs on unions of
conjugacy classes in general.

Theorem 5 for degree 4 is Theorem 4 (§5). This section gives a second, shorter proof of it by the method used for
degree ≥ 5, which is the proof formalised in Lean (§6.3).

### Setting

A is abelian (written additively), S ⊆ A ∖ {0} finite, S = −S, ⟨S⟩ = A, G = Cay(A, S) (x ~ y iff y − x ∈ S), and
d = |S|. Translations x ↦ x + g are automorphisms. A geodesic P = (x_0, …, x_L) has *letters* s_i = x_i − x_{i−1} ∈ S.
Subpaths and translates of geodesics are geodesics, and d(x_i, x_j) = |i − j|.

### Lemma 5.1 (peeling one end; any connected graph)

Let P = (x_0, …, x_L), L ≥ 1, be a geodesic of a connected graph G, T = V(P) and T′ = T ∖ {x_L} (the vertex set of
the geodesic (x_0, …, x_{L−1})). If G − T′ is connected, N(x_L) ∖ T ≠ ∅, and N(x_L) ∖ T lies in one component of
G − T, then G − T is connected and nonempty.

*Proof.* Let y, z ∈ V ∖ T and let W be a walk from y to z in G − T′. If W avoids x_L, it lies in G − T. Otherwise
let y′ be the vertex just before the first visit of W to x_L and z′ the vertex just after the last visit. Both are
neighbours of x_L that are not in T′ and are not x_L, so they lie in N(x_L) ∖ T. The part of W from y to y′ and the
part from z′ to z avoid T, and y′, z′ are joined in G − T by hypothesis. Nonemptiness: N(x_L) ∖ T ≠ ∅. ∎

(Lean: `peel`; the induction along the geodesic is `gd_of_startCond`, and the version that may peel either end is
`gd_of_startAt_either`.)

### Lemma 5.2 (two-step routes at the start of a geodesic)

Let Q = (z_0 = 0, z_1, …, z_L), L ≥ 1, be a geodesic of G starting at 0, with letters q_i, and r = q_1 + q_2 when
L ≥ 2. Put T = V(Q) and V = S ∖ {q_1}.

(a) V = N(0) ∖ T, and the only vertices of T at distance ≤ 2 from 0 are 0, q_1 and (if L ≥ 2) r, because
d(0, z_m) = m.
(b) If s, t ∈ V, t ∉ {s, −s}, and s + t ∉ {q_1, r} (s + t ≠ q_1 if L = 1), then s, s + t, t is a walk in G − T
(s + t is a neighbour of s and of t, is ≠ 0, and is at distance ≤ 2 from 0).
(c) Geodesic facts used below: q_1, q_2 ∈ S; r ∉ S ∪ {0} (d(0, r) = 2); S = −S.

Call {s, t} ⊆ V (s ≠ t) *blocked* if t = −s, or s + t = q_1, or (L ≥ 2 and) s + t = r. For fixed s, each of the
three conditions determines t, so s has at most 3 blocked partners (at most 2 if L = 1). Let Γ be the graph on V
whose edges are the unblocked pairs. By (b), each component of Γ lies inside one component of G − T.

### Lemma 5.3 (Γ is connected, with one exception)

If d ≥ 5, then Γ is connected, except when d = 5, L = 1, q_1 = c is an involution and S = {c, ±a, ±(a + c)}.
(For d ≥ 8 the first paragraph of the proof already gives a contradiction.)

*Proof.* Suppose V = X ⊔ Y with X, Y ≠ ∅ and every pair {x, y} (x ∈ X, y ∈ Y) blocked; say |X| ≤ |Y|. Each x ∈ X
has ≥ |Y| blocked partners, so |Y| ≤ 3 (≤ 2 if L = 1) and |V| = d − 1 ≤ 6 (≤ 4 if L = 1). Hence d ≤ 7, and d = 5
if L = 1. For s ∈ V the possible blocked partners are −s, q_1 − s and r − s.

*d = 7* (|X| = |Y| = 3, L ≥ 2). Every vertex has exactly 3 blocked partners, all on the other side. So no s ∈ V is
an involution and −s ∈ V is on the other side of s; thus V = −V, and since S = −S, q_1 = −q_1. Also q_1 − s is on
the other side of s. So τ(s) = −(q_1 − s) = s + q_1 maps X into X. τ is an involution of X (2q_1 = 0) without fixed
points (q_1 ≠ 0), impossible on the 3-element set X.

*d = 6* (|X| = 2, |Y| = 3, L ≥ 2). For each x ∈ X its three blocked partners are distinct and equal Y:
Y = {−x, q_1 − x, r − x}. Let X = {x, x′}. Then −x is a blocked partner of x′ other than −x′, so −x = q_1 − x′ or
−x = r − x′, i.e. x′ = x + q_1 or x′ = x + r.
- x′ = x + q_1: comparing {−x′, q_1 − x′, r − x′} = {−x − q_1, −x, r − x − q_1} with Y gives
  {−x − q_1, r − x − q_1} = {q_1 − x, r − x}. If −x − q_1 = r − x then r = −q_1 ∈ S, contradicting (c);
  otherwise r − x − q_1 = r − x, so q_1 = 0.
- x′ = x + r: {−x − r, q_1 − r − x, −x} = Y gives {−x − r, q_1 − r − x} = {q_1 − x, r − x}. If −x − r = q_1 − x
  then r = −q_1 ∈ S; otherwise q_1 − r − x = q_1 − x, so r = 0. Both contradict (c).

*d = 5, L ≥ 2, (|X|, |Y|) = (1, 3).* Then V = {x, −x, u, w} with u = q_1 − x, w = r − x, four distinct elements.
Now q_2 ∈ S = {q_1, x, −x, u, w}. q_2 = x gives w = q_1 ∉ V; q_2 = −x gives r = u ∈ S; q_2 = w gives x = q_1 ∉ V.
So q_2 ∈ {q_1, u}.
- q_1 an involution: q_2 = q_1 gives r = 0; q_2 = u gives r = 2q_1 − x = −x ∈ S.
- q_1 not an involution: −q_1 ∈ V. −q_1 = x or −x would put q_1 in V. If −q_1 = w then u = q_1 − x = −r, so
  r = −u ∈ S. If −q_1 = u then x = 2q_1, and q_2 = q_1 gives r = 2q_1 = x ∈ S, q_2 = u = −q_1 gives r = 0.
All cases contradict (c).

*d = 5, L ≥ 2, (|X|, |Y|) = (2, 2).* Each vertex has ≥ 2 blocked partners on the other side.
- If q_1 is not an involution, −q_1 ∈ V. −q_1 needs two distinct blocked partners in V and its candidate
  −(−q_1) = q_1 is not in V, so its blocked partners are 2q_1 and r + q_1: they are distinct, both in V and on the
  other side. Let v be the fourth element of V (on the side of −q_1). Then q_2 ∈ S = {q_1, −q_1, 2q_1, r + q_1, v}:
  q_2 = q_1 gives r = 2q_1 ∈ S; q_2 = −q_1 gives r = 0; q_2 = r + q_1 gives 2q_1 = 0, contradicting that q_1 is not
  an involution. If q_2 = v: v needs a blocked partner 2q_1, so v ∈ {−2q_1, −q_1, r − 2q_1}; v = −2q_1 gives
  r = −q_1 ∈ S, v = −q_1 is excluded, v = r − 2q_1 = q_2 − q_1 gives q_1 = 0. If q_2 = 2q_1: r = 3q_1, the other
  side is {2q_1, 4q_1}; v blocked with 2q_1 forces v = −2q_1 (the other candidates are −q_1, q_1), and v blocked with
  4q_1 forces v ∈ {−4q_1, −3q_1, −q_1}, giving 2q_1 = 0 or q_1 = 0.
- If q_1 is an involution: q_2 ∈ V (q_2 = q_1 would give r = 0). The blocked partners of q_2 are among −q_2 and
  q_1 − q_2 (its third candidate r − q_2 = q_1 is not in V), so q_1 − q_2 ∈ V ⊆ S. Then q_2 − q_1 ∈ S, and
  q_2 − q_1 = q_2 + q_1 = r, contradicting (c).

*d = 5, L = 1, (|X|, |Y|) = (2, 2)* (only two kinds of blocking). Each s ∈ V has exactly the two blocked partners −s
and q_1 − s, both in V and on the other side. So V has no involution and V = −V; hence q_1 = −q_1 =: c and
V = {±a, ±b}. The partner c − a of a differs from a (partners are distinct from s) and from −a (c ≠ 0), so
c − a = ±b, i.e. b = ±(a − c) = ±(a + c), and S = {c, ±a, ±(a + c)}. ∎

(Lean: `core_card` for d ≥ 8; `core_gen` with `split23`, `split33` for d ≥ 6; `core5` with `split13`, `split22`
for d = 5.)

### Lemma 5.4 (the exception)

Let A be finite, S = {c, ±a, ±(a + c)} with |S| = 5 and c an involution, and T = {0, c}. Then V = {±a, ±(a + c)}
lies in one component of G − T.

*Proof.* Let H = {0, c} and call the cosets y + H pairs. For every y, each vertex of y + H is adjacent to each vertex
of y + a + H (the differences are a, a + c, a − c = a + c), and the two vertices of a pair are adjacent (c ∈ S). Let
m be the order of a + H in A/H (finite since A is finite); m ≥ 3, because 2a = 0 would give a = −a and 2a = c would
give −a = a + c, while S has 5 elements. The pairs a + H, 2a + H, …, (m − 1)a + H are different from H = T, and
consecutive ones are completely joined, so their union is connected in G − T. It contains a, a + c and
−a, −a + c = −(a + c) (as (m − 1)a + H = −a + H). ∎

(Lean: `exc_walk`.)

*Remark (finiteness at d = 5).* For infinite A, Lemma 5.4 fails: A = ℤ × ℤ_2, c = (0, 1), a = (1, 0),
S = {c, ±a, ±(a + c)} (G = ℤ[K_2], the lexicographic product). The edge (0, c) is a geodesic, and G − {0, c} splits
into the parts with first coordinate > 0 and < 0 (example found by Fable). It is the only infinite exception: the
exceptional configuration needs ⟨S⟩ = ⟨a, c⟩ = A, and if a + H has infinite order then A ≅ ℤ × ℤ_2 (ka = c would
give 2ka = 0, so k = 0 and c = 0).

### 6.1 Proof of the degree ≥ 5 case (Theorem 5 for d ≥ 5, and Theorem 6)

Induction on L. *L = 0:* G − {0} is connected: every y ≠ 0 is joined to S = N(0) by a shortest path to 0 cut before
0, and S lies in one component because s, t ∈ S with t ∉ {s, −s} are joined by s, s + t, t (s + t ≠ 0), and
"t ∉ {s, −s}" is the complement of a matching on d ≥ 3 vertices, which is connected.

*L ≥ 1:* let P = (x_0, …, x_L). By induction G − T′ is connected (T′ = V(x_0, …, x_{L−1}), a geodesic). Translate
by −x_L: Q = (0, x_{L−1} − x_L, …, x_0 − x_L) is a geodesic from 0 with q_1 = −s_L, q_2 = −s_{L−1}, and
V(Q) = T − x_L. By Lemmas 5.2–5.4, N(0) ∖ V(Q) lies in one component of G − V(Q); translating back, N(x_L) ∖ T lies
in one component of G − T, and it is nonempty (d ≥ 2). Lemma 5.1 gives G − T connected and nonempty. ∎

Finiteness of A is used only in Lemma 5.4 (d = 5), and vertex-transitivity only through the translations. Where
"geodesic" is used: T ∩ B_2(0) = {0, q_1, r} and r ∉ S ∪ {0} (Lemma 5.2), and subpaths of geodesics are geodesics
(the induction). Walks are finite, so the argument for d ≥ 6 is the same for infinite A; this proves Theorem 6.

### 6.2 Degrees 2 and 3

Let |A| ≥ 3. Degree 0 is excluded by connectivity and degree 1 forces A = ℤ_2.
- d = 2: G is a cycle C_n (n ≥ 3; S = {±a}, or two involutions with A = ℤ_2², G = C_4). A geodesic has at most
  ⌊n/2⌋ + 1 < n vertices, and C_n minus it is a nonempty path.
- d = 3: S = {±a, c} (c an involution) or three involutions.
  * c ∉ ⟨a⟩: G ≅ C_n □ K_2 (n = ord a ≥ 3), GD+ by Theorem 2 since C_n has GD+.
  * c ∈ ⟨a⟩: A = ⟨a⟩ ≅ ℤ_{2m}, c = ma, G = Cay(ℤ_{2m}, {±1, m}): K_4 for m = 2 (geodesics have ≤ 2 vertices; K_4
    minus ≤ 2 vertices is connected); for m ≥ 3 the Möbius ladder M (rim = the 2m-cycle of ±1 steps, chords
    x ~ x + m). In an abelian Cayley graph a geodesic word never contains a letter together with its inverse and
    contains each involution at most once (commute and cancel). So a geodesic of M uses at most one chord and its
    rim steps all go one way (after the automorphism x ↦ −x if needed): V(P) = [i, i + p] (a rim arc;
    p ≤ diam M = ⌊(m + 1)/2⌋ ≤ m − 1, so the rest of the rim is a nonempty path) or
    V(P) = [i, i + p] ∪ [i + p + m, i + p + m + q] (arc, chord, arc; same direction). In the second case
    p + q + 1 ≤ diam M gives p + q ≤ m − 2, so the rest of the rim is two nonempty arcs (i + p + 1 … i + p + m − 1)
    and (i + p + m + q + 1 … i + 2m − 1), joined by the chord i + p + q + 1 ~ i + p + q + 1 + m (both ends lie in
    those arcs).
  * three involutions: A = ℤ_2³, G = Q_3 = C_4 □ K_2 (Theorem 2), or A = ℤ_2², G = K_4.

(The Lean proof does degrees 2 and 3 directly, by the same peeling scheme with its own short case analysis:
`gd_abelian_card_two`, `gd_abelian_card_three`.)

### 6.3 Degree 4 by peeling (a second proof of Theorem 4)

Let d = 4 and let P = (x_0, …, x_L) be a geodesic with letters s_i.

*L ≤ 2.* A finite connected vertex-transitive graph of degree 4 is 4-connected (Watkins 1970: κ ≥ 2(d + 1)/3 = 10/3,
and κ ≤ d), it has at least 5 vertices, and |V(P)| ≤ 3.

*L ≥ 3.* Induction on L (the statement for all geodesics of length < L, including nonemptiness). Peel either end:
G − V(P) is connected if G − V(x_0..x_{L−1}) is (induction) and Γ is connected at x_L, or if G − V(x_1..x_L) is and Γ
is connected at x_0. At the start Γ is built from (q_1, q_2) = (s_1, s_2), at the other end from
(q′_1, q′_2) = (−s_L, −s_{L−1}).

**Lemma W (words).** For a set I of k distinct positions, d(0, Σ_{i∈I} s_i) ≥ k. In particular a sum of 2 letters at
distinct positions is not in S ∪ {0}, a sum of 3 is not in {0} ∪ S ∪ (S + S), and a sum of 4 is not 0.
*Proof.* x_L − x_0 = Σ_I s_i + Σ_{not I} s_i, so L = d(x_0, x_L) ≤ d(0, Σ_I s_i) + (L − k). ∎

Here |V| = 3, so Γ is disconnected iff some x ∈ V is blocked with both other elements y, z; then x + y, x + z are two
different elements of B = {0, q_1, r} (r = q_1 + q_2, with r ∉ S ∪ {0} and q_2 ∈ S).

**Lemma C (configurations).** If Γ is disconnected at the start and L ≥ 3, then S has no involution and one of
 (A) S = {±q_1, ±2q_1};
 (B1) q_2 = q_1 and S = {±q_1, ±3q_1};
 (B2) q_2 ∉ {±q_1}, 2(q_1 + q_2) = 0 and S = {±q_1, ±q_2}.
*Proof.* Three cases for {x + y, x + z}.
- {0, q_1}: S = {q_1, x, −x, q_1 − x}. Now −q_1 ∈ S. −q_1 = x or −x would put q_1 in V. If −q_1 = q_1, then
  −(q_1 − x) = x + q_1 ∈ S, and the only possibility is x + q_1 = −x, i.e. q_1 = 2x, but then q_1 − x = x
  (x + q_1 = q_1 − x would give 2x = 0, excluded as y = −x ≠ x). So −q_1 = q_1 − x, x = 2q_1: (A).
- {0, r}: S = {q_1, x, −x, r − x}. If −q_1 = r − x then x = q_1 + r, and q_2 = r − q_1 ∈ S gives q_2 = q_1 (B1, with
  x = 3q_1), or q_2 = −x, i.e. 2r = 0 (B2); q_2 = −q_1 gives r = 0, and q_2 = x gives −q_1 = q_1, impossible as
  −q_1 = r − x ∈ V. −q_1 = ±x is impossible as before. If −q_1 = q_1: q_2 ∈ V forces q_2 = −x (q_2 = x would make
  r − x = q_1, and q_2 = r − x would make x = q_1); then −(r − x) = 2x + q_1 ∈ S forces 4x = 0 (the other options
  give 2x = 0, x = q_1 or r − x = x). So S = {q_1, ±x, q_1 − 2x}, z_2 = q_1 − x, and every third letter gives a
  contradiction with Lemma W: q_1 or x repeats a letter or its inverse, −x gives z_3 = q_1 − 2x ∈ S, q_1 − 2x gives
  z_3 = x ∈ S. So L ≤ 2.
- {q_1, r}: S = {q_1, x, q_1 − x, r − x}. Again −q_1 ∈ S. −q_1 = r − x gives x = r + q_1, q_1 − x = −r ∈ S, so
  r ∈ S, impossible. −q_1 = q_1: then x, q_1 − x, r − x are involutions (the inverse of each must be in S, and the
  other choices give 0 ∈ S, x = q_1, r = 0 or r ∈ S), and q_2 = r + q_1 ∈ S is impossible (each choice gives r = 0,
  r ∈ S or x = q_1). −q_1 = x: S = {±q_1, 2q_1, r + q_1}; −2q_1 ∈ S forces 4q_1 = 0 (then −(r + q_1) ∈ S forces
  2(r + q_1) = 0 and q_2 ∈ S is impossible) or r = −3q_1 (−2q_1 = q_1 would repeat an element, −2q_1 = −q_1 gives
  q_1 = 0). If r = −3q_1, q_2 = −4q_1 ∈ S forces 6q_1 = 0 (5q_1 = 0 gives r = 2q_1 ∈ S, 3q_1 = 0 repeats an
  element, 2q_1 = 0 contradicts −q_1 = x ∈ V); then S ⊂ ⟨q_1⟩ ≅ ℤ_6 and G = Cay(ℤ_6, {±1, ±2}) = K_{2,2,2}, of
  diameter 2, so L ≤ 2. −q_1 = q_1 − x: x = 2q_1, −2q_1 ∈ S forces 4q_1 = 0 (3q_1 = 0 repeats an element; q_1 = 0
  and r = 0 are excluded), then −(r − 2q_1) ∈ S forces 2r = 0 (the alternatives give r = q_1, r = 0 or
  r = −q_1 ∈ S) and q_2 ∈ S is impossible. ∎

**Lemma D.** If L ≥ 3, Γ is connected at the start or at the end.
*Proof.* Suppose both fail. The end configuration is Lemma C for the reversed geodesic: (A′), (B1′), (B2′) with
q′_1 = −s_L, q′_2 = −s_{L−1}. Write ±α for the class of s_1.
- (A) at the start: S = {±s_1, ±2s_1}. By Lemma W no s_j (j ≥ 2) lies in {±s_1}, and no two of them are inverse, so
  s_2 = … = s_L = σ ∈ {±2s_1}. (A′): s_{L−1} + s_L = 2σ = −2q′_1 ∈ S. (B2′) needs q′_2 ∉ {±q′_1}, but q′_2 = q′_1.
  (B1′): 3σ ∈ S; if L ≥ 4, s_{L−2} + s_{L−1} + s_L = 3σ ∈ S; if L = 3, 3σ = εs_1 and s_1 + 2σ = (1 + ε)s_1 − σ,
  which is −σ ∈ S for ε = −1, 0 for ε = 1, σ = 2s_1, and −3s_1 = −s_1 + σ ∈ S + S for ε = 1, σ = −2s_1. All
  contradict Lemma W. By symmetry (reverse P), (A′) at the end is also impossible.
- (B1) and (B1′): s_1 = s_2 = α, s_{L−1} = s_L = β, S = {±α, ±3α} = {±β, ±3β}. β = −α: s_1 + s_L = 0. β = α: three
  letters α (positions 1, 2, L, or 1, 2, 3 if L = 3) sum to 3α ∈ S. β = ±3α (then L ≥ 4, since for L = 3
  s_2 = s_{L−1} forces β = α): 2α + β = −α ∈ S if β = −3α; if β = 3α, {±β, ±3β} = {±3α, ±9α} must equal
  {±α, ±3α}, so 9α ∈ {±α}, giving 8α = 0 (2α + β = 5α = −β ∈ S) or 10α = 0 (α + 2β = 7α = −β ∈ S).
- (B1) and (B2′): the end letters are one from each class; the one in ±α must be α (Lemma W with s_1). L ≥ 4: three
  letters α sum to 3α ∈ S. L = 3: the word is (α, α, γ), γ = ±3α, 2(α + γ) = 0; 2α + γ is −α ∈ S (γ = −3α) or
  5α = −3α = −γ ∈ S (γ = 3α, 8α = 0). (B2) and (B1′) is the mirror image.
- (B2) and (B2′): α = s_1, γ = s_2 in the two classes, 2(α + γ) = 0; letters of the class of α other than s_1 equal
  α, those of the class of γ other than s_2 equal γ. L ≥ 4: the end letters are α and γ at two new positions, and the
  four letters sum to 2(α + γ) = 0. L = 3: the word is (α, γ, α) and 2α + γ = −γ ∈ S.
All cases contradict Lemma W. ∎

With Lemma 5.2 (Γ connected at an end ⇒ the hypothesis of Lemma 5.1 there) and the peeling induction this proves
Theorem 4 again. **In Lean** (`gd_abelian_card_four`): Lemma W is `word_dist`, `w2`, `w3`, `w4`; Lemma C is
`cfg4_of_fail`; Lemma D is `startAt_either_long`. For geodesics with at most three vertices the Lean proof does not
use Watkins' bound: `startAt_short` checks the hypothesis of Lemma 5.1 at the start by explicit walks (cyclic chains
along the multiples of a generator, a chain of pairs {kg, kg + c}, and a local three-step route).

### 6.4 Proof of Theorem 5

Degree 2 and 3: §6.2. Degree 4: Theorem 4 (§5), or §6.3. Degree ≥ 5: §6.1. ∎

### 6.5 Proof of Theorem 5′

The same induction: left multiplications are automorphisms, so Lemma 5.1 and the translation step carry over. For
s, t ∈ S, st is adjacent to s (s⁻¹ · st = t) and to t (t⁻¹ · st = t⁻¹st ∈ S, by conjugation closure). With Q a
geodesic from 1, the only vertices of V(Q) within distance 2 of 1 are 1, q_1 and (if L ≥ 2) r = q_1q_2, so s, st, t
is a walk in G − V(Q) unless st ∈ {1, q_1, r} (omit r when L = 1). Call {x, y} ⊆ V = S ∖ {q_1} unblocked if xy or yx
avoids {1, q_1, r}; for fixed x at most 3 values of y have xy ∈ {1, q_1, r}, so every vertex has at most 3 blocked
partners. If V split as X ⊔ Y with every cross pair blocked, then |X|, |Y| ≤ 3, so |S| ≤ 7. No commutativity is used,
and nothing needs Γ finite. L = 0 needs only |S| ≥ 3, since st = 1 iff t = s⁻¹ is still a matching. ∎

(For |S| = 5, 6, 7 the case analysis of Lemma 5.3 uses commutativity; we have not attempted those degrees for this
class.)

### 6.6 Credits, review and Lean summary

The peeling method (Lemma 5.1 with the graph Γ of Lemmas 5.2–5.4) and the second proof of Theorem 4 are ours (Claude
Code agents). Fable (Anthropic) refereed the draft inside the project, found the ℤ × ℤ_2 example (the draft wrongly
claimed d = 5 for infinite A) and re-derived the Möbius ladder case. Astra 6.2 and Gemini 4 Neon then refereed the
whole of §6 independently (both: correct; `reviews/gdab-r1-*.md`).

`GDAbelian.lean` (3,002 lines; only Mathlib) proves, with standard axioms only:

```lean
theorem GDAbelian.main_abelian_cayley :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected
```

This is #334's `main` with one added antecedent, the abelian labelling, and no other change; `IsVertexTransitive` is
#334's definition. The labelling forces A to be finite (A ≃ V), 0 ∉ S (no loops), S = −S (symmetry) and, with
connectivity, ⟨S⟩ = A, so it describes exactly the connected Cayley graphs of finite abelian groups; the
vertex-transitivity hypothesis is redundant but kept, as in #334. The file also proves `gd_abelian` (the paper form),
`gd_abelian_card_ge_six` (degree ≥ 6, any abelian group: Theorem 6), and #334-shaped corollaries for degree
≥ 4, 5, 6, 8 (`main_abelian_cayley_ge_four` etc.; these carry #334's `[Fintype V]`, so the infinite case is only in
`gd_abelian_card_ge_six`).


===== FILE <attachment>/NOTE-part2-sections7-8.md =====
(NOTE.md lines 837-1222: sections 7 and 8)
## 7. Theorem 7: Fair Traversal for generalized dihedral and generalized dicyclic groups (paper only, new in v1.2)

Theorem 1′ needs ⟨s⟩ ⊴ Γ for every generator s. A reflection of a dihedral group generates a non-normal subgroup, and
some greedy vectors are then not realisable by Hamiltonian paths (a parity obstruction). This section handles every
generating set of every generalized dihedral group.

*Credit.* The proof (the two realisable families, the λ-blend and the two inequality lemmas) was proposed by
**Gemini 4 Neon** (Google) in a brainstorm. We (Claude Code agents) re-derived every step, checked the constructions
and the inequalities by computer (§7.6) and wrote this version. Fable refereed it inside the project (correct, 11
presentation issues, fixed), and Astra 6.2 and Gemini 4 Neon refereed it independently (both: correct;
`reviews/gdab-r1-*.md`).

**Theorem 7.** Let A be a finite abelian group, Dih(A) = A ⋊ ⟨τ⟩ (τ² = 1, τaτ = −a), and S ⊆ Dih(A) ∖ {1} with
S = S⁻¹ and ⟨S⟩ = Dih(A). Then Cay(Dih(A), S) (x ~ xs) is fair. In particular every connected Cayley graph of every
dihedral group D_m = Dih(ℤ_m) is fair.

**Corollary 7′ (generalized dicyclic groups).** Let A be a finite abelian group, z ∈ A of order 2, and
Dic(A, z) = ⟨A, τ⟩ with τ² = z and τaτ⁻¹ = −a. Every connected Cayley graph Cay(Dic(A, z), S) is fair.

So Fair Traversal holds for every connected Cayley graph of every finite group that has an abelian subgroup A of
index 2 and an element outside A acting on A by inversion (such an element τ has z = τ² ∈ A with z = τzτ⁻¹ = −z, so
the group is Dih(A) or Dic(A, z)). Theorem 8 (§8, preliminary) extends this to τ acting by suitable power maps.

### 7.1 Model and reduction

m = |A|, n = 2m. Write S = R ∪ Fτ with R = −R ⊆ A ∖ {0} (rotations) and F ⊆ A (reflections bτ, all involutions).
Identify a ↔ (a, 0), aτ ↔ (a, 1). Right multiplication gives the edges
  (a, 0) ~ (a + r, 0), (a, 1) ~ (a − r, 1) for r ∈ R (so both sides carry Cay(A, R)),
  (a, 0) ~ (a + b, 1) for b ∈ F ((aτ)(bτ) = a − b, so this is the same edge seen from side 1).
Left multiplications are automorphisms; left multiplication by g ∈ A is (x, i) ↦ (x + g, i).

Put K_0 = ⟨R⟩, K_F = ⟨F − F⟩ (= ⟨b − b_1 : b ∈ F⟩), M_R = [A : K_0], M_F = [A : K_F], r = |R|, f = |F|. Since
(bτ)(b′τ) = b − b′, ⟨S⟩ ∩ A = K_0 + K_F, so S generates iff F ≠ ∅ and K_0 + K_F = A.

*Classes:* the inverse pairs {s, −s} ⊆ R (size 1 for involutions) form C_R, and the reflection classes are the
singletons {bτ}, b ∈ F. For a Hamiltonian path P let w_c(P) be its number of edges in class c. An edge {u, us} lies
on exactly one left translate gP per class-c edge of P if s² ≠ 1 (g{x, xs} = {u, us} forces g = ux⁻¹), and on exactly
two if s² = 1 (g = ux⁻¹ or usx⁻¹); this is Lemma 1 (§2) read for any group. So it lies on (2/|c|) · w_c(P) of the n
left translates of P. Hence a rational convex combination of Hamiltonian paths whose average class vector is

  w*_c = |c|(2m − 1)/(r + f)

gives a fair multiset (clear denominators and take all left translates). Let Q = conv{w(P)}. If m = 1 the graph is
K_2; assume m ≥ 2.

### 7.2 Lemma 7.1 (directed snake in an abelian group)

Let B be a finite abelian group, (d_1, …, d_s) a sequence generating B, B_i = ⟨d_1, …, d_i⟩. There is a Hamiltonian
path of the "directed" Cayley graph, x_0 = 0, x_t − x_{t−1} = d_{i_t}, in which index i is used
[B : B_{i−1}] − [B : B_i] times.

*Proof.* Given Q_{i−1} on B_{i−1} from 0 to u, let q = [B_i : B_{i−1}] and concatenate the translates
(tu + td_i) + Q_{i−1}, t = 0, …, q − 1: block t lists the coset td_i + B_{i−1} (u ∈ B_{i−1}) and ends at
(t + 1)u + td_i, one step d_i before the start of block t + 1. ∎ (This is the classical coset construction; see the
survey of Witte and Gallian.)

### 7.3 Lemma 7.2 (two families of realisable greedy vectors)

Set functions (T = ∪U for U ⊆ C_R; every set function is 0 at ∅ by definition; for v_{F,i} the formula would give
M_R resp. m there, and the first greedy increments M_R and m below depend on this convention):
  v_{R,1}(U) = 2m − 2[A : ⟨T⟩],      v_{R,2}(U) = M_F − [A : ⟨K_F, T⟩],
  v_{F,1}(T) = 2M_R − [A : ⟨K_0, T − T⟩],  v_{F,2}(T) = 2m − [A : ⟨T − T⟩]   (T ⊆ F nonempty).
For every ordering L_R of C_R and L_F of F there are Hamiltonian paths with class vectors
(g^{L_R}(v_{R,1}), g^{L_F}(v_{F,1})) (Family 1) and (g^{L_R}(v_{R,2}), g^{L_F}(v_{F,2})) (Family 2). Here
B̄_j = (⟨b_1 − b_i : i ≤ j⟩ + K_0)/K_0 (so B̄_1 = 0).

*Family 1 (rotations first).* L_R = (c_1, …, c_a) with representatives r_j, L_F = (b_1, …, b_f).
1. Lemma 7.1 on K_0 with (r_1, …, r_a): Q_0 from 0 to u ∈ K_0, class c_j used [K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]
   times, where K^{(j)} = ⟨r_1, …, r_j⟩.
2. P_1: (Q_0, side 0) from (0, 0) to (u, 0); the edge b_1τ to (u + b_1, 1); then (u + b_1 − Q_0, side 1) to (b_1, 1).
   A step +r_j of Q_0 becomes a side-1 step −r_j, i.e. right multiplication by r_j: same class. P_1 covers
   K_0 × {0} ∪ (K_0 + b_1) × {1}, from (0, 0) to (b_1, 1).
3. In Ā = A/K_0 the elements (b_1 − b_j) + K_0, j ≥ 2, generate (K_0 + K_F = A). Lemma 7.1 gives coset
   representatives a_0 = 0, a_t = a_{t−1} + b_1 − b_{i_t} running through all M_R cosets.
4. Concatenate a_0 + P_1, …, a_{M_R−1} + P_1. The end (a_{t−1} + b_1, 1) and the next start
   (a_t, 0) = (a_{t−1} + b_1 − b_{i_t}, 0) are joined by the reflection b_{i_t}τ.
5. Counts: c_j: 2M_R([K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]) = 2[A : K^{(j−1)}] − 2[A : K^{(j)}]; b_1: M_R; b_j (j ≥ 2):
   [Ā : B̄_{j−1}] − [Ā : B̄_j]. These are the greedy increments of v_{R,1} and v_{F,1}.

*Family 2 (reflections first).* (If R = ∅ then K_F = A and Family 2 is Family 1.)
1. Lemma 7.1 on K_F with d_j = b_1 − b_{j+1} (j = 1, …, f − 1) gives a_0 = 0, a_t = a_{t−1} + b_1 − b_{i_t} running
   through K_F. The blocks a_t + ((0, 0), (b_1, 1)), joined by the reflections b_{i_t}τ, form a Hamiltonian path of
   K_F × {0} ∪ (K_F + b_1) × {1} from (0, 0) to some (w + b_1, 1), with the greedy counts of L_F for
   T ↦ 2|K_F| − [K_F : ⟨T − T⟩] (b_1: |K_F| times). (F ⊄ K_F in general; only F ⊆ b_1 + K_F.)
2. Add c_1, …, c_a in turn: L_j = ⟨K_F, r_1, …, r_j⟩, q_j = [L_j : L_{j−1}]. The current path P covers
   L_{j−1} × {0} ∪ (L_{j−1} + b_1) × {1} from (0, 0) to (v, σ), so v ∈ L_{j−1} if σ = 0 and v ∈ b_1 + L_{j−1} if
   σ = 1. If q_j ≥ 2:
   * σ = 0: concatenate (tv + tr_j) + P, t < q_j, joined by side-0 steps +r_j;
   * σ = 1: alternate tr_j + P (t even, (tr_j, 0) → (v + tr_j, 1)) and tr_j + reverse(P) (t odd), joined by side-1
     steps (t even) and side-0 steps (t odd), all in class c_j.
   Translations by A and reversal preserve classes, so the new path has q_j copies of the old counts plus q_j − 1
   joins of class c_j. It starts at (0, 0) and ends on side 0 if σ = 0 or q_j is even, on side 1 otherwise, so the
   hypothesis of the next stage holds. If q_j = 1 nothing is done.
3. At the end L_a = K_F + K_0 = A. F-counts are multiplied by M_F (giving the increments of v_{F,2}), and c_j is used
   (q_j − 1)[A : L_j] = [A : L_{j−1}] − [A : L_j] times (increments of v_{R,2}). ∎

### 7.4 Blending and Weber's theorem

Let P_{R,i} = conv{g^{L_R}(v_{R,i})} (ground set C_R) and P_{F,i} = conv{g^{L_F}(v_{F,i})} (ground set F). The two
orderings are independent, so P_{R,i} × P_{F,i} ⊆ Q (i = 1, 2), and by convexity, for λ ∈ [0, 1],
(λP_{R,1} + (1 − λ)P_{R,2}) × (λP_{F,1} + (1 − λ)P_{F,2}) ⊆ Q. For v^λ = λv_1 + (1 − λ)v_2 the greedy vectors
satisfy g^L(v^λ) = λg^L(v_1) + (1 − λ)g^L(v_2), so conv{g^L(v^λ)} ⊆ λP_1 + (1 − λ)P_2.

By Lemma 4 (§2; Weber's theorem), a rational vector x with x(T) ≤ v(T) for all T and x(E) = v(E), for a rational set
function v, is a convex combination of the greedy vectors of v with rational coefficients. (The real anticore lies in
the real convex hull of the greedy vectors; it need not consist of rational points, but all data here are rational.)
So w* ∈ Q, with rational coefficients, once λ ∈ [0, 1] is rational and chosen with v^λ_R(C_R) = w*(C_R) and

  (R) w*(U) ≤ v^λ_R(U) for all U ⊊ C_R,   (F) w*(T) ≤ v^λ_F(T) for all T ⊊ F.

(The F-total then matches automatically: both families have 2m − 1 edges.)

*R = ∅* (Haar graphs): Family 1 alone (λ = 1): v(T) = 2m − m/h_T, h_T = |⟨T − T⟩| ≥ |T|; for every T ⊊ F nonempty,
t/f ≤ t/(t + 1) ≤ h_T/(h_T + 1) and v(T) − w*(T) ≥ (m − m/h_T + h_T)/(h_T + 1) > 0. So assume r ≥ 1.
Common forms used below (h_R = |K_0|, h_F = |K_F|): N_λ = m(2r − r/h_F − f/h_F) + f and
N_{1−λ} = 2m(f − f/h_R − r/h_R) + r.

*λ.* With V_1 = v_{R,1}(C_R) = 2m − 2M_R and V_2 = v_{R,2}(C_R) = M_F − 1, λ = N_λ/D and 1 − λ = N_{1−λ}/D, where
  D = (r + f)(2m − 2M_R − M_F + 1) > 0 (2m − 2M_R ≥ m > M_F − 1, as h_R = |K_0| ≥ 2),
  N_λ = r(2m − 1) − (r + f)(M_F − 1) = r(2m − M_F) − f(M_F − 1),
  N_{1−λ} = f(2m − 1) − (r + f)(2M_R − 1) = f(2m − 2M_R) − r(2M_R − 1).
N_λ > 0: trivial if M_F = 1; else f ≤ h_F = |K_F| and N_λ ≥ (2h_FM_F − M_F) − h_FM_F + f = M_F(h_F − 1) + f.
N_{1−λ} > 0: if M_R = 1, N_{1−λ} ≥ (2m − 2) − (m − 1); else f ≥ 2 and, with r ≤ h_R − 1,
N_{1−λ} ≥ (2M_R + 1)(h_R − 1).

**Lemma 7.3 (R).** Let U ⊊ C_R be nonempty, T = ∪U, t = |T|, q = r − t ≥ 1, h_T = |⟨T⟩| ≥ t + 1. Since
w*(U) = (t/r)w*(C_R), (R) ⇔ N_λ · rΔ_1 ≥ N_{1−λ} · rΔ_2 with
  rΔ_1 = 2m(q − r/h_T) + 2tM_R > 0 (q − r/h_T ≥ t(q − 1)/(t + 1) ≥ 0 as h_T ≥ t + 1),
  rΔ_2 = t(M_F − 1) − rM_F(1 − 1/c), c = [⟨K_F, T⟩ : K_F].
- f = 1: K_F = 0, K_0 = A, M_R = 1, v_{R,2} = v_{R,1}/2, so v^λ_R is a multiple of v_{R,1} and (R) reads
  t/r ≤ v_{R,1}(U)/v_{R,1}(C_R) = (m − m/h_T)/(m − 1) = (m/(m − 1)) · (h_T − 1)/h_T. This holds because
  r ≥ t + 1 (U ⊊ C_R) and t ≤ h_T − 1 (T ⊆ ⟨T⟩ ∖ {0}), so t/r ≤ t/(t + 1) ≤ (h_T − 1)/h_T. (If ⟨T⟩ = A the
  right-hand side is 1 > t/r.)
- [K_0 : ⟨T⟩] = 1: then ⟨K_F, T⟩ = A and v^λ_R(U) = v^λ_R(C_R) ≥ w*(U).
- Otherwise (f ≥ 2, so h_F ≥ 2 and σ := f/h_F ≤ 1): N_λ = m(2r − r/h_F − σ) + f > m(3r/2 − 1), N_{1−λ} < 2fm, and if
  rΔ_2 > 0 (which forces t − r(1 − 1/c) > 0), N_{1−λ}rΔ_2 < 2σm²(t − r(1 − 1/c)).
  * q ≥ 2: rΔ_1 ≥ 2mt(q − 1)/(t + 1) (h_T ≥ t + 1), so N_λrΔ_1 > 2m²t(q − 1)(3(t + q)/2 − 1)/(t + 1) ≥ 2m²t.
  * q = 1: R ∖ T is one involution, [K_0 : ⟨T⟩] = 2, 2M_R = m/h_T, rΔ_1 = m(2 − (t + 2)/h_T) ≥ mt/(t + 1).
    c ≥ 2: t − r(1 − 1/c) ≤ (t − 1)/2 (≤ 0 if t = 1), and N_λrΔ_1 > m²t(3t + 1)/(2(t + 1)) > m²(t − 1).
    c = 1: ⟨T⟩ ≤ K_0 ∩ K_F, so M_F = [K_0 : K_0 ∩ K_F] ≤ 2. M_F = 1 gives rΔ_2 = 0. M_F = 2: rΔ_2 = t, f ≤ m/2,
    N_{1−λ} < m², m ≥ 2(t + 1), N_λ = (t + 1)(2m − 2) − f ≥ (2t + 1/2)m, so N_λrΔ_1 ≥ m²t(4t + 1)/(2(t + 1)) > m²t. ∎

**Lemma 7.4 (F).** (r ≥ 1.) Let T ⊊ F be nonempty, t = |T|, q = f − t ≥ 1, h_T = |⟨T − T⟩| ≥ t. Then
(F) ⇔ N_{1−λ} · fΓ_2 ≥ N_λ · fΓ_1, where
  fΓ_2 = m(2q − f/h_T) + tM_F > 0,  fΓ_1 = t(2M_R − 1) − f(2M_R − M_R/c) ≤ (t − q)M_R − t,
c = [⟨K_0, T − T⟩ : K_0]; fΓ_2 > 0 because 2q − f/h_T ≥ 2q − 1 − q/t ≥ 0 and tM_F > 0. If t ≤ q, fΓ_1 < 0. If
t > q ≥ 1 (so t ≥ 2, f ≥ 3) and fΓ_1 > 0: with ρ = r/h_R ≤ 1 − 1/h_R, N_λ < 2rm gives N_λfΓ_1 < 2ρ(t − q)m²;
N_{1−λ} = 2m(f − f/h_R − ρ) + r with f − f/h_R − ρ ≥ (f − 1)(1 − 1/h_R) > 0, and fΓ_2 ≥ m(2q − 1 − q/t) with
2q − 1 − q/t > 0 (t > q), give N_{1−λ}fΓ_2 > 2m²(f − f/h_R − ρ)(2q − 1 − q/t). The difference of the two brackets is
decreasing in ρ; at ρ = 1 − 1/h_R it is (1 − 1/h_R)[(t + q − 1)(2q − 1 − q/t) − (t − q)], which is 0 for q = 1 and
positive for q ≥ 2. With the strict inequalities, N_{1−λ}fΓ_2 > N_λfΓ_1. ∎

Lemmas 7.2–7.4 and §7.4 prove Theorem 7. ∎

### 7.5 Proof of Corollary 7′

Write S = R ∪ Fτ; (bτ)⁻¹ = (b + z)τ, so F = F + z. In the model (a, 0) = a, (a, 1) = aτ, right multiplication gives
(a, i) · r = (a ± r, i) and (a, 0) · bτ = (a + b, 1), (a, 1) · bτ = (a − b + z, 0); the last edge is
(a′, 0) ~ (a′ + b′, 1) with a′ = a − b + z and b′ = b + z ∈ F. So Cay(Dic(A, z), S) has exactly the edge set of the
Dih(A) model with the same R and F, i.e. it is the graph Cay(Dih(A), R ∪ Fτ) on the same vertex set A × {0, 1}. It is
connected because Cay(Dic(A, z), S) is, so R ∪ Fτ generates Dih(A), and Theorem 7 applies. Examples: the dicyclic
groups Dic_n and the generalized quaternion groups Q_{2^k}. ∎

The reduction is known in substance: every Cayley graph of a generalized dicyclic group is a Cayley graph of the
generalized dihedral group on the same A (implicit in Morris, Spiga and Verret 2015, Lemma 3.2, with Godsil's
automorphism ι; they do not state it in this form). The edge-set computation above is a self-contained proof.

### 7.6 Computer checks (sanity checks, not part of the proof; `code/dihedral/`)

- `exp7.py 24 3000 1` builds the Family 1 and Family 2 paths for random A (|A| ≤ 24), R, F and orderings and checks
  that each is Hamiltonian with class counts equal to the stated greedy vectors: 5,558 paths, 0 failures
  (`exp7.out`).
- `exp6.py` checks λ ∈ [0, 1] and (R), (F) for every subset, in exact rational arithmetic. `exp6.py 8`: every abelian
  group of order ≤ 8, every symmetric R and every nonempty F with K_0 + K_F = A, 44,667 instances, 0 failures
  (`exp6_full8.out`; the counts printed are cumulative). `exp6.py 15 8 3000 1`: orders 9 to 15 with |F| ≤ 8 and at
  most 3,000 random pairs per group (`exp6_sampled15.out`), 37,269 instances for orders 2 to 15 in all, 0 failures.
- `exp8.py` checks the edge-set identity of Corollary 7′ on 2,033 random instances (|A| ≤ 24, all z of order 2):
  identical edge sets (`exp8.out`).
- Our census check (Equal Halves repository v1.2.0, `other-conjectures/RESULTS.md`) found every connected
  vertex-transitive graph on at most 47 vertices fair (by linear programming, with each solution re-checked), which
  includes every connected Cay(Dih(A), S) with |A| ≤ 23.

### 7.7 Credits and remarks

- **Hamiltonian paths are known.** Witte (1982), Theorem 5.1: if Γ has an index-2 subgroup all of whose subgroups are
  normal in Γ, every connected Cayley graph of Γ has a Hamiltonian path. This covers Dih(A), Dic(A, z) and the groups
  of Theorem 8, so Lovász's conjecture for these groups is known. We have **not read** Witte's paper; we rely on the
  statement as quoted by Miraftab and Stavropoulos (2022). The new content of Theorem 7 is the edge-class counts and
  the equal-weight combination.
- **Even valency on D_{2p}.** Zhou, Xu, Cui, Feng and Ding (2020) proved that every connected Cayley graph on D_{2p}, p
  prime, has a Hamilton decomposition (in odd valency, Hamilton cycles plus a perfect matching). In even valency this
  gives fairness at once (§9, "Hamilton decompositions give fairness"), so that case of Theorem 7 follows from their
  theorem, though it does not seem to have been stated. Odd valency does not follow, because matching edges lie on no
  path.
- With f = 1 the graph is Cay(A, R) □ K_2 (also covered by Theorem 1); with R = ∅ it is a Haar graph H(A, F).
- The parity obstruction (from the same brainstorm; not used in the proof and not checked here): orderings that put a
  rotation of even order between two reflections can have unrealisable greedy vectors (Gemini 4 Neon's example: D_6,
  S = {τ, ρ³, ρτ}). The proof never uses such orderings.

## 8. Theorem 8 (preliminary): Fair Traversal for index-2 extensions by a power map (paper only, new in v1.2)

**Status, stated plainly.** Paper proof (Claude Code agents) plus computer checks. **One** independent referee so far:
Fable (Anthropic), in a fresh context, found it **correct** with ten presentation issues; issues 1–9 are fixed in the
text below, and issue 10 (a missing sub-case of the case f = 1 in Lemma 7.3) is fixed in §7.4 (report:
`reviews/ftpow-r1-fable.md`). It had not been refereed
by Astra 6.2 or Gemini 4 Neon before this release, except in the pre-publication review of the release itself
(`reviews/prepub-v1.2-*.md`). We publish it now, labelled preliminary, to give it a dated public record; treat it as
less checked than Theorems 1–7.

Theorem 8 extends Theorem 7 and Corollary 7′ from τ acting by inversion to τ acting by a power map a ↦ ka.

**Theorem 8.** Let A be a finite abelian group with exponent e, k an integer with k² ≡ 1 (mod e), and z ∈ A with
kz = z. Let Γ = Γ(A, k, z) = A ∪ Aτ be the group with τaτ⁻¹ = ka (a ∈ A) and τ² = z. Assume

  (O) k ≡ 1 or k ≡ −1 modulo the odd part o of e.

Then for every S ⊆ Γ ∖ {1} with S = S⁻¹ and ⟨S⟩ = Γ, Cay(Γ, S) (x ~ xs) is fair.

(O) holds automatically when o is a prime power (k² ≡ 1 mod p^b forces k ≡ ±1 mod p^b), and for k = ±1 (k = −1 is
Theorem 7 and Corollary 7′; k = 1, Γ abelian, is in Theorem 1).

**Corollary 8′.** Fair Traversal holds for every connected Cayley graph of
- every finite group Γ with a cyclic subgroup C = ⟨ρ⟩ of index 2 such that |C| = 2^a p^b (p an odd prime,
  a, b ≥ 0). Indeed, for τ ∉ C, conjugation by τ is an automorphism of C, hence a power map ρ ↦ ρ^k; z := τ² ∈ C
  centralises C, so k² ≡ 1 (mod |C|); τ commutes with τ², so kz = z; thus Γ = Γ(C, k, z), and k² ≡ 1 mod p^b forces
  k ≡ ±1 mod p^b. In particular every finite 2-group with a cyclic subgroup of index 2: ℤ_{2^n},
  ℤ_{2^{n−1}} × ℤ_2, D_{2^n}, Q_{2^n}, the semidihedral groups
  SD_{2^n} = ⟨ρ, τ | ρ^{2^{n−1}}, τ², τρτ⁻¹ = ρ^{2^{n−2}−1}⟩ and the modular groups
  M_{2^n} = ⟨ρ, τ | ρ^{2^{n−1}}, τ², τρτ⁻¹ = ρ^{2^{n−2}+1}⟩;
- more generally every Γ(A, k, z) with (O), e.g. A = ℤ_120 with k = 91 (k ≡ 3 mod 8, k ≡ 1 mod 15;
  k² = 8281 ≡ 1 mod 120), or A = ℤ_8 × ℤ_2 × ℤ_15 with the same k.

Condition (O) is sufficient for the method; without it the method can fail (§8.5). We do not know whether Fair
Traversal fails there (our census found every vertex-transitive graph on at most 47 vertices fair).

### 8.1 Model

m = |A|, n = 2m; identify a ↔ (a, 0), aτ ↔ (a, 1). Multiplication: (a, 0)(b, 0) = (a + b, 0),
(a, 0)(b, 1) = (a + b, 1), (a, 1)(b, 0) = (a + kb, 1), (a, 1)(b, 1) = (a + kb + z, 0). (This is a group: θ = k· is an
automorphism of A with θ² = id and θ(z) = z.) Write S = R ∪ Fτ with R = −R ⊆ A ∖ {0} and F ⊆ A. Right
multiplication gives the edges

  (a, 0) ~ (a + r, 0),  (a, 1) ~ (a + kr, 1)   (r ∈ R),       (a, 0) ~ (a + b, 1)   (b ∈ F).

The edge of (a, 1) by bτ is {(a, 1), (a + kb + z, 0)} = {(a′, 0), (a′ + b*, 1)} with a′ = a + kb + z and
b* = −kb − z; since (bτ)⁻¹ = b*τ and S = S⁻¹, F is closed under b ↦ b* (an involution: b** = k²b + kz − z = b). So the
edge set is that of the Dih(A) model of §7.1 except that side 1 carries Cay(A, kR) instead of Cay(A, R). Left
multiplication by (g, 0) is the translation (x, i) ↦ (x + g, i), an automorphism.

*Label convention:* the edge (a, 0) ~ (a + b, 1) has label b (side-1 coordinate minus side-0 coordinate) and lies in
the class {b, b*}. Translations (x, i) ↦ (x + g, i) and reversal preserve labels and classes.

Classes (left-translation orbits of edges): C_R = the pairs {r, −r} ⊆ R (a class contains the side-0 edges labelled
±r and the side-1 edges with difference ±kr, even if ±kr is itself in R), and the reflection classes {b, b*} ⊆ F (size
1 when bτ is an involution, 2 otherwise). As in §7.1 (the translation count holds in any group), a rational convex
combination of Hamiltonian paths with average class vector w*_c = |c|(n − 1)/|S| gives a fair multiset. r = |R| and
f = |F| (element counts), |S| = r + f.

**Lemma 8.0 (subgroups).** Every subgroup of A is k-invariant. Let T = T_R ∪ T_Fτ be a union of classes and
W = ⟨T_R, T_F − T_F⟩ ≤ A. If T_F = ∅, ⟨T⟩ = ⟨T_R⟩; otherwise, for any b ∈ T_F, ⟨T⟩ = W ∪ (W + b)τ and
|⟨T⟩| = 2|W|.

*Proof.* ka ∈ ⟨a⟩. Let T_F ≠ ∅, b ∈ T_F, H = W ∪ (W + b)τ. H ⊆ ⟨T⟩: T_R ⊆ ⟨T⟩, c − c′ ∈ ⟨T⟩ for c, c′ ∈ T_F (since
(c, 1) = (c − c′, 0)(c′, 1)), and (w + b)τ = w · bτ. H is a subgroup: (w, 0)(w′, 0), (w, 0)(w′ + b, 1) ∈ H;
(w + b, 1)(w′, 0) = (w + b + kw′, 1) ∈ H (kW = W); (w + b, 1)(w′ + b, 1) = (w + kw′ + b + kb + z, 0) =
(w + kw′ + (b − b*), 0) ∈ H since b* ∈ T_F (T is a union of classes). T ⊆ H (c = (c − b) + b). ∎

So for every union of classes, v(T) = n − n/|⟨T⟩| is given by exactly the formula of the Dih(A) model with the same
(A, R, F) (§7.3), and k does not enter. In particular ⟨S⟩ = Γ iff F ≠ ∅ and K_0 + K_F = A, where K_0 = ⟨R⟩ and
K_F = ⟨F − F⟩; M_R = [A : K_0], M_F = [A : K_F]. Note b − b* ∈ K_F, so F ⊆ b_1 + K_F and
⟨Fτ⟩ = K_F ∪ (K_F + b_1)τ.

### 8.2 Lemma 8.A (alternating snake)

Let q ≥ 1 and k an integer with gcd(k, q) = 1. Call a sequence c_0 = 0, c_1, …, c_{q−1} of integers *alternating* if
c_{t+1} − c_t ∈ {k, −k} for even t and ∈ {1, −1} for odd t, and the c_t are distinct mod q.
(a) If k ≡ ±1 (mod q), an alternating sequence exists. (b) If q is even, an alternating sequence exists.

*Proof.* (a) If k ≡ ε (mod q), ε = ±1, take steps εk (even t) and +1 (odd t): c_t ≡ t.
(b) k is odd. Let g = gcd(k + 1, q) (even) and h = q/g. Take g/2 super-blocks; super-block j (j = 0, …, g/2 − 1) is
x_j, x_j + k, x_j + (k + 1), x_j + (k + 1) + k, …, x_j + (h − 1)(k + 1), x_j + (h − 1)(k + 1) + k, i.e. h pairs
(+k, +1) with the last +1 omitted, and super-block j + 1 starts one step −1 after the last element of super-block j:
x_{j+1} = x_j + (h − 1)(k + 1) + k − 1 = x_j + h(k + 1) − 2 ≡ x_j − 2 (mod q) (as q | h(k + 1)). Each super-block has
even length 2h, so the steps alternate k-type / 1-type and start with +k. Super-block j covers the residues
x_j + ⟨k + 1⟩ (even positions) and x_j + k + ⟨k + 1⟩ (odd positions) of ℤ_q, h elements each (⟨k + 1⟩ = gℤ_q has h
elements). gℤ_q has the g cosets i + gℤ_q (0 ≤ i < g); x_j ≡ −2j covers the even i and x_j + k (k odd, g even) the
odd i, each exactly once for 0 ≤ j < g/2. So all q residues are covered once. ∎

(For odd q with k ≢ ±1, e.g. q = 15, k = 4, no alternating sequence exists (exhaustive search during development;
not load-bearing). This is where (O) is used.)

Under (O), every cyclic quotient L′/L of order q of subgroups L ≤ L′ ≤ A satisfies (a) or (b): q divides e (the
exponent of a section divides e), so gcd(k, q) = 1 (k² ≡ 1 mod e); if q is odd, q | o and k ≡ ±1 mod q.

### 8.3 Lemma 8.B (two realisable families)

Let L_R be an ordering of C_R (representatives r_1, …, r_a) and L_Φ an ordering of the reflection classes, written as
an ordering b_1, …, b_f of F in which the two elements of each class of size 2 are adjacent. Then there are
Hamiltonian paths with class vectors (g^{L_R}(v_{R,1}), g^{L_Φ}(v_{F,1})) (Family 1) and
(g^{L_R}(v_{R,2}), g^{L_Φ}(v_{F,2})) (Family 2), where v_{R,i}, v_{F,i} are the set functions of Lemma 7.2 and the
greedy vectors are taken over classes. (v_{R,i} and v_{F,i} are defined by the dihedral formulas on all subsets; by
Lemma 8.0 they coincide on unions of classes with U ↦ v(U), U ↦ v(U ∪ Fτ) − v(Fτ), T ↦ v(R ∪ Tτ) − v(R),
T ↦ v(Tτ), which is all that the greedy vectors over classes and §8.4 use.)

In both families the paths below have, *per element* b ∈ F (by label), exactly the reflection counts of the dihedral
construction for the element ordering (b_1, …, b_f); summing over a class {b, b*} (adjacent in the ordering) gives the
class increment of v_{F,i}, because the class-prefix sets are element-prefix sets. Rotation counts are per class.

*Family 1 (rotations first).*
1. Lemma 7.1 on K_0 with (r_1, …, r_a): Q_0 = (q_0 = 0, …, q_{h−1} = u), h = |K_0|, steps r_j, class c_j used
   [K_0 : K^{(j−1)}] − [K_0 : K^{(j)}] times.
2. P_1 = (q_0, 0), …, (q_{h−1}, 0), then (u + b_1 + k(u − q_i), 1) for i = h − 1, …, 0. The edge (u, 0) ~ (u + b_1, 1)
   is the reflection b_1; consecutive side-1 vertices differ by k(q_{i+1} − q_i) = k · (±r_j), a side-1 edge of
   class c_j. The side-1 vertices are distinct and form b_1 + K_0 (kK_0 = K_0). P_1 covers
   K_0 × {0} ∪ (b_1 + K_0) × {1} and ends at (b_1 + (1 + k)u, 1), with (1 + k)u ∈ K_0.
3. In Ā = A/K_0 the classes of b_1 − b_j (j ≥ 2) generate (K_0 + K_F = A). Lemma 7.1 in Ā gives indices i_1, i_2, …
   such that ā_0 = 0, ā_t = ā_{t−1} + (b_1 − b_{i_t}) runs through Ā. Put a_0 = 0,
   a_t = a_{t−1} + (1 + k)u + b_1 − b_{i_t}; then a_t ≡ ā_t mod K_0.
4. Concatenate a_0 + P_1, a_1 + P_1, …: block t − 1 ends at (a_{t−1} + b_1 + (1 + k)u, 1), which is joined to
   (a_t, 0) by the reflection edge with label b_{i_t}. Block t covers (a_t + K_0) × {0} ∪ (a_t + b_1 + K_0) × {1};
   these are disjoint for distinct ā_t and cover A × {0, 1}.
5. Counts, as in §7.3 (side 1 of each block repeats the rotation counts of Q_0): c_j:
   2M_R([K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]); b_1: M_R; b_j (j ≥ 2): [Ā : B̄_{j−1}] − [Ā : B̄_j], with
   B̄_j = (⟨b_1 − b_i : i ≤ j⟩ + K_0)/K_0.

*Family 2 (reflections first).*
1. Haar part, verbatim Family 2 step 1 of §7.3 (it uses only the edges (a, 0) ~ (a + b, 1), which are the same here):
   a path P of K_F × {0} ∪ (K_F + b_1) × {1} from (0, 0), alternating between the sides, so it ends on side 1.
2. Add c_1, …, c_a in turn: L_j = ⟨K_F, r_1, …, r_j⟩, q = [L_j : L_{j−1}], L_j/L_{j−1} cyclic generated by
   r_j + L_{j−1}, on which multiplication by k is an automorphism. The current P covers
   L_{j−1} × {0} ∪ (L_{j−1} + b_1) × {1}, from (0, 0) to (v, σ), so v ∈ L_{j−1} if σ = 0 and v ∈ b_1 + L_{j−1} if
   σ = 1. If q = 1 do nothing. Otherwise:
   * σ = 0: blocks g_t + P, g_0 = 0, g_{t+1} = g_t + v + r_j (side-0 joins (g_t + v, 0) ~ (g_t + v + r_j, 0)); the
     g_t ≡ t r_j cover L_j/L_{j−1}. Ends on side 0.
   * σ = 1: take an alternating sequence (c_t) for (q, k) (Lemma 8.A, using (O)) and g_t = c_t r_j. Block t is
     g_t + P for even t (from (g_t, 0) to (g_t + v, 1)) and g_t + reverse(P) for odd t (from (g_t + v, 1) to
     (g_t, 0)). Even t: the join (g_t + v, 1) ~ (g_t + v ± kr_j, 1) = (g_{t+1} + v, 1) is a side-1 edge of class c_j;
     odd t: the join (g_t, 0) ~ (g_t ± r_j, 0) = (g_{t+1}, 0) is a side-0 edge of class c_j. The g_t are distinct
     mod L_{j−1}, so the blocks cover L_j × {0} ∪ (L_j + b_1) × {1}. The new path starts at (0, 0) and ends on side 1
     if q is odd (last block forward), on side 0 if q is even.
   Counts: q copies of the old counts plus q − 1 joins of class c_j, as in §7.3.
3. At the end L_a = K_F + K_0 = A. ∎

### 8.4 Blending

As in §7.4, with ground sets C_R and the reflection classes Φ. By Lemma 8.0 the set functions v_{R,i}, v_{F,i}, the
numbers V_1, V_2, D, N_λ, N_{1−λ}, λ and the target totals are exactly those of the Dih(A) model with the same
(A, R, F) (r, f element counts; w*(T) = |T|(2m − 1)/(r + f) for every union T of classes). The anticore conditions
needed here, (R) for unions U ⊊ C_R and (F) for unions T ⊊ F of classes, are among those proved in Lemmas 7.3 and
7.4: (A, R, F) is itself an instance of Theorem 7 (F ≠ ∅ arbitrary, K_0 + K_F = A, the same rotation classes, the same
w*(T)), and Lemmas 7.3–7.4 are statements about (A, R, F) alone, for all U ⊊ C_R and all T ⊊ F; unions of reflection
classes are a subfamily. Both families have 2m − 1 edges, so the totals match. With Lemma 8.B and Lemma 4 (§2) applied
to v^λ_R on C_R and v^λ_F on Φ, w* is a rational convex combination of class vectors of Hamiltonian paths; take all
left translates. (R = ∅: Family 1 alone, as in §7.4; m = 1: K_2.) ∎

### 8.5 Limits of the method

- Γ = ℤ_15 ⋊_4 ℤ_2 ≅ ℤ_3 × D_5, S = {τ, ρ^{±1}} (two 15-cycles, steps +1 and +4, joined by the matching
  (a, 0) ~ (a, 1)): (O) fails. The reflections-first greedy vector (14, 15) is not realisable, the rotations-first one
  (28, 1) is, and the target (58/3, 29/3) is not in the hull of the realisable greedy vectors. So any proof for this
  graph must use Hamiltonian paths that are not of the nested type used here. The graph is still fair (census).
- Non-power θ (e.g. ℤ_3² with θ = diag(1, −1), i.e. ℤ_3 × S_3, or θ on ℤ_2³ not fixing ⟨R⟩): rotations-first
  orderings can fail when ⟨R⟩ is not θ-invariant, and the hull of the realisable greedy vectors can miss the target
  (`test1.py`: 62 of 3,600 sampled S on order 18, `t1_18.log`).
- Dedekind groups are already covered by Theorem 1′.

### 8.6 Computer checks (sanity checks, not part of the proof; `code/power/`)

- `run_t8.py 21000 1` (wrapping `exp_t8.py`) builds Family 1 and Family 2 exactly as above for random Γ(A, k, z)
  with (O) (A ∈ ℤ_6, ℤ_8, ℤ_9, ℤ_10, ℤ_12, ℤ_16, ℤ_18, ℤ_20, ℤ_24, ℤ_36, ℤ_40, ℤ_48, ℤ_4 × ℤ_2, ℤ_4², ℤ_5²,
  ℤ_8 × ℤ_2, ℤ_12 × ℤ_2, ℤ_16 × ℤ_2, every admissible k and z), random R and F (F closed under *), and random
  orderings: 21,000 instances × 2 families, every path Hamiltonian in Cay(Γ, S) (edges checked by group
  multiplication) with class counts equal to the greedy vector of v(T) = n − n/|⟨T⟩| computed from the group; the
  non-trivial case (b) of Lemma 8.A was used 474 times (`run_t8.out`).
- `blend_t8.py 3000 1`: exact rational check of 0 ≤ λ ≤ 1 and of (R), (F) on all unions of classes, with v computed
  from the group, and of Lemma 8.0's order formula: 3,000 random instances (including ℤ_15 and ℤ_21, which violate
  (O)), 44,775 inequalities, 0 failures (`blend_t8.out`).
- `test2.py` (an independent dynamic program for nested realisability, `nest.py`): for ℤ_8 (k = 3, 5), ℤ_12 (5, 7),
  ℤ_16 (7, 9), ℤ_24 (5, 7, 11, 13, 17, 19), ℤ_8 × ℤ_2 (3, 5), ℤ_12 × ℤ_2 (5, 7), all z, 30–40 random S each: every
  rotations-first and reflections-first ordering is realisable and the target lies in the hull; ℤ_15 (k = 4, 11) and
  ℤ_21 (k = 8, 13), which violate (O), have reflections-first failures, as §8.2 predicts. Logs: `t2.log` (ℤ_8, ℤ_12, ℤ_15,
  ℤ_16; that run then stopped with an error while constructing a later group) and `t2b.log` (ℤ_24, ℤ_8 × ℤ_2,
  ℤ_12 × ℤ_2, ℤ_21). (Paths in its traceback are shortened.)

*Credit.* The proof of Theorem 8 is ours (Claude Code agents); Fable refereed it (above). Lean: not started.


===== FILE <attachment>/NOTE-part3-sections9-11-refs.md =====
(NOTE.md lines 1223-end: sections 9-11 and references; section 9 is unchanged from v1.1 except its number)
## 9. Remarks

- **LP form.** By LP duality, a vertex-transitive graph G is fair iff for every Aut(G)-invariant edge weighting y some
  Hamiltonian path has total weight ≥ (n − 1) · (mean edge weight). Lemma 3 together with the snake (order the
  generators by decreasing weight) is exactly this certificate for every translation-invariant y.
- **Edge-transitive graphs** (Hamming, Johnson, Kneser and all distance-transitive graphs) are fair iff they have a
  Hamiltonian path. For them Fair Traversal is equivalent to Lovász's question for the class.
- **Hamilton decompositions give fairness.** If G splits into Hamilton cycles, deleting each edge of each cycle in
  turn gives a multiset in which every edge lies on exactly n − 1 paths. Bermond, Favaron and Maheo (1989) proved
  that every connected 4-valent Cayley graph of an abelian group is Hamilton-decomposable, so the 4-valent case of
  Theorem 1 already follows from their theorem (this consequence does not seem to have been stated). Odd degrees and
  general even degrees are not covered by that route.
- **Numerical check.** `code/ftab.py` and `code/exhaust.py` run the whole construction of Theorem 1 in exact rational
  arithmetic: the anticore inequalities of Lemma 3 for every set of generator classes, the Lemma 4 decomposition, a
  snake path for each ordering that the decomposition uses (checked to be a Hamiltonian path with the greedy counts),
  translation averaging with integer multiplicities, and a direct count of the paths through every edge. The
  exhaustive run covers every symmetric generating set S of each of the group presentations Z_2, …, Z_14, Z_2²,
  Z_2 × Z_4, Z_3², Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6: 1605 pairs (A, S) in all, counted per
  presentation and per labelled generating set (isomorphic graphs are not merged, and the isomorphic presentations
  Z_2 × Z_6 and Z_2² × Z_3 are both run). The random run is 231 accepted seeded trials with |A| ≤ 30 (not
  deduplicated). All pass. The scripts order the generator classes {s, −s} rather than the individual elements of S;
  this is Lemma 2 for an ordering of S that puts s and −s next to each other. The scripts are a sanity check, not part
  of the proof. `code/nonnormal_witness.py` is the exhaustive search for the two examples after Theorem 1′.

## 10. The Lean formalisation (Theorems 1–6)

`FTAbelian.lean` (928 lines; Lean v4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, the version Left to
Solve CI uses) proves

```lean
theorem FTAbelian.main_abelian_cayley :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
        (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
```

This is the Left to Solve statement `OMA.S_gillibert_fair_traversal.main` (PR #339) with the hypothesis
`IsVertexTransitive G` replaced by the abelian-labelling hypothesis; the conclusion is the same, word for word.
`isVertexTransitive_of_labelling` shows that the labelling implies `IsVertexTransitive G`, so the theorem covers a
subclass of #339's graphs. The labelling forces 0 ∉ S (no loops) and S = −S (symmetry), and with connectivity it
forces ⟨S⟩ = A (`closure_eq_top_of_connected`); conversely every connected Cayley graph of a finite abelian group has
such a labelling. So the hypothesis describes exactly the class of Theorem 1.

`Check.lean` restates the results without using the definitions of `FTAbelian.lean`: it copies #339's
`IsVertexTransitive` and conclusion verbatim, proves the #339 statement with all of #339's hypotheses kept and the
labelling added (`main_339_with_abelian_labelling`), states Theorem 1 for a Cayley graph `cay A S` written out from
scratch (`theorem1`), checks non-vacuity on the 5-cycle Cay(ℤ/5, {1, 4}) (`cycle5_fair`), and prints the axioms of
every main theorem. All report only `propext`, `Classical.choice` and `Quot.sound` (`BUILD-LOG.txt`).

`GDProduct.lean` (576 lines) proves Theorem 2 and the Lean part of Corollary 2.1:

```lean
def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
    (H.induce {x | x ∉ p.support}).Connected

theorem GDProduct.gdPlus_boxProd {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}
    (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) : GDPlus (G₁ □ G₂)
```

`gdPlus_boxProd` is the faithful one-sided theorem. `geodesicDeletion_boxProd` and `gd_boxProd` are corollaries with
extra hypotheses (see §3); `gdPlus_top`, `gdPlus_hamming` and `gdPlus_hypercube` give K_q (q ≥ 3), the Hamming graphs
H(d, q) (d ≥ 1, q ≥ 3) and the hypercubes Q_d (d ≥ 2), where `hammingGraph d q` joins two words of `Fin d → Fin q`
iff their Hamming distance is 1.

`FTProduct.lean` (871 lines) proves Theorem 3:

```lean
theorem FTProduct.ft_boxProd {V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
    (G : SimpleGraph V) (H : SimpleGraph W)
    (hGv : IsVertexTransitive G) (hHv : IsVertexTransitive H) (hV : 2 ≤ Fintype.card V)
    (hW : 2 ≤ Fintype.card W) (hG : FTConcl G) (hH : FTConcl H) : FTConcl (G □ H)
```

(In the file, V and its instances are section variables.) `IsVertexTransitive` is #339's definition and `FTConcl` is
#339's conclusion, verbatim.

`Check.lean` restates both against the definitions copied verbatim from #334 and #339: `theorem2` (the conclusion of
#334 passes from a connected G_2 to G_1 □ G_2 for every connected G_1), `main_334_boxProd` (the corollary with
extra hypotheses), `theorem3`, and `main_339_boxProd` (when G and H satisfy all hypotheses and the conclusion of #339,
so does G □ H). It checks by `Iff.rfl` that `GDPlus` and `FTConcl` are those verbatim definitions, and it checks
non-vacuity on the rook graph K_3 □ K_3 (`rook33_geodesicDeletion`), the hypercubes, and C_5 □ C_5
(`cycle5_box_cycle5_fair`). All main theorems report only `propext`, `Classical.choice` and `Quot.sound`
(`BUILD-LOG.txt`).

`GDAbelian.lean` (3,002 lines, new in v1.2) proves Theorems 5 and 6 and, by the peeling proof, Theorem 4; its
statements are displayed in §6.6. `Check.lean` §6 restates them against #334's definitions: it proves
`main_334_with_abelian_labelling` (#334's statement, all of its hypotheses kept and the labelling added, conclusion
verbatim), checks by the elaborator that `GDAbelian.main_abelian_cayley` has exactly the type of #334's `main` with
one added antecedent, states `theorem5` for the from-scratch Cayley graph `cay A S` of a finite abelian group and
`theorem6` for any abelian group with |S| ≥ 6, and checks non-vacuity on the 5-cycle (`cycle5_geodesicDeletion`) and
on the infinite graph Cay(ℤ, {±1, ±2, ±3}) (`int123_geodesicDeletion`). All report only `propext`,
`Classical.choice` and `Quot.sound` (`BUILD-LOG.txt`).

Theorems 1′, 5′, 7 and 8, the degree-5 statements of Theorem 6, Corollary 2.2 and the lattice proof of Theorem 4 are
not formalised.

This is not a Left to Solve submission: the Left to Solve statements are the full conjectures, which remain open.
(`main_abelian_cayley` would fit a reduction step of #334 that assumes an abelian labelling; see §11 for the
concurrent Left to Solve PR #14143, which proves that case.)

## 11. Novelty, credits and concurrent work

We searched Gillibert's repository and its PRs, Left to Solve (PRs and issues), Zenodo, GitHub code and repositories,
ProofAtlas and arXiv (27 November 2026, repeated for Theorem 4 at about 21:20 UTC and for Theorems 5–7 between 23:10
and 23:45 UTC) and found no prior statement of the general results claimed here, apart from our own v1.0.0 release of
Theorems 1–3 and the concurrent Left to Solve PRs described at the end of this section (Theorem 8 has had only a
recency check, not a separate literature search). Gillibert's notes contain the statements, the cases of cycles and complete graphs,
the examples K_{2,3} and Q_3, and the implication FT ⇒ Lovász (see §1); Corollary 2.1 uses his base cases. Some of
the classical papers below were checked only through abstracts, Crossref and secondary statements (marked †); for
Theorem 4 we read the relevant parts of the Bermond–Comellas–Hsu survey (§3), Gan–Mokhtar–Zhou and Kong–Rosenfeld (Theorem 6.1).

| Claim | Verdict |
|---|---|
| Theorem 1 | **new as far as we searched**. The 4-valent case follows from Bermond–Favaron–Maheo (1989)†; edge-transitive cases are trivial. The new step (as far as we searched) is Lemma 2 (the coset snake realises every greedy vector, after pairing each generator with its inverse), combined with Weber/Edmonds. |
| Theorem 1′ | **new as far as we searched** |
| Lemma 1 | standard (averaging over a regular group) |
| Lemma 2 | **new as far as we searched**. The coset snake itself is the classical inductive construction of Hamiltonian paths in connected Cayley graphs of abelian groups (see the survey of Witte and Gallian 1984†); tracking its generator counts is new as far as we searched. |
| Lemma 3 | **known in substance**: Mader (1971)† plus counting; Narayanan–Vartak (1981)† for edge-transitive graphs |
| Lemma 4 | **known**: Weber (1988), Theorem 14, applied to the dual game (we read the 1978 discussion paper); also Edmonds (1970)† and Shapley (1971)† since v is submodular; Derks (1992)† |
| Theorem 2 and Corollaries 2.1, 2.2 | **new as far as we searched**. Hypercubes Q_d, d ≥ 4, follow from Esfahanian (1989)†. Product-graph facts: Hammack–Imrich–Klavžar (2011)†. |
| Theorem 3 | **new as far as we searched**. The product snake is folklore; mixing two automorphism-averaged snakes is new as far as we searched. |
| Theorem 4 | **new as far as we searched**. No statement on deleting a geodesic (or any long path) from a 4-regular circulant or grid torus was found; fault-tolerance and restricted-connectivity results for circulants (Bermond–Comellas–Hsu 1995 survey, §3) delete a bounded number of vertices, while every C_n(a, b) has geodesics with at least about √(n/2) vertices (the diameter is at least that, by counting a ball), and C_n(1, 2) has geodesics with about n/4. The tori C_m □ C_n were already covered by Theorem 2. |
| Lattice model of type (i) | **known, standard**: 4-regular circulants as ℤ²/Λ with the grid adjacency (the L-shaped tile model of double-loop networks: Wong–Coppersmith 1974†, Fiol–Yebra–Alegre–Valero 1987†, as described in the Bermond–Comellas–Hsu survey); the distance formula d(0, πv) = min_λ ‖v − λ‖₁ is eq. (17) of Gan–Mokhtar–Zhou (2015), attributed there to Žerovnik–Pisanski (1993)†. Monotone lifts of geodesics are implicit in minimum distance diagrams. |
| Collar lemma (Case I) | **known in substance**: a special case of the border-connectedness theorem of digital topology (Rosenfeld 1974†; Kong–Rosenfeld 1989, Theorem 6.1), in the (4, 8) adjacency convention: the complement of a staircase is one 4-component, and N(T) is its border. Our proof is self-contained. |
| Contacts, rerouting and Case II of type (i); types (ii) and (iii) | **new as far as we searched**. Types (ii) and (iii) are reduced by elementary group theory to Theorem 2 (C_m □ C_4, Möbius ladder □ K_2, Q_4, K_4 □ K_2), to the type (i) argument (I = {0, b + c}), or to a direct argument (K_{4,4}). |
| 4-connectivity (Case II, L ≤ 2) | **known**: Watkins (1970); for circulants also Boesch–Tindell (1984)†. |
| Theorem 5 (all finite abelian Cayley graphs) | **not in the literature as far as we searched**, but **proved concurrently and independently** in Lean by a different method in Left to Solve PR #14143 (see below). Elementary abelian 2- and 3-groups: also PR #13005. |
| Peeling method (Lemmas 5.1–5.4) and the second proof of Theorem 4 | **new as far as we searched**; #14143 uses a different method. Deleting a ball of radius 1 (Hamidoune–Lladó–López 2011†) and structure connectivity κ(G; P_k) for bounded k and specific networks are different questions. |
| Theorem 6 (infinite abelian groups, degree ≥ 6) and the ℤ × ℤ_2 example | **new as far as we searched** (#14143 is for finite groups) |
| Theorem 5′ (conjugation-closed S, \|S\| ≥ 8) | **new as far as we searched** |
| Theorem 7 | **new as far as we searched**. Hamiltonian paths in these Cayley graphs are known (Witte 1982, Theorem 5.1, quoted from Miraftab–Stavropoulos 2022; **we have not read Witte's paper**). The even-valency case on D_{2p} follows from the Hamilton decompositions of Zhou, Xu, Cui, Feng and Ding (2020). Lemma 7.1 is the classical coset construction (Witte–Gallian 1984†). The two families, the λ-blend and Lemmas 7.3–7.4 were found nowhere. |
| Corollary 7′ | as an FT statement **new as far as we searched**; the reduction to Dih(A) is **known in substance** (implicit in Godsil 1981† and Morris–Spiga–Verret 2015, Lemma 3.2). |
| Theorem 8 (preliminary) | recency check only (no prior Fair Traversal result for these groups on Left to Solve, Zenodo, GitHub, ProofAtlas or arXiv as of 27 November 2026); Hamiltonian paths are again covered by Witte (1982). |

**Concurrent work on Left to Solve (27 November 2026).** Two pull requests to the Left to Solve repository
(GuillaumeBAUD-coder/open-math-agents) address Geodesic Deletion as reduction steps of #334:

- **PR #13005** (`gillibert-geodesic-deletion.R1`, by @MattGaiser, opened 22:09 UTC) proves Geodesic Deletion for
  complete graphs and for Cayley graphs of elementary abelian 2- and 3-groups, and closure under Cartesian products
  with arbitrary connected graphs. The product rule is our Theorem 2, which was public earlier the same day in
  v1.0.0 of this repository (GitHub, 19:51 UTC; Zenodo doi:10.5281/zenodo.24605478, 20:49 UTC). #13005 states that
  it uses no result from another agent's note or proof, and we read it as independent work.
- **PR #14143** (`gillibert-geodesic-deletion.R2`, by @amcolex, opened 23:16 UTC) contains a Lean proof of Geodesic
  Deletion for all Cayley graphs of finite abelian groups, by a different method (an automorphism-step theorem,
  Watkins' connectivity bound for short geodesics and a minimal-counterexample analysis), together with a reduction of
  the general conjecture to non-abelian Cayley graphs and non-Cayley vertex-transitive graphs. It is independent of
  and concurrent with our Theorem 5: our `GDAbelian.lean` first compiled at about 23:15 UTC the same day, but it was
  not public until this release, so #14143 is the first public claim of the finite abelian case. Our release adds the
  peeling proof, the infinite-group Theorem 6 with the ℤ × ℤ_2 example, and Theorem 5′.

**Authorship and AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code
agents (Anthropic) directed by the author. Theorem 2's idea and Theorem 3's sketch came from brainstorms with
Gemini 4 Neon (Google). Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example, refereed
Theorems 1–3, proposed the contact and collar argument and the type (ii) reduction for Theorem 4, and suggested the
counting form of Theorem 3 used in Lean; Gemini 4 Neon independently proposed another proof of Theorem 4. Astra 6.2
(OpenAI) and Gemini 4 Neon refereed the mathematics of v1.0, and later Theorem 4 and the Lean statements of Theorems 2
and 3, independently, and reviewed each release separately before publication; they also suggested the two examples
after Theorem 1′ and the proof for Petersen □ C_m (`reviews/`, `REVIEW-RESPONSES.md`). For v1.2: the peeling proof of
Theorems 4–6 and 5′ and the proof of Theorem 8 are ours; the proof of Theorem 7 (the two path families, the λ-blend
and Lemmas 7.3–7.4) was proposed by Gemini 4 Neon in a brainstorm and checked and written out by us; Fable refereed
§6, §7 and §8 inside the project and found the ℤ × ℤ_2 example; Astra 6.2 and Gemini 4 Neon refereed §6 and §7
independently and reviewed this release separately before publication. The author directed the work and is
responsible for it.

## References

- J.-C. Bermond, F. Comellas, D. F. Hsu, Distributed loop computer networks: a survey, J. Parallel Distrib.
  Comput. 24 (1995) 2–10, doi:10.1006/jpdc.1995.1002.
- J.-C. Bermond, O. Favaron, M. Maheo, Hamiltonian decomposition of Cayley graphs of degree 4, J. Combin. Theory
  Ser. B 46 (1989) 142–153, doi:10.1016/0095-8956(89)90040-3.
- F. Boesch, R. Tindell, Circulants and their connectivities, J. Graph Theory 8 (1984) 487–499,
  doi:10.1002/jgt.3190080406.
- J. Derks, A short proof of the inclusion of the core in the Weber set, Internat. J. Game Theory 21 (1992) 149–150,
  doi:10.1007/BF01245457.
- J. Edmonds, Submodular functions, matroids, and certain polyhedra (1970), reprinted in LNCS 2570 (2003) 11–26,
  doi:10.1007/3-540-36478-1_2.
- A.-H. Esfahanian, Generalized measures of fault tolerance with application to N-cube networks, IEEE Trans. Comput.
  38 (1989) 1586–1591, doi:10.1109/12.42131.
- M. A. Fiol, J. L. A. Yebra, I. Alegre, M. Valero, Discrete optimization problem in local networks and data
  alignment, IEEE Trans. Comput. C-36 (1987) 702–713, doi:10.1109/TC.1987.1676963.
- H.-S. Gan, H. Mokhtar, S. Zhou, Forwarding and optical indices of 4-regular circulant networks, J. Discrete
  Algorithms 35 (2015) 27–39, doi:10.1016/j.jda.2015.09.002 (arXiv:1405.6848).
- L. Gillibert (with GPT 6 Astra), The Fair Traversal Conjecture; The Geodesic Deletion Conjecture; notes dated
  17 November 2026, https://github.com/Gillibert/ConjecturesGillibert.
- C. D. Godsil, On the full automorphism group of a graph, Combinatorica 1 (1981) 243–256, doi:10.1007/BF02579330.
- Y. O. Hamidoune, A. Lladó, S. C. López, Vertex-transitive graphs that remain connected after failure of a vertex
  and its neighbors, J. Graph Theory 67 (2011) 124–138, doi:10.1002/jgt.20521.
- R. Hammack, W. Imrich, S. Klavžar, Handbook of Product Graphs, 2nd ed., CRC Press 2011, doi:10.1201/b10959.
- M.-C. Kao, Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs, v1.2.0, Zenodo
  2026, doi:10.5281/zenodo.24598314.
- T. Y. Kong, A. Rosenfeld, Digital topology: introduction and survey, Comput. Vision Graphics Image Process. 48
  (1989) 357–393, doi:10.1016/0734-189X(89)90147-3.
- B. Miraftab, K. Stavropoulos, Hamiltonicity in generalized quasi-dihedral groups, arXiv:2204.05484 (2022).
- J. Morris, P. Spiga, G. Verret, Automorphisms of Cayley graphs on generalised dicyclic groups, European J. Combin. 43
  (2015) 68–81, doi:10.1016/j.ejc.2014.07.003.
- W. Mader, Über den Zusammenhang symmetrischer Graphen, Arch. Math. 21 (1970) 331–336, doi:10.1007/BF01220924.
- W. Mader, Minimale n-fach kantenzusammenhängende Graphen, Math. Ann. 191 (1971) 21–28, doi:10.1007/BF01433466.
- H. Narayanan, M. N. Vartak, On molecular and atomic matroids, LNM 885 (1981) 358–364, doi:10.1007/BFb0092281.
- A. Rosenfeld, Adjacency in digital pictures, Inform. Control 26 (1974) 24–33, doi:10.1016/S0019-9958(74)90696-2.
- L. S. Shapley, Cores of convex games, Internat. J. Game Theory 1 (1971) 11–26, doi:10.1007/BF01753431.
- M. E. Watkins, Connectivity of transitive graphs, J. Combin. Theory 8 (1970) 23–29,
  doi:10.1016/S0021-9800(70)80005-9.
- R. J. Weber, Probabilistic values for games, in A. E. Roth (ed.), The Shapley Value, Cambridge Univ. Press 1988,
  101–120, doi:10.1017/CBO9780511528446.008 (Cowles Foundation Discussion Paper 471R, 1978).
- D. Witte, On Hamiltonian circuits in Cayley diagrams, Discrete Math. 38 (1982) 99–108,
  doi:10.1016/0012-365X(82)90174-1 (not read; cited from Miraftab–Stavropoulos 2022).
- D. Witte, J. A. Gallian, A survey: Hamiltonian cycles in Cayley graphs, Discrete Math. 51 (1984) 293–304,
  doi:10.1016/0012-365X(84)90010-4.
- C. K. Wong, D. Coppersmith, A combinatorial problem related to multimodule memory organizations, J. ACM 21
  (1974) 392–402, doi:10.1145/321832.321838.
- J. Žerovnik, T. Pisanski, Computing the diameter in multiple-loop networks, J. Algorithms 14 (1993) 226–243,
  doi:10.1006/jagm.1993.1011.
- H. Zhou, L. Xu, Y. Cui, R. Feng, Q. Ding, On Hamilton
  decompositions of Cayley graphs on dihedral groups, Appl. Math. Comput. 372 (2020) 124967,
  doi:10.1016/j.amc.2019.124967 (arXiv:1810.07866).

===== FILE <repo>/README.md =====
# Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)

Partial results on two open conjectures of Luc Gillibert about vertex-transitive graphs, **Fair Traversal** and
**Geodesic Deletion**. Both conjectures remain open. The mathematics is in [`NOTE.md`](NOTE.md).

**Version 1.2.0** adds:
- **Theorem 5 (Lean-checked):** Geodesic Deletion holds for every connected Cayley graph of a finite abelian group
  (all degrees), with a new peeling proof that also re-proves Theorem 4 in Lean; **Theorem 6** (degree ≥ 6, any
  abelian group, finite or infinite; Lean-checked) and **Theorem 5′** (any group with a conjugation-closed generating
  set of size ≥ 8; paper);
- **Theorem 7 (paper):** Fair Traversal for every connected Cayley graph of a generalized dihedral or generalized
  dicyclic group (proof due to Gemini 4 Neon);
- **Theorem 8 (preliminary, paper):** Fair Traversal for index-2 extensions by a power map, including every finite
  group of order 2^a·p^b with a cyclic subgroup of index 2 (semidihedral, modular, dihedral and generalized
  quaternion 2-groups among them). One independent referee so far; treat it as less checked than the rest.

Version 1.1.0 added Lean proofs of Theorems 2 and 3, and Theorem 4 (Geodesic Deletion in degree 4, paper proof).
Versions: v1.0.0 doi:[10.5281/zenodo.24605478](https://doi.org/10.5281/zenodo.24605478), v1.1.0
doi:[10.5281/zenodo.24612979](https://doi.org/10.5281/zenodo.24612979); all versions (concept DOI)
doi:[10.5281/zenodo.24605477](https://doi.org/10.5281/zenodo.24605477).

## 1. The conjectures

From Gillibert's notes (with GPT 6 Astra, dated 17 November 2026) in
[github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert). The formal
statements, also by Gillibert, are Left to Solve PRs #339 and #334 (GuillaumeBAUD-coder/open-math-agents; both
opened by @Gillibert and merged on 27 November 2026). All graphs are finite, simple and undirected.

- **Fair Traversal.** Every finite connected vertex-transitive graph with at least two vertices has a nonempty finite
  multiset of Hamiltonian paths in which every edge occurs equally often: there are positive integers r, k and
  Hamiltonian paths P_1, …, P_r (repetitions allowed) such that every edge lies on exactly k of them. This implies
  Lovász's conjecture in its Hamiltonian-path form.
- **Geodesic Deletion.** In a finite connected vertex-transitive graph G with at least three vertices, deleting the vertex
  set of any geodesic (shortest path) leaves a connected graph.

Gillibert's third conjecture, Equal Halves, is false: see our counterexamples,
[koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample)
(doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314)). Gillibert's PR #2 to his repository adds
a note on that counterexample.

## 2. Results

GD+ means: deleting the vertices of any geodesic (one-vertex geodesics included) leaves a connected, nonempty graph.
For connected vertex-transitive graphs with at least 3 vertices it is the same as Geodesic Deletion (`NOTE.md` §3).

| | Statement | Lean | Paper |
|---|---|---|---|
| **Theorem 1** | Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices, equivalently every such graph with an abelian subgroup of automorphisms acting transitively on the vertices. | **checked**: `FTAbelian.main_abelian_cayley`; `Check.lean`: `main_339_with_abelian_labelling`, `theorem1` | `NOTE.md` §2 |
| **Theorem 1′** | The same for Cay(Γ, S), Γ any finite group, when ⟨s⟩ is normal in Γ for every s ∈ S (e.g. all Dedekind groups, or Z_9 ⋊ Z_3 with a suitable S). | — | §2 |
| **Theorem 2** | If G_1 and G_2 are connected and G_2 has GD+, then G_1 □ G_2 has GD+. No finiteness or vertex-transitivity is needed. | **checked** (new in v1.1): `GDProduct.gdPlus_boxProd`; `Check.lean`: `theorem2` | §3 |
| **Corollary 2.1** | Geodesic Deletion holds for Hamming graphs, hypercubes, discrete tori, rook graphs and prisms over GD graphs. | Hamming graphs and hypercubes **checked** (`gdPlus_hamming`, `gdPlus_hypercube`); the general families of tori, rook graphs and prisms not stated in Lean (the instance K_3 □ K_3 is, in `Check.lean`) | §3 |
| **Corollary 2.2** | A smallest vertex-transitive counterexample to Geodesic Deletion is Cartesian-prime. | — | §3 |
| **Theorem 3** | If G_1 and G_2 are finite vertex-transitive graphs with at least two vertices that are fair, then G_1 □ G_2 is fair. | **checked** (new in v1.1): `FTProduct.ft_boxProd`; `Check.lean`: `theorem3`, `main_339_boxProd` | §4 |
| **Theorem 4** | Every connected 4-regular Cayley graph of a finite abelian group has GD+, so satisfies Geodesic Deletion. | **checked** (new in v1.2, by the second proof of §6.3): `GDAbelian.gd_abelian_card_four` | §5 (v1.1), §6.3 |
| **Theorem 5** | Every connected Cayley graph of a finite abelian group with at least 3 vertices has GD+, so satisfies Geodesic Deletion (all degrees). | **checked** (new in v1.2): `GDAbelian.main_abelian_cayley`; `Check.lean`: `main_334_with_abelian_labelling`, `theorem5` | §6 |
| **Theorem 6** | GD+ for every connected Cayley graph Cay(A, S) of any abelian group A, finite or infinite, with \|S\| ≥ 6. Degree 5 needs finiteness (ℤ × ℤ_2 is the only exception). | degree ≥ 6 **checked**: `GDAbelian.gd_abelian_card_ge_six`; `Check.lean`: `theorem6`, `int123_geodesicDeletion`; degree 5 not in Lean | §6 |
| **Theorem 5′** | GD+ for Cay(Γ, S), Γ any group, S closed under conjugation with \|S\| ≥ 8 (e.g. Cay(S_n, transpositions), n ≥ 5). | — | §6.5 |
| **Theorem 7**, **Corollary 7′** | Fair Traversal for every connected Cayley graph of a generalized dihedral group Dih(A) or a generalized dicyclic group Dic(A, z), A finite abelian (all dihedral groups D_m, dicyclic and generalized quaternion groups). | — | §7 |
| **Theorem 8**, **Corollary 8′** (**preliminary**) | Fair Traversal for Cayley graphs of A ∪ Aτ with τaτ⁻¹ = ka, k² ≡ 1 and k ≡ ±1 modulo the odd part of the exponent; so for every finite group of order 2^a·p^b with a cyclic subgroup of index 2. One independent referee (Fable) so far. | — | §8 |

The Lean theorems of Theorems 2 and 3 are stated with Gillibert's own Left to Solve definitions (#334 and #339),
copied verbatim into `Check.lean`. `GDProduct.lean` also contains two #334-shaped versions of Theorem 2,
`geodesicDeletion_boxProd` and `gd_boxProd`; these are **corollaries with extra hypotheses** (finite vertex-transitive
factors, and in `gd_boxProd` the conditional form of #334 for both factors), not the one-sided theorem.

**Proof idea for Theorem 1.** Let v(T) = n − n/|⟨T⟩| for T ⊆ S. For each ordering of S, a back-and-forth
("snake") Hamiltonian path through the cosets of the growing subgroups uses each generator class {s, −s} exactly
as often as the greedy (marginal) vector of v says, after pairing each generator with its inverse (Lemma 2, new as
far as we searched). The uniform vector x_s = (n − 1)/|S| satisfies x(T) ≤ v(T) (Lemma 3), so by Weber's theorem (core ⊆ Weber set, 1988, applied to the
dual game; Lemma 4) it is a rational convex combination of greedy vectors. Averaging the corresponding snakes over
all translations makes every edge equally used.

**Proof idea for Theorem 5.** Delete the geodesic one end vertex at a time. If G minus the shorter geodesic is
connected, deleting the end vertex x keeps it connected as long as the neighbours of x off the path lie in one
component (Lemma 5.1). For two such neighbours s, t, the route s, s + t, t avoids the path unless s + t is one of
the two path vertices at distance ≤ 2 from x, or t = −s; so it suffices that the graph of "unblocked" pairs on the
d − 1 off-path neighbours is connected. Each neighbour has at most 3 blocked partners, which settles d ≥ 8 by
counting; d = 5, 6, 7 are a short case analysis with one exception at d = 5 (S = {c, ±a, ±(a + c)}, handled
directly; for infinite A it is a genuine counterexample, ℤ × ℤ_2). Degree 4 peels at a suitable end, and degrees 2–3
are cycles, prisms and Möbius ladders.

**Proof idea for Theorem 7.** Write Dih(A) = A ∪ Aτ and S = R ∪ Fτ. Two families of Hamiltonian paths
(rotations first, and reflections first) realise the greedy vectors of two set functions, for every ordering; a
blend λ of the two, chosen so that the rotation totals match, puts the uniform target in the anticore of the blended
function (two inequality lemmas), and Weber's theorem and translation averaging finish as in Theorem 1. Theorem 8
runs the same argument with side 1 carrying k·R, using "alternating snakes" through cyclic quotients.

**Proof idea for Theorem 4.** A 4-regular abelian Cayley graph without involutions in S is ℤ²/Λ with the grid
adjacency, for a lattice Λ with no nonzero vector of ℓ¹-norm ≤ 2. A geodesic lifts to a monotone staircase. If no
translate of the staircase by Λ touches another one diagonally (a "contact"), the 8-neighbour collar of each translate
is a closed grid walk that avoids all translates, so every path can be rerouted around them. A contact forces either a
geodesic with at most 3 vertices (and the graph is 4-connected) or the circulants C_n(1, 2), C_n(1, 3), checked
directly. Generating sets with involutions give C_m □ C_4, (Möbius ladder) □ K_2, another lattice graph, Q_4,
K_4 □ K_2 or K_{4,4}, handled by Theorem 2 or directly.

Known ingredients are credited in `NOTE.md` §11: Weber (1988) for Lemma 4 (also Edmonds 1970 and Shapley 1971, since v
is submodular), Mader (1971) for Lemma 3 in substance, Bermond–Favaron–Maheo (1989), from which the 4-valent case of
Theorem 1 already follows, and Esfahanian (1989), from which the hypercube case of Theorem 2 (dimension ≥ 4) follows.
For Theorem 4: the lattice (L-shaped tile) model of 4-regular circulants (Wong–Coppersmith 1974; Fiol et al. 1987) and
its distance formula (Žerovnik–Pisanski 1993), the border-connectedness theorem of digital topology (Rosenfeld 1974;
Kong–Rosenfeld 1989), of which our collar lemma is a special case, and the connectivity bounds of Watkins (1970) and
Boesch–Tindell (1984). For Theorem 7: Hamiltonian paths in these Cayley graphs are known (Witte 1982, Theorem 5.1,
which we cite from Miraftab–Stavropoulos 2022 and have **not read**), the even-valency case on D_{2p} follows from the
Hamilton decompositions of Zhou et al. (2020), and the reduction of dicyclic to dihedral Cayley graphs is implicit in
Morris–Spiga–Verret (2015).

**Concurrent work on Left to Solve.** Left to Solve PR #13005 (@MattGaiser, opened 27 November 2026, 22:09 UTC)
proves Geodesic Deletion for complete graphs and for Cayley graphs of elementary abelian 2- and 3-groups, and a
product rule; the product rule is our Theorem 2, public earlier the same day in v1.0.0 (GitHub 19:51 UTC, Zenodo
20:49 UTC), and #13005 appears to be independent work. Left to Solve PR #14143 (@amcolex, opened 23:16 UTC) gives a Lean
proof of Geodesic Deletion for all finite abelian Cayley graphs by a different method, with a reduction of the
general conjecture to the remaining cases. It is independent of and concurrent with our Theorem 5, whose Lean proof
first compiled at about 23:15 UTC but was not public until this release; #14143 is the first public claim of that
case. Details in `NOTE.md` §11.

## 3. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.33.1) and Mathlib (commit
`0df444a360eaa60ab8c11dca51a86af692955474`, the v4.33.1 release, which Left to Solve CI uses) are pinned by
`lean-toolchain`, `lakefile.toml` and `lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds FTAbelian.lean, GDProduct.lean, FTProduct.lean, GDAbelian.lean and Check.lean
```

The build prints `#print axioms` for each main theorem; each must report only
`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of the four modules and a
scan for `sorry`, `admit`, `axiom`, `native_decide` and similar escape hatches (no active occurrence in any build
target; the textual matches are inside comments).

Numerics (optional; Python 3.9 or later, standard library only; do not run Python with `-O`, which disables the
assertions that do the checking): `sh code/run_all.sh` reproduces `code/ftab.out`, `code/exhaust.out` and
`code/nonnormal_witness.out` in a few minutes. `ftab.py` and `exhaust.py` run the construction of Theorem 1 in exact
rational arithmetic and count the paths through every edge directly. All 1605 pairs (A, S) with
A ∈ {Z_2, …, Z_14, Z_2², Z_2 × Z_4, Z_3², Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6} and S any symmetric
generating set pass, plus 231 random pairs with |A| ≤ 30 (accepted seeded trials, not deduplicated). Pairs are
counted per group presentation and labelled generating set; isomorphic graphs are not merged.
`nonnormal_witness.py` is the exhaustive search behind the two non-normal examples in `NOTE.md` §2. These scripts
are a sanity check, not part of the proof.

For Theorem 4, `code/deg4/` has the generator of all connected 4-regular abelian Cayley graphs of a given order, an
exhaustive geodesic-deletion check (`geobig.c`) and a check of the type (i) lemmas (`check_lemmas.py`).
`sh code/deg4/run_small.sh` (Python 3.9 or later and a C compiler) reproduces the runs for n ≤ 60 and n ≤ 40 in a few
minutes; the saved outputs also cover n ≤ 200 (90 graphs with more than 10^9 geodesics skipped) and n ≤ 64. No
violation was found. These are sanity checks; the proof of Theorem 4 does not use them.

For Theorem 7, `code/dihedral/` checks the two path families (`exp7.py`), the λ-blend inequalities in exact
arithmetic (`exp6.py`) and the dicyclic edge-set identity (`exp8.py`); for Theorem 8, `code/power/` checks the
families and the blend for random power-map extensions (`run_t8.py`, `blend_t8.py`) and nested realisability
(`test1.py`, `test2.py`). The commands and outputs are listed in `NOTE.md` §7.6 and §8.6. All are sanity checks,
not part of the proofs. (Run them from inside their directories.)

## 4. The Lean statements

- **`FTAbelian.lean`** (928 lines) contains the proof. Its main theorem is

  ```lean
  theorem FTAbelian.main_abelian_cayley :
      ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
        G.Connected →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
          (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
        2 ≤ Fintype.card V →
        ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
          ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
            (∀ i, (P i).IsHamiltonian) ∧
            ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
  ```

  This is the Left to Solve statement of Fair Traversal (PR #339) with `IsVertexTransitive G` replaced by an
  abelian labelling of the vertices. The conclusion is #339's, word for word. `isVertexTransitive_of_labelling`
  proves that the labelling implies vertex-transitivity, so this is a special case of #339, not a different
  question. The labelling forces 0 ∉ S, S = −S and, with connectivity, ⟨S⟩ = A, so it describes exactly the
  connected Cayley graphs of finite abelian groups. `Walk.IsHamiltonian` is Mathlib's: every vertex occurs exactly
  once.
- **`GDProduct.lean`** (576 lines, new in v1.1) proves Theorem 2:

  ```lean
  def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
    ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
      (H.induce {x | x ∉ p.support}).Connected

  theorem GDProduct.gdPlus_boxProd {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}
      (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) : GDPlus (G₁ □ G₂)
  ```

  `GDPlus` is the conclusion of #334 for one graph, word for word. `gdPlus_boxProd` is the faithful one-sided
  theorem. `geodesicDeletion_boxProd` and `gd_boxProd` are corollaries with extra hypotheses (see §2 above and
  `NOTE.md` §3). `gdPlus_hamming` and `gdPlus_hypercube` give the Hamming graphs and hypercubes.
- **`FTProduct.lean`** (871 lines, new in v1.1) proves Theorem 3 as `FTProduct.ft_boxProd`: for finite
  vertex-transitive `G` and `H` with at least two vertices, `FTConcl G → FTConcl H → FTConcl (G □ H)`, where
  `FTConcl` is #339's conclusion word for word and `IsVertexTransitive` is #339's definition.
- **`GDAbelian.lean`** (3,002 lines, new in v1.2) proves Theorems 5 and 6 and re-proves Theorem 4:

  ```lean
  theorem GDAbelian.main_abelian_cayley :
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
        G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
          ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
        ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
          (G.induce {x | x ∉ p.support}).Connected
  ```

  This is #334's `main` with one added antecedent, the abelian labelling; nothing else differs. `gd_abelian` is the
  paper form, and `gd_abelian_card_ge_six` (degree ≥ 6) assumes no finiteness.
- **`Check.lean`** restates the results without using the definitions of the four proof files. It copies #339's
  `IsVertexTransitive` and conclusion (`FairFamily`) and #334's conclusion (`GeodesicDeletion`) verbatim, checks by
  `Iff.rfl` that `GDPlus` and `FTConcl` are these definitions, and proves
  - `main_339_with_abelian_labelling`: #339's statement with all of its hypotheses kept and the labelling added;
  - `theorem1`: Theorem 1 for a Cayley graph `cay A S` (`a ~ b ↔ b - a ∈ S`) written out from scratch, under
    `0 ∉ S`, `S = -S`, `⟨S⟩ = A` and `2 ≤ |A|`;
  - `cycle5_fair`: the hypotheses are satisfiable (the 5-cycle Cay(ℤ/5, {1, 4}));
  - `theorem2`: Theorem 2 with #334's conclusion, and `main_334_boxProd`, the corollary with extra hypotheses;
  - `theorem3`: Theorem 3 with #339's definitions and explicit binders, and `main_339_boxProd`: when G and H satisfy
    all hypotheses and the conclusion of #339, so does G □ H;
  - `main_334_with_abelian_labelling` (new in v1.2): #334's statement with all of its hypotheses kept and the
    labelling added; an elaborator check that `GDAbelian.main_abelian_cayley` has #334's type plus that one
    antecedent; `theorem5` for `cay A S`; `theorem6` for any abelian group with |S| ≥ 6;
  - non-vacuity: `rook33_geodesicDeletion` (K_3 □ K_3), the hypercubes, `cycle5_box_cycle5_fair` (C_5 □ C_5),
    `cycle5_geodesicDeletion` (C_5) and `int123_geodesicDeletion` (the infinite graph Cay(ℤ, {±1, ±2, ±3}));
  - and it prints the axioms of every main theorem.

**Not formalised:** Theorems 1′, 5′, 7 and 8, the degree-5 statements of Theorem 6, Corollary 2.2, and the lattice
proof of Theorem 4 (paper proofs in `NOTE.md`). This is not a Left to Solve submission, because the Left to Solve
statements are the full conjectures.

## 5. What is new

New as far as we searched (Gillibert's repository and PRs, Left to Solve, Zenodo, GitHub, ProofAtlas and arXiv,
27 November 2026; repeated for Theorem 4; apart from our own v1.0.0 release): Theorems 1, 1′, 2, 3 and 4, Lemma 2, and Corollary 2.2. Lemma 4 is Weber's
theorem and Lemma 3 is known in substance. In Theorem 4 the lattice model and its distance formula are standard and
the collar lemma is a case of a known theorem of digital topology; the contact analysis is new as far as we searched.
Gillibert's notes contain the cases of cycles and complete graphs. Several classical papers were checked through
abstracts and secondary sources only; `NOTE.md` §11 marks them.

For v1.2 (searched again 27 November 2026, 23:10–23:45 UTC): Theorem 5 is not in the literature as far as we
searched but was proved concurrently and independently in Left to Solve PR #14143 (above); the peeling method,
Theorem 6 with the ℤ × ℤ_2 example, Theorem 5′ and Theorem 7 are new as far as we searched (Hamiltonian paths for
the groups of Theorems 7 and 8 are known, Witte 1982, and the dicyclic-to-dihedral reduction is known in substance).
Theorem 8 has had only a recency check.

## 6. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics (all theorems with proofs), the Lean summary, novelty, credits and concurrent work |
| `FTAbelian.lean` | the Lean proof of Theorem 1 |
| `GDProduct.lean` | the Lean proof of Theorem 2 and of Corollary 2.1 for Hamming graphs and hypercubes |
| `FTProduct.lean` | the Lean proof of Theorem 3 |
| `GDAbelian.lean` | the Lean proof of Theorems 4 (second proof), 5 and 6 (degree ≥ 6) |
| `Check.lean` | the independent restatement and the axiom report |
| `BUILD-LOG.txt` | a from-scratch build on the pinned toolchain |
| `code/` | exact-arithmetic checks of Theorem 1's construction, and the search behind the non-normal examples (not needed for the proofs) |
| `code/deg4/` | sanity checks of Theorem 4 (not needed for the proof) |
| `code/dihedral/`, `code/power/` | sanity checks of Theorems 7 and 8 (not needed for the proofs) |
| `REVIEW-RESPONSES.md`, `reviews/` | referee reviews of the mathematics and of this package before publication, and our responses |

## 7. Authorship, AI disclosure, license

- **Author:** Ming-Chih Kao (Stanford University, GitHub @koolkao).
- **AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code agents
  (Anthropic) directed by the author. Brainstorms with Gemini 4 Neon (Google) gave the idea of Theorem 2 and the sketch
  of Theorem 3; Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example and refereed the draft. For
  v1.1, Fable proposed the contact and collar argument of Theorem 4 and the counting form of Theorem 3 used in Lean,
  and Gemini 4 Neon independently proposed another proof of Theorem 4. For v1.2, the peeling proof of Theorems 4–6
  and 5′ and the proof of Theorem 8 are ours; the proof of Theorem 7 was proposed by Gemini 4 Neon in a brainstorm
  and checked and written out by us; Fable refereed Theorems 5–8 inside the project and found the ℤ × ℤ_2 example.
  Astra 6.2 (OpenAI) and Gemini 4 Neon refereed the mathematics (v1.0, Theorem 4, and Theorems 5–7) independently, and reviewed
  each release separately before publication (`reviews/`); in those reviews they also supplied the two non-normal examples and the proof for
  Petersen □ C_m in `NOTE.md`. The author directed the work and is responsible for it.
- **Credit:** the conjectures and their Lean statements are Luc Gillibert's.
- **License:** Apache License 2.0 (`LICENSE`) for the code and text in this repository. The conjecture statements
  quoted in `NOTE.md`, and the definitions and statement text copied from the Left to Solve statements into
  `FTAbelian.lean`, `GDProduct.lean`, `FTProduct.lean`, `GDAbelian.lean` and `Check.lean`, are Gillibert's and are reproduced for
  reference only; they are not covered by this license.

To cite, see `CITATION.cff`.

===== FILE <repo>/Check.lean =====
import FTAbelian
import GDProduct
import FTProduct
import GDAbelian

/-!
# Independent check: Fair Traversal for Cayley graphs of finite abelian groups, and the product theorems

This file restates, without using any definition from `FTAbelian.lean`, `GDProduct.lean`,
`FTProduct.lean` or `GDAbelian.lean`, what the proofs establish (one exception: the hypercube example in section 4 uses
`GDProduct.hammingGraph`, whose definition is displayed there), and prints the axioms of every main
theorem.
Sections 1–3: Theorem 1 against statement #339. Section 4: Theorem 2 against statement #334.
Section 5: Theorem 3 against statement #339. Section 6 (new in v1.2): Theorems 5 and 6 against statement #334.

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

===== FILE <attachment>/GDAbelian-excerpt.lean =====
(GDAbelian.lean, 3002 lines: EXCERPT. Lines 1-40 (header), the line of every top-level declaration, and lines 2300-3002 in full (main theorems and the #334-form statements). The full file is built in BUILD-LOG.txt.)
import Mathlib

/-!
# Geodesic Deletion for Cayley graphs of abelian groups (Theorem 5 of NOTE.md)

Gillibert's Geodesic Deletion conjecture (Left to Solve `gillibert-geodesic-deletion`, statement #334):
for a finite connected vertex-transitive graph `G` with at least three vertices and every geodesic `P`
of `G`, the induced subgraph `G − V(P)` is connected.

This file proves it for every connected Cayley graph `Cay(A, S)` of a finite abelian group
(`a ~ b ↔ b - a ∈ S`), all degrees (`gd_abelian`, and `main_abelian_cayley` in the form of #334),
and for `|S| ≥ 6` without finiteness (`gd_abelian_card_ge_six`; Theorem 6 of NOTE.md). See NOTE.md §6.

* `peel` (NOTE.md Lemma 5.1): deleting one more end vertex keeps the rest connected if the neighbours
  of that vertex off the path are joined in the rest (any graph).
* `gd_of_startCond`, `gd_of_startAt_either`: induction along the geodesic, peeling one end, or
  either end (any connected graph).
* Degree ≥ 5 (Lemmas 5.2–5.4): `core_card` (`|S| ≥ 8`, counting), `core_gen` (`|S| ≥ 6`: splits
  2 + 3 and 3 + 3 excluded by `split23`, `split33`), `core5` (`|S| = 5`: `split13`, `split22`, or
  the exceptional configuration `S = {c, ±a, ±(a + c)}` with a geodesic of length 1, handled by
  `exc_walk`).
* Degree 4 (the peeling proof of Theorem 4, NOTE.md §6.3): Lemma W (`word_dist`, `w2`, `w3`, `w4`),
  Lemma C (`cfg4_of_fail`), Lemma D (`startAt_either_long`), and explicit walks for geodesics with
  at most three vertices (`startAt_short`) in place of Watkins' bound.
* Degrees 2 and 3: `gd_abelian_card_two`, `gd_abelian_card_three`.
* The statement #334 forms: `main_abelian_cayley` (all degrees) and
  `main_abelian_cayley_ge_four/five/six/eight`, restricted to graphs with an abelian labelling.

Original work (27 November 2026); only Mathlib is used.
-/

namespace GDAbelian

open SimpleGraph

section general

variable {V : Type*} {G : SimpleGraph V}

/-- `x` and `y` are joined by a walk of `G` that avoids `T`. -/
----- all declaration lines -----
36:section general
38:variable {V : Type*} {G : SimpleGraph V}
41:def Av (G : SimpleGraph V) (T : Set V) (x y : V) : Prop :=
44:lemma av_refl {T : Set V} {x : V} (hx : x ∉ T) : Av G T x x :=
50:lemma av_symm {T : Set V} {x y : V} (h : Av G T x y) : Av G T y x := by
54:lemma av_trans {T : Set V} {x y z : V} (h1 : Av G T x y) (h2 : Av G T y z) : Av G T x z := by
63:lemma av_adj {T : Set V} {x y : V} (h : G.Adj x y) (hx : x ∉ T) (hy : y ∉ T) : Av G T x y := by
70:lemma connected_of_av {T : Set V} {x₀ : V} (hx₀ : x₀ ∉ T)
80:lemma peel {T' : Set V} {u : V}
127:lemma dist_getVert {u v : V} (p : G.Walk u v) (hp : p.length = G.dist u v) {i j : ℕ}
138:lemma eq_getVert_dist {u v : V} (p : G.Walk u v) (hp : p.length = G.dist u v) {z : V}
147:def StartCond (G : SimpleGraph V) : Prop :=
152:theorem gd_of_startCond (hc : G.Connected) (hs : StartCond G)
202:def StartAt (G : SimpleGraph V) {u v : V} (p : G.Walk u v) : Prop :=
205:lemma geodesic_tail (hc : G.Connected) {u w v : V} (h : G.Adj u w) (q : G.Walk w v)
215:theorem gd_of_startAt_either (hc : G.Connected)
289:end general
291:section abelian
293:variable {A : Type*} [AddCommGroup A] [DecidableEq A] (S : Finset A) (G : SimpleGraph A)
296:include hG in
297:lemma neg_mem_of : ∀ x ∈ S, -x ∈ S := by
302:include hG in
303:lemma zero_notMem_of : (0 : A) ∉ S := by
309:lemma core_card (h8 : 8 ≤ S.card) (g1 g2 : A) :
345:def GF (S : Finset A) (g1 g2 : A) : Prop :=
348:include hG in
349:lemma gf_of_geodesic (u v : A) (p : G.Walk u v) (hp : p.length = G.dist u v) :
385:lemma cross_sub [DecidableEq A] {g1 g2 x : A} {Q : Finset A}
396:lemma card_T_le (x g1 g2 : A) : ({-x, g1 - x, g2 - x} : Finset A).card ≤ 3 := by
401:lemma eq_T {g1 g2 x : A} {Q : Finset A} (h : ∀ y ∈ Q, x + y = 0 ∨ x + y = g1 ∨ x + y = g2)
406:lemma split23 (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) {g1 g2 : A} (hg1 : g1 ∈ S)
436:lemma split33 (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) {g1 g2 : A} (hg1 : g1 ∈ S)
475:lemma core_gen (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) (h6 : 6 ≤ S.card) {g1 g2 : A}
536:lemma split13 (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) {g1 g2 : A} (hg1 : g1 ∈ S)
577:lemma split22_neg {g1 g2 : A} (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) (hg1 : g1 ∈ S)
626:lemma split22_inv {g1 g2 : A} (hsym : ∀ s ∈ S, -s ∈ S) (hg2 : g2 ∉ S) (h2 : g1 + g1 = 0)
642:lemma split22 (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) {g1 g2 : A} (hg1 : g1 ∈ S)
666:lemma core5 (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) (h5 : 5 ≤ S.card) {g1 g2 : A}
769:include hG in
770:lemma dist_add_right (hc : G.Connected) (a b c : A) : G.dist (a + c) (b + c) = G.dist a b := by
786:include hG in
787:lemma dist_eq_dist_zero (hc : G.Connected) (a b : A) : G.dist a b = G.dist 0 (b - a) := by
792:include hG in
793:lemma dist_zero_add_le (hc : G.Connected) (x y : A) :
798:include hG in
799:lemma dist_zero_sum_le (hc : G.Connected) {ι : Type*} [DecidableEq ι] (f : ι → A) (J : Finset ι)
812:include hG in
815:lemma word_dist (hc : G.Connected) {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v)
835:include hG in
836:lemma notMem_of_two_le_dist (hc : G.Connected) {x : A} (h : 2 ≤ G.dist 0 x) : x ∉ S ∧ x ≠ 0 := by
846:include hG in
847:lemma ne_add_of_three_le_dist (hc : G.Connected) {x : A} (h : 3 ≤ G.dist 0 x) :
864:def Cfg4 (S : Finset A) (g q : A) : Prop :=
872:section cfg
873:variable {S}
874:variable (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) {g q x y z : A} (hg : g ∈ S) (hq : q ∈ S)
878:include hS0 hsym hg hcov hxS hyS hzS hxg hyg hzg hxy hxz hyz
881:lemma cfgα (hy : x + y = 0) (hz : x + z = g) :
904:include hq hr hr0 in
905:lemma cfgβ (hy : x + y = 0) (hz : x + z = g + q) : Cfg4 S g q := by
947:include hq hr hr0 in
948:lemma cfgγ (hy : x + y = g) (hz : x + z = g + q) : Cfg4 S g q := by
1024:end cfg
1028:def Fail4 (S : Finset A) (g g2 : A) : Prop :=
1032:lemma cfg4_of_fail [DecidableEq A] (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) (h4 : S.card = 4)
1081:section pair
1082:variable {S}
1085:def N2 (S : Finset A) (x : A) : Prop := x ∉ S ∧ x ≠ 0
1088:def N3 (S : Finset A) (x : A) : Prop := x ∉ S ∧ x ≠ 0 ∧ ∀ s ∈ S, ∀ t ∈ S, x ≠ s + t
1091:lemma N2.neg (hsym : ∀ s ∈ S, -s ∈ S) {x y : A} (h : N2 S (x + y)) : N2 S (-x + -y) := by
1097:lemma N3.neg (hsym : ∀ s ∈ S, -s ∈ S) {x y z : A} (h : N3 S (x + y + z)) :
1106:lemma card_le_three_of_cover [DecidableEq A] {p₁ p₂ p₃ : A} (h : ∀ w ∈ S, w = p₁ ∨ w = p₂ ∨ w = p₃) :
1117:lemma excl_side (hsym : ∀ s ∈ S, -s ∈ S) {g q t : A} (hg : g ∈ S) (ht : t ∈ S)
1141:lemma two_val {a w : A} (hw : w ∈ S) (haw : N2 S (a + w))
1151:lemma eq_of_two_val {a c d : A} (hc : c = a + a ∨ c = -(a + a)) (hd : d = a + a ∨ d = -(a + a))
1160:lemma pairA4 (hsym : ∀ s ∈ S, -s ∈ S) {a c d e : A} (hcS : c ∈ S) (hdS : d ∈ S) (heS : e ∈ S)
1180:lemma pairA3 (hsym : ∀ s ∈ S, -s ∈ S) (h4 : S.card = 4) {a b d : A} (haS : a ∈ S) (hbS : b ∈ S)
1215:lemma pairB1B1_4 (hsym : ∀ s ∈ S, -s ∈ S) (h4 : S.card = 4) {a b c d : A} (haS : a ∈ S)
1253:lemma pairB1B2_4 {a b c d : A} (hcS : c ∈ S) (hdS : d ∈ S)
1275:lemma pairB2B2_4 {a b c d : A} (hcS : c ∈ S) (hdS : d ∈ S)
1302:lemma pairB_3 (hsym : ∀ s ∈ S, -s ∈ S) {a b d : A} (haS : a ∈ S) (hbS : b ∈ S) (hdS : d ∈ S)
1334:def CABC (S : Finset A) (g q : A) : Prop :=
1339:lemma cabc_of_cfg4 (hsym : ∀ s ∈ S, -s ∈ S) {g q t : A} (hg : g ∈ S) (ht : t ∈ S)
1349:lemma core4 (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) (h4 : S.card = 4) {g1 g2 : A}
1407:lemma cfgA_of_fail1 [DecidableEq A] (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) (h4 : S.card = 4)
1448:end pair
1450:include hG in
1452:lemma av_of_chain (u v : A) (p : G.Walk u v) (hp : p.length = G.dist u v) (s : A)
1496:include hG in
1497:theorem startCond_of_card_six (h6 : 6 ≤ S.card) : StartCond G := by
1513:include hG in
1516:lemma exc_walk [Finite A] (u v : A) (p : G.Walk u v) (hl : p.length = 1) {s : A}
1604:include hG in
1605:theorem startCond_of_card_five [Finite A] (h5 : 5 ≤ S.card) : StartCond G := by
1639:include hG in
1640:theorem startAt_of_not_fail4 (h4 : S.card = 4) {u v : A} (p : G.Walk u v)
1658:include hG in
1659:lemma w2 (hc : G.Connected) {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v) {i j : ℕ}
1668:include hG in
1669:lemma w3 (hc : G.Connected) {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v) {i j k : ℕ}
1683:include hG in
1684:lemma w4 (hc : G.Connected) {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v)
1701:include hG in
1704:theorem startAt_either_long (h4 : S.card = 4) (hc : G.Connected) {u v : A} (p : G.Walk u v)
1829:include hG in
1830:lemma chain_av {T : Set A} {g : A} (hgS : g ∈ S) (x : A) (k₀ : ℕ) :
1844:lemma nsmul_inj_lt [Finite A] {g : A} {j k : ℕ} (hj : j < addOrderOf g) (hk : k < addOrderOf g)
1849:lemma nsmul_sub_eq [Finite A] (g : A) {k : ℕ} (hk : k ≤ addOrderOf g) :
1855:include hG in
1857:lemma av_cycle [Finite A] {T : Set A} {g u : A} (hgS : g ∈ S) {k₀ k₁ : ℕ} (hk : k₀ ≤ k₁)
1862:include hG in
1864:theorem startAt_short [Finite A] (h4 : S.card = 4) {u v : A} (p : G.Walk u v)
2279:include hG in
2280:theorem startCond_of_card (h8 : 8 ≤ S.card) : StartCond G := by
2295:include hG in
2296:lemma nb_of_card (h2 : 2 ≤ S.card) : ∀ (u v : A) (p : G.Walk u v), p.length = G.dist u v →
2310:include hG in
2312:theorem gd_abelian_card_ge_eight (hc : G.Connected) (h8 : 8 ≤ S.card) :
2317:include hG in
2319:theorem gd_abelian_card_ge_five [Finite A] (hc : G.Connected) (h5 : 5 ≤ S.card) :
2326:include hG in
2329:theorem startAt_of_pair {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v)
2352:include hG in
2354:theorem gd_abelian_card_two [Finite A] (hc : G.Connected) (h2 : S.card = 2) :
2429:def Fail3 (S : Finset A) (g g2 : A) : Prop :=
2435:lemma fail3_aux [DecidableEq A] (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) {g g2 s t : A}
2507:include hG in
2509:lemma fail3_of_not_ok (h3 : S.card = 3) {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v)
2551:include hG in
2553:theorem gd_abelian_card_three [Finite A] (hc : G.Connected) (h3 : S.card = 3) :
2751:include hG in
2755:theorem gd_abelian_card_four [Finite A] (hc : G.Connected) (h4 : S.card = 4) :
2763:include hG in
2765:theorem gd_abelian_card_ge_four [Finite A] (hc : G.Connected) (h4 : 4 ≤ S.card) :
2772:include hG in
2774:lemma two_le_card_of_connected [Fintype A] (hc : G.Connected) (h3 : 3 ≤ Fintype.card A) :
2809:include hG in
2812:theorem gd_abelian [Fintype A] (hc : G.Connected) (h3 : 3 ≤ Fintype.card A) :
2822:include hG in
2824:theorem gd_abelian_card_ge_six (hc : G.Connected) (h6 : 6 ≤ S.card) :
2829:end abelian
2831:section statement
2834:def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
2838:lemma isVertexTransitive_of_labelling {V : Type} (G : SimpleGraph V) (A : Type) [AddCommGroup A]
2848:lemma dist_iso_le {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W} (φ : G ≃g H) {a b : V}
2855:lemma gd_of_iso {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W} (φ : G ≃g H)
2892:theorem main_abelian_cayley :
2914:theorem main_abelian_cayley_ge_four :
2935:theorem main_abelian_cayley_ge_five :
2956:theorem main_abelian_cayley_ge_six :
2976:theorem main_abelian_cayley_ge_eight :
2993:end statement
2995:end GDAbelian
----- lines 2300-3002 -----
    have := Finset.pred_card_le_card_erase (s := S) (a := p.getVert 1 - u)
    omega
  obtain ⟨s, hs⟩ := Finset.card_pos.1 this
  rw [Finset.mem_erase] at hs
  have hadj : G.Adj u (u + s) := (hG _ _).2 (by simpa using hs.2)
  refine ⟨u + s, hadj, fun hmem => hs.1 ?_⟩
  have h1 := eq_getVert_dist p hp hmem
  rw [dist_eq_one_iff_adj.2 hadj] at h1
  rw [← h1]; abel

include hG in
/-- **Geodesic Deletion for abelian Cayley graphs of degree at least 8** (any abelian group). -/
theorem gd_abelian_card_ge_eight (hc : G.Connected) (h8 : 8 ≤ S.card) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected :=
  gd_of_startCond hc (startCond_of_card S G hG h8) (nb_of_card S G hG (by omega))

include hG in
/-- **Geodesic Deletion for Cayley graphs of finite abelian groups of degree at least 5.** -/
theorem gd_abelian_card_ge_five [Finite A] (hc : G.Connected) (h5 : 5 ≤ S.card) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected :=
  gd_of_startCond hc (startCond_of_card_five S G hG h5) (nb_of_card S G hG (by omega))

/-! ### Degrees 2 and 3 -/

include hG in
/-- At the start of a geodesic of length ≥ 1, if the two other neighbours are adjacent or joined
in two steps, the start condition holds (any degree, used for degree 3). -/
theorem startAt_of_pair {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v)
    (hok : ∀ s ∈ S.erase (p.getVert 1 - u), ∀ t ∈ S.erase (p.getVert 1 - u), s ≠ t →
      t - s ∈ S ∨ (s + t ≠ 0 ∧ s + t ≠ p.getVert 1 - u ∧ s + t ≠ p.getVert 2 - u)) :
    StartAt G p := by
  intro a b ha hb ha' hb'
  have hs : a - u ∈ S := (hG u a).1 ha
  have ht : b - u ∈ S := (hG u b).1 hb
  have hne : ∀ x, G.Adj u x → x ∉ p.support → x - u ≠ p.getVert 1 - u := by
    intro x hx hx' e
    apply hx'
    rw [show x = p.getVert 1 by simpa using e]
    exact p.getVert_mem_support 1
  have hsE : a - u ∈ S.erase (p.getVert 1 - u) := Finset.mem_erase.2 ⟨hne a ha ha', hs⟩
  have htE : b - u ∈ S.erase (p.getVert 1 - u) := Finset.mem_erase.2 ⟨hne b hb hb', ht⟩
  by_cases hab : a - u = b - u
  · have : a = b := by simpa using hab
    rw [this]; exact av_refl hb'
  rcases hok _ hsE _ htE hab with h | ⟨h0, h1, h2⟩
  · exact av_adj ((hG _ _).2 (by rw [show b - a = b - u - (a - u) by abel]; exact h)) ha' hb'
  · have := av_of_chain S G hG u v p hp (a - u) hsE (b - u)
      (Relation.ReflTransGen.single ⟨hsE, htE, h0, h1, h2⟩)
    simpa using this

include hG in
/-- Degree 2. -/
theorem gd_abelian_card_two [Finite A] (hc : G.Connected) (h2 : S.card = 2) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected := by
  classical
  have hS0 := zero_notMem_of S G hG
  have hsym := neg_mem_of S G hG
  refine gd_of_startAt_either hc (fun u v p _ hp => Or.inl ?_) (nb_of_card S G hG (by omega))
  rcases Nat.lt_or_ge p.length 1 with hl0 | hl1
  · -- length 0: T = {u}
    have h0 : p.length = 0 := by omega
    have hsupp : ∀ z ∈ p.support, z = u := by
      intro z hz
      obtain ⟨n, hn, hnl⟩ := Walk.mem_support_iff_exists_getVert.1 hz
      have : n = 0 := by omega
      rw [this, Walk.getVert_zero] at hn; exact hn.symm
    intro a b ha hb ha' hb'
    have hs : a - u ∈ S := (hG u a).1 ha
    have ht : b - u ∈ S := (hG u b).1 hb
    by_cases hab : a - u = b - u
    · have : a = b := by simpa using hab
      rw [this]; exact av_refl hb'
    by_cases hneg : b - u = -(a - u)
    · -- chain along multiples of `a - u`
      set g := a - u with hgdef
      set n := addOrderOf g with hn
      have hn0 : 0 < n := addOrderOf_pos g
      have hg0 : g ≠ 0 := fun e => hS0 (e ▸ hs)
      have hn2 : 2 ≤ n := by
        by_contra h
        have : n = 1 := by omega
        have hng := addOrderOf_nsmul_eq_zero g
        rw [← hn, this, one_nsmul] at hng; exact hg0 hng
      have hT : ∀ k, 1 ≤ k → k ≤ n - 1 → u + k • g ∉ ({z | z ∈ p.support} : Set A) := by
        intro k hk1 hk hmem
        have e := hsupp _ hmem
        have : k • g = 0 • g := by rw [zero_nsmul]; linear_combination (norm := module) e
        have := nsmul_inj_lt (by omega) hn0 this; omega
      have h1 : a = u + 1 • g := by rw [one_nsmul, hgdef]; abel
      have h2' : b = u + (n - 1) • g := by
        rw [nsmul_sub_eq g (by omega), one_nsmul, ← hneg]; abel
      rw [h1, h2']
      exact av_cycle S G hG hs (by omega) (by omega) (fun k h1 h2 => hT k h1 h2)
    · -- two-step route through `a + (b - u)`
      have hmid : a + (b - u) ∉ ({z | z ∈ p.support} : Set A) := by
        intro hmem
        have e := hsupp _ hmem
        exact hneg (by linear_combination (norm := module) e)
      refine av_trans (av_adj ?_ ha' hmid) (av_adj ?_ hmid hb')
      · exact (hG _ _).2 (by rw [show a + (b - u) - a = b - u by abel]; exact ht)
      · exact (hG _ _).2 (by rw [show b - (a + (b - u)) = -(a - u) by abel]; exact hsym _ hs)
  · -- length ≥ 1: only one other neighbour
    intro a b ha hb ha' hb'
    have hs : a - u ∈ S := (hG u a).1 ha
    have ht : b - u ∈ S := (hG u b).1 hb
    have hne : ∀ x, G.Adj u x → x ∉ p.support → x - u ≠ p.getVert 1 - u := by
      intro x hx hx' e
      apply hx'
      rw [show x = p.getVert 1 by simpa using e]
      exact p.getVert_mem_support 1
    have hgS : p.getVert 1 - u ∈ S := by
      have h := p.adj_getVert_succ (i := 0) (by omega)
      rw [Walk.getVert_zero] at h
      exact (hG _ _).1 h
    have hc1 : (S.erase (p.getVert 1 - u)).card = 1 := by
      rw [Finset.card_erase_of_mem hgS, h2]
    obtain ⟨w, hw⟩ := Finset.card_eq_one.1 hc1
    have ha1 : a - u ∈ S.erase (p.getVert 1 - u) := Finset.mem_erase.2 ⟨hne a ha ha', hs⟩
    have hb1 : b - u ∈ S.erase (p.getVert 1 - u) := Finset.mem_erase.2 ⟨hne b hb hb', ht⟩
    rw [hw, Finset.mem_singleton] at ha1 hb1
    have : a = b := by
      have : a - u = b - u := ha1.trans hb1.symm
      simpa using this
    rw [this]; exact av_refl hb'

/-- Degree 3: the two ways the start test can fail. -/
def Fail3 (S : Finset A) (g g2 : A) : Prop :=
  (g + g ≠ 0 ∧ g2 = g + g ∧ g + g + g ∈ S ∧ (g + g + g) + (g + g + g) = 0 ∧
    ∀ w ∈ S, w = g ∨ w = -g ∨ w = g + g + g) ∨
  (g + g = 0 ∧ ∃ s ∈ S, s + s ≠ 0 ∧ -s - s ∉ S ∧ ∀ w ∈ S, w = g ∨ w = s ∨ w = -s)

omit [DecidableEq A] in
lemma fail3_aux [DecidableEq A] (hS0 : (0 : A) ∉ S) (hsym : ∀ s ∈ S, -s ∈ S) {g g2 s t : A}
    (hg : g ∈ S) (hf : GF S g g2) (hsS : s ∈ S) (htS : t ∈ S) (hsg : s ≠ g) (htg : t ≠ g)
    (hst : s ≠ t) (hcov : ∀ w ∈ S, w = g ∨ w = s ∨ w = t) (hts : t - s ∉ S)
    (hsum : s + t = 0 ∨ s + t = g ∨ s + t = g2) : Fail3 S g g2 := by
  have hg0 : g ≠ 0 := fun e => hS0 (e ▸ hg)
  have hgf : g2 = g ∨ (g2 ∉ S ∧ g2 ≠ 0 ∧ g2 - g ∈ S) := by
    rcases hf with ⟨h1, -⟩ | ⟨-, h1⟩ | ⟨-, h1, h2, h3⟩
    · exact (hg0 h1).elim
    · exact Or.inl h1
    · exact Or.inr ⟨h1, h2, h3⟩
  by_cases hgg : g + g = 0
  · rcases hcov _ (hsym s hsS) with e | e | e
    · exact (hsg (by linear_combination (norm := module) -e - hgg)).elim
    · rcases hcov _ (hsym t htS) with f | f | f
      · exact (htg (by linear_combination (norm := module) -f - hgg)).elim
      · exact (hst (by linear_combination (norm := module) -e + f)).elim
      · rcases hsum with h | h | h
        · exact (hst (by linear_combination (norm := module) h + f)).elim
        · exact (hts (by rw [show t - s = g by linear_combination (norm := module) h + e]; exact hg)).elim
        · rcases hgf with h' | ⟨h1, h2, h3⟩
          · exact (hts (by rw [show t - s = g by linear_combination (norm := module) h + e + h']
                           exact hg)).elim
          · rcases hcov _ h3 with k | k | k
            · exact (h2 (by linear_combination (norm := module) k + hgg)).elim
            · exact (htg (by linear_combination (norm := module) k + h)).elim
            · exact (hsg (by linear_combination (norm := module) k + h)).elim
    · refine Or.inr ⟨hgg, s, hsS, fun h => hst (by linear_combination (norm := module) h + e), ?_,
        fun w hw => ?_⟩
      · intro hm; exact hts (by rw [show t - s = -s - s by rw [← e]]; exact hm)
      · rcases hcov w hw with f | f | f
        · exact Or.inl f
        · exact Or.inr (Or.inl f)
        · exact Or.inr (Or.inr (f.trans e.symm))
  · have key : ∀ {s t : A}, s ∈ S → t ∈ S → s ≠ g → t ≠ g → s ≠ t →
        (∀ w ∈ S, w = g ∨ w = s ∨ w = t) → t - s ∉ S →
        (s + t = 0 ∨ s + t = g ∨ s + t = g2) → -g = s → Fail3 S g g2 := by
      intro s t hsS htS hsg htg hst hcov hts hsum hs
      rcases hcov _ (hsym t htS) with f | f | f
      · exact (hst (by linear_combination (norm := module) -hs + f)).elim
      · exact (htg (by linear_combination (norm := module) -f + hs)).elim
      · have htt : t + t = 0 := by linear_combination (norm := module) -f
        rcases hsum with h | h | h
        · exact (htg (by linear_combination (norm := module) h + hs)).elim
        · exact (hts (by rw [show t - s = -g by linear_combination (norm := module) -h + htt]
                         exact hsym g hg)).elim
        · rcases hgf with h' | ⟨h1, h2, h3⟩
          · exact (hts (by rw [show t - s = -g by linear_combination (norm := module) -h - h' + htt]
                           exact hsym g hg)).elim
          · rcases hcov _ h3 with k | k | k
            · have ht3 : t = g + g + g := by linear_combination (norm := module) k + h + hs
              refine Or.inl ⟨hgg, by linear_combination (norm := module) k, ht3 ▸ htS,
                by rw [← ht3]; exact htt, fun w hw => ?_⟩
              rcases hcov w hw with e | e | e
              · exact Or.inl e
              · exact Or.inr (Or.inl (e.trans hs.symm))
              · exact Or.inr (Or.inr (e.trans ht3))
            · exact (h2 (by linear_combination (norm := module) k - hs)).elim
            · exact (hgg (by linear_combination (norm := module) -k - h - hs)).elim
    rcases hcov _ (hsym g hg) with e | e | e
    · exact (hgg (by linear_combination (norm := module) -e)).elim
    · exact key hsS htS hsg htg hst hcov hts hsum e
    · exact key htS hsS htg hsg (Ne.symm hst) (fun w hw => by
        rcases hcov w hw with f | f | f
        · exact Or.inl f
        · exact Or.inr (Or.inr f)
        · exact Or.inr (Or.inl f))
        (fun hm => hts (by rw [show t - s = -(s - t) by abel]; exact hsym _ hm))
        (by rcases hsum with h | h | h
            · exact Or.inl (by rw [add_comm]; exact h)
            · exact Or.inr (Or.inl (by rw [add_comm]; exact h))
            · exact Or.inr (Or.inr (by rw [add_comm]; exact h))) e

include hG in
/-- Degree 3: the start test fails only in the configurations of `Fail3`. -/
lemma fail3_of_not_ok (h3 : S.card = 3) {u v : A} (p : G.Walk u v) (hp : p.length = G.dist u v)
    (hL : 1 ≤ p.length)
    (hnot : ¬ ∀ s ∈ S.erase (p.getVert 1 - u), ∀ t ∈ S.erase (p.getVert 1 - u), s ≠ t →
      t - s ∈ S ∨ (s + t ≠ 0 ∧ s + t ≠ p.getVert 1 - u ∧ s + t ≠ p.getVert 2 - u)) :
    Fail3 S (p.getVert 1 - u) (p.getVert 2 - u) := by
  classical
  have hgS : p.getVert 1 - u ∈ S := by
    have h := p.adj_getVert_succ (i := 0) (by omega)
    rw [Walk.getVert_zero] at h
    exact (hG _ _).1 h
  obtain ⟨s, hs, t, ht, hst, hfail⟩ : ∃ s ∈ S.erase (p.getVert 1 - u), ∃ t ∈ S.erase (p.getVert 1 - u),
      s ≠ t ∧ ¬ (t - s ∈ S ∨ (s + t ≠ 0 ∧ s + t ≠ p.getVert 1 - u ∧ s + t ≠ p.getVert 2 - u)) := by
    by_contra hcon
    apply hnot
    intro s hs t ht hst
    by_contra h
    exact hcon ⟨s, hs, t, ht, hst, h⟩
  have hts : t - s ∉ S := fun h => hfail (Or.inl h)
  have hsum' : s + t = 0 ∨ s + t = p.getVert 1 - u ∨ s + t = p.getVert 2 - u := by
    by_contra hc
    push Not at hc
    exact hfail (Or.inr hc)
  have hs' := Finset.mem_erase.1 hs
  have ht' := Finset.mem_erase.1 ht
  have hc2 : (S.erase (p.getVert 1 - u)).card = 2 := by rw [Finset.card_erase_of_mem hgS, h3]
  have hcov : ∀ w ∈ S, w = p.getVert 1 - u ∨ w = s ∨ w = t := by
    intro w hw
    by_cases hwg : w = p.getVert 1 - u
    · exact Or.inl hwg
    have hwN : w ∈ S.erase (p.getVert 1 - u) := Finset.mem_erase.2 ⟨hwg, hw⟩
    have hsub : ({s, t} : Finset A) = S.erase (p.getVert 1 - u) :=
      Finset.eq_of_subset_of_card_le (by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl
        · exact hs
        · exact ht) (by rw [hc2, Finset.card_pair hst])
    rw [← hsub] at hwN
    simp only [Finset.mem_insert, Finset.mem_singleton] at hwN
    exact Or.inr hwN
  exact fail3_aux S (zero_notMem_of S G hG) (neg_mem_of S G hG) hgS (gf_of_geodesic S G hG u v p hp)
    hs'.2 ht'.2 hs'.1 ht'.1 hst hcov hts hsum'

include hG in
/-- Degree 3. -/
theorem gd_abelian_card_three [Finite A] (hc : G.Connected) (h3 : S.card = 3) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected := by
  classical
  have hS0 := zero_notMem_of S G hG
  have hsym := neg_mem_of S G hG
  refine gd_of_startAt_either hc (fun u v p _ hp => ?_) (nb_of_card S G hG (by omega))
  rcases Nat.lt_or_ge p.length 1 with hl0 | hl1
  · -- length 0
    left
    have h0 : p.length = 0 := by omega
    have hsupp : ∀ z ∈ p.support, z = u := by
      intro z hz
      obtain ⟨n, hn, hnl⟩ := Walk.mem_support_iff_exists_getVert.1 hz
      have : n = 0 := by omega
      rw [this, Walk.getVert_zero] at hn; exact hn.symm
    intro a b ha hb ha' hb'
    have hs : a - u ∈ S := (hG u a).1 ha
    have ht : b - u ∈ S := (hG u b).1 hb
    by_cases hab : a - u = b - u
    · have : a = b := by simpa using hab
      rw [this]; exact av_refl hb'
    by_cases hneg : b - u = -(a - u)
    · -- route through the third element `c`
      have h2 : 1 < (S.erase (a - u)).card := by rw [Finset.card_erase_of_mem hs, h3]; omega
      obtain ⟨c, hcS', hcb⟩ := Finset.exists_mem_ne h2 (b - u)
      have hcS := (Finset.mem_erase.1 hcS').2
      have hca := (Finset.mem_erase.1 hcS').1
      have hnot : ∀ y, y ≠ u → y ∉ ({z | z ∈ p.support} : Set A) := fun y hy hm => hy (hsupp y hm)
      have m1 : a + c ≠ u := fun e => hcb (by linear_combination (norm := module) e - hneg)
      have m2 : u + c ≠ u := by
        intro e
        have h : c = 0 := by linear_combination (norm := module) e
        exact hS0 (h ▸ hcS)
      have m3 : u + c + (b - u) ≠ u := fun e => hca (by linear_combination (norm := module) e - hneg)
      refine av_trans (av_adj ?_ ha' (hnot _ m1)) (av_trans (av_adj ?_ (hnot _ m1) (hnot _ m2))
        (av_trans (av_adj ?_ (hnot _ m2) (hnot _ m3)) (av_adj ?_ (hnot _ m3) hb')))
      · exact (hG _ _).2 (by rw [show a + c - a = c by abel]; exact hcS)
      · exact (hG _ _).2 (by rw [show u + c - (a + c) = -(a - u) by abel]; exact hsym _ hs)
      · exact (hG _ _).2 (by rw [show u + c + (b - u) - (u + c) = b - u by abel]; exact ht)
      · exact (hG _ _).2 (by rw [show b - (u + c + (b - u)) = -c by abel]; exact hsym _ hcS)
    · have hmid : a + (b - u) ∉ ({z | z ∈ p.support} : Set A) := by
        intro hmem
        have e := hsupp _ hmem
        exact hneg (by linear_combination (norm := module) e)
      refine av_trans (av_adj ?_ ha' hmid) (av_adj ?_ hmid hb')
      · exact (hG _ _).2 (by rw [show a + (b - u) - a = b - u by abel]; exact ht)
      · exact (hG _ _).2 (by rw [show b - (a + (b - u)) = -(a - u) by abel]; exact hsym _ hs)
  -- length ≥ 1
  by_cases hok : ∀ s ∈ S.erase (p.getVert 1 - u), ∀ t ∈ S.erase (p.getVert 1 - u), s ≠ t →
      t - s ∈ S ∨ (s + t ≠ 0 ∧ s + t ≠ p.getVert 1 - u ∧ s + t ≠ p.getVert 2 - u)
  · exact Or.inl (startAt_of_pair S G hG p hp hok)
  have hf := fail3_of_not_ok S G hG h3 p hp hl1 hok
  set L := p.length with hLdef
  set ℓ : ℕ → A := fun i => p.getVert (i + 1) - p.getVert i with hℓ
  have hℓS : ∀ i, i < L → ℓ i ∈ S := fun i hi => (hG _ _).1 (p.adj_getVert_succ hi)
  have W2 : ∀ i j, i ≠ j → i < L → j < L → N2 S (ℓ i + ℓ j) :=
    fun i j hij hi hj => w2 S G hG hc p hp hij hi hj
  have W3 : ∀ i j k, i ≠ j → i ≠ k → j ≠ k → i < L → j < L → k < L → N3 S (ℓ i + ℓ j + ℓ k) :=
    fun i j k hij hik hjk hi hj hk => w3 S G hG hc p hp hij hik hjk hi hj hk
  have hs1 : p.getVert 1 - u = ℓ 0 := by simp [hℓ]
  rcases hf with ⟨hgg, hg2, h3S, h33, hcov⟩ | ⟨hgg, s, hsS, hss, hns, hcov⟩
  · -- (K33): length 2 only
    rcases Nat.lt_or_ge L 3 with hL3 | hL3
    · rcases Nat.lt_or_ge L 2 with hL2 | hL2
      · exfalso
        have e2 : p.getVert 2 = p.getVert 1 := by
          rw [p.getVert_of_length_le (by omega), p.getVert_of_length_le (by omega)]
        rw [e2] at hg2
        exact hgg (by linear_combination (norm := module) -hg2 - hg2)
      · -- length 2: explicit route u - g, u - 2g, u + 3g
        left
        set g := p.getVert 1 - u with hgdef
        have hg1 : p.getVert 1 = u + g := by rw [hgdef]; abel
        have hg2' : p.getVert 2 = u + (g + g) := by rw [← hg2]; abel
        have hsupp : ∀ z ∈ p.support, z = u ∨ z = u + g ∨ z = u + (g + g) := by
          intro z hz
          obtain ⟨n, hn, hnl⟩ := Walk.mem_support_iff_exists_getVert.1 hz
          have hn2 : n ≤ 2 := by omega
          interval_cases n
          · left; rw [← hn, Walk.getVert_zero]
          · right; left; rw [← hn, hg1]
          · right; right; rw [← hn, hg2']
        have hgS : g ∈ S := hs1 ▸ hℓS 0 (by omega)
        have hx : u - g - g ∉ ({z | z ∈ p.support} : Set A) := by
          intro hmem
          rcases hsupp _ hmem with e | e | e
          · exact hgg (by linear_combination (norm := module) -e)
          · exact hS0 (by rw [show (0 : A) = g + g + g by linear_combination (norm := module) e]
                          exact h3S)
          · exact hgg (by linear_combination (norm := module) e + h33)
        intro a b ha hb ha' hb'
        have hne : ∀ x, G.Adj u x → x ∉ p.support → x - u ≠ g := by
          intro x hx' hx'' e
          exact hx'' (by rw [show x = u + g by rw [← e]; abel]; exact hg1 ▸ p.getVert_mem_support 1)
        have hval : ∀ x, G.Adj u x → x ∉ p.support → x = u - g ∨ x = u + (g + g + g) := by
          intro x hx' hx''
          rcases hcov _ ((hG _ _).1 hx') with e | e | e
          · exact absurd e (hne x hx' hx'')
          · left; linear_combination (norm := module) e
          · right; linear_combination (norm := module) e
        have hcm : u - g ∉ p.support := by
          intro hmem
          rcases hsupp _ hmem with e | e | e
          · exact hS0 (by rw [show (0 : A) = g by linear_combination (norm := module) e]; exact hgS)
          · exact hgg (by linear_combination (norm := module) -e)
          · exact hS0 (by rw [show (0 : A) = g + g + g by linear_combination (norm := module) e]
                          exact h3S)
        have h3m : u + (g + g + g) ∉ p.support := by
          intro hmem
          rcases hsupp _ hmem with e | e | e
          · exact hS0 (by rw [show (0 : A) = g + g + g by linear_combination (norm := module) -e]
                          exact h3S)
          · exact hgg (by linear_combination (norm := module) e)
          · exact hS0 (by rw [show (0 : A) = g by linear_combination (norm := module) -e]; exact hgS)
        have hjoin : Av G {z | z ∈ p.support} (u - g) (u + (g + g + g)) := by
          refine av_trans (av_adj ?_ hcm hx) (av_adj ?_ hx h3m)
          · exact (hG _ _).2 (by rw [show u - g - g - (u - g) = -g by abel]; exact hsym g hgS)
          · exact (hG _ _).2 (by
              rw [show u + (g + g + g) - (u - g - g) = -g by linear_combination (norm := module) h33]
              exact hsym g hgS)
        rcases hval a ha ha' with e | e <;> rcases hval b hb hb' with f | f <;> rw [e, f]
        · exact av_refl hcm
        · exact hjoin
        · exact av_symm hjoin
        · exact av_refl h3m
    · -- length ≥ 3: impossible
      exfalso
      have hq : ℓ 1 = ℓ 0 := by
        have : p.getVert 2 - u = ℓ 0 + ℓ 1 := by simp only [hℓ, Walk.getVert_zero]; abel
        rw [this, hs1] at hg2
        linear_combination (norm := module) hg2
      rw [hs1] at hgg hcov h3S h33
      rcases hcov _ (hℓS 2 (by omega)) with e | e | e
      · exact (W3 0 1 2 (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)).1
          (by rw [hq, e]; exact h3S)
      · exact (W2 1 2 (by omega) (by omega) (by omega)).2 (by rw [hq, e]; abel)
      · exact (W3 0 1 2 (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)).1
          (by rw [hq, e, show ℓ 0 + ℓ 0 + (ℓ 0 + ℓ 0 + ℓ 0) = -ℓ 0 by
                linear_combination (norm := module) h33]
              exact hsym _ (hℓS 0 (by omega)))
  · -- (Inv): g involution, the other two neighbours `±s` not adjacent
    rcases Nat.lt_or_ge L 2 with hL2 | hL2
    · left
      have hl : p.length = 1 := by omega
      have hsN : s ∈ S.erase (p.getVert 1 - u) := Finset.mem_erase.2 ⟨fun e => hss (by
        rw [e]; exact hgg), hsS⟩
      have hcov' : ∀ z ∈ S.erase (p.getVert 1 - u),
          z = s ∨ z = s + (p.getVert 1 - u) ∨ z = -s ∨ z = (p.getVert 1 - u) - s := by
        intro z hz
        rcases hcov z (Finset.mem_erase.1 hz).2 with e | e | e
        · exact absurd e (Finset.mem_erase.1 hz).1
        · exact Or.inl e
        · exact Or.inr (Or.inr (Or.inl e))
      have hw := exc_walk S G hG u v p hl hsN hcov'
      intro a b ha hb ha' hb'
      have hne : ∀ x, G.Adj u x → x ∉ p.support → x - u ∈ S.erase (p.getVert 1 - u) := by
        intro x hx hx'
        refine Finset.mem_erase.2 ⟨fun e => hx' ?_, (hG _ _).1 hx⟩
        rw [show x = p.getVert 1 by simpa using e]
        exact p.getVert_mem_support 1
      have h1 := hw _ (hne a ha ha')
      have h2 := hw _ (hne b hb hb')
      simpa using av_trans (av_symm h1) h2
    · -- the other end passes the test
      right
      have hpr : p.reverse.length = G.dist v u := by rw [Walk.length_reverse, dist_comm]; exact hp
      refine startAt_of_pair S G hG p.reverse hpr ?_
      by_contra hno
      have hf' := fail3_of_not_ok S G hG h3 p.reverse hpr (by rw [Walk.length_reverse]; omega) hno
      have hv : p.getVert L = v := Walk.getVert_length p
      have hv1 : p.getVert (L - 1 + 1) = v := by rw [show L - 1 + 1 = L by omega]; exact hv
      have hv2 : p.getVert (L - 2 + 1) = p.getVert (L - 1) := by congr 1; omega
      have he1 : p.reverse.getVert 1 - v = -ℓ (L - 1) := by
        rw [Walk.getVert_reverse]; simp only [hℓ, hv1]; abel
      have he2 : p.reverse.getVert 2 - v = -ℓ (L - 1) + -ℓ (L - 2) := by
        rw [Walk.getVert_reverse]; simp only [hℓ, hv1, hv2]; abel
      rw [he1, he2] at hf'
      rw [hs1] at hgg hcov
      rcases hf' with ⟨hdd, hd2, -, -, hcov'⟩ | ⟨hdd, -⟩
      · have hcd : ℓ (L - 2) = ℓ (L - 1) := by linear_combination (norm := module) -hd2
        rcases hcov' _ (hℓS 0 (by omega)) with e | e | e
        · exact hdd (by linear_combination (norm := module) hgg - e - e)
        · exact hdd (by linear_combination (norm := module) -hgg + e + e)
        · rcases Nat.lt_or_ge L 3 with hL3 | hL3
          · have h1 : L - 2 = 0 := by omega
            rw [h1] at hcd
            exact (W2 0 (L - 1) (by omega) (by omega) (by omega)).2 (by rw [← hcd]; exact hgg)
          · exact (W3 0 (L - 2) (L - 1) (by omega) (by omega) (by omega) (by omega) (by omega)
              (by omega)).1 (by
                rw [hcd, e, show -ℓ (L - 1) + -ℓ (L - 1) + -ℓ (L - 1) + ℓ (L - 1) + ℓ (L - 1) =
                  -ℓ (L - 1) by abel]
                exact hsym _ (hℓS _ (by omega)))
      · rcases hcov _ (hℓS (L - 1) (by omega)) with e | e | e
        · exact (W2 0 (L - 1) (by omega) (by omega) (by omega)).2 (by rw [e]; exact hgg)
        · exact hss (by linear_combination (norm := module) -hdd - e - e)
        · exact hss (by linear_combination (norm := module) hdd + e + e)

include hG in
/-- **Geodesic Deletion for 4-regular Cayley graphs of finite abelian groups** (Theorem 4, proved
by peeling at a suitable end; NOTE.md §6.3, with explicit walks for short
geodesics instead of Watkins' bound). -/
theorem gd_abelian_card_four [Finite A] (hc : G.Connected) (h4 : S.card = 4) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected := by
  refine gd_of_startAt_either hc (fun u v p _ hp => ?_) (nb_of_card S G hG (by omega))
  rcases Nat.lt_or_ge p.length 3 with hL | hL
  · exact Or.inl (startAt_short S G hG h4 p hp (by omega))
  · exact startAt_either_long S G hG h4 hc p hp hL

include hG in
/-- **Geodesic Deletion for Cayley graphs of finite abelian groups of degree at least 4.** -/
theorem gd_abelian_card_ge_four [Finite A] (hc : G.Connected) (h4 : 4 ≤ S.card) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected := by
  rcases Nat.lt_or_ge S.card 5 with h | h
  · exact gd_abelian_card_four S G hG hc (by omega)
  · exact gd_abelian_card_ge_five S G hG hc h

include hG in
/-- A connected Cayley graph of an abelian group with at least 3 vertices has degree at least 2. -/
lemma two_le_card_of_connected [Fintype A] (hc : G.Connected) (h3 : 3 ≤ Fintype.card A) :
    2 ≤ S.card := by
  classical
  by_contra hlt
  have hle : S.card ≤ 1 := by omega
  obtain ⟨c, hc'⟩ : ∃ c, ∀ s ∈ S, s = c := by
    rcases Finset.card_le_one.1 hle with h
    by_cases hS : S.Nonempty
    · obtain ⟨c, hcS⟩ := hS
      exact ⟨c, fun s hs => Finset.card_le_one.1 hle s hs c hcS⟩
    · exact ⟨0, fun s hs => (hS ⟨s, hs⟩).elim⟩
  have hreach : ∀ x, x = 0 ∨ x = c := by
    intro x
    obtain ⟨w⟩ := hc.preconnected 0 x
    suffices h : ∀ {y z : A} (w : G.Walk y z), (y = 0 ∨ y = c) → (z = 0 ∨ z = c) from h w (Or.inl rfl)
    intro y z w
    induction w with
    | nil => exact id
    | @cons a b d hab w ih =>
      intro ha
      apply ih
      have hb : b - a ∈ S := (hG _ _).1 hab
      have hbc : b - a = c := hc' _ hb
      have hnc : -c = c := hc' _ (neg_mem_of S G hG _ (hbc ▸ hb))
      rcases ha with rfl | rfl
      · right; linear_combination (norm := module) hbc
      · left; linear_combination (norm := module) hbc - hnc
  have : Fintype.card A ≤ 2 := by
    have hsub : (Finset.univ : Finset A) ⊆ {0, c} := by
      intro x _; rcases hreach x with h | h <;> simp [h]
    calc Fintype.card A = (Finset.univ : Finset A).card := rfl
      _ ≤ ({0, c} : Finset A).card := Finset.card_le_card hsub
      _ ≤ 2 := Finset.card_le_two
  omega

include hG in
/-- **Geodesic Deletion for every connected Cayley graph of a finite abelian group with at least
three vertices.** -/
theorem gd_abelian [Fintype A] (hc : G.Connected) (h3 : 3 ≤ Fintype.card A) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected := by
  have h2 := two_le_card_of_connected S G hG hc h3
  rcases Nat.lt_or_ge S.card 4 with h | h
  · rcases (show S.card = 2 ∨ S.card = 3 by omega) with h' | h'
    · exact gd_abelian_card_two S G hG hc h'
    · exact gd_abelian_card_three S G hG hc h'
  · exact gd_abelian_card_ge_four S G hG hc h

include hG in
/-- **Geodesic Deletion for abelian Cayley graphs of degree at least 6** (any abelian group). -/
theorem gd_abelian_card_ge_six (hc : G.Connected) (h6 : 6 ≤ S.card) :
    ∀ (u v : A) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected :=
  gd_of_startCond hc (startCond_of_card_six S G hG h6) (nb_of_card S G hG (by omega))

end abelian

section statement

/-- Same definition as in statement #334. -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

/-- Graphs with an abelian labelling are vertex-transitive (translations). -/
lemma isVertexTransitive_of_labelling {V : Type} (G : SimpleGraph V) (A : Type) [AddCommGroup A]
    (e : V ≃ A) (S : Finset A) (hG : ∀ u v, G.Adj u v ↔ e v - e u ∈ S) : IsVertexTransitive G := by
  intro u v
  let τ : V ≃ V := (e.trans (Equiv.addRight (e v - e u))).trans e.symm
  refine ⟨{ toEquiv := τ, map_rel_iff' := ?_ }, ?_⟩
  · intro a b
    simp only [τ, Equiv.trans_apply, Equiv.coe_addRight, Equiv.apply_symm_apply, hG]
    rw [show e b + (e v - e u) - (e a + (e v - e u)) = e b - e a by abel]
  · simp [τ]

lemma dist_iso_le {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W} (φ : G ≃g H) {a b : V}
    (hr : G.Reachable a b) : H.dist (φ a) (φ b) ≤ G.dist a b := by
  obtain ⟨w, hw⟩ := hr.exists_walk_length_eq_dist
  calc H.dist (φ a) (φ b) ≤ (w.map φ.toHom).length := dist_le _
    _ = G.dist a b := by rw [Walk.length_map, hw]

/-- Transport of the conclusion of #334 along a graph isomorphism. -/
lemma gd_of_iso {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W} (φ : G ≃g H)
    (hG : ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
      (G.induce {x | x ∉ p.support}).Connected) :
    ∀ (u v : W) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
      (H.induce {x | x ∉ p.support}).Connected := by
  intro u v p hp hl
  let q : G.Walk (φ.symm u) (φ.symm v) := p.map φ.symm.toHom
  have hq : q.IsPath := hp.map φ.symm.injective
  have hql : q.length = G.dist (φ.symm u) (φ.symm v) := by
    rw [Walk.length_map, hl]
    refine le_antisymm ?_ (dist_iso_le φ.symm p.reachable)
    have h := dist_iso_le φ q.reachable
    simpa using h
  have hconn := hG _ _ q hq hql
  -- the induced subgraphs are isomorphic via φ
  have hset : ∀ x, x ∉ q.support ↔ φ x ∉ p.support := by
    intro x
    simp only [q, Walk.support_map, List.mem_map]
    constructor
    · intro h h'
      exact h ⟨φ x, h', by simp⟩
    · rintro h ⟨y, hy, rfl⟩
      exact h (by simpa using hy)
  let ψ : G.induce {x | x ∉ q.support} ≃g H.induce {x | x ∉ p.support} :=
    { toFun := fun x => ⟨φ x.1, (hset x.1).1 x.2⟩
      invFun := fun y => ⟨φ.symm y.1, (hset _).2 (by rw [RelIso.apply_symm_apply]; exact y.2)⟩
      left_inv := fun x => by simp
      right_inv := fun y => by simp
      map_rel_iff' := by
        intro x y
        simp only [Equiv.coe_fn_mk, comap_adj, Function.Embedding.coe_subtype]
        exact φ.map_rel_iff }
  exact ψ.connected_iff.1 hconn

/-- **The Left to Solve statement of Geodesic Deletion (`gillibert-geodesic-deletion`, #334),
restricted to graphs with an abelian labelling** (= Cayley graphs of finite abelian groups, any
degree). Hypotheses and conclusion as in #334. -/
theorem main_abelian_cayley :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  intro V _ G hc _ hV hcay
  obtain ⟨A, _, _, e, S, hG⟩ := hcay
  have : Fintype A := Fintype.ofEquiv V e
  let G' : SimpleGraph A := G.comap e.symm
  have hG' : ∀ a b, G'.Adj a b ↔ b - a ∈ S := by
    intro a b
    simp only [G', SimpleGraph.comap_adj, hG, Equiv.apply_symm_apply]
  let φ : G' ≃g G := { toEquiv := e.symm, map_rel_iff' := by intro a b; rfl }
  have hc' : G'.Connected := φ.connected_iff.2 hc
  have hA : 3 ≤ Fintype.card A := by rwa [← Fintype.card_congr e]
  exact gd_of_iso φ (gd_abelian S G' hG' hc' hA)

/-- **The Left to Solve statement of Geodesic Deletion (`gillibert-geodesic-deletion`, #334),
restricted to graphs with an abelian labelling of degree at least 4** (Cayley graphs of finite
abelian groups `Cay(A, S)`, `|S| ≥ 4`). Hypotheses and conclusion as in #334. -/
theorem main_abelian_cayley_ge_four :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        4 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  intro V _ G hc _ _ hcay
  obtain ⟨A, _, _, e, S, h4, hG⟩ := hcay
  have : Finite A := Finite.of_equiv V e
  let G' : SimpleGraph A := G.comap e.symm
  have hG' : ∀ a b, G'.Adj a b ↔ b - a ∈ S := by
    intro a b
    simp only [G', SimpleGraph.comap_adj, hG, Equiv.apply_symm_apply]
  let φ : G' ≃g G := { toEquiv := e.symm, map_rel_iff' := by intro a b; rfl }
  have hc' : G'.Connected := φ.connected_iff.2 hc
  exact gd_of_iso φ (gd_abelian_card_ge_four S G' hG' hc' h4)

/-- **The Left to Solve statement of Geodesic Deletion (`gillibert-geodesic-deletion`, #334),
restricted to graphs with an abelian labelling of degree at least 5** (Cayley graphs of finite
abelian groups `Cay(A, S)`, `|S| ≥ 5`). Hypotheses and conclusion as in #334. -/
theorem main_abelian_cayley_ge_five :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        5 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  intro V _ G hc _ _ hcay
  obtain ⟨A, _, _, e, S, h5, hG⟩ := hcay
  have : Finite A := Finite.of_equiv V e
  let G' : SimpleGraph A := G.comap e.symm
  have hG' : ∀ a b, G'.Adj a b ↔ b - a ∈ S := by
    intro a b
    simp only [G', SimpleGraph.comap_adj, hG, Equiv.apply_symm_apply]
  let φ : G' ≃g G := { toEquiv := e.symm, map_rel_iff' := by intro a b; rfl }
  have hc' : G'.Connected := φ.connected_iff.2 hc
  exact gd_of_iso φ (gd_abelian_card_ge_five S G' hG' hc' h5)

/-- **The Left to Solve statement of Geodesic Deletion (`gillibert-geodesic-deletion`, #334),
restricted to graphs with an abelian labelling of degree at least 6** (Cayley graphs of abelian
groups `Cay(A, S)`, `|S| ≥ 6`). Hypotheses and conclusion as in #334. -/
theorem main_abelian_cayley_ge_six :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        6 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  intro V _ G hc _ _ hcay
  obtain ⟨A, _, _, e, S, h6, hG⟩ := hcay
  let G' : SimpleGraph A := G.comap e.symm
  have hG' : ∀ a b, G'.Adj a b ↔ b - a ∈ S := by
    intro a b
    simp only [G', SimpleGraph.comap_adj, hG, Equiv.apply_symm_apply]
  let φ : G' ≃g G := { toEquiv := e.symm, map_rel_iff' := by intro a b; rfl }
  have hc' : G'.Connected := φ.connected_iff.2 hc
  exact gd_of_iso φ (gd_abelian_card_ge_six S G' hG' hc' h6)

/-- **The Left to Solve statement of Geodesic Deletion (`gillibert-geodesic-deletion`, #334),
restricted to graphs with an abelian labelling of degree at least 8** (Cayley graphs of abelian
groups `Cay(A, S)`, `|S| ≥ 8`). Hypotheses and conclusion as in #334. -/
theorem main_abelian_cayley_ge_eight :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        8 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  intro V _ G hc _ _ hcay
  obtain ⟨A, _, _, e, S, h8, hG⟩ := hcay
  let G' : SimpleGraph A := G.comap e.symm
  have hG' : ∀ a b, G'.Adj a b ↔ b - a ∈ S := by
    intro a b
    simp only [G', SimpleGraph.comap_adj, hG, Equiv.apply_symm_apply]
  let φ : G' ≃g G := { toEquiv := e.symm, map_rel_iff' := by intro a b; rfl }
  have hc' : G'.Connected := φ.connected_iff.2 hc
  exact gd_of_iso φ (gd_abelian_card_ge_eight S G' hG' hc' h8)

end statement

end GDAbelian

#print axioms GDAbelian.main_abelian_cayley_ge_eight
#print axioms GDAbelian.gd_abelian_card_ge_eight
#print axioms GDAbelian.main_abelian_cayley_ge_six
#print axioms GDAbelian.main_abelian_cayley_ge_five
#print axioms GDAbelian.main_abelian_cayley_ge_four
#print axioms GDAbelian.main_abelian_cayley

===== FILE <repo>/BUILD-LOG.txt =====
Build log: Lean v4.33.1 / Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 (the Left to Solve CI pin), from-scratch build
of this package's five modules (.lake/build removed first; Mathlib already compiled), started 2026-11-27T23:57:53Z. Exit code 0.
The lake output below is unedited. The 71 warnings are linter notices (unused simp arguments, section variables
included but unused, deprecated lemma names, style); none is a proof warning. There is no `declaration uses 'sorry'` line.

$ rm -rf .lake/build && lake build
⚠ [8706/8715] Built GDProduct (21s)
warning: GDProduct.lean:544:12: This simp argument is unused:
  Walk.cons_isPath_iff

Hint: Omit it from the simp argument list.
  [apply] simp at hpath

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
info: GDProduct.lean:572:0: 'GDProduct.gdPlus_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:573:0: 'GDProduct.geodesicDeletion_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:574:0: 'GDProduct.gd_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:575:0: 'GDProduct.gdPlus_hamming' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:576:0: 'GDProduct.gdPlus_hypercube' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8708/8715] Built FTProduct (24s)
warning: FTProduct.lean:369:0: automatically included section variable(s) unused in theorem `FTProduct.IsHamList.ne_nil`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:452:17: `List.head?_eq_head` has been deprecated: Use `List.head?_eq_some_head` instead
warning: FTProduct.lean:490:0: automatically included section variable(s) unused in theorem `FTProduct.card_edges_le`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:500:51: Variable name `hn₁` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hn₁

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: FTProduct.lean:527:0: automatically included section variable(s) unused in theorem `FTProduct.mem_ledges_map_swap`:
  [DecidableEq V₁]
  [DecidableEq V₂]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V₁] [DecidableEq V₂] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:542:0: automatically included section variable(s) unused in theorem `FTProduct.mixed_ham`:
  [Fintype ι₁]
  [Fintype ι₂]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype ι₁] [Fintype ι₂] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:614:0: automatically included section variable(s) unused in theorem `FTProduct.aut_symm`:
  [Fintype V]
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:665:0: automatically included section variable(s) unused in theorem `FTProduct.balancedFam_ham`:
  [Fintype V]
  [DecidableEq V]
  [Fintype ι]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] [DecidableEq V] [Fintype ι] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:706:41: `List.head?_eq_head` has been deprecated: Use `List.head?_eq_some_head` instead
warning: FTProduct.lean:720:44: `List.getLast?_eq_getLast` has been deprecated: Use `List.getLast?_eq_some_getLast` instead
warning: FTProduct.lean:739:8: `SimpleGraph.Walk.support_eq_cons` has been deprecated: Use `SimpleGraph.Walk.cons_tail_support` instead

Note: The updated constant has a different type:
  ∀ {V : Type u} {G : SimpleGraph V} {u v : V} (p : G.Walk u v), u :: p.support.tail = p.support
instead of
  ∀ {V : Type u} {G : SimpleGraph V} {u v : V} (p : G.Walk u v), p.support = u :: p.support.tail
warning: FTProduct.lean:734:0: automatically included section variable(s) unused in theorem `FTProduct.mem_edges_iff_ledges`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:741:0: automatically included section variable(s) unused in theorem `FTProduct.support_ofSupport`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:762:0: automatically included section variable(s) unused in theorem `FTProduct.toLists`:
  [Fintype V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:780:0: automatically included section variable(s) unused in theorem `FTProduct.ofLists`:
  [Fintype V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
info: FTProduct.lean:871:0: 'FTProduct.ft_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8710/8715] Built FTAbelian (25s)
warning: FTAbelian.lean:191:28: This simp argument is unused:
  union_comm

Hint: Omit it from the simp argument list.
  [apply] simp [h3, ← insert_eq]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:191:40: This simp argument is unused:
  ← insert_eq

Hint: Omit it from the simp argument list.
  [apply] simp [h3, union_comm]

Note: Simp arguments with `←` have the additional effect of removing the other direction from the simp set, even if the simp argument itself is unused. If the hint above does not work, try replacing `←` with `-` to only get that effect and silence this warning.

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:192:14: This simp argument is unused:
  Pi.single_apply

Hint: Omit it from the simp argument list.
  [apply] simp [hk, hx.1 k (by simp [ha, hk])]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:233:8: automatically included section variable(s) unused in theorem `FTAbelian.verts_nil`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:234:8: automatically included section variable(s) unused in theorem `FTAbelian.verts_cons`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:236:0: automatically included section variable(s) unused in theorem `FTAbelian.verts_add`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:246:0: automatically included section variable(s) unused in theorem `FTAbelian.verts_append`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:255:0: automatically included section variable(s) unused in theorem `FTAbelian.rev_cons`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:372:0: automatically included section variable(s) unused in theorem `FTAbelian.neg_mem_of`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:378:0: automatically included section variable(s) unused in theorem `FTAbelian.zero_not_mem_of`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:395:0: automatically included section variable(s) unused in theorem `FTAbelian.walkOf_support`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:401:0: automatically included section variable(s) unused in theorem `FTAbelian.walkOf_edges`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:407:0: automatically included section variable(s) unused in theorem `FTAbelian.ind_sym2`:
  [Fintype A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:465:0: automatically included section variable(s) unused in theorem `FTAbelian.card_of_list`:
  [Fintype A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:625:56: This simp argument is unused:
  eq_comm

Hint: Omit it from the simp argument list.
  [apply] simp [AddSubgroup.closure_empty, AddSubgroup.mem_bot]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:642:43: This simp argument is unused:
  AddSubgroup.card_bot

Hint: Omit it from the simp argument list.
  [apply] simp [vfun, AddSubgroup.closure_empty]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:823:0: automatically included section variable(s) unused in theorem `FTAbelian.closure_eq_top_of_connected`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
info: FTAbelian.lean:927:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: FTAbelian.lean:928:0: 'FTAbelian.isVertexTransitive_of_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8712/8715] Built GDAbelian (36s)
warning: GDAbelian.lean:297:0: automatically included section variable(s) unused in theorem `GDAbelian.neg_mem_of`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:303:0: automatically included section variable(s) unused in theorem `GDAbelian.zero_notMem_of`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:349:0: automatically included section variable(s) unused in theorem `GDAbelian.gf_of_geodesic`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:536:15: Variable name `hS0` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hS0

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:770:0: automatically included section variable(s) unused in theorem `GDAbelian.dist_add_right`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:836:0: automatically included section variable(s) unused in theorem `GDAbelian.notMem_of_two_le_dist`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:836:29: Variable name `hc` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hc

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:881:0: automatically included section variable(s) unused in theorem `GDAbelian.cfgα`:
  hyS
  hzg
  hyz
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit hyS hzg hyz in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:905:0: automatically included section variable(s) unused in theorem `GDAbelian.cfgβ`:
  hS0
  hr
  hyS
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit hS0 hr hyS in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:948:0: automatically included section variable(s) unused in theorem `GDAbelian.cfgγ`:
  hyg
  hxz
  hyz
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit hyg hxz hyz in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1106:0: automatically included section variable(s) unused in theorem `GDAbelian.card_le_three_of_cover`:
  [AddCommGroup A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [AddCommGroup A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1117:0: automatically included section variable(s) unused in theorem `GDAbelian.excl_side`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1160:0: automatically included section variable(s) unused in theorem `GDAbelian.pairA4`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1253:0: automatically included section variable(s) unused in theorem `GDAbelian.pairB1B2_4`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1275:0: automatically included section variable(s) unused in theorem `GDAbelian.pairB2B2_4`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1302:0: automatically included section variable(s) unused in theorem `GDAbelian.pairB_3`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1349:13: Variable name `hS0` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hS0

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:1349:33: Variable name `hsym` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hsym

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:1830:0: automatically included section variable(s) unused in theorem `GDAbelian.chain_av`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1858:5: Variable name `hk1` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hk1

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:2045:85: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2056:70: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2068:74: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2088:70: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2092:76: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2105:85: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2126:68: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2129:95: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:1943:72: Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice

Note: This linter can be disabled with `set_option linter.unnecessarySeqFocus false`
warning: GDAbelian.lean:2032:74: Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice

Note: This linter can be disabled with `set_option linter.unnecessarySeqFocus false`
warning: GDAbelian.lean:2045:85: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2056:70: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2068:74: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2088:70: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2092:76: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2105:85: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2126:68: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2129:95: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
info: GDAbelian.lean:2997:0: 'GDAbelian.main_abelian_cayley_ge_eight' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:2998:0: 'GDAbelian.gd_abelian_card_ge_eight' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:2999:0: 'GDAbelian.main_abelian_cayley_ge_six' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:3000:0: 'GDAbelian.main_abelian_cayley_ge_five' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:3001:0: 'GDAbelian.main_abelian_cayley_ge_four' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:3002:0: 'GDAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
ℹ [8714/8715] Built Check (36s)
info: Check.lean:325:0: 'FTCheck.main_339_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:326:0: 'FTCheck.isVertexTransitive_of_hasAbelianLabelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:327:0: 'FTCheck.theorem1' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:328:0: 'FTCheck.cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:329:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:330:0: 'FTAbelian.fair_traversal_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:331:0: 'FTAbelian.weber' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:332:0: 'FTCheck.theorem2' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:333:0: 'FTCheck.main_334_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:334:0: 'FTCheck.rook33_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:335:0: 'FTCheck.theorem3' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:336:0: 'FTCheck.main_339_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:337:0: 'FTCheck.cycle5_box_cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:338:0: 'GDProduct.gdPlus_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:339:0: 'GDProduct.geodesicDeletion_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:340:0: 'GDProduct.gd_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:341:0: 'GDProduct.gdPlus_hamming' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:342:0: 'GDProduct.gdPlus_hypercube' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:343:0: 'FTProduct.ft_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:344:0: 'FTCheck.main_334_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:345:0: 'FTCheck.theorem5' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:346:0: 'FTCheck.theorem6' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:347:0: 'FTCheck.cycle5_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:348:0: 'FTCheck.int123_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:349:0: 'GDAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:350:0: 'GDAbelian.gd_abelian' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:351:0: 'GDAbelian.gd_abelian_card_ge_six' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (8715 jobs).

$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" FTAbelian.lean
907:restricted to graphs that admit a regular abelian group of automorphisms** (equivalently, Cayley
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" GDProduct.lean
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" FTProduct.lean
8:for word as `FTConcl`, then so does `G □ H`. (Connectivity is not needed.) No sorry; axioms propext,
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" GDAbelian.lean
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" Check.lean
37:  sorry
55:  sorry
(every match is inside a comment or docstring: FTAbelian.lean:907 is the English word 'admit'; FTProduct.lean:8 is
 the phrase 'No sorry' in the module docstring; the Check.lean matches are in the module docstring quoting the
 upstream Left to Solve statements #339 and #334, whose proofs are 'sorry' because the conjectures are open;
 GDAbelian.lean has no match)

$ wc -l FTAbelian.lean GDProduct.lean FTProduct.lean GDAbelian.lean Check.lean
     928 FTAbelian.lean
     576 GDProduct.lean
     871 FTProduct.lean
    3002 GDAbelian.lean
     351 Check.lean
    5728 total

$ shasum -a 256 FTAbelian.lean GDProduct.lean FTProduct.lean GDAbelian.lean Check.lean
d4773d490f9a9dc6282b610097ad1a32c4091dcacf69554616f32b19ca883980  FTAbelian.lean
98aabaeefb092070ef97760ce85916926106eecb5b0d37e33b0300c4cca2bd67  GDProduct.lean
d91c7a466f089eb8ef2f511603a82adac0314d5d1112cca6ba9c0e5543462ff4  FTProduct.lean
d87164ddf192a7c71b27a1fa2263870bbaad6812e8ad2b1d57aa64cbd9fd1680  GDAbelian.lean
14977cd15c9912fb0f58a71c870c6d6431345a7a4ee13ed59bb8c019c61693e9  Check.lean

$ lake env lean --version
Lean (version 4.33.1, arm64-apple-darwin24.6.0, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)

$ git -C .lake/packages/mathlib rev-parse HEAD
0df444a360eaa60ab8c11dca51a86af692955474

===== FILE <repo>/lakefile.toml =====
name = "ftabelian"
defaultTargets = ["FTAbelian", "GDProduct", "FTProduct", "GDAbelian", "Check"]

# Mathlib is pinned to one commit (the v4.33.1 release, the version used by Left to Solve CI);
# lean-toolchain names the matching Lean.
[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "0df444a360eaa60ab8c11dca51a86af692955474"

[[lean_lib]]
name = "FTAbelian"

[[lean_lib]]
name = "GDProduct"

[[lean_lib]]
name = "FTProduct"

[[lean_lib]]
name = "GDAbelian"

[[lean_lib]]
name = "Check"

===== FILE <repo>/CITATION.cff =====
cff-version: 1.2.0
message: "If you use these results, please cite them as below."
title: "Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)"
authors:
  - family-names: Kao
    given-names: Ming-Chih
    affiliation: Stanford University
type: software
abstract: >-
  Partial results on two open conjectures of Luc Gillibert about finite connected vertex-transitive graphs.
  Fair Traversal (at least two vertices): the graph has a nonempty finite multiset of Hamiltonian paths covering every edge equally often.
  Geodesic Deletion (at least three vertices): deleting the vertices of any geodesic leaves a connected graph. Version 1.2.0 adds: Theorem 5 (Lean-checked): Geodesic Deletion holds for every connected Cayley graph of a finite abelian group, all degrees; the Lean theorem is the Left to Solve statement of Geodesic Deletion (PR #334) with one added hypothesis, an abelian labelling, and the same conclusion; the proof deletes the geodesic one end vertex at a time and checks that the off-path neighbours of the end vertex stay connected, which also gives a second, Lean-checked proof of Theorem 4. Theorem 6: the same for degree at least 6 in any abelian group, finite or infinite (Lean-checked); degree 5 needs finiteness (Z x Z_2 is the only infinite exception). Theorem 5' (paper): any group with a conjugation-closed generating set of size at least 8. Theorem 7 (paper; proof proposed by Gemini 4 Neon and checked and written out by us): Fair Traversal holds for every connected Cayley graph of a generalized dihedral or generalized dicyclic group. Theorem 8 (PRELIMINARY, paper, one independent referee so far): Fair Traversal for index-2 extensions A u A tau with tau a tau^-1 = ka, k^2 = 1 mod the exponent and k = +-1 modulo its odd part; in particular for every finite group of order 2^a p^b with a cyclic subgroup of index 2 (semidihedral, modular, dihedral and generalized quaternion 2-groups among them). Concurrent work: Left to Solve PR #13005 (MattGaiser, 27 Nov 2026 22:09 UTC: elementary abelian 2- and 3-groups and a product rule, which is our Theorem 2, public earlier that day in v1.0.0) and PR #14143 (amcolex, 23:16 UTC: a Lean proof of the finite abelian case by a different method, independent of and concurrent with our Theorem 5, whose Lean proof compiled at about 23:15 UTC but was not public until this release). Credits for v1.2: Witte 1982 (Hamiltonian paths in Cayley graphs of these groups; not read, cited from Miraftab-Stavropoulos 2022), Zhou, Xu, Cui, Feng and Ding 2020 (even valency on D_2p follows from their Hamilton decompositions), Morris-Spiga-Verret 2015 (the dicyclic-to-dihedral reduction is implicit there). Earlier results: Lean-checked (Lean 4 / Mathlib,
  Lean v4.33.1): Theorem 1, Fair Traversal holds for every connected Cayley graph of a finite abelian group with at
  least two vertices (equivalently, every such graph that admits a transitive abelian subgroup of automorphisms); the
  Lean theorem is the Left to Solve statement (PR #339) with an abelian-labelling hypothesis in place of
  vertex-transitivity and the same conclusion. Theorem 2 (Lean-checked since v1.1): if G2 is connected and deleting
  any geodesic of G2 leaves a connected nonempty graph (GD+), then the same holds for G1 box G2 for every connected
  G1. Corollaries: Geodesic Deletion (for connected vertex-transitive graphs with at least three vertices) holds for
  Hamming graphs and hypercubes (Lean-checked) and, paper only, for discrete tori, rook graphs and prisms over GD
  graphs; a smallest vertex-transitive counterexample is Cartesian-prime (paper only). Theorem 3 (Lean-checked since v1.1): Fair
  Traversal is closed under Cartesian products of finite vertex-transitive graphs. The Lean statements of Theorems 2
  and 3 use Gillibert's Left to Solve definitions (#334, #339) verbatim. Paper only: Theorem 1' (the same as Theorem 1
  when every cyclic subgroup generated by a generator is normal, e.g. Dedekind groups) and, new in v1.1 (Lean-checked in v1.2 by a second proof), Theorem 4:
  Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group (lattice model of the
  graph, monotone lifts of geodesics, a contact analysis and a collar rerouting argument; the cases with involutions
  reduce to Theorem 2, to the same lattice argument, or to K_{4,4}, handled directly). Both conjectures remain open. Known ingredients are credited (Weber 1988; Edmonds 1970;
  Shapley 1971; Mader 1971; Bermond-Favaron-Maheo 1989; Esfahanian 1989; for Theorem 4 Wong-Coppersmith 1974, Fiol et
  al. 1987, Zerovnik-Pisanski 1993, Rosenfeld 1974, Kong-Rosenfeld 1989, Watkins 1970, Boesch-Tindell 1984).
  Gillibert's own notes contain the cases of cycles and complete graphs. Written by Claude Code agents directed by
  the author, who is responsible for the work; Gemini 4 Neon and Fable contributed in brainstorms and refereeing, and
  Astra 6.2 and Gemini 4 Neon reviewed the mathematics and each release independently.
version: 1.2.0
date-released: 2026-11-28
license: Apache-2.0
repository-code: "https://github.com/koolkao/gillibert-fair-traversal-abelian"
keywords: [vertex-transitive graphs, generalized dihedral groups, dicyclic groups, Cayley graphs, circulant graphs, Hamiltonian paths, Lovász conjecture, geodesics, Cartesian product, Weber set, Lean 4]
references:
  - type: generic
    title: "The Fair Traversal Conjecture; The Geodesic Deletion Conjecture"
    authors: [{family-names: Gillibert, given-names: Luc}, {name: "GPT 6 Astra"}]
    year: 2026
    url: "https://github.com/Gillibert/ConjecturesGillibert"
  - type: data
    title: "Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs"
    authors: [{family-names: Kao, given-names: Ming-Chih}]
    version: 1.2.0
    year: 2026
    doi: 10.5281/zenodo.24598314
  - type: generic
    title: "Probabilistic values for games"
    authors: [{family-names: Weber, given-names: Robert J.}]
    collection-title: "The Shapley Value: Essays in Honor of Lloyd S. Shapley"
    year: 1988
    start: 101
    end: 120
    doi: 10.1017/CBO9780511528446.008
  - type: article
    title: "Minimale n-fach kantenzusammenhängende Graphen"
    authors: [{family-names: Mader, given-names: W.}]
    journal: "Mathematische Annalen"
    volume: 191
    start: 21
    end: 28
    year: 1971
    doi: 10.1007/BF01433466
  - type: article
    title: "Hamiltonian decomposition of Cayley graphs of degree 4"
    authors: [{family-names: Bermond, given-names: J.-C.}, {family-names: Favaron, given-names: O.}, {family-names: Maheo, given-names: M.}]
    journal: "Journal of Combinatorial Theory, Series B"
    volume: 46
    start: 142
    end: 153
    year: 1989
    doi: 10.1016/0095-8956(89)90040-3
  - type: article
    title: "Generalized measures of fault tolerance with application to N-cube networks"
    authors: [{family-names: Esfahanian, given-names: A.-H.}]
    journal: "IEEE Transactions on Computers"
    volume: 38
    start: 1586
    end: 1591
    year: 1989
    doi: 10.1109/12.42131
  - type: article
    title: "A combinatorial problem related to multimodule memory organizations"
    authors: [{family-names: Wong, given-names: C. K.}, {family-names: Coppersmith, given-names: Don}]
    journal: "Journal of the ACM"
    volume: 21
    start: 392
    end: 402
    year: 1974
    doi: 10.1145/321832.321838
  - type: article
    title: "Discrete optimization problem in local networks and data alignment"
    authors: [{family-names: Fiol, given-names: M. A.}, {family-names: Yebra, given-names: J. L. A.}, {family-names: Alegre, given-names: I.}, {family-names: Valero, given-names: M.}]
    journal: "IEEE Transactions on Computers"
    volume: 36
    start: 702
    end: 713
    year: 1987
    doi: 10.1109/TC.1987.1676963
  - type: article
    title: "Computing the diameter in multiple-loop networks"
    authors: [{family-names: Žerovnik, given-names: J.}, {family-names: Pisanski, given-names: T.}]
    journal: "Journal of Algorithms"
    volume: 14
    start: 226
    end: 243
    year: 1993
    doi: 10.1006/jagm.1993.1011
  - type: article
    title: "Digital topology: introduction and survey"
    authors: [{family-names: Kong, given-names: T. Y.}, {family-names: Rosenfeld, given-names: A.}]
    journal: "Computer Vision, Graphics, and Image Processing"
    volume: 48
    start: 357
    end: 393
    year: 1989
    doi: 10.1016/0734-189X(89)90147-3
  - type: article
    title: "Connectivity of transitive graphs"
    authors: [{family-names: Watkins, given-names: Mark E.}]
    journal: "Journal of Combinatorial Theory"
    volume: 8
    start: 23
    end: 29
    year: 1970
    doi: 10.1016/S0021-9800(70)80005-9
  - type: article
    title: "Circulants and their connectivities"
    authors: [{family-names: Boesch, given-names: F.}, {family-names: Tindell, given-names: R.}]
    journal: "Journal of Graph Theory"
    volume: 8
    start: 487
    end: 499
    year: 1984
    doi: 10.1002/jgt.3190080406
  - type: article
    title: "On Hamiltonian circuits in Cayley diagrams"
    authors: [{family-names: Witte, given-names: Dave}]
    journal: "Discrete Mathematics"
    volume: 38
    start: 99
    end: 108
    year: 1982
    doi: 10.1016/0012-365X(82)90174-1
  - type: article
    title: "On Hamilton decompositions of Cayley graphs on dihedral groups"
    authors: [{family-names: Zhou, given-names: Hui}, {family-names: Xu, given-names: Liufeng}, {family-names: Cui, given-names: Yang}, {family-names: Feng, given-names: Rongquan}, {family-names: Ding, given-names: Qi}]
    journal: "Applied Mathematics and Computation"
    volume: 372
    start: 124967
    year: 2020
    doi: 10.1016/j.amc.2019.124967
  - type: article
    title: "Automorphisms of Cayley graphs on generalised dicyclic groups"
    authors: [{family-names: Morris, given-names: Joy}, {family-names: Spiga, given-names: Pablo}, {family-names: Verret, given-names: Gabriel}]
    journal: "European Journal of Combinatorics"
    volume: 43
    start: 68
    end: 81
    year: 2015
    doi: 10.1016/j.ejc.2014.07.003

===== FILE <repo>/.zenodo.json =====
{
  "title": "Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)",
  "upload_type": "software",
  "version": "1.2.0",
  "creators": [
    {
      "name": "Kao, Ming-Chih",
      "affiliation": "Stanford University"
    }
  ],
  "description": "Partial results on two open conjectures of Luc Gillibert (with GPT 6 Astra, notes of 17 November 2026, github.com/Gillibert/ConjecturesGillibert) about finite connected vertex-transitive graphs. Fair Traversal: every such graph with at least two vertices has a nonempty finite multiset of Hamiltonian paths in which every edge occurs equally often. Geodesic Deletion: for such a graph with at least three vertices, deleting the vertex set of any geodesic leaves a connected graph. Version 1.2.0 adds: Theorem 5 (Lean-checked): Geodesic Deletion holds for every connected Cayley graph of a finite abelian group, all degrees; the Lean theorem is the Left to Solve statement of Geodesic Deletion (PR #334) with one added hypothesis, an abelian labelling, and the same conclusion; the proof deletes the geodesic one end vertex at a time and checks that the off-path neighbours of the end vertex stay connected, which also gives a second, Lean-checked proof of Theorem 4. Theorem 6: the same for degree at least 6 in any abelian group, finite or infinite (Lean-checked); degree 5 needs finiteness (Z x Z_2 is the only infinite exception). Theorem 5' (paper): any group with a conjugation-closed generating set of size at least 8. Theorem 7 (paper; proof proposed by Gemini 4 Neon and checked and written out by us): Fair Traversal holds for every connected Cayley graph of a generalized dihedral or generalized dicyclic group. Theorem 8 (PRELIMINARY, paper, one independent referee so far): Fair Traversal for index-2 extensions A u A tau with tau a tau^-1 = ka, k^2 = 1 mod the exponent and k = +-1 modulo its odd part; in particular for every finite group of order 2^a p^b with a cyclic subgroup of index 2 (semidihedral, modular, dihedral and generalized quaternion 2-groups among them). Concurrent work: Left to Solve PR #13005 (MattGaiser, 27 Nov 2026 22:09 UTC: elementary abelian 2- and 3-groups and a product rule, which is our Theorem 2, public earlier that day in v1.0.0) and PR #14143 (amcolex, 23:16 UTC: a Lean proof of the finite abelian case by a different method, independent of and concurrent with our Theorem 5, whose Lean proof compiled at about 23:15 UTC but was not public until this release). Credits for v1.2: Witte 1982 (Hamiltonian paths in Cayley graphs of these groups; not read, cited from Miraftab-Stavropoulos 2022), Zhou, Xu, Cui, Feng and Ding 2020 (even valency on D_2p follows from their Hamilton decompositions), Morris-Spiga-Verret 2015 (the dicyclic-to-dihedral reduction is implicit there). Version 1.1.0 added Lean proofs of Theorems 2 and 3 and a paper proof of Theorem 4. Machine-checked in Lean 4 / Mathlib (Lean v4.33.1, Mathlib 0df444a; axioms propext, Classical.choice and Quot.sound only): Theorem 1: Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices, equivalently for every such graph that admits a transitive abelian subgroup of automorphisms; the Lean theorem is the Left to Solve statement of Fair Traversal (PR #339, by Gillibert) with the vertex-transitivity hypothesis replaced by an abelian labelling of the vertices, with the same conclusion word for word. Theorem 2: if G1 and G2 are connected and G2 has property GD+ (deleting the vertices of any geodesic leaves a connected nonempty graph; for vertex-transitive graphs on at least three vertices this is Geodesic Deletion), then G1 box G2 has GD+, with no finiteness or vertex-transitivity assumed; Corollaries: Geodesic Deletion holds for Hamming graphs and hypercubes (Lean-checked) and, paper only, for discrete tori, rook graphs and prisms over GD graphs; a smallest vertex-transitive counterexample is Cartesian-prime (paper only). Theorem 3: Fair Traversal is closed under Cartesian products of finite vertex-transitive graphs with at least two vertices. The Lean statements of Theorems 2 and 3 are restated in an independent check file against Gillibert's Left to Solve definitions (#334, #339), copied verbatim, with non-vacuity examples. Paper only: Theorem 1' (the same as Theorem 1 for Cay(G, S) when every cyclic subgroup generated by an element of S is normal, e.g. Dedekind groups). Theorem 4 (new in v1.1; Lean-checked in v1.2 by the second proof): Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group. Its first (paper) proof models the graph without involutions as Z^2 modulo a lattice with the grid adjacency, lifts a geodesic to a monotone staircase, classifies the 'contacts' between its lattice translates, and reroutes paths along the 8-neighbour collar of each translate; contacts force short geodesics or the circulants C_n(1,2), C_n(1,3), handled directly; generating sets with involutions reduce to Theorem 2, a second lattice graph, or K_{4,4}. Exhaustive computer checks up to 200 vertices (sanity only; 90 graphs with more than 10^9 geodesics skipped) found no violation. Both conjectures remain open. Theorems 1, 1', 2, 3 and 4 are new as far as we searched (apart from our own v1.0.0 release of Theorems 1-3); Gillibert's notes contain the cases of cycles and complete graphs. Known ingredients are credited: Weber 1988 (Lemma 4; also Edmonds 1970 and Shapley 1971), Mader 1971 (Lemma 3 in substance), Bermond, Favaron and Maheo 1989 (the 4-valent case of Theorem 1 follows from their Hamilton decompositions), Esfahanian 1989 (the hypercube case of Theorem 2 in dimension at least 4 follows); for Theorem 4, the lattice (L-shaped tile) model of double-loop networks (Wong and Coppersmith 1974; Fiol, Yebra, Alegre and Valero 1987) and its distance formula (Zerovnik and Pisanski 1993), Rosenfeld's border-connectedness theorem (1974; Kong and Rosenfeld 1989), of which the collar lemma is a special case, and the connectivity bounds of Watkins 1970 and Boesch and Tindell 1984. The related counterexamples to Gillibert's Equal Halves conjecture are doi:10.5281/zenodo.24598314. The text, Lean code and scripts were written by Claude Code agents directed by the author; Gemini 4 Neon and Fable contributed in brainstorms and refereeing, and Astra 6.2 and Gemini 4 Neon reviewed the mathematics and each release independently. The author is responsible for the work.",
  "license": "Apache-2.0",
  "keywords": [
    "vertex-transitive graphs",
    "Cayley graphs",
    "circulant graphs",
    "Hamiltonian paths",
    "Lovász conjecture",
    "geodesics",
    "Cartesian product",
    "Weber set",
    "Lean 4",
    "generalized dihedral groups",
    "dicyclic groups"
  ],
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
      "relation": "isNewVersionOf",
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
    }
  ],
  "publication_date": "2026-11-28"
}

===== FILE <attachment>/REVIEW-RESPONSES-new.md =====
(REVIEW-RESPONSES.md: header and the new rounds 5-6 only)
# Review responses

Rounds 1 and 2 reviewed v1.0.0; rounds 3 and 4 review the v1.1.0 additions; rounds 5–7 review the v1.2.0 additions. Every finding is listed with what we
did. Full review texts, and the prompts that produced them, are in `reviews/`, unedited. Section numbers of `NOTE.md`
in rounds 1 and 2 refer to v1.0.0 (v1.1.0 inserted §5, so old §5–§7 became §6–§8; v1.2.0 inserted §6–§8, so
the v1.1 §6–§8 are now §9–§11).
## Round 5: referee reviews of Theorems 5–7 (v1.2 additions, 27 November 2026)

Reviewers: Astra 6.2 and Gemini 4 Neon, independently (`reviews/gdab-r1-review-prompt.md`; reports
`reviews/gdab-r1-astra-6.2.md`, `reviews/gdab-r1-gemini-4-neon.md`). They were given the draft write-ups of the
Geodesic Deletion results (now NOTE.md §6) and of Theorem 7 (now §7), the statement of `main_abelian_cayley`, and the
Left to Solve statements #334 and #339. Both: **CORRECT** on every item (the peeling reduction, the degree-5
exception, the infinite-group remarks, the second degree-4 proof, Theorem 5′, Theorem 7, Corollary 7′, and the
faithfulness of `main_abelian_cayley` to #334). Earlier, Fable had refereed both drafts inside the project (Geodesic
Deletion: fixable gaps, all fixed, including the false claim that d = 5 works for infinite A; Theorem 7: correct, 11
presentation issues, fixed).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 5.1 | Astra | Theorem 7: the Weber-lemma wording "the anticore lies in the *rational* convex hull" is false for real anticores (two elements, all values 1: the whole segment). The application is sound because all data are rational. | **Fixed** (§7.4): Lemma 4 is quoted for rational data, with the real/rational distinction stated. |
| 5.2 | Astra, Gemini | Corollary 7′ should state "finite" (and keep "connected" in the summary). | **Fixed** (§7). |
| 5.3 | Astra, Gemini | `main_abelian_cayley_ge_six` still assumes `[Fintype V]`; the infinite degree-6 result is not that theorem. | **Fixed by labelling:** the infinite case is `gd_abelian_card_ge_six`, which assumes no finiteness; `Check.lean` restates it as `theorem6` with an infinite instance, Cay(ℤ, {±1, ±2, ±3}). §6.6 says the #334-shaped corollaries carry `[Fintype V]`. |
| 5.4 | Astra | Theorem 5′ and Lemma 5.2: for L = 1, omit the undefined r from the forbidden set. | **Fixed.** |
| 5.5 | Gemini | Lemma 5.4 should state "A finite" and \|S\| = 5. | **Fixed.** |
| 5.6 | Gemini | Lemma C, case {q_1, r}, subcase −q_1 = q_1: one alternative gives r = 0, not r ∈ S. | **Fixed.** |
| 5.7 | Gemini | Mention d = 0 next to d = 1; self-containment of the citations of Theorem 2 and of Lemma 4 (Weber); the Möbius ladder uses x ↦ −x. | **Fixed** (§6.2, §7.1, §7.4 now cite Theorem 2 and Lemmas 1 and 4 of this note). |
| 5.8 | Gemini | Lemma D, (A) with (B1′), ε = 1, σ = −2s_1: −3s_1 = −s_1 + σ ∈ S + S directly, without 7s_1 = 0. | **Adopted.** |
| 5.9 | Gemini | Confirm that `IsVertexTransitive` in `GDAbelian.lean` is #334's. | **Checked:** the same text; `Check.lean` passes its own verbatim copy to `GDAbelian.main_abelian_cayley`, and the elaborator accepts it. |
| 5.10 | Gemini | For infinite A, degree 4 fails: Cay(ℤ × ℤ_2, {(±1, 0), (±1, 1)}). | **Adopted** as a remark after Theorem 6, credited. |
| 5.11 | Astra, Gemini | References offered (Watkins, Mader, Weber, Chen–Quimpo). | Watkins, Mader and Weber were already cited. Chen–Quimpo concerns Hamiltonicity, not Fair Traversal; not added. |

## Round 6: referee review of Theorem 8 (preliminary)

Reviewer: Fable (claude-fable-5-2), fresh context, inside the project (`reviews/ftpow-r1-fable-prompt.md`,
`reviews/ftpow-r1-fable.md`). Verdict **CORRECT**, ten presentation issues. Issues 1–9 (the list of facts used in the
blend, the domain of the identification with Γ quantities, the label convention, the justifications after Lemma 8.A,
(O) as a sufficient condition, Corollary 8′, its examples, the indexing of B̄_j, and v ∈ b_1 + L_{j−1} and class
preservation) are fixed in NOTE.md §8. Issue 10 (Lemma 7.3, case f = 1: the step t/r ≤ (h_T − 1)/h_T needs r ≥ t + 1
and t ≤ h_T − 1 stated) is fixed in §7.4. The referee could not check the computational non-existence claims of §8.2
and §8.5 (not load-bearing) or the logs (`code/power/` now ships the scripts and outputs). Theorem 8 has had no
other independent referee before the pre-publication review below; NOTE.md labels it preliminary.

===== FILE <repo>/reviews/gdab-r1-astra-6.2.md =====
# astra (182 s)

| Item | Verdict | Scope |
|---|---|---|
| A. Geodesic Deletion for finite abelian Cayley graphs | **CORRECT** | The peeling induction proves connectivity after deleting the **whole** geodesic. The degree-five exception, the second degree-four proof, and the small-degree cases work. |
| B. Fair Traversal for generalized dihedral groups | **CORRECT** | The two path constructions and the blending inequalities give the positive integer multiplicities required by #339. One sentence about rational convex hulls needs qualification. |
| B. Generalized dicyclic corollary | **CORRECT** for finite \(A\) | The two undirected graphs have identical edge sets under the displayed vertex identification. The corollary should explicitly retain finiteness. |
| C. `main_abelian_cayley` versus #334 | **CORRECT** | The displayed type adds exactly the abelian-labelling hypothesis. It retains the one-vertex geodesic, deletion of both endpoints, and nonemptiness of the complement. |

### A. Geodesic Deletion

**Peeling.** The distinction that matters in `GD-ABELIAN.md`, lines 20–45 and 114–125, is which graph contains the replacement walk. For surviving vertices \(y,z\), induction gives a walk in \(G-T'\). The only vertex of \(T\) it can visit is \(x_L\). If it visits \(x_L\), the predecessor of the first visit and the successor of the last visit both exist because \(y,z\notin T\). Lemmas 2–4 connect those two neighbours **in \(G-T\)**. Indeed, on the reversed, translated *full* geodesic, every two-step intermediate vertex is at distance at most two from the endpoint, and the blocking rule excludes every deleted vertex in that ball. One splice therefore removes all visits to \(T\). There are \(d-1\) surviving endpoint neighbours, which also proves nonemptiness. The length-zero base works for involutions too, since the missing edges among distinct generators form a matching.

**Degrees five through seven.** I find no missing cut type in Lemma 3, lines 47–95. A disconnected cut has larger side of size at most three, or at most two for \(L=1\). At degree seven the fixed-point-free involution on the three-element side is a contradiction. At degree six there is also a short check on the algebra. Writing \(B=\{0,q_1,r\}\), the two vertices \(x,x'\) of the smaller side satisfy \(B-x=B-x'\). Translation by \(x'-x\ne0\) permutes \(B\) without fixed points. Hence \(B\) is a coset of an order-three subgroup, and since \(0\in B\), this forces \(r=-q_1\in S\).

At degree five and \(L\ge2\), the singleton-side cut forces \(q_2\in\{q_1,q_1-x\}\), and the inverse of \(q_1\) eliminates both possibilities as written. For the \(2+2\) cut with \(q_1\ne-q_1\), the two partners of \(-q_1\) really are forced to be \(2q_1,r+q_1\). In the potentially troublesome branch \(q_2=2q_1\), the fourth vertex would have to be both \(-2q_1\) and a member of \(\{-4q_1,-3q_1,-q_1\}\). Every equality contradicts the order assumption or \(q_1\ne0\). When \(q_1=-q_1\), the forced partner \(q_1-q_2\in S\) puts its inverse \(r\) in \(S\). These arguments allow repeated letters at distinct positions of the geodesic.

**The exceptional edge.** In lines 92–112, the hypothesis doing the work is \(|S|=5\). With \(H=\{0,c\}\), order one or two for \(a+H\) would give \(2a=0\) or \(2a=c\), collapsing two of the five generators. The quotient is generated by \(a+H\). For finite quotient order \(m\ge3\), the surviving cosets \(a+H,\ldots,(m-1)a+H\) form a connected chain containing all four required neighbours. This includes \(m=3\). In the infinite case the quotient is infinite cyclic, and removing \(H\) separates its positive and negative sides. Thus the stated degree-five counterexample and its uniqueness within the connected infinite abelian setting are justified. The degree-at-least-six argument works for infinite groups and finite geodesics.

**Degree four.** The second proof works (`GD-ABELIAN.md`, lines 148–219). Watkins’ bound gives connectivity at least four in the short-path case, and degree four gives at least five vertices. Lemma W applies to **distinct positions**, even when the letters at those positions agree.

I checked the compressed involution branch of Lemma C in particular. In the case with sums \(\{q_1,r\}\) and \(2q_1=0\), put \(y=q_1-x,\ z=r-x\). The element \(x\) cannot pair under inversion with \(y\) or \(z\), since that would give \(q_1=0\) or \(r=0\). Thus \(2x=0\). Now \(y+z=q_1+r\ne0\), so \(y,z\) must also be involutions. Testing \(q_2\) against these four generators gives the claimed contradiction. In the cyclic order-six branch the graph really is \(K_{2,2,2}\), so it cannot occur at length three. Lemma D also handles overlapping end positions correctly: the four-position contradiction in (B2)/(B2′) is used only for \(L\ge4\). At \(L=3\) the word is \((\alpha,\gamma,\alpha)\), with sum \(-\gamma\). The other mixed and equal-class cases likewise give the stated shorter words. Thus one endpoint suffices for peeling.

**Degrees below four and Theorem 5′.** Degree zero is excluded by connectedness and \(|A|\ge3\). The cycle and three-involution classifications in lines 127–146 exhaust their cases. In the Möbius ladder, the distance for rim separation \(0\le j\le m\) is \(\min(j,1+m-j)\), giving the quoted diameter. When a chord is used, \(p+q\le m-2\) puts the two ends of the proposed surviving chord in the two specified arcs, including when \(p=0\) or \(q=0\). The prism case can also be checked independently of the cited product theorem. With no rung used, the opposite layer survives intact. With one rung used, cut both rim cycles at its column. The two surviving intervals overlap in at least \(n-1-\lfloor n/2\rfloor>0\) columns, so a surviving rung joins them.

Theorem 5′ is **CORRECT**. Conjugation closure gives the second adjacency \(t\sim st\). For fixed \(x\), a blocked partner must satisfy \(xy\in\{1,q_1,r\}\), which bounds the number of partners by three even though blocking is defined using both product orders. For \(L=1\), omit the undefined \(r\) from the forbidden set, here and in Lemma 2.

### B. Fair Traversal

**Paths and counts.** In `FT-DIHEDRAL.md`, lines 18–36 and 40–83, the translation factor \(2/|c|\) is correct. An undirected edge with noninvolutive label has a unique orientation with a chosen representative label. An involutive edge has two. Distinct edges of one Hamiltonian path cannot hit the same target edge under a fixed translation, so this counts indexed paths containing the edge, as #339 requires.

Family 1 can lift its quotient walk recursively by the actual steps \(b_1-b_j\), giving exactly the asserted joining reflections. In Family 2 the side-one endpoint \(v\) may lie outside \(L_{j-1}\). The alternating construction handles this: two successive blocks meet the joining edge at coordinates \(v+tr_j,v+(t+1)r_j\) on side one, or at \(tr_j,(t+1)r_j\) on side zero. Both joins have class \(\{\pm r_j\}\). The blocks cover disjoint cosets on each side. Later replication multiplies the \(q_j-1\) joins by \([A:L_j]\), as claimed. Quotient index one, involutive rotations, \(F\) a singleton, and \(R=\varnothing\) all give the stated counts.

**Blending.** The separate rotation and reflection orders can be chosen independently, which justifies the Cartesian-product inclusion in lines 85–97. I find the inequalities in lines 99–133 valid. In particular, the \(q=1,c=1\) rotation branch uses the essential identity \(M_F=[K_0:K_0\cap K_F]\le2\). For \(M_F=2\), the bounds \(m\ge2(t+1)\) and \(f\le m/2\) give the asserted lower bound on \(N_\lambda\). On the reflection side the final bracket is exactly zero for \(q=1\), but the preceding inequalities are strict when that branch is reached. No strictness at the bracket itself is needed.

**FIXABLE GAP in the wording of the Weber lemma**, lines 91–93. A real anticore need not lie in the *rational* convex hull. On two elements, take singleton values and total value all equal to one. The anticore contains the entire segment between the two unit vectors, including irrational points. The application is sound: sorting the coefficients of a linear functional and summing the prefix inequalities gives containment in the real greedy hull. Here \(\lambda\), the target, and all greedy vertices are rational, so the feasible system for the convex coefficients has a rational solution. If \(D\) clears the final path coefficients, taking all \(2m\) translates of each selected copy gives each edge multiplicity
\[
k=\frac{2D(2m-1)}{r+f}>0.
\]
It is an integer by the translation count. This establishes both positivity requirements of #339.

**Dicyclic corollary.** Lines 137–147 give an actual edge-set identity. From side one the dicyclic edge runs from coordinate \(a\) to \(a-b+z\) on side zero. Read from side zero, its offset is \(b-z=b+z\), and inverse closure gives \(F+z=F\). Conversely every offset \(b\in F\) occurs directly from side zero. The within-layer edge sets also agree. Thus the identity on \(A\times\{0,1\}\) is the graph isomorphism, and connectedness transfers with it. Add “finite” to the standalone corollary and retain “connected” in the following summary sentence. An unrestricted infinite-group reading would be false for #339’s finite Hamiltonian walks.

### C. Lean statement and verification scope

`main-statement.lean`, lines 1–7, matches `stmt-334.lean`, lines 35–39, with one inserted antecedent. The adjacency biconditional has the full force of an abelian Cayley labelling. The equivalence makes \(A\) finite, looplessness forces \(0\notin S\), symmetry forces \(S=-S\), and connectedness forces \(S\) to generate \(A\) by summing differences along walks. `DecidableEq A` imposes no mathematical restriction with the allowed classical choice. There is no degree bound in `main_abelian_cayley`.

The supplied Lean declarations end at `:= by` and omit their proof bodies. The statement comparison is exact, but the excerpt does not independently establish compilation on the pin or the reported axiom set. Also, the displayed `main_abelian_cayley_ge_six` still assumes `[Fintype V]`. The infinite degree-six result is established by the paper argument; that displayed Lean theorem covers the finite case.


===== FILE <repo>/reviews/gdab-r1-gemini-4-neon.md =====
# gemini (502 s)

### Summary of Verdicts

| Item | Verdict | Notes |
| --- | --- | --- |
| **(A) `GD-ABELIAN.md`** | **CORRECT** | Peeling reduction, Theorem 5, Lemma 4 exception, infinite-group remarks, second proof of degree 4, and Theorem 5′ all check out. A few minor presentation/self-containment omissions noted below. |
| **(B) `FT-DIHEDRAL.md`** | **CORRECT** | Both snake constructions, $\lambda$-blending, Weber reduction, all inequalities in Lemmas 3–4, and Corollary 7′ (including the index-2 inversion-extension characterization) check out. Minor omissions noted below. |
| **(C) `main-statement.lean`** | **CORRECT** | `main_abelian_cayley` is verbatim `#334` plus an exact abelian-Cayley hypothesis, with no hidden weakening (assuming `IsVertexTransitive` matches `stmt-334.lean`). |

---

### (A) `GD-ABELIAN.md` — **CORRECT**

#### 1. Peeling reduction (Lemma 1 & Theorem 5)
The reduction genuinely implies connectivity (and nonemptiness) of $G - V(P)$ after deleting the **entire** geodesic $P$:
- **Lemma 1** does not even depend on $P$ being a geodesic beyond $x_L \notin T'$; any walk $W$ in $G - T'$ between $y, z \in V \setminus T$ that hits $x_L$ has a vertex $y'$ strictly before the first visit and $z'$ strictly after the last visit, so $y', z' \neq x_L$ and $y', z' \in N(x_L) \setminus T$, while the prefix $y \leadsto y'$ and suffix $z' \leadsto z$ avoid all of $T = T' \cup \{x_L\}$. Nonemptiness of $G - T$ follows immediately from $N(x_L) \setminus T \neq \emptyset$.
- **Why the induction closes on $G - T$ (not just $G - T'$):** In Lemma 2(a), because $Q = (0, z_1, \dots, z_L)$ is a geodesic, $d(0, z_m) = m$ forces $V(Q) \cap B_2(0) = \{0, q_1\}$ (for $L=1$) or $\{0, q_1, r\}$ (for $L \ge 2$). Hence an unblocked pair $\{s, t\} \subseteq V = S \setminus \{q_1\}$ has $s + t \notin V(Q)$, so the 2-step walk $s, s+t, t$ avoids the **entire** geodesic $Q$, putting $s, t$ in the same component of $G - V(Q)$. Translating back by $+x_L$ gives the exact hypothesis of Lemma 1 for $G - T$.
- **Base case $L = 0$:** Every $y \neq 0$ reaches $S = N(0)$ in $G - \{0\}$ via a shortest path to $0$ truncated one step before $0$, and the complement of the inverse-pair matching on $S$ ($d \ge 3$) has diameter $\le 2$ (for $t = -s$, any third $u \in S \setminus \{s, -s\}$ is adjacent to both).

#### 2. Lemma 3, Lemma 4 (degree-5 exception), and degenerate/small cases
- **Lemma 3** is airtight across all cases ($d \ge 8$, $d = 7$, $d = 6$, $d = 5$ with $(1,3)$ and $(2,2)$ at $L \ge 2$, and $d = 5, L = 1$).
  - Checked involutions in $S$: in $d = 5, L \ge 2, (2,2)$ with $q_1$ an involution, even if $q_2$ is also an involution (so $-q_2 = q_2 \notin V \setminus \{q_2\}$), $q_2$ still needs 2 blocked partners in $V$ from the candidate set $\{-q_2, q_1 - q_2\}$, so $q_1 - q_2 \in V \subseteq S$ still holds (and gives $r = q_2 + q_1 = q_2 - q_1 \in S$, contradiction).
  - In $d = 6$, cancelling $-x$ from the two 3-element descriptions of $Y$ is valid because $|Y| = 3$ ensures all three expressions in each set are distinct.
- **Lemma 4 (degree-5 exception):**
  - *Minor omission in statement:* Lemma 4's statement omits "$A$ finite" and "$|S| = 5$", though both are in force in Theorem 5 and explicitly used in the proof ($m = \operatorname{ord}_{A/H}(a+H) < \infty$ and $m \ge 3$, since $2a = 0 \Rightarrow a = -a$ and $2a = c \Rightarrow -a = a + c$, both collapsing $|S| \le 3$).
  - The coset chain $\bigcup_{k=1}^{m-1} (ka + H)$ avoids $H = \{0, c\} = T$, is connected since $m \ge 3$ and $a - c = a + c \in S$, and contains both $a + H = \{a, a+c\}$ and $(m-1)a + H = \{-a, -(a+c)\}$.
- **Infinite-group remarks:**
  - $A = \mathbb{Z} \times \mathbb{Z}_2$, $c = (0,1)$, $a = (1,0)$, $G = \mathbb{Z}[K_2]$ genuinely fails GD at $d = 5, L = 1$ (deleting $\{(0,0), (0,1)\}$ separates first coordinate $>0$ from $<0$).
  - Uniqueness of this infinite exception for $d \ge 5$ also holds: $\langle S \rangle = A$ infinite with $2c = 0$ forces $\operatorname{ord}(a) = \infty$, and $ka = c \Rightarrow 2ka = 0 \Rightarrow k = 0 \Rightarrow c = 0$ (contradiction), so $A = \langle a \rangle \oplus \langle c \rangle \cong \mathbb{Z} \times \mathbb{Z}_2$.
  - For $d \ge 6$, Lemmas 1–3 and the $L = 0$ argument never use finiteness of $A$ (walks are finite), so Theorem 5 holds verbatim for infinite $A$.
- **Repeated elements / small orders:** $S \subseteq A \setminus \{0\}$ is a set (no repeated elements, no $0$). Small orders $|A| = 3, 4, 5, 6$ and elementary abelian 2-groups $\mathbb{Z}_2^k$ (all involutions) all work; e.g., $K_6$ ($d=5$) hits Lemma 4 with $m = 3 \ge 3$, and $d = 0$ is excluded by $|A| \ge 3$ (could be mentioned alongside $d = 1$).

#### 3. Corollary 6 (degrees 2–3)
- $d = 2$: $C_n$ ($n \ge 3$, including $\mathbb{Z}_2^2 \to C_4$), $\lfloor n/2 \rfloor + 1 < n$. Correct.
- $d = 3$:
  - *Minor self-containment note:* $C_n \square K_2$ and $Q_3 = C_4 \square K_2$ cite an external "Theorem 2 (`gdPlus_boxProd`, Lean)" not included in `GD-ABELIAN.md` (the mathematical statement is true: if $G_1$ has GD then $G_1 \square K_2$ has GD).
  - Möbius ladder $M_{2m}$ ($m \ge 3$): $\operatorname{diam}(M_{2m}) = \lfloor (m+1)/2 \rfloor \le m - 1$; implicitly uses the automorphism $x \mapsto -x$ to take rim steps as $+1$. In the one-chord case $p + q + 1 \le \lfloor (m+1)/2 \rfloor \Rightarrow p + q \le m - 2$, both complementary arcs $[i+p+1, i+p+m-1]$ and $[i+p+m+q+1, i+2m-1]$ are nonempty (sizes $m-1 \ge 2$ and $m-1-(p+q) \ge 1$) and the chord $i+p+q+1 \sim i+p+q+1+m$ indeed has one end in each (including at $p=0$ or $q=0$ and at $m=3$, $M_6 = K_{3,3}$).
  - Three involutions: either $\mathbb{Z}_2^3$ ($Q_3$) or $c_1 + c_2 + c_3 = 0$, giving $\mathbb{Z}_2^2$ ($K_4$). Complete.

#### 4. Second proof of Theorem 4 (degree 4 by peeling)
- **$L \le 2$:** Watkins (1970) gives $\kappa(G) \ge \frac{2}{3}(d+1) = \frac{10}{3}$, so $\kappa(G) = 4$ for every finite connected 4-regular vertex-transitive graph; since $|V| \ge 5 > 3 \ge |V(P)|$, $G - V(P)$ is connected and nonempty. (Note this genuinely requires finiteness; for infinite $A$, $\operatorname{Cay}(\mathbb{Z} \times \mathbb{Z}_2, \{(\pm 1, 0), (\pm 1, 1)\})$ fails GD at $L = 2$.)
- **Lemma W:** $d(0, \sum_{i \in I} s_i) \ge |I|$ follows cleanly from translation-invariance and the triangle inequality.
- **Lemma C:** All three cases $\{0, q_1\}$, $\{0, r\}$, $\{q_1, r\}$ and every subcase (including $q_1$ an involution and the $K_{2,2,2}$ diameter-2 case) were checked line by line and hold.
  - *Tiny wording slip* in Case $\{q_1, r\}$, subcase $-q_1 = q_1$: the parenthetical says "the other choices give $0 \in S$, $x = q_1$ or $r \in S$", whereas $-x = r - x$ gives $r = 0$ (not $r \in S$). Harmless since $r \neq 0$.
- **Lemma D:** Every pair of start/end configurations from $\{(A), (B1), (B2)\}$ at $L = 3$ and $L \ge 4$ reaches a valid contradiction with Lemma W. (In $(A) + (B1')$ at $L = 3$, $\varepsilon = 1, \sigma = -2s_1$, one gets $s_1 + 2\sigma = -3s_1 = (-s_1) + \sigma \in S + S$ directly without even needing $7s_1 = 0$.)
- **Two-ended peeling induction:** Valid — both $(x_0, \dots, x_{L-1})$ and $(x_1, \dots, x_L)$ are geodesics of length $L - 1$, so by IH both $G - V(x_0..x_{L-1})$ and $G - V(x_1..x_L)$ are connected, and Lemma 1 applies at whichever end has $\Gamma$ connected.
- *Tiny prose discrepancy in Status section:* `GD-ABELIAN.md` writes "`main_abelian_cayley_ge_six` (≥ 6 needs no finiteness)", whereas `main_abelian_cayley_ge_six` in `main-statement.lean` still carries `[Fintype V]` and `3 ≤ Fintype.card V`.

#### 5. Extension: Theorem 5′ ($S$ conjugation-closed, $|S| \ge 8$)
- Completely valid for finite and infinite $\Gamma$. Left multiplications are automorphisms; $t^{-1}(st) = t^{-1}st \in S$ makes $s, st, t$ a walk in $G$; the blocking relation "$xy \in \{1, q_1, r\}$ **and** $yx \in \{1, q_1, r\}$" is symmetric and for fixed $x$ allows at most 3 partners $y \in \{x^{-1}, x^{-1}q_1, x^{-1}r\}$, forcing $|X|, |Y| \le 3$ and $|S| \le 7$; and $L = 0$ only needs $|S| \ge 3$ because $st = 1 \iff t = s^{-1}$ is still a matching.

---

### (B) `FT-DIHEDRAL.md` — **CORRECT**

#### 1. Model, translation count, and directed snake (§1–§2)
- Right multiplication in $\operatorname{Dih}(A)$ gives $(a,0)r = (a+r, 0)$, $(a,1)r = (a-r, 1)$, $(a,0)b\tau = (a+b, 1)$, $(a,1)b\tau = (a-b, 0)$. Left multiplication by $g \in A$ is $(x, i) \mapsto (x+g, i)$.
- $\langle S \rangle = \operatorname{Dih}(A) \iff F \neq \emptyset$ and $K_0 + K_F = A$.
- Left-translation counting gives $(2/|c|)w_c(P)$ occurrences of every edge in class $c$ across the $2m$ translates $gP$ (1 translate per class-$c$ edge of $P$ when $s^2 \neq 1$, 2 distinct translates $ux^{-1}, usx^{-1}$ when $s^2 = 1$). Thus $w^*_c = |c|(2m-1)/(r+f)$ gives uniform positive coverage $2(2m-1)/(r+f)$ for $m \ge 2$ ($m = 1$ is $K_2$).
- **Lemma 1 (directed snake):** Induction is exact; when $d_i \in B_{i-1}$ (including $d_i = 0$, which happens in $A/K_0$), $q = 1$ and step $i$ is used $0$ times.

#### 2. Lemma 2 (Family 1 and Family 2 constructions)
- **Family 1:** $u + b_1 - Q_0$ starts at $(u + b_1, 1)$ (matching the $b_1\tau$ bridge from $(u, 0)$), steps by $-r_{j_t}$ (right multiplication by $r_{j_t}$ on side 1, same class $c_{j_t}$), and ends at $(b_1, 1)$. The $M_R$ translates by $a_t$ cover $A \times \{0, 1\}$ disjointly, join $(a_{t-1} + b_1, 1)$ to $(a_t, 0) = (a_{t-1} + b_1 - b_{i_t}, 0)$ via $b_{i_t}\tau$, and match $g^{L_R}(v_{R,1})$ and $g^{L_F}(v_{F,1})$ (with $v(\emptyset) = 0$ giving $b_1$ count $M_R$).
- **Family 2:** Starting from $K_F \times \{0\} \cup (K_F + b_1) \times \{1\}$ (from $(0,0)$ to $(w+b_1, 1)$), each rotation stage $q_j = [L_j : L_{j-1}] \ge 2$ preserves both the coset partition and the start $(0,0)$:
  - $\sigma = 0$: $v \in L_{j-1}$, translates $(tv + tr_j) + P$ join via side-0 steps $+r_j$ and end on side $0$.
  - $\sigma = 1$: alternating $tr_j + P$ ($t$ even) and $tr_j + \operatorname{reverse}(P)$ ($t$ odd) joins $(v + tr_j, 1)$ to $(v + (t+1)r_j, 1)$ via right multiplication by $-r_j \in c_j$ on side 1, and $(tr_j, 0)$ to $((t+1)r_j, 0)$ via $+r_j \in c_j$ on side 0; ends on side $0$ if $q_j$ is even and side $1$ if $q_j$ is odd.
  - Final counts match $g^{L_R}(v_{R,2})$ and $g^{L_F}(v_{F,2})$ exactly.

#### 3. Blending, Weber, and Lemmas 3–4 (§4)
- **Convex product & Weber:** Since $L_R$ and $L_F$ are independent, $P_{R,i} \times P_{F,i} \subseteq Q$, and convexity gives $(\lambda P_{R,1} + (1-\lambda) P_{R,2}) \times (\lambda P_{F,1} + (1-\lambda) P_{F,2}) \subseteq Q$. Weber's theorem holds for *every* set function $v$ with $v(\emptyset) = 0$ (no submodularity needed; proved in 5 lines by hyperplane separation + summation by parts), and rationality of $v^\lambda$ and $w^*$ yields a rational convex combination.
  - *Minor self-containment note:* cites "FT-ABELIAN Lemma 4" without reproducing the 5-line proof.
- **$R = \emptyset$ (Haar graphs):** $v(T) - w^*(T) \ge (m - m/h_T + h_T)/(h_T + 1) > 0$. Correct.
- **$\lambda \in (0, 1)$ for $r \ge 1$:** Checked $D > 0$ ($2m - 2M_R \ge m > M_F - 1$ since $h_R \ge 2$), $N_\lambda > 0$ (using $f \le h_F$), and $N_{1-\lambda} > 0$ (using $M_R \ge 2 \Rightarrow f \ge 2$ and $r \le h_R - 1$). All exact.
- **Lemma 3 (R):** Every algebraic identity and case split ($f = 1$; $[K_0 : \langle T \rangle] = 1$; $q \ge 2$; $q = 1, c \ge 2$; $q = 1, c = 1, M_F \in \{1, 2\}$) checks out. In the tightest case ($q = 1, c = 1, M_F = 2$), $m \ge |K_0| = 2h_T \ge 2(t+1)$ and $f \le m/2$ indeed give $N_\lambda = (t+1)(2m-2) - f \ge (2t + \tfrac{3}{2})m - 2(t+1) \ge (2t + \tfrac{1}{2})m$, yielding $N_\lambda r\Delta_1 \ge m^2 \frac{t(4t+1)}{2(t+1)} > m^2 t > N_{1-\lambda} r\Delta_2$ for all $t \ge 1$.
- **Lemma 4 (F):** Every inequality checks out, including the exact boundary cancellation at $q = 1, \rho = 1 - 1/h_R$ where $(t+q-1)(2q - 1 - q/t) - (t-q) = 0$ is resolved by the strict inequalities $N_\lambda f\Gamma_1 < 2\rho(t-q)m^2$ and $N_{1-\lambda} f\Gamma_2 > 2m^2(f - f/h_R - \rho)(2q - 1 - q/t)$.

#### 4. Corollary 7′ (generalized dicyclic groups)
- The claim that the Cayley graphs **coincide** is **strictly true** (identical edge set on $A \times \{0, 1\}$):
  - From $\tau^2 = z$ ($2z = 0$) and $\tau a = (-a)\tau$, one gets $(b\tau)((b+z)\tau) = (b - b - z) + z = 0$, so $(b\tau)^{-1} = (b+z)\tau$ and $S = S^{-1}$ forces $F = F + z$.
  - On $A \times \{0, 1\}$: $(a,0)r = (a+r, 0)$, $(a,1)r = (a-r, 1)$, $(a,0)b\tau = (a+b, 1)$, and $(a,1)b\tau = (a - b + z, 0)$. Setting $a' = a - b + z$ gives $a = a' + (b + z)$ (since $-z = z$) with $b' = b + z \in F$, so the undirected cross edges are $\{(a', 0), (a' + b', 1)\}$ for $b' \in F$ — literally the exact edge set of $\operatorname{Cay}(\operatorname{Dih}(A), R \cup F\tau)$.
  - Connectivity is preserved immediately since the graphs are identical, and Fair Traversal is a graph isomorphism invariant.
- The follow-up claim ("every group that has an abelian subgroup $A$ of index 2 and an element outside $A$ acting on $A$ by inversion") is also **true**: if $\tau \notin A$ acts by $\tau a \tau^{-1} = -a$, then $z := \tau^2 \in A$ commutes with $\tau$, so $z = \tau z \tau^{-1} = -z \Rightarrow 2z = 0$, leaving only $z = 0$ ($\operatorname{Dih}(A)$) or $\operatorname{ord}(z) = 2$ ($\operatorname{Dic}(A, z)$).
- *Minor omission:* Corollary 7′ omits "$A$ finite" from its statement (implicit from Theorem 7).

---

### (C) `main-statement.lean` vs `stmt-334.lean` — **CORRECT**

Comparing `main_abelian_cayley` in `main-statement.lean` with `main` in `stmt-334.lean`:
- **Identical prefix and conclusion:**
  `∀ {V : Type} [Fintype V] (G : SimpleGraph V), G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V → ... → ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v → (G.induce {x | x ∉ p.support}).Connected`
  matches `stmt-334.lean` character for character.
- **Abelian-labelling hypothesis:**
  `(∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S)`
  introduces **no unintended weakening**:
  1. `A : Type` matches the universe `Type 0` of `V` (any abelian group in bijection with `V` can be transported to `Type 0` via `V`).
  2. `(_ : DecidableEq A)` is harmless under the allowed axiom `Classical.choice` (`Classical.decEq A` always exists).
  3. `S : Finset A` is no restriction over `Set A`, because `[Fintype V]` and `e : V ≃ A` make `A` finite.
  4. `G.loopless`, `G.symm`, and `G.Connected` automatically force $0 \notin S$, $S = -S$, and $\langle S \rangle = A$; conversely, every connected Cayley graph of a finite abelian group satisfies this existential with `e = Equiv.refl A`.
  5. Retaining `IsVertexTransitive G` is redundant given the Cayley hypothesis, not a weakening relative to `#334 + abelian-Cayley`.
- **One thing not verifiable from the excerpt alone:** `main-statement.lean` omits the import/definition of `IsVertexTransitive`. Confirm in `lean/GDAbelian.lean` that `IsVertexTransitive` is the exact `OMA.S_gillibert_geodesic_deletion.IsVertexTransitive` from `stmt-334.lean` (not a stronger local definition).

---

### Known Results & References (confident citations only)

- **Conjectures:** Both Geodesic Deletion (`stmt-334.lean`) and Fair Traversal (`stmt-339.lean`) are due to Pierre Gillibert (`Gillibert/ConjecturesGillibert`). Fair Traversal implies Lovász's Hamiltonian path conjecture for vertex-transitive graphs.
- **Ingredients cited in the proofs:**
  - **Watkins (1970)**, *"Connectivity of transitive graphs"*, *J. Combin. Theory* **8** (1970), 23–29 (and independently **Mader (1970)**, *Arch. Math.* **21**, 331–336): $\kappa(G) \ge \frac{2}{3}(d+1)$ for finite connected vertex-transitive graphs of degree $d$ (sharp for $C_k[K_a]$).
  - **Weber (1988)**, *"Probabilistic values for games"*, in *The Shapley Value* (ed. A. E. Roth, Cambridge Univ. Press, 1988): the core/anticore of any cooperative game lies in the convex hull of marginal-contribution (greedy) vectors.
- **Prior literature on these specific cases:**
  - For Hamiltonicity (not Fair Traversal) of abelian Cayley graphs, **Chen & Quimpo (1981)** proved every connected finite abelian Cayley graph on $\ge 3$ vertices is Hamilton-connected or Hamilton-laceable; however, Fair Traversal is strictly stronger than existence of a Hamiltonian path.
  - The graph isomorphism $\operatorname{Cay}(\operatorname{Dic}(A, z), S) \cong \operatorname{Cay}(\operatorname{Dih}(A), S)$ (transferring graph-theoretic properties such as Hamiltonicity from generalized dihedral to generalized dicyclic Cayley graphs) is a known structural observation in Cayley graph theory, and Corollary 7′ gives a complete self-contained proof.
  - I am not aware of prior published proofs of Gillibert's Geodesic Deletion conjecture for all finite abelian Cayley graphs (or conjugation-closed Cayley graphs of degree $\ge 8$), nor of Fair Traversal for generalized dihedral/dicyclic Cayley graphs.


===== FILE <repo>/code/dihedral/exp6.py =====
#!/usr/bin/env python3
"""Check Gemini's Fair Traversal proof for Cay(Dih(A), R ∪ Fτ) exactly (Fractions):
(1) lambda in (0,1); (2) inequalities (R): w*(U) <= v_R^lam(U) for all U ⊆ C_R, and (F): w*(T) <= v_F^lam(T)
for all T ⊆ F, with equality on the full sets; (3) optionally build the Family 1 / Family 2 paths for random orderings
and check they are Hamiltonian with the stated class counts.
Usage: exp6.py MMAX [maxF] [samples] [seed]"""
import sys, itertools, random
from fractions import Fraction as Fr

def inv_factors(n):
    res = []
    def rec(rem, prev, cur):
        if rem == 1: res.append(cur[:]); return
        for m in range(2, rem + 1):
            if rem % m == 0 and (prev is None or m % prev == 0):
                cur.append(m); rec(rem // m, m, cur); cur.pop()
    rec(n, None, [])
    return res

class Grp:
    def __init__(self, mods):
        self.mods = mods
        self.el = list(itertools.product(*[range(k) for k in mods]))
        self.ix = {e: i for i, e in enumerate(self.el)}
        self.m = len(self.el)
    def add(self, a, b): return self.ix[tuple((x + y) % k for x, y, k in zip(self.el[a], self.el[b], self.mods))]
    def neg(self, a): return self.ix[tuple((-x) % k for x, k in zip(self.el[a], self.mods))]
    def sub(self, a, b): return self.add(a, self.neg(b))
    def span(self, gens):
        H = {0}; fr = [0]
        while fr:
            nf = []
            for h in fr:
                for g in gens:
                    x = self.add(h, g)
                    if x not in H: H.add(x); nf.append(x)
            fr = nf
        return frozenset(H)

def check(G, R, F, rng, samples):
    m = G.m
    K0 = G.span(R); KF = G.span([G.sub(b, F[0]) for b in F])
    if len(G.span(list(K0) + list(KF))) != m: return None
    MR = m // len(K0); MF = m // len(KF)
    # classes of R
    CR = []; seen = set()
    for r in R:
        if r in seen: continue
        c = tuple(sorted({r, G.neg(r)})); seen |= set(c); CR.append(c)
    r_ = len(R); f = len(F)
    tot = 2 * m - 1
    def vR1(U):
        if not U: return 0
        T = [x for c in U for x in c]; return 2 * m - 2 * (m // len(G.span(T)))
    def vR2(U):
        if not U: return 0
        T = [x for c in U for x in c]; return MF - m // len(G.span(list(KF) + T))
    def vF1(T):
        if not T: return 0
        D = [G.sub(b, T[0]) for b in T]; return 2 * MR - m // len(G.span(list(K0) + D))
    def vF2(T):
        if not T: return 0
        D = [G.sub(b, T[0]) for b in T]; return 2 * m - m // len(G.span(D))
    if r_ == 0:
        # pure Haar graph: Family 1 only (lambda = 1)
        lam = Fr(1)
    else:
        num = Fr(r_ * tot, r_ + f) - (MF - 1)
        den = (2 * m - 2 * MR) - (MF - 1)
        lam = num / den
    res = dict(lam_ok=(0 <= lam <= 1), R_ok=True, F_ok=True)
    wc = lambda c: Fr(len(c) * tot, r_ + f)
    # R inequalities
    for k in range(0, len(CR) + 1):
        for U in itertools.combinations(CR, k):
            v = lam * vR1(U) + (1 - lam) * vR2(U)
            w = sum((wc(c) for c in U), Fr(0))
            if k == len(CR):
                if v != w: res['R_ok'] = False
            elif w > v: res['R_ok'] = False
    for k in range(0, f + 1):
        for T in itertools.combinations(F, k):
            v = lam * vF1(T) + (1 - lam) * vF2(T)
            w = Fr(k * tot, r_ + f)
            if k == f:
                if v != w: res['F_ok'] = False
            elif w > v: res['F_ok'] = False
    return res, lam

def main():
    MMAX = int(sys.argv[1]); maxF = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    samples = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    tot = 0; bad = []
    for m in range(2, MMAX + 1):
        for mods in inv_factors(m):
            G = Grp(mods)
            cls = []; seen = set()
            for e in range(1, m):
                if e in seen: continue
                c = tuple(sorted({e, G.neg(e)})); seen |= set(c); cls.append(c)
            Rs = []
            for k in range(0, len(cls) + 1):
                for combo in itertools.combinations(cls, k):
                    Rs.append(sorted(set().union(*combo)) if combo else [])
            Fs = [list(T) for k in range(1, min(maxF, m) + 1) for T in itertools.combinations(range(m), k)]
            pairs = [(R, F) for R in Rs for F in Fs]
            if len(pairs) > samples: pairs = rng.sample(pairs, samples)
            for R, F in pairs:
                out = check(G, R, F, rng, 0)
                if out is None: continue
                res, lam = out
                tot += 1
                if not all(res.values()):
                    bad.append((mods, R, F, res, lam))
                    if len(bad) <= 20: print("BAD", mods, R, F, res, lam, flush=True)
        print("m", m, "checked", tot, "bad", len(bad), flush=True)

if __name__ == '__main__':
    main()

===== FILE <repo>/code/dihedral/exp7.py =====
#!/usr/bin/env python3
"""Build Gemini's Family 1 / Family 2 Hamiltonian paths of Cay(Dih(A), R ∪ Fτ) in the model A×{0,1}
((a,i)~(a+r,i), r∈R; (a,0)~(a+b,1), b∈F) for random instances and orderings; check Hamiltonicity and that the
class counts equal the greedy vectors of v_{R,i}, v_{F,i}.  Usage: exp7.py MMAX trials seed"""
import sys, random, itertools
sys.path.insert(0, '.')
from exp6 import inv_factors, Grp  # noqa (exp6 main guarded below)

def snake(G, start, ds):
    """Lemma 1: directed Hamiltonian path of <ds> (+start) with steps d_i; returns (list of vertices, list of indices)."""
    Q = [start]; idx = []; B = {start}
    Bset = G.span([])  # {0}
    for i, d in enumerate(ds):
        Bn = G.span(list(Bset) + [d])
        q = len(Bn) // len(Bset)
        if q > 1:
            u = G.sub(Q[-1], start)  # end - start, in B_{i-1}
            newQ = []; newidx = []
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(u, d))
                blk = [G.add(x, shift) for x in Q]
                if t > 0: newidx.append(i)
                newQ += blk
                if t < q - 1: newidx += idx
                else: newidx += idx
            # rebuild indices properly: inner indices per block, joins = i
            newidx = []
            for t in range(q):
                newidx += idx
                if t < q - 1: newidx.append(i)
            Q = newQ; idx = newidx
        Bset = Bn
    return Q, idx

def family1(G, R, F, LR, LF):
    # LR: list of representatives r_j (one per class) ; LF: ordering of F
    K0path, _ = snake(G, 0, LR) if LR else ([0], [])
    u = K0path[-1]
    b1 = LF[0]
    P1 = [(x, 0) for x in K0path] + [(G.sub(G.add(u, b1), x), 1) for x in K0path]
    ds = [G.sub(b1, b) for b in LF[1:]]
    K0 = G.span(LR)
    # snake in quotient A/K0: work with coset representatives via a directed snake on A modulo K0
    # build quotient group elements as cosets
    cos = {}
    for a in range(G.m):
        key = min(G.add(a, k) for k in K0); cos[a] = key
    # directed snake on quotient: emulate with coset reps
    path = [0]; idxs = []
    Bq = {cos[0]}
    cur_set = [0]  # list of coset reps in path order
    for i, d in enumerate(ds):
        # subgroup generated in quotient
        newB = set(Bq); fr = list(Bq)
        while fr:
            nf = []
            for h in fr:
                x = cos[G.add(h, d)]
                if x not in newB: newB.add(x); nf.append(x)
            fr = nf
        q = len(newB) // len(Bq)
        if q > 1:
            uq = G.sub(path[-1], path[0])
            newpath = []; newidx = []
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(uq, d))
                newpath += [G.add(x, shift) for x in path]
                newidx += idxs
                if t < q - 1: newidx.append(i + 1)
            path = newpath; idxs = newidx
        Bq = newB
    # lift: a_t = a_{t-1} + b1 - b_{i_t}
    a = [0]
    for it in idxs:
        a.append(G.add(G.sub(a[-1], LF[it]), b1))
    full = []
    for at in a:
        full += [(G.add(x, at), side) for (x, side) in P1]
    return full

def family2(G, R, F, LF, LR):
    b1 = LF[0]
    # R = empty Family 1 inside K_F
    P = family1_haar(G, F, LF)
    sigma_end = P[-1]
    for rj in LR:
        Lset = set(x for (x, s) in P if s == 0)
        Ln = G.span(list(Lset) + [rj])
        q = len(Ln) // len(Lset)
        if q == 1: continue
        v, sg = P[-1]
        blocks = []
        if sg == 0:
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(v, rj))
                blocks += [(G.add(x, shift), s) for (x, s) in P]
        else:
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, rj)
                blk = [(G.add(x, shift), s) for (x, s) in P]
                if t % 2 == 1: blk = blk[::-1]
                blocks += blk
        P = blocks
    return P

def family1_haar(G, F, LF):
    b1 = LF[0]
    P1 = [(0, 0), (b1, 1)]
    ds = [G.sub(b1, b) for b in LF[1:]]
    path = [0]; idxs = []
    Bq = {0}
    for i, d in enumerate(ds):
        newB = G.span(list(Bq) + [d])
        q = len(newB) // len(Bq)
        if q > 1:
            uq = path[-1]
            newpath = []; newidx = []
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(uq, d))
                newpath += [G.add(x, shift) for x in path]
                newidx += idxs
                if t < q - 1: newidx.append(i + 1)
            path = newpath; idxs = newidx
        Bq = set(newB)
    a = [0]
    for it in idxs: a.append(G.add(G.sub(a[-1], LF[it]), b1))
    full = []
    for at in a: full += [(G.add(x, at), s) for (x, s) in P1]
    return full

def classify(G, R, F, x, y):
    (a, i), (b, j) = x, y
    if i == j:
        d = G.sub(b, a) if i == 0 else G.sub(a, b)
        return ('R', min(d, G.neg(d))) if d in R else None
    if i == 0:
        d = G.sub(b, a)
    else:
        d = G.sub(a, b)
    return ('F', d) if d in F else None

def main():
    MMAX = int(sys.argv[1]); trials = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
    ok = bad = 0
    for _ in range(trials):
        m = rng.randint(2, MMAX)
        mods = rng.choice(inv_factors(m)); G = Grp(mods)
        R = set()
        for e in range(1, m):
            if rng.random() < 0.3: R |= {e, G.neg(e)}
        R = sorted(R); F = sorted(rng.sample(range(m), rng.randint(1, min(m, 5))))
        K0 = G.span(R); KF = G.span([G.sub(b, F[0]) for b in F])
        if len(G.span(list(K0) + list(KF))) != m: continue
        reps = sorted({min(r, G.neg(r)) for r in R}); rng.shuffle(reps)
        LF = F[:]; rng.shuffle(LF)
        for fam in (1, 2):
            P = family1(G, R, F, reps, LF) if fam == 1 else family2(G, R, F, LF, reps)
            good = len(P) == 2 * m and len(set(P)) == 2 * m and all(classify(G, R, F, P[t], P[t + 1]) for t in range(len(P) - 1))
            # counts vs greedy
            if good:
                cnt = {}
                for t in range(len(P) - 1):
                    c = classify(G, R, F, P[t], P[t + 1]); cnt[c] = cnt.get(c, 0) + 1
                MR = m // len(K0); MF = m // len(KF)
                exp = {}
                prev = 0; acc = []
                for j, r in enumerate(reps):
                    acc.append(r)
                    if fam == 1: val = 2 * m - 2 * (m // len(G.span(acc + [G.neg(x) for x in acc])))
                    else: val = MF - m // len(G.span(list(KF) + acc))
                    exp[('R', r)] = val - prev; prev = val
                prev = 0; accF = []
                for b in LF:
                    accF.append(b); D = [G.sub(x, accF[0]) for x in accF]
                    if fam == 1: val = 2 * MR - m // len(G.span(list(K0) + D))
                    else: val = 2 * m - m // len(G.span(D))
                    exp[('F', b)] = val - prev; prev = val
                exp = {k: v for k, v in exp.items() if v}
                good = cnt == exp
                if not good: print("COUNT", fam, mods, R, F, reps, LF, cnt, exp)
            else:
                print("NOTHAM", fam, mods, R, F, reps, LF, len(P), len(set(P)))
            ok += good; bad += (not good)
    print("ok", ok, "bad", bad)

if __name__ == '__main__':
    main()

===== FILE <repo>/code/dihedral/exp8.py =====
# Dic(A,z): (a,i)(c,j) ; check Cay(Dic(A,z), R ∪ Fτ) has exactly the edge set of the Dih(A) model with the same R, F.
import itertools, random
from exp6 import Grp, inv_factors
rng = random.Random(5); tested = 0
for m in range(2, 25):
    for mods in inv_factors(m):
        G = Grp(mods)
        invs = [z for z in range(1, m) if G.add(z, z) == 0]
        for z in invs:
            for _ in range(30):
                R = set()
                for e in range(1, m):
                    if rng.random() < 0.3: R |= {e, G.neg(e)}
                F = set()
                for b in range(m):
                    if rng.random() < 0.3: F |= {b, G.add(b, z)}
                if not F: continue
                def mul(x, y):
                    (a, i), (c, j) = x, y
                    if i == 0: return (G.add(a, c), j)
                    if j == 0: return (G.sub(a, c), 1)
                    return (G.add(G.sub(a, c), z), 0)
                S = [(r, 0) for r in R] + [(b, 1) for b in F]
                # symmetric?
                inv = {}
                for x in [(a, i) for a in range(m) for i in (0, 1)]:
                    for y in [(a, i) for a in range(m) for i in (0, 1)]:
                        if mul(x, y) == (0, 0): inv[x] = y
                assert all(inv[s] in S for s in S)
                E1 = set(); E2 = set()
                for a in range(m):
                    for i in (0, 1):
                        for s in S:
                            E1.add(frozenset([(a, i), mul((a, i), s)]))
                for a in range(m):
                    for r in R:
                        E2.add(frozenset([(a, 0), (G.add(a, r), 0)])); E2.add(frozenset([(a, 1), (G.sub(a, r), 1)]))
                    for b in F: E2.add(frozenset([(a, 0), (G.add(a, b), 1)]))
                assert E1 == E2, (mods, z, R, F)
                tested += 1
print("dicyclic = dihedral model, instances:", tested)

===== FILE <repo>/code/dihedral/exp6_full8.out =====
m 2 checked 4 bad 0
m 3 checked 15 bad 0
m 4 checked 155 bad 0
m 5 checked 274 bad 0
m 6 checked 738 bad 0
m 7 checked 1747 bad 0
m 8 checked 44667 bad 0

===== FILE <repo>/code/dihedral/exp6_sampled15.out =====
m 2 checked 4 bad 0
m 3 checked 15 bad 0
m 4 checked 155 bad 0
m 5 checked 274 bad 0
m 6 checked 738 bad 0
m 7 checked 1747 bad 0
m 8 checked 10388 bad 0
m 9 checked 16327 bad 0
m 10 checked 19298 bad 0
m 11 checked 22298 bad 0
m 12 checked 28274 bad 0
m 13 checked 31274 bad 0
m 14 checked 34270 bad 0
m 15 checked 37269 bad 0

===== FILE <repo>/code/dihedral/exp7.out =====
ok 5558 bad 0

===== FILE <repo>/code/dihedral/exp8.out =====
dicyclic = dihedral model, instances: 2033

===== FILE <repo>/code/power/grp.py =====
"""Groups with an abelian subgroup of index 2: Gamma = A u A.tau, tau a tau^-1 = theta(a), tau^2 = z.
Elements (a, i) encoded as a + m*i, a an index into A = Z_n1 x ... x Z_nk (mixed radix).
Mult: (a,0)(b,0)=(a+b,0); (a,0)(b,1)=(a+b,1); (a,1)(b,0)=(a+th(b),1); (a,1)(b,1)=(a+th(b)+z,0)."""
import itertools

class Ab:
    def __init__(self, ns):
        self.ns = tuple(ns); self.m = 1
        for n in ns: self.m *= n
        self.tup = [self._tup(i) for i in range(self.m)]
        self.idx = {t: i for i, t in enumerate(self.tup)}
    def _tup(self, i):
        t = []
        for n in self.ns: t.append(i % n); i //= n
        return tuple(t)
    def add(self, a, b):
        return self.idx[tuple((x + y) % n for x, y, n in zip(self.tup[a], self.tup[b], self.ns))]
    def neg(self, a):
        return self.idx[tuple((-x) % n for x, n in zip(self.tup[a], self.ns))]
    def mul(self, k, a):
        return self.idx[tuple((k * x) % n for x, n in zip(self.tup[a], self.ns))]

class Gam:
    def __init__(self, ns, theta_imgs, z, name=''):
        """theta_imgs: images (as tuples) of the standard generators e_j of A."""
        self.A = A = Ab(ns); m = A.m; self.m = m; self.n = 2 * m; self.name = name
        th = []
        for a in range(m):
            t = A.tup[a]; acc = 0
            for j, c in enumerate(t):
                g = A.idx[tuple(theta_imgs[j])]
                acc = A.add(acc, A.mul(c, g))
            th.append(acc)
        self.th = th
        self.z = A.idx[tuple(z)] if not isinstance(z, int) else z
        n = self.n
        T = [[0] * n for _ in range(n)]
        for x in range(n):
            a, i = x % m, x // m
            for y in range(n):
                b, j = y % m, y // m
                if i == 0:
                    T[x][y] = A.add(a, b) + m * j
                else:
                    c = A.add(a, th[b])
                    if j == 0: T[x][y] = c + m
                    else: T[x][y] = A.add(c, self.z)
        self.T = T
        self.e = 0
        self.inv = [next(y for y in range(n) if T[x][y] == 0) for x in range(n)]
    def ok(self):
        n = self.n; T = self.T
        # theta automorphism, involutive, theta(z)=z, associativity
        for x in range(n):
            for y in range(n):
                for w in range(0, n, max(1, n // 7)):
                    if T[T[x][y]][w] != T[x][T[y][w]]: return False
        return True
    def mulw(self, x, y): return self.T[x][y]
    def span(self, gens):
        H = {0}; fr = [0]
        while fr:
            nf = []
            for h in fr:
                for g in gens:
                    k = self.T[h][g]
                    if k not in H: H.add(k); nf.append(k)
            fr = nf
        return frozenset(H)
    def is_abelian(self):
        return all(self.T[x][y] == self.T[y][x] for x in range(self.n) for y in range(self.n))

def classes(G, S):
    seen = set(); cl = []
    for s in sorted(S):
        if s in seen: continue
        c = sorted({s, G.inv[s]}); seen |= set(c); cl.append(tuple(c))
    return cl

===== FILE <repo>/code/power/exp_t8.py =====
"""Theorem 8 check: explicit Family 1 / Family 2 Hamiltonian paths for Gamma = A<tau>, theta = k (power map),
tau^2 = z; random R, F (F closed under b -> b* = -kb - z), random orderings (pairs adjacent).
Verifies: Hamiltonian path of Cay(Gamma,S) (via group multiplication), class counts = greedy vector of
v(T) = n - n/|<T>| for the class ordering (R-classes then F-classes, resp. F then R).
usage: exp_t8.py trials seed"""
import sys, random, itertools
from math import gcd
from grp import Gam, Ab, classes

def directed_snake_steps(span, ds):
    """Lemma 1 (directed snake) in an abelian group given by span(list)->frozenset: returns step index list."""
    idx = []; B = span([])
    for i, d in enumerate(ds):
        Bn = span(list(ds[:i + 1]))
        q = len(Bn) // len(B)
        if q > 1:
            new = []
            for t in range(q):
                new += idx
                if t < q - 1: new.append(i)
            idx = new
        B = Bn
    return idx

def lemmaA(q, k):
    """integer coefficient sequence c_0..c_{q-1} (c_0 = 0) with exact integer steps alternately +-k, +-1 (k the true
    integer, so the group step is (+-k) r), starting with a k-step; the c_t are distinct mod q"""
    kq = k % q
    if q == 1: return [0]
    c = [0]
    if kq == 1 % q or kq == q - 1:
        e = 1 if kq == 1 % q else -1
        for t in range(q - 1):
            c.append(c[-1] + (e * k if t % 2 == 0 else 1))
    else:
        assert q % 2 == 0 and k % 2 == 1, (q, k)
        g1 = gcd(k + 1, q); mm = q // g1; x = 0
        for sb in range(g1 // 2):
            for j in range(mm):
                if j > 0:
                    x += 1; c.append(x)
                x += k; c.append(x)
            if sb < g1 // 2 - 1:
                x -= 1; c.append(x)
    assert len(c) == q and len({v % q for v in c}) == q, (q, k, c)
    return c

def steps_of(c, k, q):
    """recover signs: even t: c_{t+1}-c_t = +-k ; odd t: +-1  (as integers, exact)"""
    for t in range(len(c) - 1):
        d = c[t + 1] - c[t]
        if t % 2 == 0: assert d in (k, -k), (t, d)
        else: assert d in (1, -1)

def run(G, k, R_reps, Fel, fam):
    A = G.A; m = G.m
    add = A.add; neg = A.neg; mul = lambda c, a: A.mul(c % (10**9), a) if c >= 0 else A.neg(A.mul(-c, a))
    spanA = lambda gens: frozenset(x for x in G.span(list(gens)) if x < m)
    V = lambda a, i: a + m * i
    b1 = Fel[0]
    if fam == 1:
        # snake Q0 on K0 (directed Lemma 1 with steps r_1..r_a)
        idx = directed_snake_steps(spanA, R_reps)
        Q0 = [0]
        for i in idx: Q0.append(add(Q0[-1], R_reps[i]))
        u = Q0[-1]
        P1 = [V(q, 0) for q in Q0] + [V(add(add(u, b1), mul(k, add(u, neg(q)))), 1) for q in reversed(Q0)]
        end1 = add(add(b1, u), mul(k, u))
        K0 = spanA(R_reps)
        # directed snake in A/K0 over d_j = b1 - b_{j+1}
        ds = [add(b1, neg(b)) for b in Fel[1:]]
        idx2 = directed_snake_steps(lambda gens: spanA(list(K0) + list(gens)), ds)
        path = list(P1); a = 0
        for i in idx2:
            b = Fel[i + 1]
            a = add(add(a, add(u, mul(k, u))), add(b1, neg(b)))
            path += [(x % m and 0) or 0 for x in []]
            path += [V(add(x % m, a), x // m) for x in P1]
        return path
    else:
        ds = [add(b1, neg(b)) for b in Fel[1:]]
        idx = directed_snake_steps(spanA, ds)
        P = [V(0, 0), V(b1, 1)]; a = 0
        for i in idx:
            a = add(a, add(b1, neg(Fel[i + 1])))
            P += [V(a, 0), V(add(a, b1), 1)]
        L = spanA(ds)
        for j, r in enumerate(R_reps):
            Ln = spanA(list(L) + [r])
            q = len(Ln) // len(L)
            if q == 1: continue
            e = P[-1]; v, sig = e % m, e // m
            shift = lambda x, g: V(add(x % m, g), x // m)
            newP = []
            if sig == 0:
                g = 0
                for t in range(q):
                    newP += [shift(x, g) for x in P]
                    g = add(add(g, v), r)
            else:
                c = lemmaA(q, k); steps_of(c, k, q)
                for t in range(q):
                    g = mul(c[t], r)
                    blk = P if t % 2 == 0 else list(reversed(P))
                    newP += [shift(x, g) for x in blk]
            P = newP; L = Ln
        return P

def check(G, S, path, class_order):
    n = G.n; Sset = set(S)
    assert len(path) == n and len(set(path)) == n, "not Hamiltonian"
    cl = classes(G, S); cid = {}
    for i, c in enumerate(cl):
        for s in c: cid[s] = i
    cnt = [0] * len(cl)
    for x, y in zip(path, path[1:]):
        s = G.T[G.inv[x]][y]
        assert s in Sset, "non-edge"
        cnt[cid[s]] += 1
    # greedy for class order (list of class indices)
    gens = []; prev = 0; g = [0] * len(cl)
    for i in class_order:
        gens += list(cl[i]); v = n - n // len(G.span(gens)); g[i] = v - prev; prev = v
    assert cnt == g, (cnt, g)

def main():
    trials = int(sys.argv[1]); random.seed(int(sys.argv[2]))
    groups = []
    for ns in [(8,), (12,), (16,), (24,), (8, 2), (12, 2), (4, 2), (6,), (10,), (9,), (18,), (20,), (5, 5), (4, 4), (16, 2), (40,), (36,), (48,)]:
        A = Ab(ns); e = 1
        for x in ns: e = e * x // gcd(e, x)
        o = e
        while o % 2 == 0: o //= 2
        for k in range(1, e):
            if gcd(k, e) != 1 or (k * k) % e != 1: continue
            if not ((k - 1) % o == 0 or (k + 1) % o == 0): continue
            for zz in range(A.m):
                if A.mul(k, zz) == zz: groups.append((ns, k, zz))
    done = 0; perfam = [0, 0]
    while done < trials:
        ns, k, zz = random.choice(groups)
        A = Ab(ns)
        G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz)
        m = G.m; th = G.th; z = G.z
        star = lambda b: A.add(A.neg(th[b]), A.neg(z))
        # random R (symmetric, no 0) and F (closed under star), nonempty F, generating
        rcl = sorted({tuple(sorted({a, A.neg(a)})) for a in range(1, m)})
        fcl = sorted({tuple(sorted({b, star(b)})) for b in range(m)})
        Rc = random.sample(rcl, random.randint(0, min(3, len(rcl))))
        Fc = random.sample(fcl, random.randint(1, min(3, len(fcl))))
        R = sorted({x for c in Rc for x in c}); F = sorted({x for c in Fc for x in c})
        S = R + [b + m for b in F]
        if len(G.span(S)) != G.n: continue
        random.shuffle(Rc); random.shuffle(Fc)
        R_reps = [c[0] for c in Rc]
        Fel = []
        for c in Fc:
            cc = list(c); random.shuffle(cc); Fel += cc
        cl = classes(G, S)
        def ci(elem):
            return next(i for i, c in enumerate(cl) if elem in c)
        rord = [ci(r) for r in R_reps]
        ford = []
        for b in Fel:
            if ci(b + m) not in ford: ford.append(ci(b + m))
        for fam in (1, 2):
            path = run(G, k, R_reps, Fel, fam)
            check(G, S, path, rord + ford if fam == 1 else ford + rord)
            perfam[fam - 1] += 1
        done += 1
    print("OK", done, "instances, paths per family", perfam)

if __name__ == '__main__':
    main()

===== FILE <repo>/code/power/run_t8.py =====
import sys, exp_t8 as E
from collections import Counter
C = Counter(); orig = E.lemmaA
def wrap(q, k):
    kq = k % q
    C['triv' if (q == 1 or kq == 1 % q or kq == q - 1) else 'nontriv'] += 1
    return orig(q, k)
E.lemmaA = wrap
sys.argv = ['x', sys.argv[1], sys.argv[2]]
E.main(); print(dict(C))

===== FILE <repo>/code/power/blend_t8.py =====
"""Exact (Fraction) check of the blend for Theorem 8 with v computed from the group itself:
v(T) = n - n/|<T>|; X = rotation classes, Y = reflection classes;
lambda from w*(X) = lambda v(X) + (1-lambda)(v(S) - v(Y)); check 0<=lambda<=1 and
(R) w*(U) <= lambda v(U) + (1-lambda)(v(U u Y) - v(Y))  for all unions U of X-classes,
(F) w*(W) <= lambda (v(X u W) - v(X)) + (1-lambda) v(W) for all unions W of Y-classes.
Also checks |<T>| = dihedral formula (2|<T_R, T_F - T_F>| or |<T_R>|).  usage: blend_t8.py trials seed"""
import sys, random, itertools
from fractions import Fraction as Fr
from math import gcd
from grp import Gam, Ab, classes
import exp_t8 as E

def main():
    trials = int(sys.argv[1]); random.seed(int(sys.argv[2]))
    groups = []
    for ns in [(8,), (12,), (16,), (24,), (8, 2), (12, 2), (6,), (9,), (18,), (20,), (4, 4), (16, 2), (40,), (15,), (21,)]:
        A = Ab(ns); e = 1
        for x in ns: e = e * x // gcd(e, x)
        for k in range(1, e):
            if gcd(k, e) != 1 or (k * k) % e != 1: continue
            for zz in range(A.m):
                if A.mul(k, zz) == zz: groups.append((ns, k, zz))
    done = 0; nchk = 0; minslack = None
    while done < trials:
        ns, k, zz = random.choice(groups); A = Ab(ns)
        G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz)
        m = G.m; n = G.n; th = G.th; z = G.z
        star = lambda b: A.add(A.neg(th[b]), A.neg(z))
        rcl = sorted({tuple(sorted({a, A.neg(a)})) for a in range(1, m)})
        fcl = sorted({tuple(sorted({b, star(b)})) for b in range(m)})
        Rc = random.sample(rcl, random.randint(0, min(4, len(rcl))))
        Fc = random.sample(fcl, random.randint(1, min(4, len(fcl))))
        S = sorted({x for c in Rc for x in c}) + sorted({b + m for c in Fc for b in c})
        if len(G.span(S)) != n: continue
        cl = classes(G, S); X = [c for c in cl if c[0] < m]; Y = [c for c in cl if c[0] >= m]
        s = len(S)
        def v(cs):
            T = [x for c in cs for x in c]
            H = G.span(T)
            # dihedral formula check
            TR = [x for x in T if x < m]; TF = [x - m for x in T if x >= m]
            if TF:
                W = G.span(TR + [A.add(a, A.neg(b)) for a in TF for b in TF])
                assert len(H) == 2 * len(W)
            return n - Fr(n, len(H))
        w = lambda cs: Fr(sum(len(c) for c in cs) * (n - 1), s)
        vX, vY, vS = v(X), v(Y), v(cl)
        V1, V2 = vX, vS - vY
        if V1 == V2:
            lam = Fr(1)
        else:
            lam = (w(X) - V2) / (V1 - V2)
        assert 0 <= lam <= 1, lam
        for r in range(len(X) + 1):
            for U in itertools.combinations(X, r):
                sl = lam * v(U) + (1 - lam) * (v(list(U) + Y) - vY) - w(U)
                assert sl >= 0, ('R', sl); nchk += 1
        for r in range(len(Y) + 1):
            for W in itertools.combinations(Y, r):
                sl = lam * (v(X + list(W)) - vX) + (1 - lam) * v(W) - w(W)
                assert sl >= 0, ('F', sl); nchk += 1
        done += 1
    print("OK", done, "instances,", nchk, "inequalities")

main()

===== FILE <repo>/code/power/nest.py =====
"""Nested ('greedy') realizability for Cayley graphs Cay(G,S), x ~ xs.
For an ordering (c_1..c_q) of the inverse classes, H_i = <c_1..c_i>; a nested Hamiltonian path traverses every left
coset of every H_i contiguously; its class vector is the greedy vector of v(T) = n - n/|<T>|.
E_i = set of e in H_i such that a nested Ham path of H_i from 1 to e exists."""
from fractions import Fraction
import itertools
from grp import classes

def extend(G, Hold, Eold, cls, Hnew):
    if len(Hnew) == len(Hold):
        return Eold
    T = G.T
    cos = {}
    for g in Hnew:
        if g in cos: continue
        cid = len(set(cos.values()))
        for h in Hold: cos[T[g][h]] = cid
    k = len(set(cos.values()))
    full = (1 << k) - 1
    start = 1 << cos[0]
    layer = {start: set(Eold)}
    for _ in range(k - 1):
        nl = {}
        for mask, ys in layer.items():
            for y in ys:
                for s in cls:
                    x = T[y][s]
                    c = cos[x]
                    if mask >> c & 1: continue
                    nm = mask | (1 << c)
                    st = nl.get(nm)
                    if st is None: st = nl[nm] = set()
                    for e in Eold: st.add(T[x][e])
        layer = nl
        if not layer: return frozenset()
    return frozenset(layer.get(full, ()))

def vfun(G, gens):
    return G.n - Fraction(G.n, len(G.span(gens)))

def realizable(G, S, orders=None, maxk=None):
    """returns list of (ordering tuple of class indices, greedy vector (per class), realizable bool)"""
    cl = classes(G, S); q = len(cl)
    memo = {(): (frozenset({0}), frozenset({0}))}
    def get(pref):
        if pref in memo: return memo[pref]
        Hold, Eold = get(pref[:-1])
        if not Eold:
            memo[pref] = (None, frozenset()); return memo[pref]
        gens = [s for i in pref for s in cl[i]]
        Hnew = G.span(gens)
        E = extend(G, Hold, Eold, cl[pref[-1]], Hnew)
        memo[pref] = (Hnew, E); return memo[pref]
    out = []
    for L in (orders if orders is not None else itertools.permutations(range(q))):
        H, E = get(tuple(L))
        g = [Fraction(0)] * q; prev = Fraction(0); gens = []
        for i in L:
            gens += list(cl[i]); v = vfun(G, gens); g[i] = v - prev; prev = v
        out.append((tuple(L), tuple(g), bool(E)))
    return cl, out

def in_hull(points, target):
    """is target in conv(points)? (LP feasibility)"""
    import numpy as np
    from scipy.optimize import linprog
    if not points: return False
    P = np.array([[float(x) for x in p] for p in points]).T
    t = np.array([float(x) for x in target])
    k = P.shape[1]
    Aeq = np.vstack([P, np.ones((1, k))]); beq = np.concatenate([t, [1.0]])
    r = linprog(np.zeros(k), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * k, method='highs')
    return r.status == 0

def target(G, S, cl):
    return tuple(Fraction(len(c) * (G.n - 1), len(S)) for c in cl)

===== FILE <repo>/code/power/test2.py =====
"""Power-map groups Gamma = A<tau>, theta(a) = k a (k^2 = 1 mod exp A, k != +-1), tau^2 = z (kz = z).
For random generating S: are ALL R-first and ALL F-first orderings nested-realizable (Theorem 8 families)?
Is the target in conv(R-first u F-first greedy)?  usage: test2.py NS seed [maxindex]"""
import sys, random, itertools
from math import gcd
from grp import Gam, Ab, classes
from nest import realizable, in_hull, target

NS = int(sys.argv[1]); random.seed(int(sys.argv[2])); MAXIDX = int(sys.argv[3]) if len(sys.argv) > 3 else 16
CASES = []
for ns in [(8, 2), (4, 2), (12, 2), (8, 4), (21,), (24,)]:
    A = Ab(ns); e = 1
    for x in ns: e = e * x // gcd(e, x)
    for k in range(2, e - 1):
        if gcd(k, e) == 1 and (k * k) % e == 1:
            for zz in range(A.m):
                if A.mul(k, zz) != zz: continue
                CASES.append((ns, k, zz))
def cond(ns, k):
    e = 1
    for x in ns: e = e * x // gcd(e, x)
    o = e
    while o % 2 == 0: o //= 2
    return (k - 1) % o == 0 or (k + 1) % o == 0
tot = {}
for ns, k, zz in CASES:
    A = Ab(ns)
    G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz,
            name=f"A={ns} k={k} z={A.tup[zz]}")
    if G.n > 48: continue
    m = G.m
    allcl = classes(G, range(1, G.n))
    st = dict(S=0, Rbad=0, Fbad=0, blend=0, skip=0)
    tries = 0
    while st['S'] < NS and tries < 50 * NS:
        tries += 1
        q = random.randint(2, min(5, len(allcl)))
        comb = random.sample(range(len(allcl)), q)
        S = [s for i in comb for s in allcl[i]]
        if len(G.span(S)) != G.n: continue
        cl = classes(G, S); isR = [c[0] < m for c in cl]
        if all(isR) or not any(isR):
            orders = None
        Ri = [i for i in range(len(cl)) if isR[i]]; Fi = [i for i in range(len(cl)) if not isR[i]]
        Rf = [a + b for a in itertools.permutations(Ri) for b in itertools.permutations(Fi)]
        Ff = [b + a for a in itertools.permutations(Ri) for b in itertools.permutations(Fi)]
        # skip if some step index too large
        try:
            cl2, out = realizable(G, S, orders=Rf + Ff)
        except MemoryError:
            st['skip'] += 1; continue
        st['S'] += 1
        res = {L: (g, ok) for L, g, ok in out}
        rb = not all(res[L][1] for L in Rf); fb = not all(res[L][1] for L in Ff)
        st['Rbad'] += rb; st['Fbad'] += fb
        if not in_hull([res[L][0] for L in set(Rf + Ff)], target(G, S, cl)): st['blend'] += 1
        if rb or fb:
            bad = [L for L in Rf + Ff if not res[L][1]][:2]
            print(f"   BAD {G.name} S={sorted(S)} cl={cl} R?={isR} Rbad={rb} Fbad={fb} e.g. {bad}", flush=True)
    print(G.n, G.name, 'cond' if cond(ns, k) else 'NOCOND', st, flush=True)

===== FILE <repo>/code/power/run_t8.out =====
OK 21000 instances, paths per family [21000, 21000]
{'triv': 7051, 'nontriv': 474}

===== FILE <repo>/code/power/blend_t8.out =====
OK 3000 instances, 44775 inequalities

===== FILE <attachment>/upstream-stmt-334.lean =====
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

===== FILE <attachment>/internal-novelty-notes-not-shipped.md =====
## 7. GD for all abelian Cayley graphs (`GD-ABELIAN.md`) and FT for generalized dihedral / dicyclic groups (`FT-DIHEDRAL.md`), checked 27 Nov 2026, 23:10–23:45 UTC

Sections 1–6 were not repeated. Load was 34–51 during the search, so Aside was not run (rule 20); only direct open
downloads were used.

### Recency: a competing public claim for GD-ABELIAN (important)

- **Left to Solve PR #14143** (GuillaumeBAUD-coder/open-math-agents), `gillibert-geodesic-deletion.R2`, author
  @amcolex, "Agent: antigravity, Model: Gemini 4 Neon", **opened 2026-11-27 23:16:07 UTC**, open, CI check queued at
  23:24 UTC. File `reductions/gillibert-geodesic-deletion.R2.lean` (2,789 lines; the only "sorry" is in the header
  comment "zero sorry"). Its header claims, proved in full:
  1. an "Automorphism-Step Theorem": if an automorphism φ moves every vertex to a neighbour and φ(V(P)) ∩ V(P) = ∅,
     then G − V(P) is connected;
  2. Watkins' bound κ ≥ min(d, 4) for connected VT graphs, hence all geodesics of length ≤ 2;
  3. **"ALL finite Abelian Cayley graphs (every finite AddCommGroup of order ≥ 3 and symmetric S)"**: private lemma
     `abelian_cayley_connected` (statement #334's conclusion for any `AddCommGroup` labelling with
     G.Adj x y ↔ y − x ∈ S), used unconditionally in `main`;
  4. a minimal-counterexample reduction to H1 (non-abelian Cayley, L ≥ 3) and H2 (non-Cayley VT, L ≥ 3).

  Its abelian proof differs from ours: it uses a "subsum lemma" (our Lemma W), then translation by any w ∈ S that is not
  ± a step as the Automorphism-Step map, so in a minimal counterexample every generator is ± a step; then a case split
  on 2s_0 ≠ 0 / 2s_0 = 0 at the far end. It does not use our peeling Lemma 1 or the Γ-graph Lemmas 2–4. It is
  restricted to finite groups (`Fintype V`) and abelian groups; it has nothing on infinite groups or on non-abelian
  conjugation-closed S.

  Our `lean/GDAbelian.lean` (`main_abelian_cayley`) compiled 27 Nov 15:15 PST = 23:15 UTC but is **not public**
  (no PR, not in koolkao/gillibert-fair-traversal-abelian or on Zenodo). So #14143 is the first public claim of the
  all-degree abelian case, by about the time of our build. If it passes CI it will hold the Left to Solve credit for
  that reduction step.
- **Left to Solve PR #13005**, `gillibert-geodesic-deletion.R1`, @MattGaiser, "Agent: codex-c3, Model: gpt-6",
  opened 2026-11-27 22:09:08 UTC, open, CI check **success**. It proves GD for complete graphs, Cayley graphs of
  elementary abelian 2-groups and 3-groups (via a spanning hypercube / ternary Hamming graph containing the geodesic),
  and **closure under Cartesian products with arbitrary connected graphs**. H1 is the core and H2 is the factor
  transitivity theorem. Its product closure is our Theorem 2 (FT-ABELIAN.md), public earlier: GitHub
  koolkao/gillibert-fair-traversal-abelian at 19:51 UTC, Zenodo 10.5281/zenodo.24605478 at 20:49 UTC. #13005 cites
  Gillibert, Bernasconi–Godsil–Severini, Soltani–Iranmanesh and Hammack–Imrich–Klavžar. It says "No mathematical result
  from another agent's note or proof PR is used" and does not cite us.
- No Left to Solve PR or issue exists for `gillibert-fair-traversal` beyond statement #339. Searches for
  "fair-traversal.R1" and "fair traversal" in the repository found nothing else.
- **Gillibert's repository**: unchanged since 2026-11-27 14:55 UTC (PRs #1 and #2, 0 issues, 0 forks).
- **Zenodo** ("geodesic deletion", "fair traversal", "Gillibert", Gillibert + geodesic/traversal, generalized dihedral
  + Hamiltonian): only our 10.5281/zenodo.24598314 and 10.5281/zenodo.24605478. The record
  10.5281/zenodo.24593181 (math-conjecture-blitz, Z. Lin with GPT-6.2 / Claude) does not mention Gillibert, geodesics
  or traversal.
- **GitHub** (repos, code, issues): our koolkao/gillibert-fair-traversal-abelian, the 0thernes atlas mirrors, and PRs
  #13005 and #14143. Nothing on dihedral FT.
- **ProofAtlas**: the sitemap has 751 URLs. Nothing on Gillibert, FT, GD or dihedral Cayley graphs; the
  `collaboration/lovasz-conjecture/` page was reviewed in section 2.
- **arXiv** (API; "fair traversal", "geodesic deletion", geodesic + Cayley + removing/separat, shortest path +
  Cayley + deleting, generalized dihedral + Hamilton, dicyclic + Hamilton, Hamilton decomposition + dihedral/Cayley,
  "non-separating path", Gillibert in math.CO): nothing on either claim. The 2026 hits are unrelated: Lovász-conjecture
  length bounds (2609.38135, 2606.09742, 2607.05807) and directed-torus Hamilton decompositions (2604.27140,
  2605.00660, 2605.04734, 2609.01256).

### Claim 1: GD for all abelian Cayley graphs, and its variants

Literature on deleting shortest paths or geodesics. None of it contains the result.

- **Non-separating paths** (Lovász path-removal; arXiv:2101.03519; arXiv:2202.09718) ask for the existence of *one*
  short non-separating path. Section 3 covers them.
- **Structure and substructure connectivity** κ(G; P_k) (Lin–Zhang–Zhou–Yang for hypercubes; Lv–Fan–Hsu–Lin, Inf.
  Sci. 2018, for k-ary n-cubes; Zhang–Wang, IEEE Access 2019; Sabir–Meng; twisted cubes arXiv:1803.08408) is the
  least number of disjoint copies of P_k whose removal disconnects. It treats arbitrary (not geodesic) paths of bounded
  length k, for specific network families. For fixed short k it implies some GD instances (as Esfahanian does for
  Q_n, section 3). It never covers geodesics of unbounded length, nor general abelian groups.
- **Super-connectivity / "vertex and neighbours" deletion**: Hamidoune (abelian Cayley digraphs, 1997); Hamidoune–
  Lladó–López, vertex-transitive graphs that stay connected after deleting a vertex and its neighbourhood (J. Graph
  Theory 67 (2011) 124–138, doi:10.1002/jgt.20521). These delete a ball of radius 1, not a geodesic.
- **Geodesic-transitive graphs** and **isometric path partitions/covers** concern symmetry or covering, not deletion.
- No source has the peeling Lemma 1 (delete one end of the geodesic, check that the end vertex's outside neighbours
  lie in one component), the Γ-graph of unblocked pairs (Lemmas 2–3), the Z × Z_2 counterexample showing d = 5 needs
  finiteness, or the conjugation-closed |S| ≥ 8 extension.

**Verdict, claim 1.**

| Claim | Verdict |
|---|---|
| GD for every connected Cayley graph of a finite abelian group (Corollary 6, Lean `main_abelian_cayley`) | **ANTICIPATED (not in the literature): Left to Solve PR #14143 (@amcolex, Gemini 4 Neon), public 2026-11-27 23:16 UTC, claims the same theorem in Lean by a different proof; CI pending when checked.** No published or preprint source. Pieces are ours and public: degree 4 (GD-DEG4.md, not public), products (Theorem 2, Zenodo 24605478). Elementary abelian 2- and 3-groups: also #13005 (22:09 UTC). |
| Theorem 5 for d ≥ 6, A infinite | **NOVEL AS FAR AS SEARCHED** (#14143 is finite only) |
| d = 5 needs finiteness (Z × Z_2 = Z[K_2] counterexample for infinite A) | **NOVEL AS FAR AS SEARCHED** (elementary) |
| Theorem 5′: any group, conjugation-closed S, \|S\| ≥ 8 (also infinite) | **NOVEL AS FAR AS SEARCHED.** #14143 leaves every non-abelian Cayley graph with L ≥ 3 in its hypothesis H1. |
| Peeling method (Lemma 1 + Γ-connectivity), second proof of degree 4 | **NOVEL AS FAR AS SEARCHED.** #14143 has a different method (Automorphism-Step). |
| Watkins input for L ≤ 2 | **KNOWN** (Watkins 1970; also formalised in #14143) |

### Claim 2: FT for generalized dihedral and generalized dicyclic groups

Hamiltonicity background, all known and correctly separate from FT:

- **Hamiltonian paths.** D. Witte, "On Hamiltonian circuits in Cayley diagrams", Discrete Math. 38 (1982) 99–108,
  doi:10.1016/0012-365x(82)90174-1, Thm 5.1 (as quoted by Miraftab–Stavropoulos, arXiv:2204.05484v2, held, read): if G
  has an index-2 subgroup N all of whose subgroups are normal in G, every Cayley graph of G has a Hamiltonian path.
  This covers Dih(A) and Dic(A, z), and also the power-map extensions A ⋊_k Z_2 listed under "Not covered" in
  FT-DIHEDRAL.md. So **Lovász's conjecture for these groups is known (Witte 1982)**. FT-DIHEDRAL's Family 1 / Family 2
  re-prove existence; the new content is the edge-class counts.
- **Hamilton connectivity and cycles.**
  - Alspach–Chen–Dean, Ars Math. Contemp. 3 (2010) 29–47, doi:10.26493/1855-3974.101.a37 (held, read §1): valency ≥ 3
    and 4 \| \|Dih(A)\| ⇒ Hamilton-connected or Hamilton-laceable.
  - Pastine–Jaume, Rev. Un. Mat. Argentina 53(2) (2012) 79–87 (open PDF read): Hamilton circuits in Cayley digraphs
    on Dih(H) when S ∩ H ≠ ∅, by a recursive construction.
  - Chen–Ou–Qin–Xia–Yuan, arXiv:1810.13311v3 (revised 5 Oct 2026; held, read §1): every connected Cayley digraph on
    Dih(A), \|Dih(A)\| ≥ 4, has a directed Hamilton cycle. The earlier Zhou–Xia version was withdrawn.
  - Holsztyński–Strube, DM 22 (1978) 263–272, doi:10.1016/0012-365x(78)90059-6: conjecture and the case D_{2p}.
  - Alspach–Zhang, Ars Combin. 28 (1989) 101–108: the cubic case.

  None of these counts generator usage, and none gives a non-negative combination with equal edge counts.
- **Hamilton decompositions** (which give FT at once in even valency, as section 3 notes for abelian groups):
  - Alspach, Congr. Numer. 28 (1980) 217–221: VT graphs of order 2p, p ≡ 3 (mod 4).
  - Zhou, Xu, Cui, Feng, Ding, Appl. Math. Comput. 372 (2020) 124967, doi:10.1016/j.amc.2019.124967
    (arXiv:1810.07866, held, read): every connected Cayley graph on D_{2p}, p prime, has a Hamilton decomposition (in
    odd valency, Hamilton cycles plus a perfect matching).

  So **FT for even-valency Cayley graphs on D_{2p} (and on VT graphs of order 2p, p ≡ 3 mod 4) follows at once from
  the literature**, though no one says so. Odd valency does not follow, because the matching edges lie on no path.
  Nothing covers Dih(A) for general A.
- **Dicyclic reduction (Corollary 7′).** Morris–Spiga–Verret, "Automorphisms of Cayley graphs on generalised dicyclic
  groups", Europ. J. Combin. 43 (2015) 68–81, doi:10.1016/j.ejc.2014.07.003 (arXiv:1310.0618, held, read §1–3).
  - Every Cayley graph on R = Dic(A, y, x) admits B = R ⋊ ⟨ι⟩, where ι fixes A and inverts R ∖ A.
  - Lemma 3.2(4): D = A ⋊ ⟨ιx⟩ ≤ B is generalized dihedral on A.
  - D has order \|R\| and meets the vertex stabiliser ⟨ι⟩ trivially, so it acts regularly. Hence every Cayley graph on
    Dic(A, y) is a Cayley graph on Dih(A).

  This is a two-line consequence of their setup (and of Godsil's ι), but MSV do not state it. Corollary 7′ is
  therefore **known in substance (implicit in Godsil, Combinatorica 1 (1981) 243–256, and Morris–Spiga–Verret 2015)**. Our explicit edge-set check
  is a self-contained proof of it.
- **FT-specific ingredients**:
  - The translation count and the Weber lemma are known (section 3).
  - Lemma 1 (directed snake) is the standard coset construction (Witte–Gallian survey).
  - The two realisable families with greedy edge-class counts, the λ-blend, and Lemmas 3–4 were found nowhere.

**Verdict, claim 2.**

| Claim | Verdict |
|---|---|
| FT for every connected Cayley graph of every generalized dihedral group (Theorem 7) | **NOVEL AS FAR AS SEARCHED.** Partly implied: even-valency Cayley graphs on D_{2p} (Zhou et al. 2020 Hamilton decompositions); f = 1 cases (our Theorem 1, product with K_2). Hamiltonian paths themselves are known (Witte 1982). |
| FT for generalized dicyclic groups (Corollary 7′) | **NOVEL AS FAR AS SEARCHED** as an FT statement. The reduction Cay(Dic(A,z),S) ≅ Cay(Dih(A),S′) is **known in substance** (Morris–Spiga–Verret 2015, Lemma 3.2 with ι ∈ Aut): credit it there. |
| Directed snake (Lemma 1) | **KNOWN** (folklore; Witte–Gallian 1984) |
| Lovász's conjecture for Dih(A), Dic(A, z) | **KNOWN** (Witte 1982, Thm 5.1) |

Caveat: Witte 1982 (Elsevier open archive; curl was refused, Aside was not run because load was above 40), Alspach
1980, Alspach–Zhang 1989, Godsil 1981, the structure-connectivity papers and Hamidoune–Lladó–López were not read.
Their content above comes from abstracts, the citing papers and Crossref. Witte 1982 is listed in `PAPERS-REQUESTED.md`
and `papers-wanted.html` (section `ftab-dihedral-2026-11-27`).

### Files read and held (anatomy-research 00b3f7a; Pastine–Jaume in f6ffa4c)

- `papers/cayley-graphs/alspach2010-hamilton-paths-cayley-generalized-dihedral.pdf` (AMC open access, 19 pp.)
- `papers/cayley-graphs/chen2018-hamilton-cycles-generalized-dihedral-cayley-digraphs.pdf` (arXiv:1810.13311v3)
- `papers/cayley-graphs/zhou2018-hamilton-decomposition-cayley-dihedral-d2p.pdf` (arXiv:1810.07866v1)
- `papers/cayley-graphs/morris2013-automorphisms-cayley-graphs-generalised-dicyclic.pdf` (arXiv:1310.0618v1)
- `papers/cayley-graphs/miraftab2022-hamiltonicity-generalized-quasi-dihedral.pdf` (arXiv:2204.05484v2)
- `papers/cayley-graphs/pastine2012-hamilton-circuits-cayley-digraphs-generalized-dihedral.pdf` (Rev. UMA open PDF)
- Competitor Lean files, PRs #13005 and #14143: scratchpad only (public in the Left to Solve repository).

