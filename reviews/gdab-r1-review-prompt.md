Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

You are a skeptical independent referee. (A) GD-ABELIAN.md claims Gillibert's Geodesic Deletion conjecture (statement: stmt-334.lean) holds for every connected Cayley graph of a finite abelian group, all degrees: method = delete the geodesic one end vertex at a time, reduce to connectivity of off-path neighbours via a small graph on the generators; Theorem 5 (degree >= 5: counting for degree >= 8, algebra for 5-7 with one exceptional case at degree 5); a new degree-4 proof; degrees 2-3; remarks on infinite groups (degree 5 fails for Z x Z2; degree >= 6 works) and Theorem 5' (any group, S conjugation-closed, |S| >= 8). Check every step, especially the peeling reduction (is connectivity of the remaining graph after deleting the whole geodesic really implied?), the exceptional degree-5 case, small orders and degenerate generating sets (involutions, repeated elements, S containing elements of order 2). (B) FT-DIHEDRAL.md claims Fair Traversal (stmt-339.lean) for every Cayley graph of a generalized dihedral group Dih(A) and (corollary) generalized dicyclic groups. Check the proof and the corollary's claim that the Cayley graphs coincide. (C) main-statement.lean: is main_abelian_cayley exactly the #334 statement plus an abelian-labelling hypothesis (no other weakening)? Verdict per item: CORRECT / FIXABLE GAP / WRONG. Known results? References only if sure.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE work/reviews/gdab/GD-ABELIAN.md =====
# Geodesic Deletion for all Cayley graphs of finite abelian groups (Lane D run 6, 27 Nov 2026, draft)

Separate from `FT-ABELIAN.md` and `GD-DEG4.md` (both under independent review; not edited). Degree 4 is
`GD-DEG4.md` Theorem 4; this note does every other degree, so together they give GD for every connected Cayley
graph of a finite abelian group. The degree ≥ 5 proof below is new and short: an induction that deletes the path
one end vertex at a time, plus a statement about the neighbourhood of one vertex.

