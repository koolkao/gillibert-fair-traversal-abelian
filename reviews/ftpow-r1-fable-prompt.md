You are an independent, skeptical referee (graph theory / group theory). Do not use any tools. Below are three notes: FT-ABELIAN.md (background, Theorem 1 and the Weber-type Lemma 4), FT-DIHEDRAL.md (Theorem 7, generalized dihedral groups; treat it as given but flag anything in it that FT-POWER relies on and that is false), and FT-POWER.md (NEW: Theorem 8, the note to referee). Check Theorem 8 line by line: the model and classes (§1), Lemma 0, Lemma A (both cases; and the claim that (O) makes every cyclic section satisfy (a) or (b)), Lemma B Family 1 and Family 2 (every edge claim, disjointness/covering, end-side bookkeeping, per-element vs per-class counts with pairs {b, b*}), the transfer of the blend (§4: are the dihedral Lemmas 3-4 really valid for arbitrary F ⊆ A and all subsets, so that class-closed subsets suffice?), and the corollaries (are SD, M, groups with a cyclic subgroup of index 2 of order 2^a p^b really instances?). Give: verdict CORRECT / FIXABLE GAPS / WRONG, then a numbered list of issues with severity.

===== FT-ABELIAN.md =====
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

===== FT-DIHEDRAL.md =====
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

===== FT-POWER.md =====
# Fair Traversal for index-2 extensions by a power automorphism (Lane D run 7, 27 Nov 2026, draft)

Extends Theorem 7 / Corollary 7′ (`FT-DIHEDRAL.md`, under review; not edited) from τ acting by inversion to τ acting
by any power map a ↦ ka. Covers the semidihedral groups SD_{2^n}, the modular groups M_{2^n}, and with Theorem 7 every
2-group with a cyclic maximal subgroup.

**Theorem 8.** Let A be a finite abelian group with exponent e, k an integer with k² ≡ 1 (mod e), and z ∈ A with
kz = z. Let Γ = Γ(A, k, z) = A ∪ Aτ be the group with τaτ⁻¹ = ka (a ∈ A) and τ² = z. Assume

  (O) k ≡ 1 or k ≡ −1 modulo the odd part o of e.

Then for every S ⊆ Γ ∖ {1} with S = S⁻¹ and ⟨S⟩ = Γ, Cay(Γ, S) (x ~ xs) satisfies Fair Traversal.

(O) holds automatically when o is a prime power (k² ≡ 1 mod p^b forces k ≡ ±1), e.g. when |A| = 2^a p^b, and for
k = ±1 (k = −1 is Theorem 7 / 7′; k = 1, Γ abelian, is Theorem 1).

**Corollary 8′.** Fair Traversal holds for every connected Cayley graph of
* the semidihedral groups SD_{2^n} = ⟨ρ, τ | ρ^{2^{n−1}}, τ², τρτ⁻¹ = ρ^{2^{n−2}−1}⟩ and the modular groups
  M_{2^n} = ⟨ρ, τ | ρ^{2^{n−1}}, τ², τρτ⁻¹ = ρ^{2^{n−2}+1}⟩ (n ≥ 4); with Theorem 7 / 7′ and Theorem 1, of every
  finite 2-group with a cyclic subgroup of index 2 (Z_{2^n}, Z_{2^{n−1}} × Z_2, D, Q, SD, M);
* every group with a cyclic subgroup C of index 2 and |C| = 2^a p^b (p an odd prime): every automorphism of a cyclic
  group is a power map, so such a group is a Γ(C, k, z);
* more generally every Γ(A, k, z) with (O), e.g. SD_16 × Z_3 or M_16 × Z_9 (A = Z_8 × Z_3 or Z_8 × Z_9, k ≡ 3 or 5
  mod 8 and ≡ 1 mod the odd part).

Condition (O) is needed by the method, not (as far as we know) by the conjecture: see §6.

## 1. Model

m = |A|, n = 2m; identify a ↔ (a, 0), aτ ↔ (a, 1). Multiplication: (a,0)(b,0) = (a+b, 0), (a,0)(b,1) = (a+b, 1),
(a,1)(b,0) = (a+kb, 1), (a,1)(b,1) = (a+kb+z, 0). (This is a group: θ = k· is an automorphism of A with θ² = id and
θ(z) = z.) Write S = R ∪ Fτ with R = −R ⊆ A ∖ {0} and F ⊆ A. Right multiplication gives the edges

  (a, 0) ~ (a + r, 0),  (a, 1) ~ (a + kr, 1)   (r ∈ R),       (a, 0) ~ (a + b, 1)   (b ∈ F).

