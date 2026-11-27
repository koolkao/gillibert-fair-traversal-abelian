Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

PRE-PUBLICATION REVIEW, PART 2 (completion). You are an independent, skeptical referee. In part 1 you reviewed the
v1.1.0 delta of github.com/koolkao/gillibert-fair-traversal-abelian, but your input was truncated: you could not see
REVIEW-RESPONSES.md (from round 1 row 1.4 on, including round 3), any file under code/deg4/, the upstream Left to Solve
statements #334 and #339, or our novelty-search notes for Theorem 4. They are attached here in full, together with the
current text of NOTE.md section 5 (Theorem 4, with the fix you asked for in type (ii), I = {0, b + c}: the lattice
norm bound is now a three-case argument giving minimum norm 4) and section 8 (novelty and credits). A separate referee
reviewed the same delta; you do not see that report.

Please check, with OK / FIX / BLOCKER per item and file/line:
1. The repaired type (ii) norm argument, and anything else in NOTE.md section 5 you would still change.
2. code/deg4: do gen4.py, check_lemmas.py, geobig.c and run_small.sh do what NOTE.md section 5 says (coverage,
   counts, what each test checks, that failures propagate as non-zero exit codes)? Do the saved outputs support the
   numbers in section 5 (785 graphs / 839,149 geodesics for n = 5..60; 7,720 / 7,630 checked / 90 skipped /
   8,693,512,938 geodesics for n = 61..200; 50,413 / 2,444 for n = 5..40 and 1,489,516 / 6,654 for n = 41..64, all
   cumulative)?
3. REVIEW-RESPONSES.md round 3: is every finding of the earlier round-3 reviews answered accurately and is each
   claimed fix actually present in the attached section 5 / section 8 text?
4. Faithfulness: the upstream #334 and #339 texts versus the verbatim copies you saw in Check.lean in part 1
   (Check.lean quotes main of each; GeodesicDeletion and FairFamily are their conclusions).
5. Novelty and credits for Theorem 4 (section 8) against the novelty-search notes.
End with an overall verdict for the whole v1.1.0 delta, combining part 1 and part 2: PUBLISH / PUBLISH AFTER FIXES /
DO NOT PUBLISH, and a numbered list of any remaining required fixes.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE attach/NOTE-section5-excerpt.md =====
## 5. Theorem 4: Geodesic Deletion for degree-4 abelian Cayley graphs (paper only, new in v1.1)

**Theorem 4.** Let A be a finite abelian group and S ⊆ A ∖ {0} with S = −S, |S| = 4 and ⟨S⟩ = A. Then
G = Cay(A, S) has property GD+: for every geodesic P of G (one-vertex geodesics included), G − V(P) is connected
and nonempty. In particular, Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian
group. (Such a graph has at least 5 vertices, since 0 and the four elements of S are distinct.)

The proof uses Theorem 2 for the cases with involutions and a lattice argument for the rest. The finite case
analysis below is complete; the computer checks at the end are a sanity check only, and no step relies on them.

*Credit.* Fable (Anthropic) proposed the contact and collar argument for type (i) and the reduction of type (ii) in a
brainstorm; Gemini 4 Neon independently proposed a different proof. We wrote out and checked every step, and Astra 6.2
and Gemini 4 Neon refereed the proof independently (both: correct). Known ingredients, credited in §8: the lattice
model of 4-regular circulants and its distance formula, and the border-connectedness theorem of digital topology,
of which the collar lemma below is a special case.

### Types

Negation is an involution on S without fixed points except the involutions of A. So the number of involutions in S
is 0, 2 or 4:

- **(i)** S = {±a, ±b} with no involution. Distinctness of the four elements means exactly a, b, 2a, 2b, a + b, a − b ≠ 0.
- **(ii)** S = {±a, b, c} with 2a ≠ 0 and b ≠ c involutions (so b, c ∉ {a, −a}).
- **(iii)** S consists of four involutions.

### Type (i): lattice model

The homomorphism π : ℤ² → A, (x, y) ↦ xa + yb, is onto since ⟨a, b⟩ = A. Let Λ = ker π (a lattice of index |A|). The four grid steps ±e₁, ±e₂ map bijectively onto S, so G ≅ ℤ²/Λ with the grid
adjacency (x ~ y iff y − x ∈ {±e₁, ±e₂} + Λ). The nonzero vectors of ℓ¹-norm at most 2 are ±e₁, ±e₂, ±2e₁, ±2e₂ and
±e₁ ± e₂, so the conditions of type (i) say exactly that **Λ has no nonzero vector of ℓ¹-norm ≤ 2**. A walk of
length ℓ in G lifts step by step to a grid walk of length ℓ, and grid walks project to walks, so

  d_G(π x, π y) = min_{λ ∈ Λ} ‖y − x + λ‖₁.

The rest of the type (i) argument uses only this structure (a lattice Λ ⊆ ℤ² with no nonzero vector of norm ≤ 2 and
the graph ℤ²/Λ), so it also applies to the graph produced in type (ii) below.

**Lifting a geodesic.** Let P = (v_0, …, v_L) be a geodesic. Choose z_0 with π z_0 = v_0 and lift each step: z_{i+1} =
z_i + (the grid step that maps to v_{i+1} − v_i). By the triangle inequality ‖z_L − z_0‖₁ ≤ L, and by the distance
formula ‖z_L − z_0‖₁ ≥ d_G(v_0, v_L) = L. Equality in the ℓ¹ triangle inequality means that each coordinate is
monotone along the lift. A reflection of a coordinate maps Λ to a lattice with the same property and induces a graph
isomorphism, so we may assume that every step is H = e₁ or V = e₂ (a north-east staircase). Write Z = {z_0, …, z_L}
for the lifted vertex set and w ∈ {H, V}^L for the step word. Since every subpath of P is a geodesic,

  (★) ‖(z_j − z_i) − λ‖₁ ≥ j − i for all i < j and all λ ∈ Λ.

Note π^{−1}(V(P)) = Z + Λ, and z_j − z_i has nonnegative coordinates and norm j − i for i ≤ j.

**Contacts.** A *contact* is a quadruple (i, j, δ, λ) with λ ∈ Λ ∖ {0}, δ ∈ ℤ², ‖δ‖_∞ = 1 and z_i + δ = z_j + λ.
Then v_j − v_i = π(δ), so d_G(v_i, v_j) ≤ ‖δ‖₁ ≤ 2, and since P is a geodesic, |i − j| ≤ 2. (i, j, δ, λ) is a contact
iff (j, i, −δ, −λ) is one, so for diagonal δ it suffices to treat δ = (1, 1) and δ = (1, −1).

- *Axis δ* (‖δ‖₁ = 1): then |i − j| ≤ 1 and ‖λ‖₁ = ‖z_i − z_j + δ‖₁ ≤ 2, impossible.
- *δ = (1, 1)*, λ = z_i − z_j + (1, 1). For j ≥ i the vector λ is (1, 1), (0, 1), (1, 0), (−1, 1), (1, −1) or 0, none
  allowed (0 is excluded by definition). For j = i − 1, λ = (2, 1) or (1, 2) (the step from z_j to z_i is H or V);
  for j = i − 2, λ = (3, 1), (2, 2) or (1, 3) (the two steps are HH, HV or VH, or VV). By (★) applied to λ:
  (2, 1) ∈ Λ forbids every two-step window of difference (2, 0) or (1, 1) (distance 1 < 2 from λ), so the H step of
  the contact has no neighbouring step and L = 1; (1, 2) is symmetric. (3, 1) ∈ Λ forbids every three-step window
  of difference (3, 0) or (2, 1) (distance 1 < 3), so the HH of the contact has no neighbouring step and L = 2;
  (2, 2) ∈ Λ forbids every three-step window of difference (2, 1) or (1, 2), and every extension of HV or VH by one
  step has one of these, so L = 2; (1, 3) is symmetric. **So a contact with δ = ±(1, 1) forces L ≤ 2.**
- *δ = (1, −1)*, λ = z_i − z_j + (1, −1). Every case has ‖λ‖₁ ≤ 2 except λ = (1, −2) (j = i + 1, step V),
  (1, −3) (j = i + 2, steps VV), (2, −1) (j = i − 1, step H) and (3, −1) (j = i − 2, steps HH). If (1, −2) ∈ Λ,
  then (−1, 2) ∈ Λ, and a window with exactly two V's and h H's has difference (h, 2), at distance h + 1 < h + 2
  from (−1, 2); by (★) no such window exists, so w has at most one V, and the contact supplies one: w = H^p V H^q.
  In the same way (1, −3) ∈ Λ forbids windows with exactly three V's (distance h + 1 < h + 3 from (−1, 3)), and the
  contact supplies two consecutive V's: w = H^p VV H^q. By symmetry, (2, −1) gives w = V^p H V^q and (3, −1)
  gives w = V^p HH V^q.

**Case I: no contact.** For a translate T = Z + μ (μ ∈ Λ, with points t_i = z_i + μ) let
N(T) = {x ∉ T : ‖x − t‖_∞ = 1 for some t ∈ T} be its 8-neighbour collar. We claim

  N(T) = (T + (−1, 1)) ∪ (T + (1, −1)) ∪ C_0 ∪ C_L,

where C_0 = t_0 + {(−1, 1), (−1, 0), (−1, −1), (0, −1), (1, −1)} is the south-west cap and
C_L = t_L + {(−1, 1), (0, 1), (1, 1), (1, 0), (1, −1)} the north-east cap.

- *The right side avoids T.* A difference of two points of a north-east staircase has both coordinates ≥ 0 or both
  ≤ 0, so it is never ±(−1, 1). Every point of C_0 has a coordinate smaller than t_0's, so it is not in T; likewise
  for C_L and t_L.
