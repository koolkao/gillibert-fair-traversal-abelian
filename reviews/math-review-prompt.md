Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

You are a skeptical, independent referee. Attached: FT-ABELIAN.md (claims: Theorem 1 — Gillibert's Fair Traversal conjecture holds for every connected Cayley graph of a finite abelian group (equivalently every connected graph with a vertex-transitive abelian automorphism group), also for groups where every cyclic subgroup <s> is normal; Theorem 2 — Geodesic Deletion is closed under Cartesian products; Theorem 3 — Fair Traversal is closed under Cartesian products of vertex-transitive graphs), stmt-339.lean (the Left to Solve statement of Fair Traversal) and main-statement.lean (our Lean theorem: the #339 statement plus an abelian-labelling hypothesis). Check: (1) Theorem 1's proof — the back-and-forth Hamiltonian paths through cosets and their greedy edge counts v(T) = n - n/|<T>|; the Weber-type convexity lemma and its use; the averaging over translations; the extension to normal cyclic subgroups. (2) Theorems 2 and 3. (3) Is main-statement.lean faithful to stmt-339.lean plus exactly the stated extra hypothesis (no weakening of the conclusion; is the extra hypothesis equivalent to 'Cayley graph of an abelian group')? Verdict per theorem: CORRECT / FIXABLE GAP / WRONG. Known in the literature (references only if sure)?

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE work/reviews/ftab/FT-ABELIAN.md =====
# Fair Traversal holds for Cayley graphs of abelian groups (Lane D, 27 Nov 2026, draft)

Conjecture (Gillibert, Fair Traversal; Left to Solve `gillibert-fair-traversal`, #339): every connected
vertex-transitive graph G on n >= 2 vertices has Hamiltonian paths P_1..P_r (repetitions allowed) such that every
edge of G lies on exactly k >= 1 of them.

**Theorem 1.** Let A be a finite abelian group, |A| = n >= 2, and S ⊆ A \ {0} with S = -S and <S> = A. Then the
Cayley graph Cay(A,S) (a ~ b iff b - a ∈ S) satisfies Fair Traversal. Equivalently: every connected graph that
admits a vertex-transitive abelian group of automorphisms satisfies Fair Traversal (a transitive abelian
permutation group is regular, so such a graph is a Cayley graph of that group).

**Theorem 1'.** Same conclusion for Cay(Γ,S) (x ~ xs), Γ any finite group, S = S^{-1} ∌ 1 generating, provided
<s> is normal in Γ for every s ∈ S (equivalently <T> ⊴ <T ∪ {s}> for all T ⊆ S, s ∈ S). Examples: Dedekind groups
(abelian, or Q_8 × Z_2^a × B with B abelian of odd order) with any S, and e.g. Z_9 ⋊ Z_3 with
S = {a^{±1}, (ab)^{±1}} (Fable). The proof is the same with left translations:
* Lemma 1: differences p_i^{-1}p_{i+1}, translates g·p, same distinctness argument; pc_s is invariant under left
  translation and reversal.
* Lemma 2: with Q a Hamiltonian path of H from 1 to e, put g_0 = 1, g_{t+1} = g_t e s e^{-1} (t even),
  g_{t+1} = g_t s (t odd), and B_t = g_t Q (t even), g_t reverse(Q) (t odd); the joins are right multiplications by
  s, and since e ∈ H ⊴ K, g_t H = s^t H, so the blocks partition K.
* Lemmas 3, 4 and the final count are group-agnostic.
It fails as stated when some <s> is not normal (e.g. a reflection in D_m, m >= 3): Gemini found greedy vectors that no
Hamiltonian path realises (parity obstruction in D_24), so other groups need the Farkas form with slack.

**Status.** Fable referee: CORRECT. Lean: proved, `lean/FTAbelian.lean` (928 lines, no sorry, standard axioms,
fc-pinned Mathlib / Lean v4.33.1); `FTAbelian.main_abelian_cayley` is the Left to Solve #339 statement restricted to
graphs with an abelian labelling (conclusion word for word), `isVertexTransitive_of_labelling` shows the class is VT.

## Notation

Players: the elements of S (s and -s are different players). For T ⊆ S let <T> be the generated subgroup and

  v(T) = n - n/|<T>|   (so v(∅) = 0, v(S) = n - 1).

For an ordering L = (s_1,...,s_q) of S (q = |S|) the greedy vector is g^L_{s_i} = v({s_1..s_i}) - v({s_1..s_{i-1}}).
For a vertex sequence p = (p_0,...,p_{n-1}) and d ∈ A let cnt_d(p) = #{i : p_{i+1} - p_i = d} and
pc_s(p) = cnt_s(p) + cnt_{-s}(p) (so pc_s = 2 cnt_s when s = -s). pc_s is invariant under translating p and under
reversing p.

## Lemma 1 (translation counting)

Let p be a Hamiltonian path (distinct vertices, consecutive differences in S) and e = {u, u+s} an edge (s ∈ S).
Then #{a ∈ A : e is an edge of p + a} = pc_s(p).

Proof. {p_i + a, p_{i+1} + a} = {u, u+s} iff (a = u - p_i and p_{i+1} - p_i = s) or (a = u + s - p_i and
p_{i+1} - p_i = -s). The translations a obtained from different pairs (i, case) are distinct: equal a's from the
same case force p_i = p_j, so i = j; from (i, case 1) and (j, case 2) they force p_j = p_i + s = p_{i+1}, so j = i+1,
and then p_{j+1} = p_j - s = p_i, contradicting distinctness; and for the same i the two cases give a's differing by
s ≠ 0. So the count is cnt_s(p) + cnt_{-s}(p). ∎

## Lemma 2 (snake paths realise the greedy vectors)

For every ordering L of S there is a Hamiltonian path p^L of Cay(A,S) with pc_s(p^L) = g^L_s + g^L_{-s} for all
s ∈ S.

Proof. Write L = (s_1,...,s_q), H_i = <s_1..s_i> (H_0 = {0}) and g_i = g^L_{s_i} = n/|H_{i-1}| - n/|H_i|.
We build lists Q_i: a Hamiltonian path of Cay(H_i, S ∩ H_i) starting at 0, with the invariant

  (*) pc_d(Q_i) = (|H_i|/n) · (1 + [d = -d]) · Σ_{l <= i, s_l ∈ {d,-d}} g_l      for every d ∈ S.

Q_0 = (0). Given Q = Q_{i-1} from 0 to e, let s = s_i and r = [H_i : H_{i-1}]. If r = 1, Q_i = Q (and g_i = 0).
Otherwise H_i is the disjoint union of the cosets H_{i-1} + ts, 0 <= t < r, and Q_i is the concatenation of the
blocks B_t = Q + ts (t even) and B_t = reverse(Q) + ts (t odd). B_t lists the coset H_{i-1} + ts; an even block ends
at e + ts and the next block starts at e + (t+1)s; an odd block ends at ts and the next block starts at (t+1)s. So
Q_i is a Hamiltonian path of H_i whose consecutive differences are those of Q (negated in odd blocks) plus r - 1
joins equal to s. Since pc_d is invariant under translation and reversal, pc_d(Q_i) = r·pc_d(Q) for d ∉ {s,-s} and
pc_d(Q_i) = r·pc_d(Q) + (r-1)(1 + [d = -d]) for d ∈ {s,-s}; as r - 1 = (|H_i|/n)·g_i and r|H_{i-1}| = |H_i|, (*)
is preserved. For i = q, |H_q| = n, and the right side of (*) is g^L_d + g^L_{-d} (if d ≠ -d, the indices l with
s_l ∈ {d,-d} are exactly the positions of d and -d; if d = -d it is 2 g^L_d). Put p^L = Q_q. ∎

(For Theorem 1': block t is the left translate g_t·Q or g_t·reverse(Q); normality of H in K gives
g_t H = s^t H, so the blocks again cover K.)

## Lemma 3 (the target lies in the "anticore")

Let x_s = (n-1)/|S| for all s ∈ S. Then x(T) := Σ_{s∈T} x_s <= v(T) for every T ⊆ S, and x(S) = v(S).

Proof. If <T> = A then x(T) <= x(S) = n - 1 = v(T). Otherwise let h = |<T>| < n. Since T ⊆ <T> \ {0},
|T| <= h - 1; since S generates A and <T> ≠ A, S ⊄ <T>, so |S| >= |T| + 1. Hence
|T|/|S| <= |T|/(|T|+1) <= (h-1)/h, and x(T) <= (n-1)(h-1)/h <= n(h-1)/h = v(T). ∎

## Lemma 4 (anticore ⊆ convex hull of greedy vectors; Weber-type, any set function, constructive)

Let N be a finite set, v : 2^N → Q with v(∅) = 0, F ⊆ N, R ⊆ N \ F, and x ∈ Q^R with x(U) <= v(F ∪ U) - v(F) for all
U ⊆ R and x(R) = v(F ∪ R) - v(F). Then x is a convex combination with rational coefficients of the vectors
g^{F,L} (L an ordering of R; g^{F,L}_{l_i} = v(F ∪ {l_1..l_i}) - v(F ∪ {l_1..l_{i-1}})).

Proof by induction on |R|. |R| = 1: x is the single greedy vector. Otherwise:
(a) If some U with ∅ ≠ U ⊊ R is tight (x(U) = v(F∪U) - v(F)), then x|_U satisfies the hypotheses for (F, U) and
x|_{R\U} those for (F ∪ U, R \ U) (x(W) = x(U ∪ W) - x(U) <= v(F∪U∪W) - v(F∪U)). By induction both are convex
combinations of greedy vectors, and g^{F,L1} ⊕ g^{F∪U,L2} = g^{F,L1 L2}; multiply out the two combinations.
(b) If no proper nonempty U is tight, pick i ≠ j in R and move x in the directions ±(e_i - e_j): the largest steps
ε+ = min{slack(U) : i ∈ U, j ∉ U} and ε- = min{slack(U) : j ∈ U, i ∉ U} are positive rationals (finite because
U = {i}, resp. {j}, qualifies) and the endpoints x' = x + ε+(e_i - e_j), x'' = x - ε-(e_i - e_j) satisfy the
hypotheses and have a proper nonempty tight set; x = (ε- x' + ε+ x'')/(ε+ + ε-) and case (a) applies to x', x''. ∎

(This is Weber's theorem, core ⊆ Weber set, for the dual game (R. J. Weber, in The Shapley Value, 1988);
the proof above is a self-contained constructive version. No submodularity is needed. In fact v here is submodular — (a - c)(b - c) >= 0 with c = |<T>∩<U>| — so this
is Edmonds' base-polytope theorem, but we do not use it.)

## Proof of Theorem 1

By Lemmas 3 and 4 (F = ∅, R = S) there are orderings L_1..L_m and rationals λ_j >= 0, Σλ_j = 1, with
Σ_j λ_j g^{L_j} = x. Let D be a common denominator, μ_j = Dλ_j ∈ N. Take the multiset consisting, for every j, every
a ∈ A and μ_j copies, of the Hamiltonian path p^{L_j} + a (translates of Hamiltonian paths are Hamiltonian paths:
translation is an automorphism). By Lemma 1 and Lemma 2, an edge e = {u, u+s} lies on

  Σ_j μ_j pc_s(p^{L_j}) = D Σ_j λ_j (g^{L_j}_s + g^{L_j}_{-s}) = D (x_s + x_{-s}) = 2D(n-1)/|S|

members, independent of e, and positive since n >= 2. ∎

## Remarks

* By LP duality, a vertex-transitive G is fair iff for every Aut(G)-invariant edge weighting y some Hamiltonian
  path has total weight >= (n-1)·(mean edge weight). Lemma 3 + the snake are exactly this certificate for every
  translation-invariant y (order the generators by decreasing weight).
* Edge-transitive graphs (Hamming, Johnson, Kneser, all distance-transitive graphs) are fair iff they have a
  Hamiltonian path, so for them Fair Traversal is equivalent to the Lovász problem for the class.
* Checked numerically (ftab.py / exhaust.py, exact rationals, direct edge counts): all 1605 connected Cayley graphs
  Cay(A,S) with A ∈ {Z_2..Z_14, Z_2^2, Z_2×Z_4, Z_3^2, Z_2×Z_6, Z_2^3, Z_2^2×Z_3, Z_2×Z_8, Z_3×Z_6} and every
  symmetric generating S, plus 231 random ones up to order 30.

---

# Part II. Geodesic Deletion is closed under Cartesian products

Conjecture (Gillibert, Geodesic Deletion; `gillibert-geodesic-deletion`, #334): for every connected
vertex-transitive G with n >= 3 and every geodesic P, G - V(P) is connected.

Say a connected graph H has property GD+ if H - V(Q) is connected AND nonempty for every geodesic Q of H,
including one-vertex geodesics (S_a or P_2 below can be a single vertex).
For a connected VT graph with n >= 3, GD+ is the same as GD: a geodesic through all n vertices would make G a path
of diameter n - 1, and a VT path has <= 2 vertices.

**Theorem 2.** If G_2 has GD+ and G_1 is any connected graph, then G_1 □ G_2 has GD+.

Proof (idea from Gemini 4 Neon, checked here). Let P = ((x_0,y_0),...,(x_L,y_L)) be a geodesic of G = G_1 □ G_2.
Each step changes exactly one coordinate and d_G = d_1 + d_2, so deleting consecutive repetitions from (x_t) gives a geodesic
P_1 of G_1 and from (y_t) a geodesic P_2 of G_2 (a shorter walk in either coordinate would shorten P).
(i) For a ∈ V(G_1), the indices t with x_t = a form an interval (P_1 visits a at most once), and on it only y
changes, so S_a = {y : (a,y) ∈ V(P)} is empty or the vertex set of a subpath of P_2, which is a geodesic of G_2.
Hence the fibre F_a = {a} × (V(G_2) \ S_a) induces a connected graph (G_2 itself if S_a = ∅, by GD+ otherwise).
(ii) By GD+ for P_2 there is b* ∈ V(G_2) \ V(P_2). Every vertex of P has second coordinate in V(P_2), so the whole
copy V(G_1) × {b*} avoids P; it induces a copy of G_1 (connected) and meets every fibre F_a in (a, b*).
So G - V(P) = ∪_a F_a is connected, and nonempty. ∎

**Corollary.** Geodesic Deletion holds for every connected Cartesian product G_1 □ G_2 in which G_2 is a connected
VT graph with >= 3 vertices satisfying Geodesic Deletion; in particular (base cases K_q, q >= 3, and C_m, m >= 3,
which clearly have GD+; Q_2 = C_4) for all Hamming graphs H(d,q) (q^d >= 3), hypercubes Q_d (d >= 2), discrete tori
C_{m_1} □ ... □ C_{m_k}, rook graphs K_p □ K_q (pq >= 3), prisms H □ K_2 over VT GD graphs H with |H| >= 3.
Consequently a vertex-transitive counterexample with the fewest vertices is Cartesian-prime: in a nontrivial
factorisation every factor is VT (Hammack–Imrich–Klavžar, Handbook of Product Graphs), a factor with >= 3 vertices
would be a smaller counterexample or would force GD by Theorem 2, and a product of K_2's is a hypercube.

**Remark (trivial range).** If diam(G) + 1 < κ(G) then GD holds (|V(P)| <= diam + 1). For VT graphs
κ >= 2(d+1)/3 (Watkins/Mader), so GD holds whenever diam(G) < (2d - 1)/3; e.g. all Johnson graphs J(n,k) with more than 3 vertices
(κ = k(n-k) by Watkins' theorem for edge-transitive graphs, diam = min(k, n-k)).

# Part III. Fair Traversal is closed under Cartesian products of VT graphs (checked by Fable)

**Theorem 3.** If G_1, G_2 are connected VT graphs (n_i >= 2, degrees d_i) that satisfy Fair Traversal, then so
does G_1 □ G_2.

Proof. Let F_i be fair families; a uniform member of F_i contains a given edge with probability
p_i = 2(n_i - 1)/(n_i d_i). Choose P_1 = (u_1..u_{n_1}) ∈ F_1, P_2 = (v_1..v_{n_2}) ∈ F_2, α ∈ Aut(G_1),
β ∈ Aut(G_2) uniformly and independently. Snake A: traverse αP_1 in the fibre over βv_1, step along βv_1βv_2 from the
end αu_{n_1}, traverse αP_1 backwards in the next fibre, step along βv_2βv_3 from αu_1, and so on. It is a
Hamiltonian path; it uses e × {v} iff e ∈ αP_1 (probability p_1 for every G_1-edge), and {a} × f iff f is the j-th
edge of βP_2 and a is the endpoint αu_{n_1} or αu_1 fixed by the parity of j; as each of αu_1, αu_{n_1} is
uniformly distributed (Aut(G_1) transitive), this has probability p_2/n_1 for every G_2-edge (only the marginal of
each endpoint matters). Snake B (roles swapped) gives p_2 on G_2-edges and p_1/n_2 on G_1-edges. Mixing with weight
λ = [n_1 d_1 (n_2-1) - d_2 (n_1-1)] / [(n_1-1)(n_2-1)(d_1+d_2)] equalises the two classes, and 0 < λ < 1 follows
from 1 <= d_i <= n_i - 1. λ is rational and the groups are finite, so clearing denominators gives a fair
multiset. ∎

Corollary: e.g. Petersen □ C_m, and products of abelian Cayley graphs with any edge-transitive VT graph that has a
Hamiltonian path, satisfy Fair Traversal (non-Cayley, non-edge-transitive families).

===== FILE work/reviews/ftab/stmt-339.lean =====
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

===== FILE work/reviews/ftab/main-statement.lean =====
theorem main_abelian_cayley :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      G.Connected →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
        (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      2 ≤ Fintype.card V →
      ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
        ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k := by