The edge of (a, 1) by bτ is {(a,1), (a+kb+z, 0)} = {(a′,0), (a′+b*,1)} with a′ = a+kb+z and b* = −kb − z; since
(bτ)⁻¹ = b*τ and S = S⁻¹, F is closed under b ↦ b* (an involution: b** = k²b + kz − z = b). So the edge set is that
of the Dih(A) model of FT-DIHEDRAL §1 except that side 1 carries Cay(A, kR) instead of Cay(A, R). Left
multiplication by (g, 0) is the translation (x, i) ↦ (x + g, i), an automorphism.

Classes (left-translation orbits of edges): C_R = the pairs {r, −r} ⊆ R (a class contains the side-0 edges labelled
±r and the side-1 edges with difference ±kr), and the reflection classes {b, b*} ⊆ F (size 1 when bτ is an
involution, 2 otherwise). As in FT-DIHEDRAL §1 (translation count, valid in any group), a rational convex combination
of Hamiltonian paths with average class vector w*_c = |c|(n − 1)/|S| gives a fair multiset. r = |R|, f = |F|
(element counts), |S| = r + f.

**Lemma 0 (subgroups).** Every subgroup of A is k-invariant. Let T = T_R ∪ T_Fτ be a union of classes and
W = ⟨T_R, T_F − T_F⟩ ≤ A. If T_F = ∅, ⟨T⟩ = ⟨T_R⟩; otherwise, for any b ∈ T_F, ⟨T⟩ = W ∪ (W + b)τ and |⟨T⟩| = 2|W|.

*Proof.* ka ∈ ⟨a⟩. Let T_F ≠ ∅, b ∈ T_F, H = W ∪ (W + b)τ. H ⊆ ⟨T⟩: T_R ⊆ ⟨T⟩, and c − c′ = (cτ)(c′τ)⁻¹ for
c, c′ ∈ T_F (indeed (c,1)(c′,1)⁻¹: (c,1) = (c − c′, 0)(c′, 1)), and (w + b)τ = w·bτ. H is a subgroup:
(w,0)(w′,0), (w,0)(w′+b,1) ∈ H; (w+b,1)(w′,0) = (w+b+kw′, 1) ∈ H (kW = W); (w+b,1)(w′+b,1) =
(w + kw′ + b + kb + z, 0) = (w + kw′ + (b − b*), 0) ∈ H since b* ∈ T_F (T is a union of classes). T ⊆ H
(c = (c − b) + b). ∎

So for every union of classes, v(T) = n − n/|⟨T⟩| is given by exactly the formula of the Dih(A) model with the same
(A, R, F) (FT-DIHEDRAL §3), and k does not enter. In particular ⟨S⟩ = Γ iff F ≠ ∅ and K_0 + K_F = A, where
K_0 = ⟨R⟩, K_F = ⟨F − F⟩; M_R = [A : K_0], M_F = [A : K_F]. Note b − b* ∈ K_F, so F ⊆ b_1 + K_F and
⟨Fτ⟩ = K_F ∪ (K_F + b_1)τ.

## 2. Lemma A (alternating snake)

Let q ≥ 1 and k an integer with gcd(k, q) = 1. Call a sequence c_0 = 0, c_1, …, c_{q−1} of integers *alternating* if
c_{t+1} − c_t ∈ {k, −k} for even t and ∈ {1, −1} for odd t, and the c_t are distinct mod q.
(a) If k ≡ ±1 (mod q), an alternating sequence exists.  (b) If q is even, an alternating sequence exists.

*Proof.* (a) If k ≡ ε (mod q), ε = ±1, take steps εk (even t) and +1 (odd t): c_t ≡ t.
(b) k is odd. Let g = gcd(k + 1, q) (even) and h = q/g. Take g/2 super-blocks; super-block j (j = 0..g/2 − 1) is
x_j, x_j + k, x_j + (k+1), x_j + (k+1) + k, …, x_j + (h−1)(k+1), x_j + (h−1)(k+1) + k, i.e. h pairs
(+k, +1) with the last +1 omitted, and super-block j + 1 starts one step −1 after the last element of super-block j:
x_{j+1} = x_j + (h−1)(k+1) + k − 1 = x_j + h(k+1) − 2 ≡ x_j − 2 (mod q) (as q | h(k+1)). The steps alternate
k-type / 1-type and start with +k. Super-block j covers the residues x_j + ⟨k+1⟩ (even positions) and
x_j + k + ⟨k+1⟩ (odd positions) of Z_q, h elements each (j′(k+1), 0 ≤ j′ < h, are distinct mod q since
⟨k+1⟩ = gZ_q has h elements). ⟨k+1⟩ = gZ_q has the g cosets i + gZ_q (0 ≤ i < g); x_j ≡ −2j covers the even i,
x_j + k (k odd, g even) the odd i, each exactly once for 0 ≤ j < g/2. So all q residues are covered once. ∎

(For odd q with k ≢ ±1, e.g. q = 15, k = 4, no alternating sequence exists (exhaustive search); this is where (O)
is used.)

