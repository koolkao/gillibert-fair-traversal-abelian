# Fair Traversal for abelian Cayley graphs, product theorems, and degree-4 Geodesic Deletion: partial results on Gillibert's vertex-transitive graph conjectures (partly Lean-checked)

Ming-Chih Kao (Stanford University). Version 1.1.0, 27 November 2026 (v1.0.0: 27 November 2026).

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
| **Theorem 4.** Geodesic Deletion (as GD+) holds for every connected 4-regular Cayley graph of a finite abelian group | paper only (new in v1.1) |

None of these settles either conjecture. Both remain open.

## 1. The conjectures

Both conjectures are by **Luc Gillibert** (with GPT 6 Astra, per the byline of his notes, dated 17 November 2026).
His repository is [github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert).
Formal Lean statements, also by Gillibert, are on Left to Solve (GuillaumeBAUD-coder/open-math-agents): PR #339
(`gillibert-fair-traversal`) and PR #334 (`gillibert-geodesic-deletion`), both merged. All graphs here are finite,
simple and undirected.

**Fair Traversal Conjecture** ([source](https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex)).
Every connected vertex-transitive graph G = (V, E) with at least two vertices admits a nonempty finite multiset of
Hamiltonian paths in which every edge occurs equally often. Explicitly, there are positive integers r, k and
Hamiltonian paths P_1, …, P_r, not necessarily distinct, such that every e ∈ E lies on exactly k of them. Gillibert
notes that it implies the Hamiltonian-path form of Lovász's conjecture. A graph with this property is called *fair*
below.

