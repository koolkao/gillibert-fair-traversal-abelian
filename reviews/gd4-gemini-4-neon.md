# gemini (403 s)

### Summary of Verdicts

| Item | Verdict | Core reason |
| --- | --- | --- |
| **(A) `GD-DEG4.md` (Theorem 4)** | **CORRECT** | All cases, lattice/covering arguments, and boundary orders hold. Only minor expository compressions; the proof does **not** actually rely on the computer checks for any finite step. |
| **(B1) `geodesicDeletion_boxProd`** (`GDProduct-statements.lean:354-361`) | **FIXABLE GAP** (weakening) | Matches `stmt-334.lean`'s definitions, but adds extra hypotheses (`Fintype`, `IsVertexTransitive` on both factors, `3 ≤ card W`) compared to the one-sided connected-factor statement (which `gdPlus_boxProd` at lines 218–219 already states without them). |
| **(B1') `gd_boxProd`** (`GDProduct-statements.lean:370-376`) | **WRONG** (as a statement of the one-sided claim) / **FIXABLE GAP** | Requires `GD G ∧ GD H` (both factors, not just `G₂`), plus `Fintype`, `IsVertexTransitive` on both factors, and `3 ≤ card V ∨ 3 ≤ card W`; also omits `GD`'s definition from the excerpt. |
| **(B2) `ft_boxProd`** (`FTProduct-statements.lean:800-802`) | **FIXABLE GAP** (unverifiable from excerpt) | Visible signature matches the target statement (and omitting `Connected` is strictly stronger, since `FTConcl` implies connectedness), **but** `FTConcl`, `IsVertexTransitive`, `□`, and the section `variable`s on `V` are omitted from the excerpt, so faithfulness to `stmt-339.lean` cannot be certified without them. |

---

### (A) Referee Audit of `GD-DEG4.md`

**Verdict: CORRECT.**

#### 1. Case classification ("Types")
- A simple connected 4-regular abelian Cayley graph $\mathrm{Cay}(A, S)$ has $0 \notin S$, $S = -S$, $|S| = 4$, hence $|A| \ge 5$ (so `3 ≤ card V` of `stmt-334.lean` holds automatically).
- Note on the prompt's degenerate cases: $a = \pm b$ cannot occur under $|S| = 4$ (it collapses $|\{\pm a, \pm b\}| \le 2$), and $2a = 0$ (or $2b = 0$) is precisely captured by Types (ii) and (iii). Partitioning by the number of involutions in $S$ (0, 2, or 4) is exhaustive:
  - Type (i): $S = \{\pm a, \pm b\}$ with $a, b, 2a, 2b, a \pm b \neq 0$.
  - Type (ii): $S = \{\pm a, b, c\}$ with $2a \neq 0$ and $b \neq c$ distinct involutions (implicit $b, c \neq 0$, whence $\pm a \notin \{b, c\}$).
  - Type (iii): four distinct involutions, so $A \cong \mathbb{F}_2^r$ with $3 \le r \le 4$ ($|A| \ge 5$ forces $r \ge 3$, $|S| = 4$ forces $r \le 4$).

#### 2. Type (i)
- **Lattice and lift:** $\Lambda = \ker((x,y) \mapsto xa + yb)$ has no nonzero vector of $\ell^1$-norm $\le 2$ iff $a, b, 2a, 2b, a \pm b \neq 0$. Each edge step lifts uniquely to $\{\pm e_1, \pm e_2\}$. For a geodesic of length $L$, $L = d_G(\pi s_0, \pi s_L) \le \|s_L - s_0\|_1 \le L$ (the upper bound is implicit by the triangle inequality), forcing monotonicity and, after sign reflections of coordinates (which preserve $\ell^1$-norm and grid adjacency), a NE staircase ($H = e_1$, $V = e_2$). Property $(\star)$ follows from sub-path geodesicity.
- **Contact table:** Checked all 8 vectors $\delta$ with $\|\delta\|_\infty = 1$ and all $|i - j| \le 2$ (modulo the valid symmetry $(i,j,\delta,\lambda) \leftrightarrow (j,i,-\delta,-\lambda)$):
  - Axis $\delta$: $|i - j| \le 1 \implies \|\lambda\|_1 \le 2$, impossible since $\lambda \neq 0$.
  - $\delta = (1, 1)$: $j \ge i$ gives $\lambda = 0$ (not a contact) or $\|\lambda\|_1 \le 2$; $j = i - 1$ gives $(2,1)$ (after $H$) or $(1,2)$ (after $V$), each forbidding any adjacent step via $(\star)$ so $L = 1$; $j = i - 2$ gives $(3,1)$ (after $HH$), $(2,2)$ (after $HV/VH$), $(1,3)$ (after $VV$), each forbidding any adjacent step so $L = 2$.
  - $\delta = (1, -1)$: the only cases with $\|\lambda\|_1 > 2$ are $(1,-2)$ (at a $V$), $(1,-3)$ (at a $VV$), $(2,-1)$ (at an $H$), $(3,-1)$ (at an $HH$). Using $-\lambda = (-1, 2)$ forbids any window with two $V$'s (giving at most one $V$, hence $H^p V H^q$); using $(-1, 3)$ forbids any window with three $V$'s, and crucially the contact itself already guarantees two **consecutive** $V$'s, forcing $H^p VV H^q$ (and symmetrically for $(2,-1), (3,-1)$).
- **Case I (no contact):** Every detail holds, including $L = 0$ and $L = 1$. The SW and NE 5-point caps and $T \pm (-1, 1)$ all miss $T$ by monotonicity, share endpoints to form a closed grid walk, and miss $S + \Lambda$ by absence of contacts. The claim that every $t_i + (1,1)$ lies in $T$, a diagonal translate, or the NE cap is slightly compressed in the text (it requires inspecting both $t_{i+1}$ and $t_{i+2}$: e.g., if $t_{i+1} = t_i + (1,0)$, then $t_i + (1,1) = t_{i+1} + (0,1)$, which is in the NE cap if $i+1 = L$, in $T$ if the next step is $V$, and in $T + (-1,1)$ if the next step is $H$), but it is completely true. Rerouting strictly decreases the finite number of translates met without introducing points of $S + \Lambda$, and $\pi(\mathbb{Z}^2 \setminus (S + \Lambda)) = G - V(P)$ is connected and nonempty (contains $\pi(N(S))$).
- **Case II ($L \le 2$):** Watkins (1970) gives $\kappa(G) \ge \frac{2}{3}(d+1) = \frac{10}{3}$ for connected vertex-transitive $d$-regular graphs ($d \ge 2$), so $\kappa = 4$, and $|A| \ge 5$; deleting $\le 3$ vertices leaves a connected nonempty graph. (As noted in "Status", formalizing this in Lean requires proving 4-connectivity, which for $d = 4$ is a short atom argument: $\kappa < 4 \implies$ atom size $a \ge 2$ and $N(A)$ contains $\ge 2$ atoms, so $\kappa \ge 2a \ge 4$.)
- **Case II ($L \ge 3$):** After swapping $a, b$ if needed (and translating the start to $0$), $a = kb$ ($k \in \{2, 3\}$), $A = \langle b \rangle \cong \mathbb{Z}_n$ ($n \ge 5$), $G = C_n(1, k)$, and $P$ has step word $H^p V^{k-1} H^q$ ending at $m = kp + (k-1) + kq$.
  - $m \le n - 2$: if $m \ge n - 1$, the first $x_t \ge n - 1$ satisfies $n - 1 \le x_t \le n - 2 + k \le n + 1$, so $\pi(x_t) \in \{-1, 0, 1\}$, hence $t \le 1$ and $n - 1 \le x_t \le k \le 3$, contradicting $n \ge 5$. This holds uniformly for all $n \ge 5$ (including $n = 5, k = 3$ where $G = K_5$ has $L \le 1$).
  - Hence $P$ does not wrap mod $n$, $J = \{m+1, \dots, n-1\}$ is nonempty and connected by $\pm 1$, and all remaining vertices in $[0, m]$ chain cleanly into $-1 \in J$ and $m+1 \in J$ (checked for $p = 0$, $q = 0$, and $m = n - 2$ where $J = \{-1\} = \{m+1\}$; note $k \not\equiv 0 \pmod n$ since $a = kb \neq 0$).

#### 3. Type (ii)
- $I = \langle a \rangle \cap \langle b, c \rangle$ has order $\le 2$ since $\langle b, c \rangle \cong \mathbb{Z}_2^2$ has exponent 2 and $\langle a \rangle$ has at most one involution.
- **$I = 0$:** $G \cong C_m \square C_4$ ($m = \operatorname{ord}(a) \ge 3$ as $2a \neq 0$). $C_4$ has GD; Theorem 2 applies.
- **$I = \{0, b\}$ (or $\{0, c\}$):** $\operatorname{ord}(a) = 2m$ ($m \ge 2$ since $2a \neq 0$), $G \cong M \square K_2$ with $M = \mathrm{Cay}(\mathbb{Z}_{2m}, \{\pm 1, m\})$.
  - $m = 2 \implies M = K_4$ (geodesics have $\le 2$ vertices, so GD holds).
  - $m \ge 3$: after translating start to $0$ and possibly reflecting $x \mapsto -x$ (implicit WLOG), a geodesic has $V(P) = [0, p]$ or $[0, p] \cup [p+m, p+m+q]$ with $d(0, x) = \min(x, m+1-x)$ for $0 \le x \le m$, so $\operatorname{diam} M = \lfloor(m+1)/2\rfloor \le m - 1$ (valid for all $m \ge 3$). In the 1-chord case, $p + q + 1 \le m - 1 \implies p + q \le m - 2$, which simultaneously ensures no wraparound ($p + m + q \le 2m - 2$), nonemptiness of both complementary arcs $[p+1, p+m-1]$ and $[p+m+q+1, 2m-1]$, and that the chord $p + q + 1 \sim p + q + 1 + m$ lands inside the two arcs (checked down to $m = 3$). Theorem 2 (`gdPlus_boxProd_left`) applies with $K_2$ only needing connectedness.
- **$I = \{0, b+c\}$:** $\operatorname{ord}(a) = 2m$ ($m \ge 2$), $b + c = ma$. Checked $f(x, y) = xa + \lceil y/2 \rceil b + \lfloor y/2 \rfloor c$ on all $(x, y) \in \mathbb{Z}^2$ (even/odd/negative $y$): horizontal steps change $f$ by $\pm a$, vertical steps alternate $b, c$ (both involutions), so $f$ is a genuine graph covering $\mathbb{Z}^2 \to G$. Invariance under $(2m, 0)$ and $(m, 2)$ holds identically on $\mathbb{Z}^2$ since $\lceil(y+2)/2\rceil = \lceil y/2\rceil + 1$, $\lfloor(y+2)/2\rfloor = \lfloor y/2\rfloor + 1$, and $ma + b + c = 0$. Since $|A| = 4m = [\mathbb{Z}^2 : \Lambda]$ and $f$ is surjective, $G \cong \mathrm{Cay}(\mathbb{Z}^2/\Lambda, \{\pm e_1, \pm e_2\})$ as graphs. Every nonzero $((2u+v)m, 2v) \in \Lambda$ has $\ell^1$-norm $\ge \min(2m, m + 2) \ge 4 > 2$ (for $m \ge 2$), so this reduces to Type (i).

#### 4. Type (iii)
- $r = 4$: $Q_4 \cong C_4 \square C_4$, done by Theorem 2.
- $r = 3$: the 3 missing nonzero vectors in $\mathbb{F}_2^3$ are either dependent (a projective line in $\mathrm{PG}(2,2)$, so $S$ is the nonzero coset of a 2-plane and $G \cong K_{4,4}$, diameter 2 and 4-connected) or a basis $\{x, y, z\}$ (giving $S = \{x+y, y+z, x+z, x+y+z\} = \{u, v, u+v, w\}$ with $u, v, w$ independent, hence $G \cong K_4 \square K_2$, done by Theorem 2).

#### 5. Do the computer checks suffice for the finite steps?
- **The proof does not actually depend on the computer checks at all.** Every case—including small orders ($|A| \ge 5$, $m = 2, 3$, $C_4$, $K_4$, $K_{4,4}$) and the contact/collar lemmas—is proved analytically in the text.
- The intro sentence *"and the finite lemmas were checked by computer (see 'Checks')"* is therefore slightly misleading: the lemmas checked by `check_lemmas.py` (monotonicity, contact classification, collar connectivity) are universal statements over all lattices $\Lambda$, not finite base cases. As *empirical sanity checks* (`gen4.py` vs `brute4.py` for $n \le 32$, `check_lemmas.py` for $n \le 64$, `geobig4` for $n \le 200$ with 90 graphs skipped), they are reassuring corroboration, **not** sufficient as a proof of any non-finite step—and fortunately none is needed.
- Minor expository blemishes (non-blocking): the letter $S$ is overloaded across Type (i) for the generating set, the lifted vertex set $\{s_0, \dots, s_L\}$, and the step word $H^p V H^q$; Type (iii) mixes projective ("line") and affine ("plane") terminology.

---

### (B) Referee Audit of Lean Theorem Statements

#### 1. `geodesicDeletion_boxProd` and `gd_boxProd` (`GDProduct-statements.lean`)

Reference statement (`stmt-334.lean:28-37`):
- `IsVertexTransitive {V : Type*} (G : SimpleGraph V)` = `∀ u v : V, ∃ φ : G ≃g G, φ u = v`.
- `main`: for `{V : Type} [Fintype V] (G : SimpleGraph V)`, `G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V → ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v → (G.induce {x | x ∉ p.support}).Connected`.

Findings:
- **`gdPlus_boxProd` (`GDProduct-statements.lean:218-219`)** — **CORRECT** (assuming `□` is `SimpleGraph.boxProd`, evidenced by `Walk.length_boxProd`, `dist_boxProd`, `hG.boxProd hH` on lines 224–225, 362):
  - Although `GDPlus` is defined outside the excerpt, line 362 (`gdPlus_boxProd hG hH hgd`) forces `GDPlus` to be definitionally identical to the exact geodesic-deletion conclusion of `stmt-334.lean`.
  - It requires only `G₁.Connected`, `G₂.Connected`, and `GDPlus G₂` — no `Fintype`, no `IsVertexTransitive`, no `3 ≤ card`. This is the faithful, unweakened statement of the prompt's claim.
- **`geodesicDeletion_boxProd` (`GDProduct-statements.lean:354-361`)** — **FIXABLE GAP (weakening via extra hypotheses)**:
  - Definitions match `stmt-334.lean` verbatim (`IsVertexTransitive` on lines 329–330, and the full geodesic-deletion predicate expanded inline on lines 357–361).
  - However, compared to *"if `G₁` is connected and `G₂` is connected and satisfies Geodesic Deletion (as in `stmt-334.lean`) then the box product does"*, it adds unnecessary hypotheses:
    1. `[Fintype V]` and `[Fintype W]` (matches `stmt-334.lean`, though not needed by `gdPlus_boxProd`);
    2. `hGt : IsVertexTransitive G` and `hHt : IsVertexTransitive H` (genuine weakening — only used to prove the bundled `IsVertexTransitive (G □ H)` conjunct in the conclusion, not needed for geodesic deletion itself);
    3. `hW : 3 ≤ Fintype.card W` (actually redundant given `hH` and `hgd`, since a connected graph on 1 or 2 vertices has a spanning geodesic whose deletion is empty, violating `Connected`).
  - If the goal is merely closure within the `#334` hypothesis class (and for `GD-DEG4.md`, where all factors are finite and vertex-transitive), this suffices; relative to the prompt's stated theorem, `gdPlus_boxProd` is the faithful theorem and `geodesicDeletion_boxProd` is a strictly weaker corollary.
- **`gd_boxProd` (`GDProduct-statements.lean:370-376`)** — **WRONG as a statement of the one-sided theorem / FIXABLE GAP**:
  - **Substantive weakening:** `hgd : GD G ∧ GD H` requires Geodesic Deletion on **both** factors, not just `G₂`. While `GD K₂` happens to hold vacuously (since `GD` appears from lines 373–376 to be `G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V → GDPlus G`), whenever `|V| ≥ 3` (e.g., $C_m \square C_4$ in `GD-DEG4.md` Type (ii)), `gd_boxProd` forces the caller to prove `GD G` as well as `GD H` even though the proof only uses one of `hgd.1` or `hgd.2`.
  - Also adds `[Fintype V]`, `[Fintype W]`, `hGt : IsVertexTransitive G`, `hHt : IsVertexTransitive H`, and `hcard : 3 ≤ Fintype.card V ∨ 3 ≤ Fintype.card W` (which excludes `K₂ □ K₂`, as noted in the docstring).
  - Additionally, `GD`'s definition is omitted from the excerpt (only inferred from lines 373–376).

#### 2. `ft_boxProd` (`FTProduct-statements.lean:800-802`)

Reference statement (`stmt-339.lean:27-38`):
- `IsVertexTransitive {V : Type*} (G : SimpleGraph V)` = `∀ u v : V, ∃ φ : G ≃g G, φ u = v`.
- `main`: for `{V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)`, `G.Connected → IsVertexTransitive G → 2 ≤ Fintype.card V → ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧ ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)), (∀ i, (P i).IsHamiltonian) ∧ ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k`.

**Verdict: FIXABLE GAP (unverifiable from excerpt alone).**

- **What checks out in lines 800–814:**
  - The visible hypotheses `(hGv : IsVertexTransitive G) (hHv : IsVertexTransitive H) (hV : 2 ≤ Fintype.card V) (hW : 2 ≤ Fintype.card W) (hG : FTConcl G) (hH : FTConcl H)` and conclusion `FTConcl (G □ H)` match the prompt's statement, with `[DecidableEq W]` matching `stmt-339.lean:32`.
  - Omitting `G.Connected` and `H.Connected` is **not** a bug or weakening—it is strictly stronger, because any graph satisfying `stmt-339.lean`'s conclusion has `r > 0` and a Hamiltonian walk `P ⟨0, hr⟩`, which automatically implies `Connected` (and hence `(G □ H).Connected`).
  - Unlike `geodesicDeletion_boxProd`, `ft_boxProd` does not bundle `(G □ H).Connected`, `IsVertexTransitive (G □ H)`, and `2 ≤ Fintype.card (V × W)` into its conclusion, which is fine for the prompt's wording ("Fair Traversal ... implies it for G box H").
- **Blocking gaps in the excerpt (must be checked / bridged before certifying):**
  1. `FTConcl` is **never defined** in `FTProduct-statements.lean` and there is no expanded bridge theorem tying `FTConcl` directly to `stmt-339.lean`'s conclusion (unlike `geodesicDeletion_boxProd` for `#334`). Line 806 (`toLists hG`) suggests `FTConcl` involves `r, k > 0`, but without seeing `FTConcl` we cannot rule out definition drift (e.g., `IsHamiltonian` vs path length, `edgeSet` vs `edgeFinset`, `0 < k`, repetition via `Fin r` vs `Finset`).
  2. `V` and its typeclass binders are **not declared in `ft_boxProd`'s signature** (only `{W : Type} [Fintype W] [DecidableEq W]` appear on line 800); they come from earlier section `variable`s that are omitted, so hidden extra hypotheses on `V` (or a universe mismatch) cannot be ruled out from this excerpt.
  3. `IsVertexTransitive` and `□` are likewise omitted from the excerpt.
- **Fix:** Add an explicit wrapper theorem (analogous to `geodesicDeletion_boxProd`) with explicit `{V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]` binders and the exact expanded `stmt-339.lean` conclusion in both hypotheses and goal (or explicitly expose `FTConcl`, `IsVertexTransitive`, and `V`'s `variable`s).

---

### Is the degree-4 result known?

- I am **not aware** of a published proof of Gillibert's Geodesic Deletion conjecture for all connected 4-regular Cayley graphs of finite abelian groups, and cannot confirm with certainty whether it already appears in the literature.
- The ingredients that *are* established: Watkins' connectivity bound $\kappa(G) \ge \frac{2}{3}(d+1)$ for connected $d$-regular vertex-transitive graphs (**M. E. Watkins**, *"Connectivity of transitive graphs"*, *J. Combin. Theory* **8** (1970), 23–29), and the standard classification of connected 4-regular abelian Cayley graphs via 2D lattice quotients $\mathbb{Z}^2/\Lambda$ (plus products with $K_2, C_4$ and the small $\mathbb{F}_2^r$ cases).