Under (O), every quotient L′/L of subgroups L ≤ L′ ≤ A that is cyclic of order q satisfies (a) or (b): if q is odd,
q | o and k ≡ ±1 mod q.

## 3. Lemma B (two realisable families)

Let L_R be an ordering of C_R (representatives r_1..r_a) and L_Φ an ordering of the reflection classes, written as an
ordering b_1, …, b_f of F in which the two elements of each class of size 2 are adjacent. Then there are Hamiltonian
paths with class vectors (g^{L_R}(v_{R,1}), g^{L_Φ}(v_{F,1})) (Family 1) and (g^{L_R}(v_{R,2}), g^{L_Φ}(v_{F,2}))
(Family 2), where v_{R,i}, v_{F,i} are the set functions of FT-DIHEDRAL Lemma 2 (equal, by Lemma 0, to
U ↦ v(U), U ↦ v(U ∪ Fτ) − v(Fτ), T ↦ v(R ∪ Tτ) − v(R), T ↦ v(Tτ)) and the greedy vectors are taken over classes.

In both families the paths below have, *per element* b ∈ F, exactly the reflection counts of the dihedral
construction for the element ordering (b_1..b_f); summing over a class {b, b*} (adjacent in the ordering) gives the
class increment of v_{F,i}, because the class-prefix sets are element-prefix sets. Rotation counts are per class.

*Family 1 (rotations first).*
1. FT-DIHEDRAL Lemma 1 on K_0 with (r_1..r_a): Q_0 = (q_0 = 0, …, q_{h−1} = u), h = |K_0|, steps r_j, class c_j
   used [K_0 : K^{(j−1)}] − [K_0 : K^{(j)}] times.
2. P_1 = (q_0,0), …, (q_{h−1},0), then (u + b_1 + k(u − q_i), 1) for i = h−1, …, 0. The edge (u,0) ~ (u+b_1,1) is the
   reflection b_1; consecutive side-1 vertices differ by k(q_{i+1} − q_i) = k·(±r_j), a side-1 edge of class c_j. The
   side-1 vertices are distinct and form b_1 + K_0 (kK_0 = K_0). P_1 covers K_0×{0} ∪ (b_1 + K_0)×{1} and ends at
   (b_1 + (1+k)u, 1), with (1+k)u ∈ K_0.
3. In Ā = A/K_0 the classes of b_1 − b_j (j ≥ 2) generate (K_0 + K_F = A). FT-DIHEDRAL Lemma 1 in Ā gives indices
   i_1, i_2, … such that ā_0 = 0, ā_t = ā_{t−1} + (b_1 − b_{i_t}) runs through Ā. Put a_0 = 0,
   a_t = a_{t−1} + (1+k)u + b_1 − b_{i_t}; then a_t ≡ ā_t mod K_0.
4. Concatenate a_0 + P_1, a_1 + P_1, …: block t − 1 ends at (a_{t−1} + b_1 + (1+k)u, 1), which is joined to
   (a_t, 0) by the reflection edge with label b_{i_t}. Block t covers (a_t + K_0)×{0} ∪ (a_t + b_1 + K_0)×{1};
   these are disjoint for distinct ā_t and cover A × {0, 1}.
5. Counts: as in FT-DIHEDRAL (side 1 of each block repeats the rotation counts of Q_0): c_j:
   2M_R([K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]); b_1: M_R; b_j (j ≥ 2): [Ā : B̄_{j−1}] − [Ā : B̄_j].

*Family 2 (reflections first).*
1. Haar part, verbatim FT-DIHEDRAL Family 2 step 1 (it uses only the edges (a,0) ~ (a+b,1), which are the same here):
   a path P of K_F×{0} ∪ (K_F + b_1)×{1} from (0,0), alternating between the sides, so it ends on side 1.
2. Add c_1, …, c_a in turn: L_j = ⟨K_F, r_1..r_j⟩, q = [L_j : L_{j−1}], L_j/L_{j−1} cyclic generated by r_j + L_{j−1},
   on which multiplication by k is an automorphism. The current P covers L_{j−1}×{0} ∪ (L_{j−1}+b_1)×{1}, from (0,0)
   to (v, σ). If q = 1 do nothing. Otherwise:
   * σ = 0: blocks g_t + P, g_0 = 0, g_{t+1} = g_t + v + r_j (side-0 joins (g_t + v, 0) ~ (g_t + v + r_j, 0)); the
     g_t ≡ t r_j cover L_j/L_{j−1}. Ends on side 0.
   * σ = 1: take an alternating sequence (c_t) for (q, k) (Lemma A; (O)) and g_t = c_t r_j. Block t is g_t + P for
     even t (from (g_t,0) to (g_t+v,1)) and g_t + reverse(P) for odd t (from (g_t+v,1) to (g_t,0)). Even t: the
     join (g_t + v, 1) ~ (g_t + v ± k r_j, 1) = (g_{t+1} + v, 1) is a side-1 edge of class c_j; odd t: the join
     (g_t, 0) ~ (g_t ± r_j, 0) = (g_{t+1}, 0) is a side-0 edge of class c_j. The g_t are distinct mod L_{j−1}, so the
     blocks cover (L_j)×{0} ∪ (L_j + b_1)×{1}. The new path starts at (0,0) and ends on side 1 if q is odd (last
     block forward), on side 0 if q is even.
   Counts: q copies of the old counts plus q − 1 joins of class c_j, as in FT-DIHEDRAL.