**Geodesic Deletion Conjecture** ([source](https://github.com/Gillibert/ConjecturesGillibert/blob/main/geodesic_deletion_conjecture.tex)).
Let G be a connected vertex-transitive graph with at least three vertices. For every geodesic (shortest path) P of
G, the induced subgraph G − V(P) is connected. All vertices of P, endpoints included, are deleted.

Gillibert's third conjecture, Equal Halves, is false. We gave counterexamples on 28, 30 and 36 vertices
([koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample),
doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314), v1.2.0; Lean disproof merged on Left to
Solve as PR #5576). Gillibert's PR #2 to his repository (merged 27 November 2026) adds a note on that counterexample:
it identifies one witness as an orbital graph of PSL(2, 8), confirms our counts with an independent C# search, and
credits the construction to us. Our Equal Halves repository (v1.2.0) also reports exhaustive and partial computer
checks of Fair Traversal and Geodesic Deletion on small vertex-transitive graphs, with no counterexample found
(`other-conjectures/RESULTS.md` there).

Gillibert's notes also contain small cases, which we use below. The Geodesic Deletion note proves the conjecture for
cycles C_n and complete graphs K_n (n ≥ 3), shows that edge-transitivity cannot replace vertex-transitivity
(K_{2,3}), and that "geodesic" cannot be weakened to "induced path" (Q_3). The Fair Traversal note gives a fair
family for cycles (delete each edge in turn) and proves that Fair Traversal implies Lovász's conjecture.

**Two equivalent forms of Theorem 1's hypothesis.** A finite abelian group A of automorphisms acting transitively on
V acts regularly: if a ∈ A fixes x_0 and x = b(x_0), then a(x) = b(a(x_0)) = x, so a is the identity. Identifying V
with A by a ↦ a(x_0) and putting S = {s : x_0 ~ s(x_0)} makes G the Cayley graph Cay(A, S) (a ~ b iff b − a ∈ S),
with 0 ∉ S (no loops), S = −S (symmetry) and ⟨S⟩ = A (connectivity). So "connected Cayley graph of a finite abelian
group" and "connected graph with an abelian subgroup of automorphisms acting transitively on the vertices" are the
same class. (The full automorphism group need not be abelian: for the 5-cycle it is the dihedral group of order 10.) The Lean
hypothesis (§7) is a third form: a bijection e : V ≃ A onto a finite abelian group and a set S with
u ~ v ⇔ e(v) − e(u) ∈ S.

## 2. Theorem 1: Fair Traversal for abelian Cayley graphs

**Theorem 1.** Let A be a finite abelian group with |A| = n ≥ 2, and let S ⊆ A ∖ {0} satisfy S = −S and ⟨S⟩ = A.
Then Cay(A, S) is fair.

### Notation

The elements of S are indexed individually (s and −s are different indices when s ≠ −s). For T ⊆ S let ⟨T⟩ be
the subgroup generated by T and

  v(T) = n − n/|⟨T⟩|,  so v(∅) = 0 and v(S) = n − 1.

v(T) is n minus the number of components of the spanning subgraph whose edges have labels in T ∪ (−T) (the
components are the cosets of ⟨T⟩). In other words, v(T) = r(E_T), where r is the rank function of the graphic
matroid of Cay(A, S) and E_T is the set of edges with labels in T ∪ (−T). So v is a polymatroid rank function on S
(monotone and submodular), though not itself a matroid rank: v({s}) can exceed 1.

For an ordering L = (s_1, …, s_q) of S (q = |S|), the *greedy vector* is
g^L_{s_i} = v({s_1, …, s_i}) − v({s_1, …, s_{i−1}}). For a vertex sequence p = (p_0, …, p_{n−1}) and d ∈ A let
cnt_d(p) = #{i : p_{i+1} − p_i = d} and pc_d(p) = cnt_d(p) + cnt_{−d}(p) (so pc_d = 2 cnt_d when d = −d).
pc_d is unchanged by translating p and by reversing p.

### Lemma 1 (translation counting)

Let p be a Hamiltonian path (distinct vertices, consecutive differences in S) and e = {u, u + s} an edge, s ∈ S.
Then #{a ∈ A : e is an edge of p + a} = pc_s(p).

*Proof.* {p_i + a, p_{i+1} + a} = {u, u + s} holds iff (a = u − p_i and p_{i+1} − p_i = s) or
(a = u + s − p_i and p_{i+1} − p_i = −s). The translations a obtained from different pairs (i, case) are distinct.
Two from the same case force p_i = p_j, so i = j. From (i, case 1) and (j, case 2) they force
p_j = p_i + s = p_{i+1}, so j = i + 1, and then p_{j+1} = p_j − s = p_i, contradicting distinctness. For the same i
the two cases give translations differing by s ≠ 0. So the count is cnt_s(p) + cnt_{−s}(p). This includes
involutions s = −s, where one step contributes two distinct translations. ∎

### Lemma 2 (snake paths realise the greedy vectors, in paired form)

For every ordering L of S there is a Hamiltonian path p^L of Cay(A, S) with pc_s(p^L) = g^L_s + g^L_{−s} for every
s ∈ S.

*Proof.* Write L = (s_1, …, s_q), H_i = ⟨s_1, …, s_i⟩ (H_0 = {0}) and g_i = g^L_{s_i} = n/|H_{i−1}| − n/|H_i|.
We build lists Q_i, each a Hamiltonian path of Cay(H_i, S ∩ H_i) starting at 0, with the invariant

  (\*) pc_d(Q_i) = (|H_i|/n) · (1 + [d = −d]) · Σ_{l ≤ i, s_l ∈ {d, −d}} g_l  for every d ∈ S.

Put Q_0 = (0). Given Q = Q_{i−1}, running from 0 to e, let s = s_i and r = [H_i : H_{i−1}]. If r = 1, put Q_i = Q
(then g_i = 0). Otherwise H_i is the disjoint union of the cosets H_{i−1} + ts, 0 ≤ t < r, and Q_i is the
concatenation of the blocks B_t = Q + ts (t even) and B_t = reverse(Q) + ts (t odd). B_t lists the coset
H_{i−1} + ts. An even block ends at e + ts and the next block starts at e + (t + 1)s; an odd block ends at ts and the
next starts at (t + 1)s. So Q_i is a Hamiltonian path of H_i. Its consecutive differences are those of Q (negated in
odd blocks) plus r − 1 joins equal to s. Since pc_d is invariant under translation and reversal,
pc_d(Q_i) = r · pc_d(Q) for d ∉ {s, −s} and pc_d(Q_i) = r · pc_d(Q) + (r − 1)(1 + [d = −d]) for d ∈ {s, −s}. As
r − 1 = (|H_i|/n) · g_i and r · |H_{i−1}| = |H_i|, (\*) is preserved. For i = q we have |H_q| = n, and the right
side of (\*) is g^L_d + g^L_{−d}: if d ≠ −d, the indices l with s_l ∈ {d, −d} are exactly the positions of d and
−d; if d = −d, it is 2 g^L_d. Put p^L = Q_q. ∎

Individual directed counts cnt_s(p^L) need not equal g^L_s; only the symmetrised count is used.

### Lemma 3 (the uniform vector lies in the anticore)

Let x_s = (n − 1)/|S| for every s ∈ S. Then x(T) := Σ_{s ∈ T} x_s ≤ v(T) for every T ⊆ S, and x(S) = v(S).

*Proof.* If ⟨T⟩ = A then x(T) ≤ x(S) = n − 1 = v(T). Otherwise let h = |⟨T⟩| < n. Since T ⊆ ⟨T⟩ ∖ {0},
|T| ≤ h − 1. Since S generates A and ⟨T⟩ ≠ A, S ⊄ ⟨T⟩, so |S| ≥ |T| + 1. Hence
|T|/|S| ≤ |T|/(|T| + 1) ≤ (h − 1)/h and x(T) ≤ (n − 1)(h − 1)/h ≤ n(h − 1)/h = v(T). This includes T = ∅. ∎

*Credit.* In substance Lemma 3 is known. It says the constant edge vector lies in the spanning-tree polytope
("uniform density"). Every connected vertex-transitive graph has edge connectivity equal to its degree (Mader 1971),
and a short counting step then gives uniform density. The edge-transitive case is Narayanan–Vartak (1981). Our
counting proof is self-contained. Since Hamiltonian paths are spanning trees, uniform density is necessary for
fairness; for vertex-transitive graphs it always holds, so this condition alone can never yield a counterexample.

### Lemma 4 (anticore ⊆ convex hull of the greedy vectors)

Let N be a finite set, v : 2^N → ℚ any set function with v(∅) = 0, F ⊆ N, R ⊆ N ∖ F, and x ∈ ℚ^R with
x(U) ≤ v(F ∪ U) − v(F) for all U ⊆ R and x(R) = v(F ∪ R) − v(F). Then x is a convex combination, with rational
coefficients, of the vectors g^{F,L} (L an ordering of R; g^{F,L}_{l_i} = v(F ∪ {l_1, …, l_i}) − v(F ∪ {l_1, …, l_{i−1}})).

*Proof,* by induction on |R|.
- **|R| = 0.** x is the empty vector, which is the greedy vector of the empty ordering; take coefficient 1.
- **|R| = 1.** x(R) = v(F ∪ R) − v(F) says x is the single greedy vector.
- **|R| ≥ 2, case (a): some U with ∅ ≠ U ⊊ R is tight** (x(U) = v(F ∪ U) − v(F)). Then x|_U satisfies the
  hypotheses for (F, U), and x|_{R∖U} satisfies them for (F ∪ U, R ∖ U), since
  x(W) = x(U ∪ W) − x(U) ≤ v(F ∪ U ∪ W) − v(F ∪ U). Both sets are nonempty and smaller than R. By induction both
  restrictions are rational convex combinations of greedy vectors, and g^{F,L_1} ⊕ g^{F∪U,L_2} = g^{F,L_1 L_2}.
  Multiply out the two combinations.
- **|R| ≥ 2, case (b): no proper nonempty U is tight.** Pick i ≠ j in R and move x along ±(e_i − e_j). The largest
  admissible steps ε₊ = min{slack(U) : i ∈ U, j ∉ U} and ε₋ = min{slack(U) : j ∈ U, i ∉ U} are positive rationals
  (the sets are nonempty because U = {i}, resp. {j}, qualifies). The endpoints x′ = x + ε₊(e_i − e_j) and
  x″ = x − ε₋(e_i − e_j) satisfy the hypotheses (the total is unchanged) and each has a proper nonempty tight set.
  Then x = (ε₋ x′ + ε₊ x″)/(ε₊ + ε₋), and case (a) applies to x′ and x″. ∎

*Credit.* Lemma 4 is known: it is Weber's theorem that the core is contained in the Weber set (R. J. Weber, 1988,
Theorem 14; Cowles Foundation Discussion Paper 471R, 1978), applied to the dual game v*(T) = v(N) − v(N ∖ T). Our
hypothesis is the anticore of v, which is the core of v*, and v* has the same marginal vectors as v up to
reversing the order. Weber's proof is the same split at a tight set; our step (b) replaces his compactness argument
by an explicit segment, which keeps the coefficients rational. See also Derks (1992). No submodularity is needed. Our
v is in fact submodular (it is the graphic-matroid rank evaluated on the edge classes E_T, see the Notation), so
Lemma 4 is also a case of Edmonds' polymatroid greedy theorem (1970) and Shapley's theorem on convex games (1971).

### Proof of Theorem 1

By Lemmas 3 and 4 (with F = ∅, R = S; S ≠ ∅ because n ≥ 2 and ⟨S⟩ = A) there are orderings L_1, …, L_m and rationals
λ_j ≥ 0 with Σ λ_j = 1 and Σ_j λ_j g^{L_j} = x. Let D ≥ 1 be a common denominator and μ_j = D λ_j ∈ ℕ. Take the
multiset containing, for every j and every a ∈ A, μ_j copies of the Hamiltonian path p^{L_j} + a (translation is an
automorphism, so translates of Hamiltonian paths are Hamiltonian paths). It has Dn ≥ 2 members. By Lemmas 1 and 2,
an edge e = {u, u + s} lies on

  Σ_j μ_j pc_s(p^{L_j}) = D Σ_j λ_j (g^{L_j}_s + g^{L_j}_{−s}) = D (x_s + x_{−s}) = 2D(n − 1)/|S|

members. This is independent of e and positive since n ≥ 2. (It is an integer because it counts paths.) ∎

**Lean.** Theorem 1 is proved in `FTAbelian.lean` along exactly these lines: Lemma 4 is `FTAbelian.weber`, Lemma 2 is
`inv_list`/`inv_step` (with invariant `Inv`), Lemma 3 is `adm_x`, Lemma 1 is `sum_count_edgesL`, and the assembly is
`fair_traversal_cayley`. See §7 for the statements.

### Theorem 1′ (paper only)

**Theorem 1′.** Let Γ be a finite group, |Γ| = n ≥ 2, and S = S^{−1} ⊆ Γ ∖ {1} a generating set such that ⟨s⟩ is
normal in Γ for every s ∈ S. Then Cay(Γ, S) (x ~ xs) is fair.

The normality condition is equivalent to ⟨T⟩ ⊴ ⟨T ∪ {s}⟩ for all T ⊆ S and s ∈ S. (⇒: ⟨T⟩ is generated by normal
subgroups, so it is normal in Γ. ⇐: T = {t} shows every s ∈ S normalises ⟨t⟩, and S generates Γ.) Examples:

- every Dedekind group (abelian, or Q_8 × Z_2^a × B with B abelian of odd order), with any S;
- Γ = Z_9 ⋊ Z_3 = ⟨a, b | a^9 = b^3 = 1, b a b^{−1} = a^4⟩ with S = {a^{±1}, (ab)^{±1}}. Here (ab)^3 = a^3, so
  ⟨a⟩ and ⟨ab⟩ have order 9 and index 3 in a group of order 27, hence are normal; ⟨b⟩ is not normal, so Γ is not
  Dedekind. (Example suggested by Fable.)

*Proof.* The proof of Theorem 1 goes through with left translations.
- *Lemma 1:* use the differences p_i^{−1} p_{i+1} and the translates g · p. The same distinctness argument applies,
  and pc_s is invariant under left translation and reversal (reversal inverts differences).
- *Lemma 2:* let H = H_{i−1} ⊴ K = H_i = ⟨H, s⟩, r = [K : H], and let Q be a Hamiltonian path of H from 1 to e.
  Put g_0 = 1, g_{t+1} = g_t e s e^{−1} (t even), g_{t+1} = g_t s (t odd), and B_t = g_t Q (t even),
  B_t = g_t reverse(Q) (t odd). At an even-to-odd join the vertices are g_t e and g_{t+1} e = g_t e s; at an
  odd-to-even join they are g_t and g_{t+1} = g_t s. So every join is a right multiplication by s. Since e ∈ H ⊴ K,
  g_t H = s^t H by induction, and K/H = ⟨sH⟩ has order r, so the blocks cover K exactly once.
- *Lemmas 3, 4* and the final count do not use commutativity. ∎

**Without normality, Lemma 2 can fail.** Lemma 2 needs the cosets of H_{i−1} to be permuted cyclically by s.
Example (suggested by Astra 6.2): in S_4 take S = {a, b, c} with a = (12), b = (34), c = (23), all involutions, and
L = (a, b, c). The subgroup orders are 1, 2, 4, 24, so Lemma 2 would need a Hamiltonian path with exactly 12 a-steps,
6 b-steps and 5 c-steps. None exists. The five c-steps cut such a path into six blocks lying in left cosets of
H = ⟨a, b⟩, each covering a different 4-element coset; twelve a-steps use the whole a-matching, so every block has
steps a, b, a with product aba = b. Successive block starts then differ by right multiplication by bc, which has
order 3, so the fourth block starts where the first did. A second example (suggested by Gemini 4 Neon) is D_6, the
dihedral group of order 12 with rotation ρ of order 6 and a reflection t, with S = {t, ρ³, tρ} and L = (t, ρ³, tρ),
which needs step counts (6, 3, 2). An exhaustive search (`code/nonnormal_witness.py`) confirms that no Hamiltonian
path has these counts in either graph (344 and 38 Hamiltonian paths from the identity, respectively).

This only shows that this proof does not extend; it says nothing against Fair Traversal for these graphs. For
instance, two reflections generating a dihedral group give a cycle, which is fair (delete each edge in turn).

## 3. Theorem 2: Geodesic Deletion is closed under Cartesian products (Lean-checked)

Say a connected graph H has **property GD+** if H − V(Q) is connected **and nonempty** for every geodesic Q of H,
including one-vertex geodesics. For a connected vertex-transitive graph with n ≥ 3 vertices, GD+ is the same as
Geodesic Deletion: a geodesic through all n vertices would make G a path (any further edge would shorten it), and a
vertex-transitive path has at most 2 vertices.

**Theorem 2.** If G_1 and G_2 are connected graphs and G_2 has GD+, then G_1 □ G_2 has GD+. (Connectedness of G_2
is needed: two isolated vertices satisfy the deletion condition, but K_2 times them is two disjoint edges.)

*Proof.* (The idea is due to Gemini 4 Neon; the proof was checked by us and by the referees.) Let
P = ((x_0, y_0), …, (x_L, y_L)) be a geodesic of G = G_1 □ G_2. Each step changes exactly one coordinate and
d_G = d_1 + d_2. Deleting consecutive repetitions from (x_t) gives a walk P_1 of G_1, and from (y_t) a walk P_2 of
G_2; their lengths add up to L = d_1(x_0, x_L) + d_2(y_0, y_L), so both are geodesics (one may be a single vertex).

(i) For a ∈ V(G_1), the indices t with x_t = a form an interval, because P_1 visits a at most once. On it only y
changes, so S_a = {y : (a, y) ∈ V(P)} is empty or the vertex set of a subpath of P_2, which is a geodesic of G_2.
Hence the fibre F_a = {a} × (V(G_2) ∖ S_a) induces a connected graph: G_2 itself if S_a = ∅, and by GD+ otherwise.

(ii) By GD+ for P_2 there is b* ∈ V(G_2) ∖ V(P_2). Every vertex of P has second coordinate in V(P_2), so the whole
copy V(G_1) × {b*} avoids P. It induces a copy of G_1, which is connected, and it meets every fibre F_a in (a, b*).

So G − V(P) = ⋃_a F_a is connected and nonempty. ∎

**Lean.** `GDProduct.gdPlus_boxProd` proves Theorem 2 exactly as stated: `GDPlus` is, word for word, the conclusion
of the Left to Solve statement #334 for one graph (Mathlib's `Connected` includes nonemptiness, so it is GD+), and the
only hypotheses are that G_1 and G_2 are connected and G_2 has GD+; no finiteness or vertex-transitivity is assumed.
The two #334-shaped versions in `GDProduct.lean` are **corollaries with extra hypotheses**, not the one-sided theorem:
`geodesicDeletion_boxProd` assumes both factors finite and vertex-transitive and |V(G_2)| ≥ 3 (and also concludes that
G_1 □ G_2 satisfies the hypotheses of #334), and `gd_boxProd` assumes the conditional form `GD` of #334 ("if
connected, vertex-transitive and with ≥ 3 vertices, then GD+") for **both** factors, both finite and
vertex-transitive, one of them with at least 3 vertices. Note that this conditional `GD` holds vacuously for K_2,
whereas GD+ fails for K_2; Theorem 2 needs GD+ itself for the second factor. See §7.

**Corollary 2.1** (Lean-checked for Hamming graphs and hypercubes: `gdPlus_top`, `gdPlus_hamming`, `gdPlus_Q2`,
`gdPlus_hypercube`; the C_m base case and the general families of tori, rook graphs and prisms are paper only;
`Check.lean` has the instance K_3 □ K_3). Let G_2 be a connected
vertex-transitive graph with at least 3 vertices that satisfies Geodesic Deletion, and G_1 any connected graph. Then G_1 □ G_2 satisfies the conclusion of Geodesic Deletion. Starting from
K_q (q ≥ 3), C_m (m ≥ 3) and Q_2 = C_4, which have GD+ (for K_q and C_m this is in Gillibert's note; C_4 minus a
geodesic is a path or a vertex), and inducting, Geodesic Deletion holds for:
- Hamming graphs H(d, q) = K_q^{□d} with q^d ≥ 3;
- hypercubes Q_d, d ≥ 2;
- discrete tori C_{m_1} □ ⋯ □ C_{m_k}, all m_i ≥ 3;
- rook graphs K_p □ K_q with pq ≥ 3;
- prisms H □ K_2 over connected vertex-transitive H with |H| ≥ 3 satisfying Geodesic Deletion.

*Credit.* The hypercube case Q_d, d ≥ 4, also follows from Esfahanian (1989): Q_d minus at most 2d − 3 vertices is
connected unless some vertex loses all its neighbours, a geodesic has at most d + 1 ≤ 2d − 3 vertices, and since
Q_d is bipartite a vertex off a geodesic has at most 2 neighbours on it. (d ≤ 3 is a finite check.)

**Corollary 2.2.** A vertex-transitive counterexample to Geodesic Deletion with the fewest vertices is
Cartesian-prime.

*Proof.* Let G be such a counterexample and suppose G is not prime. Every prime factor of a connected
vertex-transitive graph is vertex-transitive (Hammack–Imrich–Klavžar, *Handbook of Product Graphs*, 2nd ed., 2011,
via unique prime factorisation and the structure of the automorphism group of a product). If some prime factor H has
at least 3 vertices, write G = G′ □ H. Then H is connected, vertex-transitive and smaller than G. If H satisfies
Geodesic Deletion, it has GD+ and Theorem 2 gives GD for G, a contradiction; otherwise H is a smaller
counterexample, also a contradiction. If every prime factor is K_2, G is a hypercube Q_d with d ≥ 2, which satisfies
Geodesic Deletion by Corollary 2.1. ∎

**Remark (a trivial range).** If diam(G) + 1 < κ(G), Geodesic Deletion holds, since a geodesic has at most
diam(G) + 1 vertices. A connected vertex-transitive graph of degree d ≥ 2 has κ ≥ 2(d + 1)/3 (Watkins 1970; Mader
1970), so Geodesic Deletion holds whenever diam(G) < (2d − 1)/3. Example: every Johnson graph J(n, k) with more than
3 vertices. Take 1 ≤ k ≤ n − k; then diam = k and κ = k(n − k) (Watkins 1970, edge-transitive case). For k = 1,
n ≥ 4 gives k + 1 = 2 < n − 1; for k ≥ 2, k + 1 < 2k ≤ k(n − k).

## 4. Theorem 3: Fair Traversal is closed under Cartesian products (Lean-checked)

**Theorem 3.** If G_1 and G_2 are connected vertex-transitive graphs (n_i ≥ 2 vertices, degree d_i) that are fair,
then G_1 □ G_2 is fair.

*Proof.* (Sketch by Gemini 4 Neon; written out and checked by Fable; checked again by the referees.) Let F_i be a
fair multiset for G_i. Since G_i has n_i d_i/2 edges and each path has n_i − 1, a uniformly chosen member of F_i
contains a given edge with probability p_i = 2(n_i − 1)/(n_i d_i). Choose P_1 = (u_1, …, u_{n_1}) ∈ F_1,
P_2 = (v_1, …, v_{n_2}) ∈ F_2, α ∈ Aut(G_1) and β ∈ Aut(G_2), uniformly and independently.

*Snake A.* Traverse αP_1 in the fibre over βv_1, step along βv_1 βv_2 from the end αu_{n_1}, traverse αP_1
backwards in the next fibre, step along βv_2 βv_3 from αu_1, and so on. This is a Hamiltonian path of G_1 □ G_2.
- It uses a G_1-edge e × {v} iff e ∈ αP_1, which has probability p_1 for every e (for fixed α, because F_1 is fair).
- It uses a G_2-edge {a} × f iff f is an edge of βP_2, say the j-th (its position is unique), and a is the endpoint
  αu_{n_1} or αu_1 fixed by the parity of j. Given (P_2, β), the endpoint is uniformly distributed over V(G_1),
  because α is uniform and Aut(G_1) is transitive. So the probability is p_2/n_1 for every G_2-edge. Only the
  marginal of each endpoint matters, not their joint law.

*Snake B* (roles swapped) uses each G_2-edge with probability p_2 and each G_1-edge with probability p_1/n_2.

Using snake A with weight λ and snake B with weight 1 − λ equalises the two edge classes when
λ p_1 + (1 − λ) p_1/n_2 = λ p_2/n_1 + (1 − λ) p_2, that is,

  λ = [n_1 d_1 (n_2 − 1) − d_2 (n_1 − 1)] / [(n_1 − 1)(n_2 − 1)(d_1 + d_2)],
  1 − λ = [n_2 d_2 (n_1 − 1) − d_1 (n_2 − 1)] / [(n_1 − 1)(n_2 − 1)(d_1 + d_2)].

From 1 ≤ d_i ≤ n_i − 1, the first numerator is at least n_1(n_2 − 1) − (n_2 − 1)(n_1 − 1) = n_2 − 1 > 0 and the
second at least n_1 − 1 > 0, so 0 < λ < 1. λ is rational and all the distributions are uniform on finite sets, so
clearing denominators gives a fair multiset: with λ = a/b, take a copies of the snake-A multiset (one path for each
choice of (P_1, P_2, α, β)) and b − a copies of the snake-B multiset. ∎

**Lean.** `FTProduct.ft_boxProd` proves Theorem 3 for finite vertex-transitive G and H with at least two vertices
each, with hypotheses and conclusion `FTConcl`, which is #339's conclusion word for word (`Check.lean` displays the
definition and checks `FTConcl G ↔ FairFamily G` by `Iff.rfl`). Connectedness is not assumed; it follows from the
conclusion of #339, which provides a Hamiltonian path. The formal proof is the same argument in counting form
(suggested by Fable): each fair family is first averaged over the automorphism group, which makes it *balanced*
(every vertex is the first vertex of the same number of paths, and the last vertex of the same number); snakes are
taken over all pairs of paths; the two snake families are mixed with positive integer weights obtained from the
strict inequalities behind 0 < λ < 1. The paths are handled as lists (`IsHamList`) and converted back to Mathlib walks
at the end.

**Examples.** Theorem 3 applies beyond Theorem 1. Any edge-transitive graph with a Hamiltonian path is fair (average
one Hamiltonian path over the automorphism group), so, for example, the Petersen graph is fair and so is
Petersen □ C_m (m ≥ 3). For m ≥ 3 the graph Petersen □ C_m is neither edge-transitive nor a Cayley graph (proof
below, following the referees' arguments; not needed elsewhere). Not every product covered by Theorem 3 has these
properties: K_2 □ K_2 = C_4 is a Cayley graph and edge-transitive.

*Proof.* Write D_m for the dihedral group of order 2m and view the Petersen vertices as the 2-subsets of {1, …, 5}.
- The Petersen graph is Cartesian-prime (it has no 4-cycle) and shares no prime factor with C_m (for m = 4,
  C_4 = K_2 □ K_2). So every automorphism of the product is a product of automorphisms of the factors, the
  automorphism group is S_5 × D_m, and it preserves the two edge classes. Hence the graph is not edge-transitive.
- Suppose Γ ≤ S_5 × D_m acts regularly, so |Γ| = 10m. Its projection B ≤ D_m is transitive on the cycle, and the
  kernel K = Γ ∩ (S_5 × 1) acts freely on the Petersen vertices. Since |B| ≤ 2m, |K| ≥ 5, and freeness gives
  |K| ∈ {5, 10}. Every involution of S_5 fixes a 2-subset, so K has no involution: |K| = 5, K ≅ C_5 and B = D_m.
- The projection A ≤ S_5 of Γ normalises K, so A ≤ N_{S_5}(C_5) = C_5 ⋊ C_4 of order 20. A is transitive on the 10
  vertices, so |A| ∈ {10, 20}. If |A| = 10, A would act regularly on the 10 vertices, but its involutions fix
  2-subsets; so |A| = 20 and A/K ≅ C_4.
- Then (a, b) ↦ aK is a well-defined surjection from B = D_m onto C_4 (well defined because the kernel of Γ → B is
  K). This is impossible: the abelianisation of D_m has exponent at most 2. ∎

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

- *L ≤ 2.* At most 3 vertices are deleted. A connected vertex-transitive graph of degree d ≥ 2 has vertex
  connectivity at least 2(d + 1)/3 (Watkins 1970), so κ(G) ≥ 10/3, i.e. κ(G) ≥ 4; and |ℤ²/Λ| ≥ 5, because 0, ±e₁, ±e₂ have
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
rejected disconnected inputs as checked, and no input was rejected). `check_lemmas.py` tests, for every lattice of index n with no nonzero vector of ℓ¹-norm ≤ 2 (that is, every degree-4 quotient; one
per orbit of the 8 grid symmetries) and every geodesic
from 0, that the lift is monotone, that every contact has diagonal δ and |i − j| ≤ 2, that for L ≥ 3 every contact
vector is one of the eight listed with the stated word shape, and, when there is no contact, that the collar misses
Z + Λ and is grid-connected (it does not compare the collar with the four-piece decomposition): no failure for n = 5, …, 40
(50,413 geodesics, 2,444 with a contact; `lemmas_5_40.out`) and n = 41, …, 64 (1,489,516 geodesics, 6,654 with
a contact; `lemmas_41_64.out`); each file's counts are cumulative within its own range. `brute4.py` (shipped; needs pynauty) compares the isomorphism classes
from `gen4.py` with a brute-force enumeration of all abelian groups and generating 4-sets; it agreed for n ≤ 32 when
run during development, but its output is not part of this package. None of these runs is needed for the proof.

**Not in Lean.** This release does not formalise Theorem 4; a formalisation would need the ℤ² lift and Watkins'
connectivity bound (or a direct proof of 4-connectivity).

## 6. Remarks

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

## 7. The Lean formalisation (Theorems 1, 2 and 3)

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

Theorems 1′ and 4 and Corollary 2.2 are not formalised.

This is not a Left to Solve submission: the Left to Solve statements are the full conjectures, which remain open.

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
| Theorem 4 | **new as far as we searched**. No statement on deleting a geodesic (or any long path) from a 4-regular circulant or grid torus was found; fault-tolerance and restricted-connectivity results for circulants (Bermond–Comellas–Hsu 1995 survey, §3) delete a bounded number of vertices, while every C_n(a, b) has geodesics with at least about √(n/2) vertices (the diameter is at least that, by counting a ball), and C_n(1, 2) has geodesics with about n/4. The tori C_m □ C_n were already covered by Theorem 2. |
| Lattice model of type (i) | **known, standard**: 4-regular circulants as ℤ²/Λ with the grid adjacency (the L-shaped tile model of double-loop networks: Wong–Coppersmith 1974†, Fiol–Yebra–Alegre–Valero 1987†, as described in the Bermond–Comellas–Hsu survey); the distance formula d(0, πv) = min_λ ‖v − λ‖₁ is eq. (17) of Gan–Mokhtar–Zhou (2015), attributed there to Žerovnik–Pisanski (1993)†. Monotone lifts of geodesics are implicit in minimum distance diagrams. |
| Collar lemma (Case I) | **known in substance**: a special case of the border-connectedness theorem of digital topology (Rosenfeld 1974†; Kong–Rosenfeld 1989, Theorem 6.1), in the (4, 8) adjacency convention: the complement of a staircase is one 4-component, and N(T) is its border. Our proof is self-contained. |
| Contacts, rerouting and Case II of type (i); types (ii) and (iii) | **new as far as we searched**. Types (ii) and (iii) are reduced by elementary group theory to Theorem 2 (C_m □ C_4, Möbius ladder □ K_2, Q_4, K_4 □ K_2), to the type (i) argument (I = {0, b + c}), or to a direct argument (K_{4,4}). |
| 4-connectivity (Case II, L ≤ 2) | **known**: Watkins (1970); for circulants also Boesch–Tindell (1984)†. |

**Authorship and AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code
agents (Anthropic) directed by the author. Theorem 2's idea and Theorem 3's sketch came from brainstorms with
Gemini 4 Neon (Google). Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example, refereed
Theorems 1–3, proposed the contact and collar argument and the type (ii) reduction for Theorem 4, and suggested the
counting form of Theorem 3 used in Lean; Gemini 4 Neon independently proposed another proof of Theorem 4. Astra 6.2
(OpenAI) and Gemini 4 Neon refereed the mathematics of v1.0, and later Theorem 4 and the Lean statements of Theorems 2
and 3, independently, and reviewed each release separately before publication; they also suggested the two examples
after Theorem 1′ and the proof for Petersen □ C_m (`reviews/`, `REVIEW-RESPONSES.md`). The author directed the work
and is responsible for it.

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
- R. Hammack, W. Imrich, S. Klavžar, Handbook of Product Graphs, 2nd ed., CRC Press 2011, doi:10.1201/b10959.
- M.-C. Kao, Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs, v1.2.0, Zenodo
  2026, doi:10.5281/zenodo.24598314.
- T. Y. Kong, A. Rosenfeld, Digital topology: introduction and survey, Comput. Vision Graphics Image Process. 48
  (1989) 357–393, doi:10.1016/0734-189X(89)90147-3.
- W. Mader, Über den Zusammenhang symmetrischer Graphen, Arch. Math. 21 (1970) 331–336, doi:10.1007/BF01220924.
- W. Mader, Minimale n-fach kantenzusammenhängende Graphen, Math. Ann. 191 (1971) 21–28, doi:10.1007/BF01433466.
- H. Narayanan, M. N. Vartak, On molecular and atomic matroids, LNM 885 (1981) 358–364, doi:10.1007/BFb0092281.
- A. Rosenfeld, Adjacency in digital pictures, Inform. Control 26 (1974) 24–33, doi:10.1016/S0019-9958(74)90696-2.
- L. S. Shapley, Cores of convex games, Internat. J. Game Theory 1 (1971) 11–26, doi:10.1007/BF01753431.
- M. E. Watkins, Connectivity of transitive graphs, J. Combin. Theory 8 (1970) 23–29,
  doi:10.1016/S0021-9800(70)80005-9.
- R. J. Weber, Probabilistic values for games, in A. E. Roth (ed.), The Shapley Value, Cambridge Univ. Press 1988,
  101–120, doi:10.1017/CBO9780511528446.008 (Cowles Foundation Discussion Paper 471R, 1978).
- D. Witte, J. A. Gallian, A survey: Hamiltonian cycles in Cayley graphs, Discrete Math. 51 (1984) 293–304,
  doi:10.1016/0012-365X(84)90010-4.
- C. K. Wong, D. Coppersmith, A combinatorial problem related to multimodule memory organizations, J. ACM 21
  (1974) 392–402, doi:10.1145/321832.321838.
- J. Žerovnik, T. Pisanski, Computing the diameter in multiple-loop networks, J. Algorithms 14 (1993) 226–243,
  doi:10.1006/jagm.1993.1011.