- *Every collar point is on the right side.* Let x = t_i + δ. If δ = ±(−1, 1), x is in a diagonal translate.
  If δ = (1, 0): for i = L, x ∈ C_L; if step i + 1 is H, x = t_{i+1} ∈ T; if it is V, x = t_{i+1} + (1, −1). The case
  δ = (0, 1) is symmetric. If δ = (1, 1): for i = L, x ∈ C_L; for i = L − 1, x = t_L + (0, 1) or t_L + (1, 0), both in
  C_L; for i ≤ L − 2, the steps i + 1, i + 2 are HV or VH (x = t_{i+2} ∈ T), HH (x = t_{i+2} + (−1, 1)) or VV
  (x = t_{i+2} + (1, −1)). The cases δ = (−1, 0), (0, −1), (−1, −1) are the same argument for the reversed staircase,
  with C_0.
- *It is grid-connected.* T + (1, −1) is a grid path from t_0 + (1, −1) to t_L + (1, −1); the cap C_L, read in the
  order (1, −1), (1, 0), (1, 1), (0, 1), (−1, 1), is a grid path from there to t_L + (−1, 1); T + (−1, 1) runs back to
  t_0 + (−1, 1); and C_0, read in its order, returns to t_0 + (1, −1). So N(T) is a closed grid walk around T. (For
  L = 0 this is the ordinary 8-point ring.)

N(T) misses Z + Λ: if x = z_i + μ + δ ∈ N(T) equals z_j + λ′, then λ′ = μ would put x in T, and λ′ ≠ μ would make
(i, j, δ, λ′ − μ) a contact. Now take a grid path γ between two points of ℤ² ∖ (Z + Λ). It meets finitely many
translates. If it meets T, let γ_s be its first point in T and γ_e its last. Then γ_{s−1} and γ_{e+1} are outside T
and grid-adjacent to T, hence in N(T); replace the piece of γ between them by a path inside N(T). The new path does
not meet T, its new points avoid Z + Λ, and its other points are unchanged, so it meets fewer translates. Repeating,
we get a grid path that avoids Z + Λ. Hence ℤ² ∖ (Z + Λ) = π^{−1}(V(G) ∖ V(P)) is grid-connected. It is nonempty (it
contains N(Z)), and π maps it onto V(G) ∖ V(P) and grid edges to edges of G, so G − V(P) is connected and nonempty.

**Case II: some contact exists.**

- *L ≤ 2.* At most 3 vertices are deleted. A connected vertex-transitive graph of degree d has vertex connectivity at
  least 2(d + 1)/3 (Watkins 1970), so κ(G) ≥ 10/3, i.e. κ(G) ≥ 4; and |ℤ²/Λ| ≥ 5, because 0, ±e₁, ±e₂ have
  distinct images (their differences are nonzero vectors of norm ≤ 2). So G − V(P) is connected and nonempty. (For circulants
  the connectivity also follows from Boesch–Tindell 1984.)
- *L ≥ 3.* By the contact table, the lattice vector λ of the contact is ±(1, −2), ±(1, −3), ±(2, −1) or ±(3, −1)
  (contacts with axis δ do not exist and those with δ = ±(1, 1) force L ≤ 2). Exchanging the roles of
  the two coordinates if necessary, (1, −k) ∈ Λ with k ∈ {2, 3} and w = H^p V^{k−1} H^q. Then e₁ ≡ k e₂ mod Λ, so
  ℤ²/Λ is cyclic, generated by e₂: identify it with ℤ_n (n = |ℤ²/Λ| ≥ 5, e₂ = 1, e₁ = k), so G = C_n(1, k), and k ≢ 0
  (mod n) because e₁ ∉ Λ. Translate P to start at 0 and read its vertices as integers before reduction mod n: the
  positions x_0 = 0 < x_1 < ⋯ < x_L are p steps of +k, then k − 1 steps of +1, then q steps of +k, ending at
  m = kp + (k − 1) + kq; consecutive positions differ by at most k.
  * *m ≤ n − 2.* Otherwise let t be the first index with x_t ≥ n − 1. Then t ≥ 1 and x_{t−1} ≤ n − 2, so
    n − 1 ≤ x_t ≤ n − 2 + k ≤ n + 1, and x_t mod n ∈ {−1, 0, 1} is within distance 1 of v_0 = 0. As P is a geodesic,
    t = d_G(v_0, v_t) ≤ 1, so n − 1 ≤ x_1 ≤ k ≤ 3, contradicting n ≥ 5.
  * Hence the deleted vertices are x_0, …, x_L ∈ [0, m] without wrap-around, and J = {m + 1, …, n − 1} is a nonempty
    arc, connected by the ±1 edges.
  * k = 2: the undeleted vertices in [0, m] are 1, 3, …, 2p − 1, chained by +2 and joined to J by 1 − 2 = −1, and
    2p + 2, 2p + 4, …, m − 1, chained by +2 and joined to J by (m − 1) + 2 = m + 1 (either chain may be empty).
  * k = 3: they are the pairs {3j + 1, 3j + 2} (j < p) and {3p + 3 + 3j, 3p + 4 + 3j} (j < q); each pair is an edge,
    consecutive pairs are joined by +3, and the chains reach J by 2 − 3 = −1 and (m − 2) + 3 = m + 1.

  So G − V(P) is connected and nonempty.

### Type (ii): S = {±a, b, c}

B = ⟨b, c⟩ ≅ ℤ_2² (b ≠ c are involutions, so b + c ≠ 0). I = ⟨a⟩ ∩ B has order at most 2, since a cyclic group has
at most one involution. Let m = ord(a) ≥ 3 in the first case and ord(a) = 2m in the other two (m ≥ 2, since 2a ≠ 0).

- *I = 0.* A = ⟨a⟩ ⊕ B and G = C_m □ C_4 (Cay(B, {b, c}) is the 4-cycle 0, b, b + c, c). C_4 = Q_2 has GD+
  (Corollary 2.1), so G has GD+ by Theorem 2.
- *I = {0, b}* (I = {0, c} is the same with b and c exchanged). Then b = ma, c ∉ ⟨a⟩, A = ⟨a⟩ ⊕ ⟨c⟩ and
  G = M □ K_2 with M = Cay(ℤ_{2m}, {±1, m}). If m = 2, M = K_4, which has GD+. If m ≥ 3, M is the Möbius ladder. In
  a Cayley graph of an abelian group a geodesic's step word contains no generator together with its inverse and
  each involution at most once (otherwise reorder and cancel to get a shorter walk). So a geodesic of M uses the chord
  m at most once and its rim steps all go the same way; after translating its start to 0 and, if needed, applying the
  automorphism x ↦ −x, V(P) = [0, p] or V(P) = [0, p] ∪ [p + m, p + m + q]. For 0 ≤ x ≤ m,
  d(0, x) = min(x, m + 1 − x), so diam M = ⌊(m + 1)/2⌋ ≤ m − 1. In the first case p ≤ m − 1 and the rest is the
  rim arc [p + 1, 2m − 1]. In the second, p + q + 1 ≤ diam M gives p + q ≤ m − 2; the rest is the two nonempty arcs
  [p + 1, p + m − 1] and [p + m + q + 1, 2m − 1], joined by the chord from p + q + 1 (in the first arc) to
  p + q + 1 + m (in the second). So M has GD+, and G = M □ K_2 has GD+ by Theorem 2 (K_2 is only the connected factor).
- *I = {0, b + c}.* Then b + c = ma. Define f : ℤ² → A by f(x, y) = xa + ⌈y/2⌉b + ⌊y/2⌋c. A horizontal step changes
  f by ±a, and a vertical step changes it by b or c (in an order depending on the parity of y; b and c are
  involutions), so f maps the four grid neighbours of each point bijectively onto the four neighbours of its image.
  f is constant on the cosets of Λ = ⟨(2m, 0), (m, 2)⟩, since 2ma = 0 and ma + b + c = 2ma = 0. f is onto: its image
  contains 0 and is closed under adding elements of S, which generate A. As |A| = |⟨a⟩|·|B|/|I| = 4m = [ℤ² : Λ], the
  induced map ℤ²/Λ → A is a bijection, and by the local bijection on neighbourhoods it is a graph isomorphism from
  ℤ²/Λ with the grid adjacency onto G. (ℤ²/Λ need not be isomorphic to A as a group; only the graph matters.) A
  nonzero vector ((2u + v)m, 2v) of Λ has ℓ¹-norm at least 4: if v = 0, then u ≠ 0 and the norm is 2m|u| ≥ 4; if v
  is odd, then 2u + v is odd, hence nonzero, and the norm is at least m + 2 ≥ 4; if v ≠ 0 is even, the norm is at
  least |2v| ≥ 4. (The bound 4 is attained by (0, 4) = −(2m, 0) + 2(m, 2).) So Λ has no nonzero vector of norm ≤ 2
  and the type (i) argument applies.

### Type (iii): four involutions

A is an elementary abelian 2-group generated by the four elements of S, so A = F_2^r with r ≤ 4, and r ≥ 3 since
|A| ≥ 5.

- r = 4: S is a basis and G = Q_4 = C_4 □ C_4, which has GD+ by Theorem 2.
- r = 3: S is 4 of the 7 nonzero vectors; let x, y, z be the other 3. If x + y + z = 0, then W = {0, x, y, z} is a
  subgroup of order 4, S = F_2^3 ∖ W is its nontrivial coset, and G = K_{4,4} (W versus S): a geodesic has at most
  3 vertices (diameter 2) and κ(K_{4,4}) = 4, so G − V(P) is connected and nonempty. Otherwise x, y, z is a basis and
  S = {x + y, y + z, x + z, x + y + z}; with u = x + y, v = y + z and t = x + y + z (a basis of F_2^3), S = {u, v, u + v, t}
  and G = Cay(⟨u, v⟩, {u, v, u + v}) □ Cay(⟨t⟩, {t}) = K_4 □ K_2, which has GD+ by Theorem 2. ∎