Conjecture (Gillibert, Left to Solve `gillibert-geodesic-deletion`, statement #334): G finite, connected,
vertex-transitive, |V| ≥ 3 ⇒ for every geodesic P (one-vertex geodesics included), G − V(P) is connected
(in particular nonempty).

Setting. A abelian (written additively), S ⊆ A \ {0} finite, S = −S, ⟨S⟩ = A, G = Cay(A, S): x ~ y iff y − x ∈ S.
d = |S|. Translations x ↦ x + g are automorphisms, so G is vertex-transitive.

**Theorem 5.** If A is finite and d ≥ 5, then for every geodesic P of G, G − V(P) is connected and nonempty.
(For d ≥ 6 the proof works verbatim for infinite A; for d = 5 finiteness is needed, see the remark after Lemma 4.)

**Corollary 6.** Gillibert's Geodesic Deletion conjecture holds for every connected Cayley graph of a finite
abelian group with at least 3 vertices.

## Lemma 1 (peeling one end; any connected graph)

Let P = (x_0, …, x_L), L ≥ 1, be a geodesic of a connected graph G, T = V(P), T′ = T \ {x_L} (the vertex set of
the geodesic (x_0, …, x_{L−1})). If G − T′ is connected, N(x_L) \ T ≠ ∅, and N(x_L) \ T lies in one component of
G − T, then G − T is connected and nonempty.

*Proof.* Let y, z ∈ V \ T and let W be a walk
from y to z in G − T′. If W avoids x_L it lies in G − T. Otherwise let y′ be the vertex just before the first
visit of W to x_L and z′ the vertex just after the last visit. Both are neighbours of x_L that are not in T′ and are
not x_L, so they lie in N(x_L) \ T. The part of W from y to y′ and the part from z′ to z avoid T, and y′, z′ are
joined in G − T by hypothesis. ∎

## Lemma 2 (two-step routes at the start of a geodesic)

Let Q = (z_0 = 0, z_1, …, z_L), L ≥ 1, be a geodesic of G starting at 0, with letters q_i = z_i − z_{i−1} ∈ S, and
r = q_1 + q_2 when L ≥ 2. Put T = V(Q) and V = S \ {q_1}.

(a) V = N(0) \ T, and the only vertices of T at distance ≤ 2 from 0 are 0, q_1 and (if L ≥ 2) r, because
d(0, z_m) = m.
(b) If s, t ∈ V, t ∉ {s, −s}, and s + t ∉ {q_1, r}, then s, s + t, t is a walk in G − T (s + t is a neighbour of s
and of t, is ≠ 0, and is at distance ≤ 2 from 0).
(c) Geodesic facts used below: q_1, q_2 ∈ S; r ∉ S ∪ {0} (d(0, r) = 2); S = −S.

Call {s, t} ⊆ V (s ≠ t) *blocked* if t = −s, or s + t = q_1, or (L ≥ 2 and) s + t = r. For fixed s, each of
the three conditions determines t, so s has at most 3 blocked partners (at most 2 if L = 1). Let Γ be the graph
on V whose edges are the unblocked pairs. By (b), each component of Γ lies inside one component of G − T.

## Lemma 3 (Γ is connected, with one exception)

(For d ≥ 8 no case analysis is needed: the first paragraph of the proof already gives a contradiction.)

If d ≥ 5, then Γ is connected, except when d = 5, L = 1, q_1 = c is an involution and S = {c, ±a, ±(a + c)}.

*Proof.* Suppose V = X ⊔ Y with X, Y ≠ ∅ and every pair {x, y} (x ∈ X, y ∈ Y) blocked; say |X| ≤ |Y|. Each x ∈ X
has ≥ |Y| blocked partners, so |Y| ≤ 3 (≤ 2 if L = 1) and |V| = d − 1 ≤ 6 (≤ 4 if L = 1). Hence d ≤ 7, and d = 5
if L = 1. For s ∈ V the possible blocked partners are −s, q_1 − s and r − s.

*d = 7* (|X| = |Y| = 3, L ≥ 2). Every vertex has exactly 3 blocked partners, all on the other side. So no s ∈ V is
an involution and −s ∈ V is on the other side of s; thus V = −V, and since S = −S, q_1 = −q_1. Also q_1 − s is on
the other side of s. So τ(s) = −(q_1 − s) = s + q_1 maps X into X. τ is an involution of X (2q_1 = 0) without fixed
points (q_1 ≠ 0), impossible on the 3-element set X.

*d = 6* (|X| = 2, |Y| = 3, L ≥ 2). For each x ∈ X its three blocked partners are distinct and equal Y:
Y = {−x, q_1 − x, r − x}. Let X = {x, x′}. Then −x is a blocked partner of x′ other than −x′, so −x = q_1 − x′ or −x = r − x′, i.e. x′ = x + q_1 or
x′ = x + r.
- x′ = x + q_1: comparing {−x′, q_1 − x′, r − x′} = {−x − q_1, −x, r − x − q_1} with Y gives
  {−x − q_1, r − x − q_1} = {q_1 − x, r − x}. If −x − q_1 = r − x then r = −q_1 ∈ S, contradicting (c);
  otherwise r − x − q_1 = r − x, so q_1 = 0.
- x′ = x + r: {−x − r, q_1 − r − x, −x} = Y gives {−x − r, q_1 − r − x} = {q_1 − x, r − x}. If −x − r = q_1 − x
  then r = −q_1 ∈ S; otherwise q_1 − r − x = q_1 − x, so r = 0. Both contradict (c).

*d = 5, L ≥ 2*, (|X|, |Y|) = (1, 3). Then V = {x, −x, u, w} with u = q_1 − x, w = r − x, four distinct
elements. Now q_2 ∈ S = {q_1, x, −x, u, w}. q_2 = x gives w = q_1 ∉ V; q_2 = −x gives r = u ∈ S; q_2 = w gives
x = q_1 ∉ V. So q_2 ∈ {q_1, u}.
- q_1 an involution: q_2 = q_1 gives r = 0; q_2 = u gives r = 2q_1 − x = −x ∈ S.
- q_1 not an involution: −q_1 ∈ V. −q_1 = x or −x would put q_1 in V. If −q_1 = w then u = q_1 − x = −r, so
  r = −u ∈ S. If −q_1 = u then x = 2q_1, and q_2 = q_1 gives r = 2q_1 = x ∈ S, q_2 = u = −q_1 gives r = 0.
All cases contradict (c).

*d = 5, L ≥ 2*, (|X|, |Y|) = (2, 2). Each vertex has ≥ 2 blocked partners on the other side.
- If q_1 is not an involution, −q_1 ∈ V. −q_1 needs two distinct blocked partners in V and its candidate
  −(−q_1) = q_1 is not in V, so its blocked partners are 2q_1 and r + q_1: they are distinct, both in V and on the
  other side. Let v be the fourth element of V (on the side of −q_1). Then
  q_2 ∈ S = {q_1, −q_1, 2q_1, r + q_1, v}: q_2 = q_1 gives r = 2q_1 ∈ S; q_2 = −q_1 gives r = 0; q_2 = r + q_1 gives
  2q_1 = 0, contradicting that q_1 is not an involution. If q_2 = v: v needs a blocked partner 2q_1, so v ∈ {−2q_1, −q_1, r − 2q_1}; v = −2q_1 gives r = −q_1 ∈ S,
  v = −q_1 is excluded, v = r − 2q_1 = q_2 − q_1 gives q_1 = 0. If q_2 = 2q_1: r = 3q_1, the other side is
  {2q_1, 4q_1}; v blocked with 2q_1 forces v = −2q_1 (the other candidates are −q_1, q_1), and v blocked with
  4q_1 forces v ∈ {−4q_1, −3q_1, −q_1}, giving 2q_1 = 0 or q_1 = 0.
- If q_1 is an involution: q_2 ∈ V (q_2 = q_1 would give r = 0). The blocked partners of q_2 are among −q_2 and
  q_1 − q_2 (its third candidate r − q_2 = q_1 is not in V), so q_1 − q_2 ∈ V ⊆ S. Then q_2 − q_1 ∈ S, and
  q_2 − q_1 = q_2 + q_1 = r, contradicting (c).

*d = 5, L = 1* ((|X|, |Y|) = (2, 2), only two kinds of blocking). Each s ∈ V has exactly the two blocked partners
−s and q_1 − s, both in V and on the other side. So V has no involution and V = −V; hence q_1 = −q_1 =: c and
V = {±a, ±b}. The partner c − a of a differs from a (partners are distinct from s) and from −a (c ≠ 0), so
c − a = ±b, i.e. b = ±(a − c) = ±(a + c), and S = {c, ±a, ±(a + c)}. ∎

## Lemma 4 (the exception)

If S = {c, ±a, ±(a + c)} with c an involution and T = {0, c}, then V = {±a, ±(a + c)} lies in one component of
G − T.

*Proof.* Let H = {0, c} and call the cosets y + H pairs. For every y, each vertex of y + H is adjacent to each
vertex of y + a + H (the differences are a, a + c, a − c = a + c), and the two vertices of a pair are adjacent
(c ∈ S). Let m be the order of a + H in A/H (finite since A is finite); m ≥ 3, because 2a = 0 would give a = −a
and 2a = c would give −a = a + c, while S has 5 elements.
The pairs a + H, 2a + H, …, (m − 1)a + H are different from H = T, and consecutive ones are completely joined, so
their union is connected in G − T. It contains a, a + c and −a, −a + c = −(a + c) (as (m − 1)a + H = −a + H). ∎

*Remark (finiteness).* For infinite A Lemma 4 and Theorem 5 fail at d = 5: A = Z × Z_2, c = (0, 1), a = (1, 0),
S = {c, ±a, ±(a + c)} (G = Z[K_2], the lexicographic product); the edge (0, c) is a geodesic and G − {0, c} splits
into the parts with first coordinate > 0 and < 0 (Fable). This is the only infinite exception (a of infinite order
forces A = ⟨a, c⟩ ≅ Z × Z_2).

## Proof of Theorem 5

Induction on L. *L = 0:* G − {0} is connected: every y ≠ 0 is joined to S = N(0) by a shortest path to 0 cut
before 0, and S lies in one component because s, t ∈ S with t ∉ {s, −s} are joined by s, s + t, t (s + t ≠ 0), and
"t ∉ {s, −s}" is the complement of a matching on d ≥ 3 vertices, which is connected.

*L ≥ 1:* Let P = (x_0, …, x_L). By induction G − T′ is connected (T′ = V(x_0, …, x_{L−1}), a geodesic). Translate
by −x_L: Q = (0, x_{L−1} − x_L, …, x_0 − x_L) is a geodesic from 0 with q_1 = −s_L, q_2 = −s_{L−1}, and
V(Q) = T − x_L. By Lemmas 2–4, N(0) \ V(Q) lies in one component of G − V(Q); translating back, N(x_L) \ T lies in
one component of G − T, and it is nonempty (d ≥ 2). Lemma 1 gives G − T connected and nonempty. ∎

Finiteness of A is used only in Lemma 4 (d = 5), and vertex-transitivity only through the translations.

## Proof of Corollary 6

d = |S|, |A| ≥ 3.
- d = 1: A = Z_2, excluded.
- d = 2: G is a cycle C_n (n ≥ 3; S = {±a} or two involutions with A = Z_2², G = C_4). A geodesic has at most
  ⌊n/2⌋ + 1 < n vertices and C_n minus it is a nonempty path.
- d = 3: S = {±a, c} (c an involution) or three involutions.
  * c ∉ ⟨a⟩: G ≅ C_n □ K_2 (n = ord a ≥ 3), GD by Theorem 2 (`gdPlus_boxProd`, Lean) since C_n has GD.
  * c ∈ ⟨a⟩: A = ⟨a⟩ ≅ Z_{2m}, c = ma, G = Cay(Z_{2m}, {±1, m}): K_4 for m = 2 (geodesics have ≤ 2 vertices; K_4
    minus ≤ 2 vertices is connected); for m ≥ 3 the Möbius ladder M (rim = the 2m-cycle of ±1 steps, chords
    x ~ x + m). In an abelian Cayley graph a geodesic word never contains a letter together with its inverse and
    contains each involution at most once (commute and cancel). So a geodesic of M uses at most one chord and its
    rim steps all go one way: V(P) = [i, i + p] (a rim arc; p ≤ diam M = ⌊(m + 1)/2⌋ ≤ m − 1, so the rest of the
    rim is a nonempty path) or V(P) = [i, i + p] ∪ [i + p + m, i + p + m + q] (arc, chord, arc; same direction).
    In the second case p + q + 1 ≤ diam M gives p + q ≤ m − 2, so the rest of the rim is two nonempty arcs
    (i + p + 1 … i + p + m − 1) and (i + p + m + q + 1 … i + 2m − 1), joined by the chord i + p + q + 1 ~
    i + p + q + 1 + m (both ends lie in those arcs). (Also in GD-DEG4.md, type (ii); Fable re-derived it.)
  * three involutions: A = Z_2³, G = Q_3 = C_4 □ K_2 (Theorem 2), or A = Z_2², G = K_4.
- d = 4: Theorem 4 (GD-DEG4.md).
- d ≥ 5: Theorem 5. ∎

## A second proof of Theorem 4 (degree 4) by peeling

GD-DEG4.md proves degree 4 with a Z² lift. The peeling method gives a shorter proof, using Watkins' bound only for
geodesics with at most 3 vertices. Let d = 4 and let P = (x_0, …, x_L) be a geodesic with letters s_i = x_i − x_{i−1}.

*L ≤ 2.* A connected vertex-transitive graph of degree 4 is 4-connected (Watkins 1970: κ ≥ 2(d + 1)/3 = 10/3), and
|V(P)| ≤ 3.

*L ≥ 3.* Induction on L (the theorem for all geodesics of length < L, including nonemptiness; prefixes and
suffixes of geodesics are geodesics). Peel either end: G − V(P) is connected if G − V(x_0..x_{L−1}) is (induction) and the end lemma holds at
x_L, or if G − V(x_1..x_L) is and the end lemma holds at x_0. By Lemma 2 it suffices that Γ is connected at one of
the two ends; at the start Γ is built from (q_1, q_2) = (s_1, s_2), at the other end from (q′_1, q′_2) =
(−s_L, −s_{L−1}).

**Lemma W (words).** For a set I of k distinct positions, d(0, Σ_{i∈I} s_i) ≥ k. In particular a sum of 2 letters
at distinct positions is not in S ∪ {0}, a sum of 3 is not in {0} ∪ S ∪ (S + S), and a sum of 4 is not 0.
*Proof.* x_L − x_0 = Σ_I s_i + Σ_{not I} s_i, so L = d(x_0, x_L) ≤ d(0, Σ_I s_i) + (L − k). ∎

Here |V| = 3, so Γ is disconnected iff some x ∈ V is blocked with both other elements y, z; then x + y, x + z are
two different elements of B = {0, q_1, r} (r = q_1 + q_2, with r ∉ S ∪ {0} and q_2 ∈ S).

**Lemma C (configurations).** If Γ is disconnected at the start and L ≥ 3, then S has no involution and one of
 (A) S = {±q_1, ±2q_1};
 (B1) q_2 = q_1 and S = {±q_1, ±3q_1};
 (B2) q_2 ∉ {±q_1}, 2(q_1 + q_2) = 0 and S = {±q_1, ±q_2}.
*Proof.* Three cases for {x + y, x + z}.
- {0, q_1}: S = {q_1, x, −x, q_1 − x}. Now −q_1 ∈ S. −q_1 = x or −x would put q_1 in V. If −q_1 = q_1, then
  −(q_1 − x) = x + q_1 ∈ S, and the only possibility is x + q_1 = −x, i.e. q_1 = 2x, but then q_1 − x = x
  (x + q_1 = q_1 − x would give 2x = 0, excluded as y = −x ≠ x). So
  −q_1 = q_1 − x, x = 2q_1: (A).
- {0, r}: S = {q_1, x, −x, r − x}. If −q_1 = r − x then x = q_1 + r, and q_2 = r − q_1 ∈ S gives q_2 = q_1 (B1, with
  x = 3q_1), or q_2 = −x, i.e. 2r = 0 (B2); q_2 = −q_1 gives r = 0, and q_2 = x gives −q_1 = q_1, impossible as
  −q_1 = r − x ∈ V. −q_1 = ±x is impossible as before. If −q_1 = q_1: q_2 ∈ V forces q_2 = −x (q_2 = x would make
  r − x = q_1, and q_2 = r − x would make x = q_1); then −(r − x) = 2x + q_1 ∈ S forces 4x = 0 (the other options
  give 2x = 0, x = q_1 or r − x = x). So S = {q_1, ±x, q_1 − 2x}, z_2 = q_1 − x, and every third letter gives a
  contradiction with Lemma W: q_1 or x repeats a letter or its inverse, −x gives z_3 = q_1 − 2x ∈ S, q_1 − 2x gives
  z_3 = x ∈ S. So L ≤ 2.
- {q_1, r}: S = {q_1, x, q_1 − x, r − x}. Again −q_1 ∈ S. −q_1 = r − x gives x = r + q_1, q_1 − x = −r ∈ S, so
  r ∈ S, impossible. −q_1 = q_1: then x, q_1 − x, r − x are involutions (the
  inverse of each must be in S, and the other choices give 0 ∈ S, x = q_1 or r ∈ S), and q_2 = r + q_1 ∈ S is
  impossible (each choice gives r = 0, r ∈ S or x = q_1). −q_1 = x: S = {±q_1, 2q_1, r + q_1}; −2q_1 ∈ S forces
  4q_1 = 0 (then −(r + q_1) ∈ S forces 2(r + q_1) = 0 and q_2 ∈ S is impossible) or r = −3q_1 (−2q_1 = q_1 would
  repeat an element, −2q_1 = −q_1 gives q_1 = 0). If r = −3q_1, q_2 = −4q_1 ∈ S forces 6q_1 = 0 (5q_1 = 0 gives
  r = 2q_1 ∈ S, 3q_1 = 0 repeats an element, 2q_1 = 0 contradicts −q_1 = x ∈ V); then S ⊂ ⟨q_1⟩ ≅ Z_6 and
  G = Cay(Z_6, {±1, ±2}) = K_{2,2,2}, of diameter 2, so L ≤ 2. −q_1 = q_1 − x: x = 2q_1,
  −2q_1 ∈ S forces 4q_1 = 0 (3q_1 = 0 repeats an element; q_1 = 0 and r = 0 are excluded), then −(r − 2q_1) ∈ S
  forces 2r = 0 (the alternatives give r = q_1, r = 0 or r = −q_1 ∈ S) and q_2 ∈ S is impossible. ∎

(Computer check, exp9.py: over all abelian groups of order ≤ 40 and all symmetric 4-sets, the only start failures
are (A), (B1), (B2), the K_{2,2,2} case at L = 2, and the case {0, r} with q_1 an involution at L = 2 — as above.)

**Lemma D.** If L ≥ 3, Γ is connected at the start or at the end.
*Proof.* Suppose both fail. The end configuration is Lemma C for the reversed geodesic: (A′), (B1′), (B2′) with
q′_1 = −s_L, q′_2 = −s_{L−1}. Classes: write ±α for the class of s_1.
- (A) at the start: S = {±s_1, ±2s_1}. By Lemma W no s_j (j ≥ 2) lies in {±s_1}, and no two of them are inverse, so
  s_2 = … = s_L = σ ∈ {±2s_1}. (A′): s_{L−1} + s_L = 2σ = −2q′_1 ∈ S. (B2′) needs q′_2 ∉ {±q′_1}, but q′_2 = q′_1.
  (B1′): 3σ ∈ S; if L ≥ 4, s_{L−2} + s_{L−1} + s_L = 3σ ∈ S; if L = 3, 3σ = εs_1 and s_1 + 2σ = (1 + ε)s_1 − σ,
  which is −σ ∈ S for ε = −1, 0 for ε = 1, σ = 2s_1, and 4s_1 = −s_1 + σ ∈ S + S (7s_1 = 0) for ε = 1, σ = −2s_1.
  All contradict Lemma W. By symmetry (reverse P) (A′) at the end is also impossible.
- (B1) and (B1′): s_1 = s_2 = α, s_{L−1} = s_L = β, S = {±α, ±3α} = {±β, ±3β}. β = −α: s_1 + s_L = 0. β = α: three
  letters α (positions 1, 2, L, or 1, 2, 3 if L = 3) sum to 3α ∈ S. β = ±3α (then L ≥ 4, since for L = 3
  s_2 = s_{L−1} forces β = α): 2α + β = −α ∈ S if β = −3α; if β = 3α, {±β, ±3β} = {±3α, ±9α} must equal
  {±α, ±3α}, so 9α ∈ {±α}, giving 8α = 0 (2α + β = 5α = −β ∈ S) or 10α = 0 (α + 2β = 7α = −β ∈ S).
- (B1) and (B2′): the end letters are one from each class; the one in ±α must be α (Lemma W with s_1). L ≥ 4: three
  letters α sum to 3α ∈ S. L = 3: the word is (α, α, γ), γ = ±3α, 2(α + γ) = 0; 2α + γ is −α ∈ S (γ = −3α) or 5α =
  −3α = −γ ∈ S (γ = 3α, 8α = 0). (B2) and (B1′) is the mirror image.
- (B2) and (B2′): α = s_1, γ = s_2 in the two classes, 2(α + γ) = 0; letters of the class of α other than s_1 equal α,
  those of the class of γ other than s_2 equal γ. L ≥ 4: the end letters are α and γ at two new positions, and the
  four letters sum to 2(α + γ) = 0. L = 3: the word is (α, γ, α) and 2α + γ = −γ ∈ S.
All cases contradict Lemma W. ∎

With Lemma 2 (Γ connected ⇒ end lemma) and the peeling induction this proves Theorem 4 again. Lane-internal
referee (Fable, fresh context, laneD6/ref_fable3/out.md): CORRECT, 7 cosmetic omissions, fixed here. Γ-checks (exp4.py,
both ends, L ≥ 3): abelian groups of order ≤ 48 (all symmetric 4-sets) and circulants of order ≤ 160: some end is
Γ-connected for every geodesic.

## Extension: conjugation-closed generating sets (Theorem 5′)

Let Γ be any group, S ⊆ Γ \ {1} finite, S = S⁻¹, ⟨S⟩ = Γ, **gSg⁻¹ = S for all g**, and G = Cay(Γ, S) with g ~ gs.
If |S| ≥ 8, G has GD.

*Proof.* Same induction (left multiplications are automorphisms, so Lemma 1 and the translation step carry over).
For s, t ∈ S, st is adjacent to s (s⁻¹·st = t) and to t (t⁻¹·st = t⁻¹st ∈ S). With Q a geodesic from 1, the only
vertices of V(Q) within distance 2 of 1 are 1, q_1, r = q_1q_2, so s, st, t is a walk in G − V(Q) unless
st ∈ {1, q_1, r}. Call {x, y} ⊆ V = S \ {q_1} unblocked if xy or yx avoids {1, q_1, r}; for fixed x at most 3 values of y
have xy ∈ {1, q_1, r}, so every vertex has at most 3 blocked partners. If V split as X ⊔ Y with every cross pair
blocked, then |X|, |Y| ≤ 3, so |S| ≤ 7. No commutativity is used, and nothing needs Γ finite. L = 0 needs only |S| ≥ 3 as before. ∎

(For |S| = 5, 6, 7 the abelian case analysis above uses commutativity; not attempted for this class.)
Examples: Cay(S_n, all transpositions) for n ≥ 5 (degree n(n−1)/2 ≥ 10), Cayley graphs on unions of conjugacy
classes in general.

## Where "geodesic" is used

T ∩ B_2(0) = {0, q_1, r} and r ∉ S ∪ {0} (Lemma 2); subpaths of geodesics are
geodesics (induction).

## Checks (work/vt-check/gdab/: scripts, logs, referee reports)

- `exp4.py` (Γ connectivity at the start and at the end of every geodesic from 0; all abelian groups by invariant
  factors, symmetric generating sets of size d, up to 200–300 random sets per group): d = 5, L ≥ 2, n ≤ 40 and
  circulants n ≤ 128: 0 failures (about 3.9M geodesics); d = 6, n ≤ 48: 0 failures (1.67M, L ≥ 1); d = 7, n ≤ 40: 0;
  d = 8, n ≤ 36: 0; circulants n ≤ 120 (d = 6) and n ≤ 100 (d = 7): 0 failures.
- `exp3.py` (start lemma inside the ball of radius 2 or 3, and globally): d = 6, 7, n ≤ 36: 0 local failures;
  d = 5: the only local failures are L = 1, all of the Lemma 4 form (e.g. Z_16, S = {±1, ±7, 8}, P = (0, 8)).
- `exp1.py`: GD itself, all geodesics, d = 4 (n ≤ 40) and d = 6 (n ≤ 45): 0 failures.

## Status

**Lean (lean/GDAbelian.lean, fc-pinned Mathlib v4.33.1, no sorry, axioms propext/Classical.choice/Quot.sound):**
- `main_abelian_cayley_ge_five` / `_ge_six` / `_ge_eight`: statement #334 for graphs with an abelian labelling
  e : V ≃ A, S of degree ≥ 5 (≥ 6 needs no finiteness). Peeling (`peel`, `gd_of_startCond`), Lemma 3 (`core_card`,
  `core_gen` with `split23`/`split33`, `core5` with `split13`/`split22`), Lemma 4 (`exc_walk`).
- `main_abelian_cayley_ge_four`: degree ≥ 4, via the second proof of Theorem 4: peeling at either end
  (`gd_of_startAt_either`), Lemma W (`word_dist`, `w2`, `w3`, `w4`), Lemma C (`cfg4_of_fail` with `cfgα/β/γ`,
  `excl_side`), Lemma D (`pairA4`, `pairA3`, `pairB1B1_4`, `pairB1B2_4`, `pairB2B2_4`, `pairB_3`,
  `startAt_either_long`); short geodesics (L ≤ 2) by explicit walks instead of Watkins (`startAt_short`: cyclic
  chains along multiples of g for (A), (K₂,₂,₂), (B1), a chain of pairs {kg, kg + c} for (B2), and a local
  three-step route for the side case).
- `gd_abelian_card_two`, `gd_abelian_card_three` (degree 3: `Fail3`, `fail3_aux`, `fail3_of_not_ok`, the K_{3,3}
  word (a, a) walk, `exc_walk` for a rung), `two_le_card_of_connected`, and **`main_abelian_cayley`: statement #334,
  hypotheses and conclusion as in #334, for every graph with an abelian labelling (all degrees)** — compiled
  27 Nov 15:15 PST, 2,996 lines, standard axioms only (GDAbelian.build.log). Corollary 6 is thus fully machine-checked.

Paper proof (Lane D). Lane-internal referee (Fable, fresh context, scratchpad laneD6/ref_fable/out.md): FIXABLE GAPS —
the claim "A may be infinite" was false at d = 5 (Z × Z_2 example, now a remark); Lemma 4 m ≥ 3; self-contained
Möbius-ladder argument; wording in d = 5 (2,2), d = 6, Theorem 5′. All fixed above. Independent review: not yet. 

===== FILE work/reviews/gdab/FT-DIHEDRAL.md =====
# Fair Traversal for Cayley graphs of generalized dihedral groups (Lane D run 6, 27 Nov 2026, draft)

Separate from `FT-ABELIAN.md` (under review; not edited). Theorem 1′ there needs ⟨s⟩ ⊴ Γ for every generator; a
reflection of a dihedral group is not normal, and some greedy vectors are not realisable (parity obstruction).
This note handles all generalized dihedral groups with *any* generating set.

Credit: the proof (the two realisable families, the λ-blend and the two inequality lemmas) was proposed by
Gemini 4 Neon in the Lane D brainstorm (rule 8, scratchpad laneD6/bs_gem/out.md). Lane D re-derived every step,
checked the constructions and the inequalities by computer (see "Checks"), and wrote this version.

**Theorem 7.** Let A be a finite abelian group, Dih(A) = A ⋊ ⟨τ⟩ (τ² = 1, τaτ = −a), and S ⊆ Dih(A) \ {1} with
S = S⁻¹ and ⟨S⟩ = Dih(A). Then Cay(Dih(A), S) (x ~ xs) satisfies Fair Traversal: there are Hamiltonian paths
P_1, …, P_N (repetitions allowed) covering every edge equally often. In particular this holds for every Cayley
graph of every dihedral group D_m = Dih(Z_m).

## 1. Model and reduction

m = |A|, n = 2m. Write S = R ∪ Fτ with R = −R ⊆ A \ {0} (rotations) and F ⊆ A (reflections bτ, all involutions).
Identify a ↔ (a, 0), aτ ↔ (a, 1). Right multiplication gives the edges
  (a, 0) ~ (a + r, 0), (a, 1) ~ (a − r, 1) for r ∈ R  (so both sides carry Cay(A, R)),
  (a, 0) ~ (a + b, 1) for b ∈ F  ((aτ)(bτ) = a − b, so the same edge seen from side 1).
Left multiplications are automorphisms; left multiplication by g ∈ A is (x, i) ↦ (x + g, i).

Put K_0 = ⟨R⟩, K_F = ⟨F − F⟩ (= ⟨b − b_1 : b ∈ F⟩), M_R = [A : K_0], M_F = [A : K_F], r = |R|, f = |F|.
Since (bτ)(b′τ) = b − b′, ⟨S⟩ ∩ A = K_0 + K_F, so S generates iff F ≠ ∅ and K_0 + K_F = A.

Classes: C_R = the inverse pairs {s, −s} ⊆ R (size 1 for involutions), and the singletons {bτ}, b ∈ F. For a
Hamiltonian path P let w_c(P) be its number of edges in class c. An edge {u, us} lies on exactly one left translate
gP per class-c edge of P if s² ≠ 1 (g{x, xs} = {u, us} forces g = ux⁻¹), and on exactly two if s² = 1
(g = ux⁻¹ or usx⁻¹); this is FT-ABELIAN Lemma 1 read for any group. So it lies on (2/|c|)·w_c(P) of the n left
translates of P. So a rational convex
combination of Hamiltonian paths whose average class vector is

  w*_c = |c|(2m − 1)/(r + f)

gives a fair multiset (clear denominators, take all left translates). Let Q = conv{w(P)}.

Trivial: m = 1 gives K_2. Assume m ≥ 2.

## 2. Lemma 1 (directed snake in an abelian group)

B finite abelian, (d_1, …, d_s) a sequence generating B, B_i = ⟨d_1..d_i⟩. There is a Hamiltonian path of the
"directed" Cayley graph, x_0 = 0, x_t − x_{t−1} = d_{i_t}, in which index i is used [B : B_{i−1}] − [B : B_i] times.

*Proof.* Given Q_{i−1} on B_{i−1} from 0 to u, let q = [B_i : B_{i−1}] and concatenate the translates
(tu + td_i) + Q_{i−1}, t = 0..q−1: block t lists the coset td_i + B_{i−1} (u ∈ B_{i−1}) and ends at (t+1)u + td_i,
one step d_i before the start of block t + 1. ∎

## 3. Lemma 2 (two families of realisable greedy vectors)

Set functions (T = ∪U for U ⊆ C_R; every set function is 0 at ∅ by definition — for v_{F,i} the formula would
give M_R resp. m there, and the first greedy increments M_R and m below depend on this convention):
  v_{R,1}(U) = 2m − 2[A : ⟨T⟩],      v_{R,2}(U) = M_F − [A : ⟨K_F, T⟩],
  v_{F,1}(T) = 2M_R − [A : ⟨K_0, T − T⟩],  v_{F,2}(T) = 2m − [A : ⟨T − T⟩]   (T ⊆ F nonempty).
For every ordering L_R of C_R and L_F of F there are Hamiltonian paths with class vectors
(g^{L_R}(v_{R,1}), g^{L_F}(v_{F,1})) (Family 1) and (g^{L_R}(v_{R,2}), g^{L_F}(v_{F,2})) (Family 2).

*Family 1 (rotations first).* L_R = (c_1..c_a) with representatives r_j, L_F = (b_1..b_f).
1. Lemma 1 on K_0 with (r_1..r_a): Q_0 from 0 to u ∈ K_0, class c_j used [K_0 : K^{(j−1)}] − [K_0 : K^{(j)}] times.
2. P_1: (Q_0, side 0) from (0,0) to (u,0); the edge b_1τ to (u + b_1, 1); then (u + b_1 − Q_0, side 1) to (b_1, 1).
   A step +r_j of Q_0 becomes a side-1 step −r_j, i.e. right multiplication by r_j: same class. P_1 covers
   K_0 × {0} ∪ (K_0 + b_1) × {1}, from (0, 0) to (b_1, 1).
3. In Ā = A/K_0 the elements (b_1 − b_j) + K_0, j ≥ 2, generate (K_0 + K_F = A). Lemma 1 gives coset
   representatives a_0 = 0, a_t = a_{t−1} + b_1 − b_{i_t} running through all M_R cosets.
4. Concatenate a_0 + P_1, …, a_{M_R−1} + P_1. The end (a_{t−1} + b_1, 1) and the next start (a_t, 0) =
   (a_{t−1} + b_1 − b_{i_t}, 0) are joined by the reflection b_{i_t}τ.
5. Counts: c_j: 2M_R([K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]) = 2[A : K^{(j−1)}] − 2[A : K^{(j)}]; b_1: M_R; b_j (j ≥ 2):
   [Ā : B̄_{j−1}] − [Ā : B̄_j]. These are the greedy increments of v_{R,1} and v_{F,1}.

*Family 2 (reflections first).* (If R = ∅ then K_F = A and Family 2 is Family 1.)
1. Lemma 1 on K_F with d_j = b_1 − b_{j+1} (j = 1..f−1) gives a_0 = 0, a_t = a_{t−1} + b_1 − b_{i_t} running through
   K_F; the blocks a_t + ((0, 0), (b_1, 1)) joined by the reflections b_{i_t}τ form a Hamiltonian path of
   K_F × {0} ∪ (K_F + b_1) × {1} from (0, 0) to some (w + b_1, 1), with the greedy counts of L_F for
   T ↦ 2|K_F| − [K_F : ⟨T − T⟩] (b_1: |K_F| times). (F ⊄ K_F in general; only F ⊆ b_1 + K_F.)
2. Add c_1..c_a in turn: L_j = ⟨K_F, r_1..r_j⟩, q_j = [L_j : L_{j−1}]; the current path P covers
   L_{j−1} × {0} ∪ (L_{j−1} + b_1) × {1} from (0, 0) to (v, σ). If q_j ≥ 2:
   * σ = 0: concatenate (tv + tr_j) + P, t < q_j, joined by side-0 steps +r_j;
   * σ = 1: alternate tr_j + P (t even, (tr_j, 0) → (v + tr_j, 1)) and tr_j + reverse(P) (t odd), joined by side-1
     steps (t even) and side-0 steps (t odd), all in class c_j.
   The new path starts at (0, 0) and ends on side 0 if σ = 0 or q_j is even, on side 1 otherwise, so the
   hypothesis of the next stage holds. If q_j = 1 nothing is done.
3. At the end L_a = K_F + K_0 = A. F-counts are multiplied by M_F (giving the increments of v_{F,2}), and c_j is
   used (q_j − 1)[A : L_j] = [A : L_{j−1}] − [A : L_j] times (increments of v_{R,2}). ∎

## 4. Blending and Weber

Let P_{R,i} = conv{g^{L_R}(v_{R,i})} (ground set C_R, the rotation classes) and P_{F,i} = conv{g^{L_F}(v_{F,i})}
(ground set F). Orderings are independent, so
P_{R,i} × P_{F,i} ⊆ Q (i = 1, 2), and by convexity, for λ ∈ [0, 1],
(λP_{R,1} + (1 − λ)P_{R,2}) × (λP_{F,1} + (1 − λ)P_{F,2}) ⊆ Q. For v^λ = λv_1 + (1 − λ)v_2 the greedy vectors
satisfy g^L(v^λ) = λg^L(v_1) + (1 − λ)g^L(v_2), so conv{g^L(v^λ)} ⊆ λP_1 + (1 − λ)P_2 (in general strictly). By the Weber-type lemma (FT-ABELIAN Lemma 4: for any set function,
the anticore {x : x(T) ≤ v(T) ∀T, x(E) = v(E)} lies in the rational convex hull of the greedy vectors), w* ∈ Q
once λ ∈ [0, 1] is chosen with v^λ_R(C_R) = w*(C_R) and

  (R) w*(U) ≤ v^λ_R(U) for all U ⊊ C_R,   (F) w*(T) ≤ v^λ_F(T) for all T ⊊ F.

(The F-total then matches automatically: both families have 2m − 1 edges.)

*R = ∅* (Haar graphs): Family 1 alone (λ = 1): v(T) = 2m − m/h_T, h_T = |⟨T − T⟩| ≥ |T|; for every T ⊊ F
nonempty, t/f ≤ t/(t + 1) ≤ h_T/(h_T + 1) and v(T) − w*(T) ≥ (m − m/h_T + h_T)/(h_T + 1) > 0. So assume r ≥ 1.
Common forms used below: N_λ = m(2r − r/h_F − f/h_F) + f and N_{1−λ} = 2m(f − f/h_R − r/h_R) + r
(h_R = |K_0|, h_F = |K_F|).

*λ.* With V_1 = v_{R,1}(C_R) = 2m − 2M_R and V_2 = v_{R,2}(C_R) = M_F − 1, λ = N_λ/D, 1 − λ = N_{1−λ}/D,
  D = (r + f)(2m − 2M_R − M_F + 1) > 0 (2m − 2M_R ≥ m > M_F − 1, as h_R = |K_0| ≥ 2),
  N_λ = r(2m − 1) − (r + f)(M_F − 1) = r(2m − M_F) − f(M_F − 1),
  N_{1−λ} = f(2m − 1) − (r + f)(2M_R − 1) = f(2m − 2M_R) − r(2M_R − 1).
N_λ > 0: trivial if M_F = 1; else f ≤ h_F = |K_F| and N_λ ≥ (2h_FM_F − M_F) − h_FM_F + f = M_F(h_F − 1) + f.
N_{1−λ} > 0: if M_R = 1, ≥ (2m − 2) − (m − 1); else f ≥ 2 and, with r ≤ h_R − 1, N_{1−λ} ≥ (2M_R + 1)(h_R − 1).

**Lemma 3 (R).** U ⊊ C_R nonempty, T = ∪U, t = |T|, q = r − t ≥ 1, h_T = |⟨T⟩| ≥ t + 1. Since
w*(U) = (t/r)w*(C_R), (R) ⇔ N_λ·rΔ_1 ≥ N_{1−λ}·rΔ_2 with
  rΔ_1 = 2m(q − r/h_T) + 2tM_R > 0 (q − r/h_T ≥ t(q − 1)/(t + 1) ≥ 0 as h_T ≥ t + 1),
  rΔ_2 = t(M_F − 1) − rM_F(1 − 1/c), c = [⟨K_F, T⟩ : K_F].
- f = 1: K_F = 0, K_0 = A, v_{R,2} = v_{R,1}/2, and (R) is t/r ≤ (m − m/h_T)/(m − 1), true as t/r ≤ (h_T − 1)/h_T.
- [K_0 : ⟨T⟩] = 1: then ⟨K_F, T⟩ = A and v^λ_R(U) = v^λ_R(C_R) ≥ w*(U).
- Otherwise (f ≥ 2, so h_F ≥ 2, σ := f/h_F ≤ 1): N_λ = m(2r − r/h_F − σ) + f > m(3r/2 − 1), N_{1−λ} < 2fm,
  and if rΔ_2 > 0 (which forces t − r(1 − 1/c) > 0), N_{1−λ}rΔ_2 < 2σm²(t − r(1 − 1/c)).
  * q ≥ 2: rΔ_1 ≥ 2m t(q − 1)/(t + 1) (h_T ≥ t + 1), so N_λrΔ_1 > 2m²t(q − 1)(3(t + q)/2 − 1)/(t + 1) ≥ 2m²t.
  * q = 1: R \ T is one involution, [K_0 : ⟨T⟩] = 2, 2M_R = m/h_T, rΔ_1 = m(2 − (t + 2)/h_T) ≥ mt/(t + 1).
    c ≥ 2: t − r(1 − 1/c) ≤ (t − 1)/2 (≤ 0 if t = 1), and N_λrΔ_1 > m²t(3t + 1)/(2(t + 1)) > m²(t − 1).
    c = 1: ⟨T⟩ ≤ K_0 ∩ K_F, so M_F = [K_0 : K_0 ∩ K_F] ≤ 2. M_F = 1 gives rΔ_2 = 0. M_F = 2: rΔ_2 = t, f ≤ m/2,
    N_{1−λ} < m², m ≥ 2(t + 1), N_λ = (t + 1)(2m − 2) − f ≥ (2t + 1/2)m, so N_λrΔ_1 ≥ m²t(4t + 1)/(2(t + 1)) > m²t. ∎

**Lemma 4 (F).** (r ≥ 1.) T ⊊ F nonempty, t = |T|, q = f − t ≥ 1, h_T = |⟨T − T⟩| ≥ t. (F) ⇔ N_{1−λ}·fΓ_2 ≥ N_λ·fΓ_1,
  fΓ_2 = m(2q − f/h_T) + tM_F > 0,  fΓ_1 = t(2M_R − 1) − f(2M_R − M_R/c) ≤ (t − q)M_R − t,
c = [⟨K_0, T − T⟩ : K_0]; fΓ_2 > 0 because 2q − f/h_T ≥ 2q − 1 − q/t ≥ 0 and tM_F > 0. If t ≤ q, fΓ_1 < 0. If t > q ≥ 1
(so t ≥ 2, f ≥ 3) and fΓ_1 > 0: with ρ = r/h_R ≤ 1 − 1/h_R, N_λ < 2rm gives N_λfΓ_1 < 2ρ(t − q)m²;
N_{1−λ} = 2m(f − f/h_R − ρ) + r with f − f/h_R − ρ ≥ (f − 1)(1 − 1/h_R) > 0, and fΓ_2 ≥ m(2q − 1 − q/t) with
2q − 1 − q/t > 0 (t > q), give
N_{1−λ}fΓ_2 > 2m²(f − f/h_R − ρ)(2q − 1 − q/t). The difference of the two brackets is decreasing in ρ; at
ρ = 1 − 1/h_R it is (1 − 1/h_R)[(t + q − 1)(2q − 1 − q/t) − (t − q)], which is 0 for q = 1 and positive for
q ≥ 2. With the strict inequalities, N_{1−λ}fΓ_2 > N_λfΓ_1. ∎

Lemmas 2–4 and §4 prove Theorem 7. ∎

**Corollary 7′ (generalized dicyclic groups).** For A abelian, z ∈ A of order 2, Dic(A, z) = ⟨A, τ⟩ with τ² = z,
τaτ⁻¹ = −a: every connected Cayley graph Cay(Dic(A, z), S) satisfies Fair Traversal.
*Proof.* Write S = R ∪ Fτ; (bτ)⁻¹ = (b + z)τ, so F = F + z. In the model (a, 0) = a, (a, 1) = aτ, right
multiplication gives (a, i)·r = (a ± r, i) and (a, 0)·bτ = (a + b, 1), (a, 1)·bτ = (a − b + z, 0); the last edge is
(a′, 0) ~ (a′ + b′, 1) with b′ = b + z ∈ F. So Cay(Dic(A, z), S) has exactly the edge set of the Dih(A) model with
the same R and F, i.e. it is isomorphic to Cay(Dih(A), R ∪ Fτ) (connected, as the graph is), and Theorem 7
applies. (Checked by `exp8.py`: 2,033 random instances, identical edge sets.) Examples: dicyclic groups Dic_n,
generalized quaternion groups Q_{2^k}. ∎

So Fair Traversal holds for every Cayley graph of every group that has an abelian subgroup A of index 2 and an
element outside A acting on A by inversion.

## Remarks

* With f = 1 the graph is Cay(A, R) □ K_2 (already covered by Theorem 1); with R = ∅ it is a Haar graph H(A, F).
  If F + c = −(F + c) for some c, Cay(Dih(A), S) is even an abelian Cayley graph (Cay(A × Z_2, …)).
* The parity obstruction (Gemini; not used in the proof and not checked here): orderings that put a rotation of
  even order between two reflections can have unrealisable greedy vectors (Gemini's example: D_6, S = {τ, ρ³, ρτ});
  the proof never uses such orderings.
* Not covered: index-2 abelian extensions A ⋊_θ Z_2 (or with τ² = z) with θ ≠ −id. If θ is a power map x ↦ kx
  (e.g. A cyclic: semidihedral and modular 2-groups) Family 1 still works (side 1 carries steps +kr and
  θ(K_0) = K_0), but the σ = 1 step of Family 2 needs side-1 joins ±kr_j, which do not in general step through the
  cosets of L_{j−1} in order; reflection classes can also have size 2. Next case to study: SD_16, M_16, then
  A = Z_3², θ(x, y) = (y, x) (order 18, K_0 not θ-invariant).

## Checks (work/vt-check/gdab/)

- `exp7.py`: builds the Family 1 and Family 2 paths for random A (|A| ≤ 24), R, F and orderings: 5,628 paths, all
  Hamiltonian, all with class counts exactly the stated greedy vectors.
- `exp6.py`: exact (Fraction) check of λ ∈ [0, 1] and of (R), (F) for every subset: all A with |A| ≤ 8, every
  symmetric R and every nonempty F (44,667 generating pairs at |A| = 8), 0 failures; 9 ≤ |A| ≤ 15 with |F| ≤ 8,
  up to 3,000 random pairs per group (37,289 instances in all): 0 failures (laneD6/d6check.log; the run stopped at
  |A| = 16, where the subset list exhausts memory).
- Census (Lane D run 2): every VT graph ≤ 47 vertices is fair, which includes all Cay(Dih(A), S) with |A| ≤ 23.

## Status

Paper proof (Gemini's argument, verified by Lane D). Lane-internal referee (Fable, fresh context,
scratchpad laneD6/ref_fable2/out.md): **CORRECT**, 11 minor presentation issues (citation of the translation count
for involutions, v(∅) = 0 convention, Family 2 step 1 wording, side bookkeeping, unstated positivity facts in
Lemmas 3–4, notation clashes); fixed above except the notation renaming. Independent review: not yet. Lean: not started (Lean would follow
FTAbelian.lean: snake lists, Weber lemma, translation counting).

===== FILE work/reviews/gdab/main-statement.lean =====
theorem main_abelian_cayley :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
theorem main_abelian_cayley_ge_four :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        4 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
theorem main_abelian_cayley_ge_five :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        5 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
theorem main_abelian_cayley_ge_six :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        6 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
theorem main_abelian_cayley_ge_eight :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        8 ≤ S.card ∧ ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by

===== FILE work/reviews/gdab/stmt-334.lean =====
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

===== FILE work/reviews/gdab/stmt-339.lean =====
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