3. At the end L_a = K_F + K_0 = A. ∎

## 4. Blending

Verbatim FT-DIHEDRAL §4, with ground sets C_R and the reflection classes Φ. By Lemma 0 the set functions
v_{R,i}, v_{F,i}, the numbers V_1, V_2, D, N_λ, N_{1−λ}, λ and the target totals are exactly those of the Dih(A)
model with the same (A, R, F) (r, f element counts; w*(T) = |T|(2m−1)/(r+f) for every union T of classes). The
anticore conditions needed here, (R) for unions U ⊊ C_R and (F) for unions T ⊊ F of classes, are among those proved
in FT-DIHEDRAL Lemmas 3 and 4, which hold for every subset T ⊊ F of an arbitrary F ⊆ A (they use only
|T| ≤ |⟨T − T⟩|, f ≤ |K_F|, r ≤ |K_0| − 1 and K_0 + K_F = A). With Lemma B and the Weber-type lemma
(FT-ABELIAN Lemma 4) applied to v^λ_R on C_R and v^λ_F on Φ, w* is a rational convex combination of class vectors
of Hamiltonian paths; take all left translates. (R = ∅: Family 1 alone, as in FT-DIHEDRAL; m = 1: K_2.) ∎

## 5. Checks (scratchpad laneD7/, session 0dd606a7)

* `exp_t8.py` / `run_t8.py`: builds Family 1 and Family 2 exactly as above for random Γ(A, k, z) with (O)
  (A ∈ Z_6, Z_8, Z_9, Z_10, Z_12, Z_16, Z_18, Z_20, Z_24, Z_36, Z_40, Z_48, Z_4×Z_2, Z_4², Z_5², Z_8×Z_2,
  Z_12×Z_2, Z_16×Z_2, every admissible k and z), random R, F (F closed under *), random orderings: 21,000
  instances × 2 families, every path Hamiltonian in Cay(Γ, S) (edges checked by group multiplication) with class
  counts equal to the greedy vector of v(T) = n − n/|⟨T⟩| computed from the group; Lemma A's non-trivial case (b)
  exercised 444 times.
* `blend_t8.py`: exact Fraction check of 0 ≤ λ ≤ 1 and of (R), (F) on all unions of classes with v computed from
  the group, and of Lemma 0's order formula: 3,000 random instances (including Z_15, Z_21 without (O)), 44,775
  inequalities, 0 failures.
* `test2.py` (nested-realisability DP `nest.py`, independent of the constructions): for Z_8 (k = 3, 5),
  Z_12 (5, 7), Z_16 (7, 9), Z_24 (5, 7, 11, 13, 17, 19), Z_8×Z_2 (3, 5), Z_12×Z_2 (5, 7), all z, 30–40 random S
  each: every R-first and F-first ordering realisable, target in the hull. Z_15 (k = 4, 11) and Z_21 (k = 8, 13),
  which violate (O): F-first failures, as predicted by §2.
* Census (Lane D run 2): every VT graph on ≤ 47 vertices is fair; this includes all Γ(A, k, z) of order ≤ 47.

## 6. Limits of the method (where (O) fails, and beyond power maps)

* Γ = Z_15 ⋊_4 Z_2 ≅ Z_3 × D_5, S = {τ, ρ^{±1}} (two 15-cycles, steps +1 and +4, joined by the matching
  (a,0) ~ (a,1)): the reflections-first greedy vector (14, 15) is not realisable, the rotations-first one is (28, 1),
  and the target (58/3, 29/3) is not in the hull of realisable greedy vectors: any proof must use non-nested
  Hamiltonian paths (the census says the graph is fair).
* Non-power θ (e.g. Z_3² with θ = diag(1, −1), i.e. Z_3 × S_3, or θ on Z_2³ not fixing ⟨R⟩): rotations-first
  orderings can fail when ⟨R⟩ is not θ-invariant, and the hull of realisable greedy vectors can miss the target
  (`test1.py`: 62 of 3,600 sampled S on order 18).
* Dedekind/Hamiltonian groups: already Theorem 1′ (FT-ABELIAN).

## Status

Paper proof (Lane D). Referee: pending.