**Where "geodesic" is used:** the monotone lift; |i − j| ≤ 2 for contacts; (★) in the contact table; the bound
m ≤ n − 2; and, in the Möbius ladder, one chord, rim steps in one direction and p + q + 1 ≤ diam M.

**Computer checks (sanity only; `code/deg4/`).** `gen4.py` lists the connected 4-regular abelian Cayley graphs of
each order n by the classification above (type (i) by the Hermite normal forms of Λ, one per orbit of the 8
symmetries of ℤ²; types (ii) and (iii) explicitly; isomorphic graphs of different types are not merged).
`geobig.c` enumerates every geodesic from vertex 0 (enough by vertex-transitivity) and tests that its deletion leaves
a connected nonempty graph. For n = 5, …, 60: 785 graphs, 839,149 geodesics, no violation (`geobig_5_60.summary`,
reproduced by `run_small.sh`). For n = 61, …, 200: 7,720 graphs, of which 7,630 were checked completely
(8.69 · 10^9 geodesics, no violation) and 90 were skipped because they have more than 10^9 geodesics from 0
(`geobig_61_200.out` lists the 90 skipped graphs; `geobig_61_200.summary` has the totals; this run used the
v1.1 development version of `geobig.c`, which differs from the shipped one only in exit codes and in not counting
rejected disconnected inputs as checked, and no input was rejected). `check_lemmas.py` tests, for every lattice of index n (one per orbit of the 8 grid symmetries) and every geodesic
from 0, that the lift is monotone, that every contact has diagonal δ and |i − j| ≤ 2, that for L ≥ 3 every contact
vector is one of the eight listed with the stated word shape, and, when there is no contact, that the collar misses
Z + Λ and is grid-connected (it does not compare the collar with the four-piece decomposition): no failure for n = 5, …, 40
(50,413 geodesics, 2,444 with a contact; `lemmas_5_40.out`, cumulative counts) and n = 41, …, 64 (1,489,516
geodesics, 6,654 with a contact; `lemmas_41_64.out`). `brute4.py` (shipped; needs pynauty) compares the isomorphism classes
from `gen4.py` with a brute-force enumeration of all abelian groups and generating 4-sets; it agreed for n ≤ 32 when
run during development, but its output is not part of this package. None of these runs is needed for the proof.

**Not in Lean.** This release does not formalise Theorem 4; a formalisation would need the ℤ² lift and Watkins'
connectivity bound (or a direct proof of 4-connectivity).

## 6. Remarks

===== FILE attach/NOTE-section8-excerpt.md =====
## 8. Novelty and credits

We searched Gillibert's repository and its PRs, Left to Solve (PRs and issues), Zenodo, GitHub code and repositories,
ProofAtlas and arXiv (27 November 2026, repeated for Theorem 4 at about 21:20 UTC) and found no prior statement of
the general results claimed here, apart from our own v1.0.0 release of Theorems 1–3. Gillibert's notes contain the statements, the cases of cycles and complete graphs,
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
| Theorem 4 | **new as far as we searched**. No statement on deleting a geodesic (or any long path) from a 4-regular circulant or grid torus was found; fault-tolerance and restricted-connectivity results for circulants (Bermond–Comellas–Hsu 1995 survey, §3) delete a bounded number of vertices, while a geodesic of C_n(a, b) can have about √(n/2) vertices. The tori C_m □ C_n were already covered by Theorem 2. |
| Lattice model of type (i) | **known, standard**: 4-regular circulants as ℤ²/Λ with the grid adjacency (the L-shaped tile model of double-loop networks: Wong–Coppersmith 1974†, Fiol–Yebra–Alegre–Valero 1987†, as described in the Bermond–Comellas–Hsu survey); the distance formula d(0, πv) = min_λ ‖v − λ‖₁ is eq. (17) of Gan–Mokhtar–Zhou (2015), attributed there to Žerovnik–Pisanski (1993)†. Monotone lifts of geodesics are implicit in minimum distance diagrams. |
| Collar lemma (Case I) | **known in substance**: a special case of the border-connectedness theorem of digital topology (Rosenfeld 1974†; Kong–Rosenfeld 1989, Theorem 6.1): the complement of a staircase is one 4-component, and N(T) is its border. Our proof is self-contained. |
| Contacts, rerouting and Case II of type (i); types (ii) and (iii) | **new as far as we searched**. Types (ii) and (iii) are reduced by elementary group theory to Theorem 2 (C_m □ C_4, Möbius ladder □ K_2, Q_4, K_4 □ K_2), to the type (i) argument (I = {0, b + c}), or to a direct argument (K_{4,4}). |
| 4-connectivity (Case II, L ≤ 2) | **known**: Watkins (1970); for circulants also Boesch–Tindell (1984)†. |

**Authorship and AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code

===== FILE REVIEW-RESPONSES.md =====
# Review responses

Rounds 1 and 2 reviewed v1.0.0; rounds 3 and 4 review the v1.1.0 additions. Every finding is listed with what we
did. Full review texts, and the prompts that produced them, are in `reviews/`, unedited. Section numbers of `NOTE.md`
in rounds 1 and 2 refer to v1.0.0 (v1.1.0 inserted §5, so old §5–§7 are now §6–§8).

## Round 1: referee reviews of the mathematics (27 November 2026)

Reviewers: Fable (claude-fable-5-2), then Astra 6.2 (`codex exec`, read-only) and Gemini 4 Neon (`agy`, plan mode),
independently; neither saw the other's report. Astra and Gemini were given the draft write-up, the Left to Solve
statement (#339) and the statement of our main Lean theorem (`reviews/math-review-prompt.md`).

**Verdicts.** All three: Theorems 1, 1′, 2 and 3 **CORRECT**; Astra and Gemini: the Lean main statement is **faithful**
to #339 plus exactly the abelian-labelling hypothesis (same conclusion; the hypothesis characterises connected
abelian Cayley graphs and implies vertex-transitivity).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 1.1 | Fable | Theorem 1′: the translates g_t were used without being defined. | Fixed before the Astra/Gemini round (NOTE.md §2, Theorem 1′, Lemma 2). |
| 1.2 | Fable | Theorem 2: small fixes. | Applied before the Astra/Gemini round. |
| 1.3 | Astra, Gemini | Lemma 4 is stated for all R ⊆ N ∖ F, but the induction starts at \|R\| = 1. (Theorem 1 uses R = S ≠ ∅, and case (a) never produces an empty set, so the application is unaffected.) | Fixed: NOTE.md §2, Lemma 4 now has the base case \|R\| = 0 (the empty vector is the greedy vector of the empty ordering, coefficient 1), and the proof of Theorem 1 notes S ≠ ∅. The Lean `weber` theorem is proved for every R. |
| 1.4 | Astra | "It fails as stated when some ⟨s⟩ is not normal" is too strong: failure to realise a greedy vector disproves only the extension of Lemma 2, not Fair Traversal (two reflections generating a dihedral group give a cycle, which is fair). The D_24 parity obstruction is reported without an instance. | Agreed. NOTE.md §2 now says only that the proof does not extend, gives Astra's cycle example, and drops the unverified D_24 claim. In round 2 the claim that Lemma 2 can fail was given two explicit witnesses, checked by exhaustive search (P1.2). |
| 1.5 | Astra | The parenthetical "non-Cayley, non-edge-transitive families" after Theorem 3 is too broad: K_2 □ K_2 = C_4 is in the stated product class and is both Cayley and edge-transitive. | Agreed. NOTE.md §4 now names one specific family, Petersen □ C_m (m ≥ 3), as neither edge-transitive nor Cayley, with a proof (completed in round 2, P1.3), and says explicitly that C_4 = K_2 □ K_2 is both. |
| 1.6 | Gemini | Z_9 ⋊ Z_3 example: a, b and the action are not defined. | Fixed: NOTE.md gives the presentation ⟨a, b \| a^9 = b^3 = 1, bab^{−1} = a^4⟩, the computation (ab)^3 = a^3, and why ⟨a⟩, ⟨ab⟩ are normal and ⟨b⟩ is not. |
| 1.7 | Gemini | Remark on the trivial range: κ ≥ 2(d+1)/3 needs d ≥ 2 (n ≥ 3); attribution to Watkins vs Mader. | Fixed: the remark now says "degree d ≥ 2" and cites both Watkins (1970) and Mader (1970), with DOIs. |
| 1.8 | Astra | Verification scope: the review excerpt ends at `:= by`, so the axiom report could not be checked from it. | Answered by this package: `BUILD-LOG.txt` is a from-scratch build with the `#print axioms` output, and the full proof is included. |
| 1.9 | Gemini | (Observation) v is submodular for every finite group, not only abelian ones. | Noted; not needed. NOTE.md says v is a graphic-matroid rank, which gives submodularity directly. |
| 1.10 | Astra | Leave priority of the three graph results open; Lemma 4 is classical. | Agreed: NOTE.md §7 says "new as far as we searched" for Theorems 1–3 and credits Weber, Edmonds, Shapley and Derks for Lemma 4. |

## Round 2: pre-publication reviews of the whole package (27 November 2026)

Reviewers: Astra 6.2 (`codex exec -m gpt-6.2-astra … -s read-only`) and Gemini 4 Neon (`agy --mode plan`), run
separately with `tools/triad_review.py --only astra,gemini`; neither saw the other's report.

