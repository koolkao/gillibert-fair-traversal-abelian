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