- **What they received**, in full and unshortened: README.md, NOTE.md, FTAbelian.lean, Check.lean, BUILD-LOG.txt,
  lakefile.toml, lean-toolchain, lake-manifest.json, CITATION.cff, .zenodo.json, REVIEW-RESPONSES.md (round 1 only),
  code/ftab.py, code/exhaust.py, code/ftab.out, code/exhaust.out, code/run_all.sh, the upstream Left to Solve
  statements #339 and #334, and Gillibert's two source notes (`reviews/prepub-review-prompt.md`). LICENSE and the
  `reviews/` folder were not attached.
- **Verdicts.** Both: **PUBLISH AFTER FIXES**. Both found every theorem correct, the Lean statement faithful
  (conclusion word for word, hypothesis exactly the connected abelian Cayley graphs), and the axioms acceptable.
- **Raw reviews:** `reviews/prepub-astra-6.2.md`, `reviews/prepub-gemini-4-neon.md`.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P1.1 | Astra, Gemini | v is not literally a matroid rank on S (v({s}) can exceed 1); it is the graphic-matroid rank evaluated on the edge classes, a polymatroid rank. | **Fixed** in NOTE.md §2 (Notation and Lemma 4 credit). |
| P1.2 | Astra, Gemini | "A greedy vector need not be realised" without normality had no witness, and the dihedral example did not exhibit one (Gemini: D_3, D_4, D_5 may have no failing vector). | **Fixed.** NOTE.md §2 now gives Astra's S_4 witness with its proof and Gemini's D_6 witness, both confirmed by exhaustive search (`code/nonnormal_witness.py`, `.out`: 344 and 38 Hamiltonian paths from the identity, none with the required counts). The text no longer says anything about general D_m. Gemini's claims about D_3–D_5 were not checked and are not made. |
| P1.3 | Astra (Gemini: optional) | The Petersen □ C_m non-Cayley sketch omitted the decisive step. | **Fixed.** NOTE.md §4 now has the full argument (Astra's, consistent with Gemini's): primeness, Aut = S_5 × D_m, a free kernel of order 5, A ≤ C_5 ⋊ C_4 with A/K ≅ C_4, and no C_4 quotient of D_m. |
| P1.4 | Astra | "Cayley graphs of abelian groups are Hamiltonian" asserts cycles; the snake gives paths. | **Fixed** (NOTE.md §7 table: "construction of Hamiltonian paths"). |
| P1.5 | Astra | The summaries say the snakes realise every greedy vector, losing the pairing qualification. | **Fixed** in NOTE.md (Lemma 2 title, §7), README.md, CITATION.cff and .zenodo.json: "after pairing each generator with its inverse". |
| P1.6 | Astra | Add finiteness and \|V\| ≥ 2 to the short statements. | **Fixed** in README.md §1–2, NOTE.md status table, CITATION.cff and .zenodo.json. |
| P1.7 | Astra | "Vertex-transitive abelian automorphism group" should say "transitive abelian **subgroup** of automorphisms" (Aut(C_5) is not abelian). | **Fixed** in NOTE.md §1, README.md, CITATION.cff and .zenodo.json. (The docstrings inside the Lean files are unchanged, so that the built files are byte-identical to `BUILD-LOG.txt`.) |
| P2.1 | Astra | `cycle5_fair` exercises `theorem1`, not the #339-shaped wrapper. Gemini (optional): add a direct instance of `main_339_with_abelian_labelling`. | **Answered.** `cycle5_fair` shows the Cayley-form hypotheses are satisfiable; the wrapper's hypotheses are equivalent to them (`closure_eq_top_of_connected`, `isVertexTransitive_of_labelling`, and the identity labelling), as both reviewers confirmed. We did not add another Lean instance in this release, to avoid a rebuild under the shared machine's compile gate. |
| P3.1 | Astra | BUILD-LOG footer: the grep output order did not match the command. | **Fixed:** the scan is now one grep per file, regenerated, followed by `wc` and `shasum` of exactly the built files. `lake env lean --version` and the Mathlib checkout revision were appended, as Astra asked for evidence of the runtime version. |
| P3.2 | Astra | README should say "no active occurrence in either build target". | **Fixed** (README §3). |
| P3.3 | Gemini (optional) | 17 linter warnings in FTAbelian.lean. | **Not changed.** They are unused-simp-argument and unused-section-variable notices. `FTAbelian.lean` is kept byte-identical to the development copy that was reviewed. |
| P4.1 | Astra | `ftab.py` builds snakes only for the orderings used by the decomposition, not "for each ordering"; the 231 are accepted trials, not distinct graphs; Z_2 × Z_6 ≅ Z_2² × Z_3 are both counted. | **Fixed** in NOTE.md §5, README.md §3, .zenodo.json and the `ftab.py` docstring and output line (re-run; counts unchanged: 1605 and 231). |
| P4.2 | Astra, Gemini | `run_all.sh` hides a failure of the first script; `math.lcm` needs Python 3.9+; assertions vanish under `-O`. | **Fixed:** `set -e`; README and `run_all.sh` say Python 3.9 or later and not to use `-O`; `ftab.py` docstring says so too. |
| P4.3 | Gemini | `ftab.py`: internal "Lane D" label, a duplicated if/else branch, unused `sys` imports. | **Fixed** (re-run; outputs unchanged except the reworded summary line). |
| P5.1 | Astra | "Gillibert's notes contain … no partial results" is wrong: his GD note proves cycles and complete graphs, gives K_{2,3} and Q_3 examples; his FT note gives a fair family for cycles. | **Fixed.** NOTE.md §1 lists his cases, §3 (Corollary 2.1) credits his base cases, §7 now says we found no prior statement of the general results claimed here, and CITATION.cff / .zenodo.json mention his cases. |
| P5.2 | Astra | Some "is new" wording lacked the "as far as we searched" qualification. | **Fixed** throughout NOTE.md §7. |
| P5.3 | Gemini | NOTE.md §7 omitted Claude Code's primary role. | **Fixed:** NOTE.md §7 now carries the full authorship and AI disclosure, matching README §7, including the round-2 contributions. |
| P5.4 | Gemini | Verify that #334 is merged and that @Gillibert authored #334 and #339. | **Checked** with `gh pr view`: both opened by Gillibert, merged 2026-11-27 10:42 UTC. README §1 says so. |
| P6.1 | Astra, Gemini | REVIEW-RESPONSES had only round 1; `reviews/` and LICENSE not seen. | **Fixed/answered:** this section added; `reviews/` holds the five review texts (Fable's as notes) and both prompts; `LICENSE` (Apache 2.0 full text) is at the root (it was not attached to the review). |
| P6.2 | Astra, Gemini | The license carve-out should also cover the #339 text copied into FTAbelian.lean; provenance of `upstream/`. | **Fixed** (README §7 names both Lean files). The `upstream/` files were attached to the review only and are not shipped. |
| P6.3 | Gemini | Titles differ between README, NOTE, CITATION and Zenodo. | **Fixed:** one title everywhere. |
| P6.4 | Astra | Zenodo record has no `publication_date`. | **Fixed:** `"publication_date": "2026-11-27"`. |
| P6.5 | Gemini | Zenodo license id case ("apache-2.0"). | **Not changed:** our earlier Zenodo records used "Apache-2.0" and were accepted. |
| P7.1 | Gemini | "The same repository (v1.2)" pointed to Gillibert's repository. | **Fixed:** "Our Equal Halves repository (v1.2.0)". |

## Round 3: referee reviews of Theorem 4 and of the Lean statements of Theorems 2 and 3 (27 November 2026)

Reviewers: Astra 6.2 and Gemini 4 Neon, separately (`tools/triad_review.py --only astra,gemini`); neither saw the
other's report. They received the draft proof of Theorem 4 (`GD-DEG4.md`), the statements (proofs omitted) of the
Lean theorems of Theorems 2 and 3, and the upstream statements #334 and #339 (`reviews/gd4-review-prompt.md`).
Raw reviews: `reviews/gd4-astra-6.2.md`, `reviews/gd4-gemini-4-neon.md`.

**Verdicts.** Both: Theorem 4 **CORRECT** (Gemini: "only minor expository compressions; the proof does not rely on
the computer checks for any finite step"). Both: `gdPlus_boxProd` is the faithful one-sided theorem;
`geodesicDeletion_boxProd` and `gd_boxProd` are weaker corollaries (FIXABLE GAP; Gemini: `gd_boxProd` WRONG *as a
statement of the one-sided claim*); `ft_boxProd`: FIXABLE GAP because the excerpt omitted the definition of `FTConcl`
and the section variables.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 3.1 | Astra, Gemini | `geodesicDeletion_boxProd` adds hypotheses (both factors finite and vertex-transitive, \|W\| ≥ 3) to the one-sided claim; `gdPlus_boxProd` is the faithful statement. | **Fixed by labelling.** The docstrings in `GDProduct.lean`, NOTE.md §3 and §7, and README §2 call `gdPlus_boxProd` the one-sided theorem and the other two "corollaries with extra hypotheses". `Check.lean` restates the one-sided theorem as `theorem2` with #334's conclusion copied verbatim, and the corollary as `main_334_boxProd`. |
| 3.2 | Gemini, Astra | `gd_boxProd` assumes `GD` for both factors; the conditional `GD` is vacuous for K_2, whereas GD+ fails for K_2. | **Fixed by labelling,** as in 3.1; the `gd_boxProd` docstring and NOTE.md §3 state the vacuity and that Theorem 2 needs GD+ itself for the second factor. |
| 3.3 | Astra, Gemini | `ft_boxProd`: `FTConcl` and the section variables for V were not shown, so faithfulness to #339 could not be certified. | **Fixed.** `Check.lean` §5 displays the definition of `FTConcl`, checks `FTProduct.FTConcl G ↔ FairFamily G` by `Iff.rfl` (`FairFamily` is #339's conclusion copied verbatim), and states `theorem3` with all binders explicit, plus `main_339_boxProd`. NOTE.md §7 gives the full signature. Both reviewers agreed that omitting connectedness strengthens the theorem (the conclusion of #339 implies it). |
| 3.4 | Gemini | `hW : 3 ≤ card W` in `geodesicDeletion_boxProd` is redundant. | **Noted** in its docstring; kept (harmless). |
| 3.5 | Gemini | Case I: the claim that t_i + (1, 1) lies in T, a diagonal translate or a cap is compressed. | **Fixed:** NOTE.md §5 now checks every collar direction (by the next one or two steps), and shows that the four pieces avoid T and form a closed grid walk. |
| 3.6 | Gemini, Astra | "The finite lemmas were checked by computer" is misleading: the checks are bounded corroboration, not proof, and do not cover the 90 skipped graphs. | **Fixed:** NOTE.md §5 says the case analysis is complete, the checks are a sanity check only and no step relies on them, and reports the ranges and the skipped graphs. |
| 3.7 | Gemini | The letter S is overloaded (generating set, lifted vertex set, step word). | **Fixed:** the lift is z_0, …, z_L with vertex set Z, the step word is w, translates are T. |
| 3.8 | Gemini | Type (iii) mixes projective ("line") and affine ("plane") terms. | **Fixed:** now "a subgroup W of order 4 with S its nontrivial coset" versus "the three missing vectors form a basis". |
| 3.9 | Gemini | The bound ‖z_L − z_0‖₁ ≤ L is implicit. | **Fixed** (triangle inequality stated). |
| 3.10 | Gemini | Möbius ladder: the reduction to a geodesic starting at 0 with rim steps +1 is implicit. | **Fixed** (translation and the automorphism x ↦ −x stated). |
| 3.11 | Gemini | Type (ii): b, c ∉ {±a} and \|A\| ≥ 5 are implicit. | **Fixed** (both stated). |
| 3.12 | Astra | Type (ii), I = {0, b + c}: surjectivity of f follows from the local neighbour images and generation. | **Fixed** (stated). |
| 3.13 | Gemini | Case II, L ≥ 3: edge cases m = n − 2 and k ≢ 0 (mod n). | **Fixed:** k ≢ 0 (mod n) is stated; m = n − 2 is covered (J = {n − 1} is nonempty). |
| 3.14 | Astra, Gemini | Neither knows a reference for the degree-4 result; no priority claim from the reviews. | **Answered:** novelty rests on our full-text search (NOTE.md §8: "new as far as we searched"), which credits the lattice model, the distance formula, the border theorem and the connectivity bounds. |
| 3.15 | Astra | The excerpts do not certify compilation or axioms. | **Answered:** `BUILD-LOG.txt` is a from-scratch build of all four modules with the `#print axioms` output. |
| 3.16 | Gemini (optional) | 4-connectivity has a short atom proof for d = 4. | **Not needed:** we cite Watkins (1970) and, for circulants, Boesch–Tindell (1984). |


===== FILE code/deg4/run_small.sh =====
#!/bin/sh
# Reproduces geobig_5_60.out, geobig_5_60.summary and lemmas_5_40.out in a few minutes (Python 3.9 or later, standard
# library only, and a C compiler). These are sanity checks of Theorem 4 (NOTE.md section 5), not part of its proof.
# Every step fails loudly: geobig exits 1 on a violation or a rejected input, check_lemmas.py exits 1 on a failure.
# The larger runs (hours): python3 gen4.py 61 200 > g.txt && FMT=adj ./geobig 1e9 < g.txt   and
#                          python3 check_lemmas.py 41 64
set -e
cd "$(dirname "$0")"
cc -O2 -o geobig geobig.c
python3 gen4.py 5 60 > g5_60.tmp
FMT=adj ./geobig 1e9 < g5_60.tmp > geobig_5_60.out 2> geobig_5_60.summary
rm -f g5_60.tmp
python3 check_lemmas.py 5 40 > lemmas_5_40.out
echo "run_small.sh: all checks passed"

===== FILE code/deg4/gen4.py =====
#!/usr/bin/env python3
"""Generate every connected 4-regular Cayley graph of a finite abelian group with n in [N0, N1] (Lane D, 27 Nov 2026).
Output lines for geobig FMT=adj: "id n 4 nbrs(0) nbrs(1) ...".
Types (S generates A):
 (i)  S = {±a, ±b}, 4 distinct nonzero: A = Z^2/L, a = e1, b = e2; L runs over all index-n sublattices of Z^2 in
      Hermite normal form span{(p,0),(q,r)}, pr = n, 0 <= q < p; one lattice per orbit of the 8 symmetries of Z^2.
 (ii) S = {±a, b, c}, b != c involutions, 2a != 0. Classification (see NOTES): either A = Z_m x Z_2^2 (= C_m box C_4,
      a product) or A = Z_m x Z_2 (m even) with (ii-a) c = (m/2, 0) or (ii-b) c = (m/2, 1), b = (0,1). We emit
      all three for completeness.
 (iii) four involutions: Q_4, K_4 box K_2, K_{4,4} (n <= 16).
"""
import sys
SYM = [lambda x, y: (x, y), lambda x, y: (y, x), lambda x, y: (-x, y), lambda x, y: (x, -y),
       lambda x, y: (-x, -y), lambda x, y: (-y, x), lambda x, y: (y, -x), lambda x, y: (-y, -x)]

def hnf(v1, v2):
    # HNF (p,q,r) of lattice spanned by integer vectors v1, v2 (full rank): basis (p,0),(q,r)
    import math
    (a, b), (c, d) = v1, v2
    # column-2 gcd via extended Euclid on (b, d)
    def eg(x, y):
        if y == 0: return (abs(x), (1 if x >= 0 else -1), 0)
        g, s, t = eg(y, x % y); return (g, t, s - (x // y) * t)
    r, s, t = eg(b, d)          # s*b + t*d = r
    w = (s * a + t * c, r)      # vector with second coord r
    # vector with second coord 0: (b/r)*v2 - (d/r)*v1
    z = ((b // r) * c - (d // r) * a, 0)
    p = abs(z[0]); q = w[0] % p
    return (p, q, r)

def contains(L, x, y):
    p, q, r = L
    if y % r: return False
    k = y // r
    return (x - k * q) % p == 0

def emit_lattice(p, q, r, out):
    n = p * r
    def idx(x, y):
        k = y // r; x -= k * q; y -= k * r
        return (x % p) + p * y
    L = (p, q, r)
    for (x, y) in [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]:
        if contains(L, x, y): return False  # degree < 4
    nb = []
    for v in range(n):
        x, y = v % p, v // p
        nb += [idx(x + 1, y), idx(x - 1, y), idx(x, y + 1), idx(x, y - 1)]
    out.write(f"L{p}_{q}_{r} {n} 4 " + " ".join(map(str, nb)) + "\n")
    return True

def lattices(n):
    for p in range(1, n + 1):
        if n % p: continue
        r = n // p
        for q in range(p):
            yield (p, q, r)

def canon(L):
    p, q, r = L
    best = None
    for f in SYM:
        H = hnf(f(p, 0), f(q, r))
        if best is None or H < best: best = H
    return best

def emit_group(name, mods, gens, out):
    # A = prod Z_mods, S = gens (list of tuples, closed under negation assumed), check generation & connectivity later
    import itertools
    elems = list(itertools.product(*[range(m) for m in mods])); n = len(elems)
    ix = {e: i for i, e in enumerate(elems)}
    S = gens
    nb = []
    for e in elems:
        for s in S:
            nb.append(ix[tuple((e[i] + s[i]) % mods[i] for i in range(len(mods)))])
    out.write(f"{name} {n} {len(S)} " + " ".join(map(str, nb)) + "\n")

def main():
  N0, N1 = int(sys.argv[1]), int(sys.argv[2])
  out = sys.stdout
  cnt = 0
  for n in range(N0, N1 + 1):
      for L in lattices(n):
          if canon(L) != L: continue
          if emit_lattice(*L, out): cnt += 1
      if n % 4 == 0 and n // 4 >= 3:
          m = n // 4
          emit_group(f"P{m}x4", (m, 2, 2), [(1, 0, 0), (m - 1, 0, 0), (0, 1, 0), (0, 0, 1)], out); cnt += 1
      if n % 2 == 0 and (n // 2) % 2 == 0 and n // 2 >= 4:
          m = n // 2
          emit_group(f"A{m}", (m, 2), [(1, 0), (m - 1, 0), (0, 1), (m // 2, 0)], out)
          emit_group(f"B{m}", (m, 2), [(1, 0), (m - 1, 0), (0, 1), (m // 2, 1)], out); cnt += 2
  if N0 <= 8 <= N1:
      emit_group("K4xK2", (2, 2, 2), [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)], out)
      emit_group("K44", (2, 2, 2), [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)], out); cnt += 2
  if N0 <= 16 <= N1:
      emit_group("Q4", (2, 2, 2, 2), [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)], out); cnt += 1
  sys.stderr.write(f"graphs {cnt}\n")

if __name__ == "__main__":
  main()

===== FILE code/deg4/check_lemmas.py =====
#!/usr/bin/env python3
r"""Check the lemmas of the degree-4 abelian GD proof (type (i), Fable's contact argument) on every lattice
quotient Z^2/L of index n in [N0,N1] (degree 4) and every geodesic from 0 (Lane D, 27 Nov 2026).
For each geodesic P (lifted to a staircase S, normalised to north-east by reflecting coordinates):
 (1) S is monotone (lift of a geodesic);
 (2) every contact (s_i + d = s_j + lam, lam in L \ 0, |d|_inf = 1) has diagonal d and |i - j| <= 2;
 (3) if a contact exists and L >= 3, then every contact lam is in {±(1,-2), ±(1,-3), ±(2,-1), ±(3,-1)}, and
     S = H^p V H^q (lam = ±(1,-2)), H^p VV H^q (±(1,-3)), V^p H V^q (±(2,-1)), V^p HH V^q (±(3,-1));
 (4) with no contact, the collar N(S) = {x : dist_inf(x, S) = 1} is grid-connected and misses S + L.
"""
import sys
from gen4 import lattices, canon, contains  # noqa
N0, N1 = int(sys.argv[1]), int(sys.argv[2])
D8 = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
bad = 0; ngeo = 0; ncontact = 0
def shape_ok(steps, kind):
    # steps: list of 'H'/'V'; kind: ('V',1) means exactly one maximal V-run of length 1 etc.
    s = "".join(steps); letter, k = kind
    other = 'H' if letter == 'V' else 'V'
    runs = [r for r in s.split(other) if r]
    return s.count(letter) == k and len(runs) == 1
for n in range(N0, N1 + 1):
    for Lt in lattices(n):
        if canon(Lt) != Lt: continue
        if any(contains(Lt, x, y) for (x, y) in [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]): continue
        p, q, r = Lt
        def idx(x, y):
            k = y // r; x -= k * q; y -= k * r
            return (x % p) + p * y
        # BFS from 0
        dist = {0: 0}; frontier = [(0, 0)]; pos = {0: (0, 0)}
        while frontier:
            nf = []
            for (x, y) in frontier:
                for (dx, dy) in STEPS:
                    v = idx(x + dx, y + dy)
                    if v not in dist:
                        dist[v] = dist[idx(x, y)] + 1; pos[v] = (x + dx, y + dy); nf.append((x + dx, y + dy))
            frontier = nf
        assert len(dist) == n
        def check(S):
            global bad, ngeo, ncontact
            ngeo += 1
            L = len(S) - 1
            st = [(S[i+1][0]-S[i][0], S[i+1][1]-S[i][1]) for i in range(L)]
            sx = 1 if all(dx >= 0 for dx, dy in st) else (-1 if all(dx <= 0 for dx, dy in st) else 0)
            sy = 1 if all(dy >= 0 for dx, dy in st) else (-1 if all(dy <= 0 for dx, dy in st) else 0)
            if sx == 0 or sy == 0: bad += 1; print("NONMONO", Lt, S); return
            T = [(sx * x, sy * y) for (x, y) in S]
            inL = lambda x, y: contains(Lt, sx * x, sy * y)
            contacts = []
            for i in range(L + 1):
                for d in D8:
                    rx, ry = T[i][0] + d[0], T[i][1] + d[1]
                    for j in range(L + 1):
                        lx, ly = rx - T[j][0], ry - T[j][1]
                        if (lx, ly) != (0, 0) and inL(lx, ly):
                            contacts.append((i, j, d, (lx, ly)))
            for (i, j, d, lam) in contacts:
                if abs(d[0]) + abs(d[1]) == 1 or abs(i - j) > 2:
                    bad += 1; print("CONTACT2", Lt, T, i, j, d, lam); return
            steps = ['H' if dy == 0 else 'V' for dx, dy in [(T[i+1][0]-T[i][0], T[i+1][1]-T[i][1]) for i in range(L)]]
            if contacts:
                ncontact += 1
                if L >= 3:
                    lams = set(c[3] for c in contacts)
                    allowed = {(1, -2): ('V', 1), (-1, 2): ('V', 1), (1, -3): ('V', 2), (-1, 3): ('V', 2),
                               (2, -1): ('H', 1), (-2, 1): ('H', 1), (3, -1): ('H', 2), (-3, 1): ('H', 2)}
                    for lam in lams:
                        if lam not in allowed or not shape_ok(steps, allowed[lam]):
                            bad += 1; print("CONTACT3", Lt, T, steps, sorted(lams)); return
            else:
                Sset = set(T)
                coll = set((x + d[0], y + d[1]) for (x, y) in T for d in D8) - Sset
                for (x, y) in coll:
                    for (sx2, sy2) in T:
                        if inL(x - sx2, y - sy2): bad += 1; print("COLLAR", Lt, T); return
                # grid-connected
                start = next(iter(coll)); seen = {start}; stack = [start]
                while stack:
                    (x, y) = stack.pop()
                    for (dx, dy) in STEPS:
                        w = (x + dx, y + dy)
                        if w in coll and w not in seen: seen.add(w); stack.append(w)
                if len(seen) != len(coll): bad += 1; print("COLLARCONN", Lt, T); return
        def dfs(v, S):
            check(S)
            x, y = S[-1]
            for (dx, dy) in STEPS:
                w = idx(x + dx, y + dy)
                if dist[w] == dist[v] + 1: dfs(w, S + [(x + dx, y + dy)])
        dfs(0, [(0, 0)])
    print(n, "geodesics", ngeo, "with contact", ncontact, "bad", bad, flush=True)
sys.exit(1 if bad else 0)

===== FILE code/deg4/geobig.c =====
// Geodesic Deletion check for large sparse VT graphs (Lane D, 27 Nov 2026). Input: cvt lines (see ftbig.c), or
// FMT=adj "id n d nbrs...". Every geodesic is the image of one starting at vertex 0 (vertex-transitivity), so DFS over
// all geodesics from 0 (each prefix is a geodesic) and test that G - V(P) is connected (BFS). Graphs whose geodesic
// count from 0 (sum of shortest-path counts sigma(0,v)) exceeds CAP are reported as SKIP (not checked).
// Output: "VIOLATION id path..." / "SKIP id count"; summary on stderr. Usage: geobig [CAP]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, d, *nb, *dist, *rem, *mark, *q, *path, stamp; static long ngeo; static int viol, vlen, *vpath;
static int connected_rest(int len){
  int start=-1; for(int k=0;k<len&&start<0;k++) for(int j=0;j<d;j++){ int w=nb[path[k]*d+j]; if(!rem[w]){ start=w; break; } }
  if(start<0) return (n-len)==0 ? 2 : 0;
  stamp++; int h=0,t=0; q[t++]=start; mark[start]=stamp;
  while(h<t){ int v=q[h++]; for(int j=0;j<d;j++){ int w=nb[v*d+j]; if(!rem[w] && mark[w]!=stamp){ mark[w]=stamp; q[t++]=w; } } }
  return t==n-len;
}
static void dfs(int last,int len){
  ngeo++;
  int c=connected_rest(len);
  if(c!=1 && !viol){ viol=c==2?2:1; vlen=len; memcpy(vpath,path,sizeof(int)*len); return; }
  for(int j=0;j<d;j++){ int w=nb[last*d+j]; if(dist[w]==dist[last]+1){ path[len]=w; rem[w]=1; dfs(w,len+1); rem[w]=0; if(viol) return; } }
}
int main(int argc,char**argv){
  double CAP=argc>1?atof(argv[1]):2e6; int adjfmt=getenv("FMT")&&!strcmp(getenv("FMT"),"adj");
  char*line=0; size_t cap=0; char id[64]; long ngr=0, nskip=0, nviol=0, nrej=0; double tot=0;
  while(getline(&line,&cap,stdin)>0){
    char*s=line; int off;
    if(adjfmt){ if(sscanf(s,"%63s %d %d%n",id,&n,&d,&off)<3) continue; s+=off; }
    else { if(sscanf(s,"%63s %d%n",id,&n,&off)<2) continue; char*colon=strchr(s,':'); if(!colon) continue; s=colon+1; d=3; }
    nb=realloc(nb,sizeof(int)*n*d); dist=realloc(dist,sizeof(int)*n); rem=realloc(rem,sizeof(int)*n); mark=realloc(mark,sizeof(int)*n);
    q=realloc(q,sizeof(int)*n); path=realloc(path,sizeof(int)*n); vpath=realloc(vpath,sizeof(int)*n);
    int bad=0; for(int i=0;i<n*d;i++){ if(sscanf(s,"%d%n",&nb[i],&off)<1){ bad=1; break; } s+=off; }
    if(bad){ fprintf(stderr,"bad line %s\n",id); nrej++; continue; }
    double *sig=malloc(sizeof(double)*n); for(int i=0;i<n;i++){ dist[i]=-1; sig[i]=0; rem[i]=0; mark[i]=0; }
    int h=0,t=0; q[t++]=0; dist[0]=0; sig[0]=1;
    while(h<t){ int v=q[h++]; for(int j=0;j<d;j++){ int w=nb[v*d+j]; if(dist[w]<0){ dist[w]=dist[v]+1; q[t++]=w; } if(dist[w]==dist[v]+1) sig[w]+=sig[v]; } }
    double cnt=0; for(int i=0;i<n;i++) cnt+=sig[i]; free(sig);
    if(t!=n){ fprintf(stderr,"disconnected %s\n",id); nrej++; continue; }
    ngr++;
    if(cnt>CAP){ nskip++; printf("SKIP %s %.3g\n",id,cnt); fflush(stdout); continue; }
    ngeo=0; viol=0; stamp=0; path[0]=0; rem[0]=1; dfs(0,1); rem[0]=0; tot+=ngeo;
    if(viol){ nviol++; printf("VIOLATION %s type=%d path=",id,viol); for(int i=0;i<vlen;i++) printf("%d ",vpath[i]); printf("\n"); fflush(stdout); }
  }
  fprintf(stderr,"graphs=%ld checked=%ld skipped=%ld geodesics_from_0=%.0f violations=%ld\n",ngr,ngr-nskip,nskip,tot,nviol);
  if(nrej) fprintf(stderr,"rejected_inputs=%ld\n",nrej);
  return (nviol||nrej) ? 1 : 0;
}

===== FILE code/deg4/brute4.py =====
#!/usr/bin/env python3
"""Independent check of gen4.py's coverage: for each n <= N, all abelian groups (invariant factors), all symmetric
generating 4-subsets S; compare the set of isomorphism classes (pynauty certificates) with gen4.py's output."""
import sys, itertools, subprocess, pynauty
N = int(sys.argv[1])
def inv_factors(n):
    # all lists m1 | m2 | ... with product n, m1 >= 2
    res = []
    def rec(rem, prev, cur):
        if rem == 1: res.append(cur[:]); return
        for m in range(2, rem + 1):
            if rem % m == 0 and (prev is None or m % prev == 0):
                # remaining product must be divisible structure: next factors multiples of m
                cur.append(m); rec(rem // m, m, cur); cur.pop()
    rec(n, None, [])
    return [r for r in res if all(r[i+1] % r[i] == 0 for i in range(len(r)-1))]
def cert(n, adj):
    g = pynauty.Graph(n, adjacency_dict={v: list(adj[v]) for v in range(n)})
    return pynauty.certificate(g)
def classes_brute(n):
    out = set()
    for mods in inv_factors(n):
        elems = list(itertools.product(*[range(m) for m in mods])); ix = {e: i for i, e in enumerate(elems)}
        add = lambda x, y: tuple((x[i] + y[i]) % mods[i] for i in range(len(mods)))
        neg = lambda x: tuple((-x[i]) % mods[i] for i in range(len(mods)))
        zero = tuple(0 for _ in mods)
        nz = [e for e in elems if e != zero]
        # symmetric 4-sets: unions of inverse-classes
        cls = []; seen = set()
        for e in nz:
            if e in seen: continue
            c = frozenset([e, neg(e)]); seen |= c; cls.append(c)
        for k in range(1, 5):
            for combo in itertools.combinations(cls, k):
                S = frozenset().union(*combo)
                if len(S) != 4: continue
                adj = [set(ix[add(e, s)] for s in S) for e in elems]
                # connected?
                seenv = {0}; st = [0]
                while st:
                    v = st.pop()
                    for w in adj[v]:
                        if w not in seenv: seenv.add(w); st.append(w)
                if len(seenv) != n: continue
                out.add(cert(n, adj))
    return out
def classes_gen(n):
    txt = subprocess.run([sys.executable, "gen4.py", str(n), str(n)], capture_output=True, text=True).stdout
    out = set()
    for line in txt.split("\n"):
        if not line: continue
        f = line.split(); m, d = int(f[1]), int(f[2]); nb = list(map(int, f[3:]))
        if m != n: continue
        adj = [set(nb[v*d:(v+1)*d]) for v in range(m)]
        out.add(cert(m, adj))
    return out
for n in range(5, N + 1):
    b, g = classes_brute(n), classes_gen(n)
    print(n, len(b), len(g), "OK" if b == g else ("MISSING %d EXTRA %d" % (len(b - g), len(g - b))), flush=True)

===== FILE code/deg4/geobig_5_60.summary =====
graphs=785 checked=785 skipped=0 geodesics_from_0=839149 violations=0

===== FILE code/deg4/geobig_61_200.out =====
SKIP L56_2_2 1.07e+09
SKIP L112_55_1 1.07e+09
SKIP L57_2_2 1.07e+09
SKIP L58_2_2 2.15e+09
SKIP L116_57_1 2.15e+09
SKIP L59_2_2 2.15e+09
SKIP L60_2_2 4.29e+09
SKIP L120_59_1 4.29e+09
SKIP L61_2_2 4.29e+09
SKIP L62_2_2 8.59e+09
SKIP L124_61_1 8.59e+09
SKIP L63_2_2 8.59e+09
SKIP L64_2_2 1.72e+10
SKIP L128_63_1 1.72e+10
SKIP L65_2_2 1.72e+10
SKIP L66_2_2 3.44e+10
SKIP L132_65_1 3.44e+10
SKIP L67_2_2 3.44e+10
SKIP L68_2_2 6.87e+10
SKIP L136_67_1 6.87e+10
SKIP L69_2_2 6.87e+10
SKIP L70_2_2 1.37e+11
SKIP L140_69_1 1.37e+11
SKIP L71_2_2 1.37e+11
SKIP L72_2_2 2.75e+11
SKIP L144_71_1 2.75e+11
SKIP L73_2_2 2.75e+11
SKIP L74_2_2 5.5e+11
SKIP L148_73_1 5.5e+11
SKIP L75_2_2 5.5e+11
SKIP L76_2_2 1.1e+12
SKIP L152_75_1 1.1e+12
SKIP L77_2_2 1.1e+12
SKIP L78_2_2 2.2e+12
SKIP L156_77_1 2.2e+12
SKIP L79_2_2 2.2e+12
SKIP L80_2_2 4.4e+12
SKIP L160_79_1 4.4e+12
SKIP L81_2_2 4.4e+12
SKIP L82_2_2 8.8e+12
SKIP L164_81_1 8.8e+12
SKIP L83_2_2 8.8e+12
SKIP L56_3_3 1.07e+09
SKIP L84_2_2 1.76e+13
SKIP L168_55_1 1.07e+09
SKIP L168_83_1 1.76e+13
SKIP L85_2_2 1.76e+13
SKIP L57_3_3 1.07e+09
SKIP L171_56_1 1.07e+09
SKIP L86_2_2 3.52e+13
SKIP L172_85_1 3.52e+13
SKIP L58_3_3 2.15e+09
SKIP L87_2_2 3.52e+13
SKIP L174_59_1 2.15e+09
SKIP L88_2_2 7.04e+13
SKIP L176_87_1 7.04e+13
SKIP L59_3_3 2.15e+09
SKIP L177_58_1 2.15e+09
SKIP L89_2_2 7.04e+13
SKIP L60_3_3 4.29e+09
SKIP L90_2_2 1.41e+14
SKIP L180_59_1 4.29e+09
SKIP L180_89_1 1.41e+14
SKIP L91_2_2 1.41e+14
SKIP L61_3_3 4.29e+09
SKIP L183_62_1 4.29e+09
SKIP L92_2_2 2.81e+14
SKIP L184_91_1 2.81e+14
SKIP L62_3_3 8.59e+09
SKIP L93_2_2 2.81e+14
SKIP L186_61_1 8.59e+09
SKIP L94_2_2 5.63e+14
SKIP L188_93_1 5.63e+14
SKIP L63_3_3 8.59e+09
SKIP L189_62_1 8.59e+09
SKIP L95_2_2 5.63e+14
SKIP L64_3_3 1.72e+10
SKIP L96_2_2 1.13e+15
SKIP L192_65_1 1.72e+10
SKIP L192_95_1 1.13e+15
SKIP L97_2_2 1.13e+15
SKIP L65_3_3 1.72e+10
SKIP L195_64_1 1.72e+10
SKIP L98_2_2 2.25e+15
SKIP L196_97_1 2.25e+15
SKIP L66_3_3 3.44e+10
SKIP L99_2_2 2.25e+15
SKIP L198_65_1 3.44e+10
SKIP L100_2_2 4.5e+15
SKIP L200_99_1 4.5e+15

===== FILE code/deg4/geobig_61_200.summary =====
graphs=7720 checked=7630 skipped=90 geodesics_from_0=8693512938 violations=0

===== FILE code/deg4/lemmas_5_40.out =====
5 geodesics 5 with contact 4 bad 0
6 geodesics 14 with contact 10 bad 0
7 geodesics 25 with contact 18 bad 0
8 geodesics 70 with contact 40 bad 0
9 geodesics 109 with contact 48 bad 0
10 geodesics 172 with contact 76 bad 0
11 geodesics 208 with contact 90 bad 0
12 geodesics 393 with contact 116 bad 0
13 geodesics 458 with contact 134 bad 0
14 geodesics 578 with contact 164 bad 0
15 geodesics 756 with contact 190 bad 0
16 geodesics 1146 with contact 230 bad 0
17 geodesics 1272 with contact 256 bad 0
18 geodesics 1681 with contact 302 bad 0
19 geodesics 1847 with contact 344 bad 0
20 geodesics 2590 with contact 394 bad 0
21 geodesics 2986 with contact 436 bad 0
22 geodesics 3481 with contact 502 bad 0
23 geodesics 3758 with contact 556 bad 0
24 geodesics 5385 with contact 626 bad 0
25 geodesics 5895 with contact 688 bad 0
26 geodesics 6804 with contact 768 bad 0
27 geodesics 7560 with contact 844 bad 0
28 geodesics 9756 with contact 938 bad 0
29 geodesics 10339 with contact 1014 bad 0
30 geodesics 12651 with contact 1120 bad 0
31 geodesics 13356 with contact 1222 bad 0
32 geodesics 17253 with contact 1332 bad 0
33 geodesics 18547 with contact 1434 bad 0
34 geodesics 21009 with contact 1570 bad 0
35 geodesics 22511 with contact 1690 bad 0
36 geodesics 30398 with contact 1830 bad 0
37 geodesics 31643 with contact 1962 bad 0
38 geodesics 35574 with contact 2118 bad 0
39 geodesics 37822 with contact 2270 bad 0
40 geodesics 50413 with contact 2444 bad 0

===== FILE code/deg4/lemmas_41_64.out =====
41 geodesics 1628 with contact 152 bad 0
42 geodesics 10868 with contact 344 bad 0
43 geodesics 12738 with contact 532 bad 0
44 geodesics 33561 with contact 728 bad 0
45 geodesics 38336 with contact 916 bad 0
46 geodesics 50172 with contact 1148 bad 0
47 geodesics 52623 with contact 1360 bad 0
48 geodesics 96166 with contact 1596 bad 0
49 geodesics 99576 with contact 1824 bad 0
50 geodesics 122287 with contact 2082 bad 0
51 geodesics 128511 with contact 2336 bad 0
52 geodesics 201792 with contact 2616 bad 0
53 geodesics 205457 with contact 2870 bad 0
54 geodesics 251497 with contact 3174 bad 0
55 geodesics 257307 with contact 3474 bad 0
56 geodesics 400997 with contact 3782 bad 0
57 geodesics 410945 with contact 4082 bad 0
58 geodesics 484682 with contact 4436 bad 0
59 geodesics 489882 with contact 4766 bad 0
60 geodesics 779080 with contact 5124 bad 0
61 geodesics 785169 with contact 5474 bad 0
62 geodesics 926231 with contact 5860 bad 0
63 geodesics 945208 with contact 6242 bad 0
64 geodesics 1489516 with contact 6654 bad 0

===== FILE attach/upstream-stmt-334-gillibert-geodesic-deletion.lean =====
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

===== FILE attach/upstream-stmt-339-gillibert-fair-traversal.lean =====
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

===== FILE attach/novelty-search-notes-theorem4.md =====
## 6. Degree-4 Geodesic Deletion (`GD-DEG4.md`, Theorem 4), checked 27 Nov 2026, about 21:20 UTC

Claim: Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group (circulants C_n(a, b),
2-generated tori Z²/Λ, C_m □ C_4, Möbius ladder □ K_2, K_{4,4}, K_4 □ K_2, Q_4). Sections 1–5 above were not repeated.
Load was 14–40 during the search, so one Aside session was run (rule 20) after the direct routes failed.

### Recency (since section 1–2)

- **Gillibert repo**: unchanged since 2026-11-27 14:55 UTC (same 7 commits, PRs #1 and #2 only, 0 issues, no forks).
- **Left to Solve**: the only Gillibert-related PRs are the statements #334, #337 and #339 (all merged) and our #5576. No
  proof or partial-result PR for `gillibert-geodesic-deletion`.
- **Zenodo** ("geodesic deletion", Gillibert, VT + geodesic, circulant + geodesic): only our records 10.5281/zenodo.24598314
  and 10.5281/zenodo.24605478 (Kao, 27 Nov, FT-abelian and products, v1.0.0). Neither mentions degree 4 for GD.
- **GitHub** (repos, code, PRs): only our koolkao/gillibert-fair-traversal-abelian.
- **ProofAtlas**: the sitemap still has 752 URLs; nothing on Gillibert, circulants or geodesic deletion.
- **arXiv** (API, 14 queries: "geodesic deletion"; circulant + geodesic + connected; double loop + shortest path;
  geodesic-transitive circulant; path separable + torus; shortest path separator; non-separating + shortest path; isometric
  path + separator; 4-regular circulant + connectivity; Gillibert; and others): nothing on deleting a geodesic. 2026 hits
  are unrelated (e.g. arXiv:2610.41820, Alon–Tarsi number of 4-regular circulants).

### Literature on the ingredients

| Ingredient of Theorem 4 | Status | Credit |
|---|---|---|
| C_n(a, b) ≅ Z²/Λ with the grid adjacency, d(0, π v) = min_{λ∈Λ} ‖v − λ‖₁ | **known, standard** | Plane tessellation / L-shaped tile model: Wong–Coppersmith, J. ACM 21 (1974) 392–402, doi:10.1145/321832.321838; Fiol–Yebra–Alegre–Valero, IEEE Trans. Comput. C-36 (1987) 702–713, doi:10.1109/TC.1987.1676963 (both as described in the Bermond–Comellas–Hsu survey, held and read, §3 and Fig. 2). The distance formula as stated is eq. (17) of Gan–Mokhtar–Zhou (held, read), attributed to Žerovnik–Pisanski, J. Algorithms 14 (1993) 226–243, doi:10.1006/jagm.1993.1011. For non-cyclic 2-generated groups (Smith normal form of Λ): Fiol, Discrete Math. 141 (1995) 123–134, doi:10.1016/0012-365x(94)00361-l (not read). |
| Lifts of geodesics are monotone staircases; a geodesic word has no generator with its inverse | folklore | Implicit in minimum distance diagrams (Sabariego–Santos 2009, held, read §1–2, and the survey). |
| Case I collar lemma: the 8-neighbour collar N(T) of a staircase T is grid-connected | **known in substance** | Special case of the border-connectedness theorem of digital topology (Kong–Rosenfeld, CVGIP 48 (1989) 357–393, doi:10.1016/0734-189x(89)90147-3, Thm 6.1, held, read): in the (4,8) picture with black = Z² ∖ T (one 4-component, since a staircase has no holes) and white = T, N(T) is the border of the black component with respect to T, hence connected. Original: Rosenfeld, Inform. Control 26 (1974) 24–33, doi:10.1016/s0019-9958(74)90696-2 (not read). Our direct proof is self-contained; cite Rosenfeld as the known form. |
| Case I rerouting (Z² ∖ (S + Λ) connected) and the contact table; Case II (contacts force C_n(1, 2) or C_n(1, 3), explicit check) | **new as far as searched** | Nothing found on removing a lifted path's periodic translates, or on "contacts". It is a discrete form of "an arc does not separate the torus"; no combinatorial statement of that for grid tori was found. |
| 4-connectivity for L ≤ 2 | known | Watkins 1970 (in section 3 above); for circulants also Boesch–Tindell, J. Graph Theory 8 (1984) 487–499, doi:10.1002/jgt.3190080406 (not read; cited by the survey). |
| Types (ii), (iii) via Theorem 2 (products) and Möbius-ladder geodesics | ours (Theorem 2) + elementary | Theorem 2 is ours (sections 3–4). K_{4,4}: diameter 2. |

Related topics that do **not** contain the result:

- **Fault tolerance of double-loop networks** (Bermond–Comellas–Hsu §3: Escudero–Fàbrega–Morillo, Ars Combin. 25A (1988)
  187–198; Hu et al.; Erdős–Hsu) treats one failed node (diameter grows by ≤ 1) and fault-tolerant routings. Restricted,
  super and extra connectivity results for circulants concern deleting a bounded number of vertices. A geodesic of
  C_n(a, b) can have about √(n/2) vertices, so none of these cover it beyond short geodesics.
- **Edge-forwarding and optical indices of 4-regular circulants** (Gan–Mokhtar–Zhou, J. Discrete Algorithms 35 (2015)
  27–39, doi:10.1016/j.jda.2015.09.002, arXiv:1405.6848) use the same lattice and shortest-path routings, but study edge
  load, not deletion.
- **Geodesic-transitive circulants** (e.g. Jin–Liu–Wang, Finite 2-geodesic transitive abelian Cayley graphs, Graphs
  Combin. 32 (2016) 713–720, doi:10.1007/s00373-015-1601-y): a symmetry condition on geodesics. Unrelated to deletion.
- **Path separators** (Diot–Gavoille, Path separability of graphs, FAW 2010, LNCS 6213, 262–273,
  doi:10.1007/978-3-642-14553-7_25; Thorup's planar 3-path separators): GD says that no single geodesic is a vertex
  separator. These papers ask for *balanced* separators made of k geodesics and do not treat tori or circulants. No
  statement was found that a grid torus or circulant has no 1-geodesic separator.
- **Lovász path-removal and non-separating paths** (section 3) ask for the existence of one good path, not every geodesic.

### Verdict

**NOVEL AS FAR AS SEARCHED.** Known ingredients to credit: the lattice / L-shaped-tile model of double-loop networks
(Wong–Coppersmith 1974; Fiol et al. 1987; distance formula as in Žerovnik–Pisanski 1993), Rosenfeld's border theorem for the
Case I collar (Kong–Rosenfeld 1989, Thm 6.1), Watkins 1970 / Boesch–Tindell 1984 for 4-connectivity, and our own
Theorem 2 for types (ii) and (iii). The contact analysis, Case II, and the complete degree-4 classification argument
were not found anywhere. The tori C_m □ C_n part was already covered by our Theorem 2 (section 4).

Caveat: Wong–Coppersmith, Fiol et al. 1987, Hwang's 2001 survey, Žerovnik–Pisanski, Boesch–Tindell, Fiol 1995 and
Rosenfeld 1974 were not read; their content above comes from the Bermond–Comellas–Hsu survey, Gan–Mokhtar–Zhou and
Crossref. They are listed in `PAPERS-REQUESTED.md` and `papers-wanted.html` (section `gd-deg4-2026-11-27`).

### Files read and held (anatomy-research commit 7c81c08)

- `papers/cayley-graphs/bermond1995-distributed-loop-computer-networks-survey.pdf`: HAL hal-03013440 (via Aside), scanned; OCR'd.
- `papers/cayley-graphs/gan2015-forwarding-optical-indices-4-regular-circulant.pdf`: arXiv:1405.6848v2.
- `papers/cayley-graphs/sabariego2009-triple-loop-networks-minimum-distance-diagrams.pdf`: arXiv:0705.3631v1.
- Already held: `papers/digital-topology/kong1989-digital-topology-introduction-survey.pdf` (Thm 6.1).

