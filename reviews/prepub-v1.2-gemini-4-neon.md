# gemini (517 s)

### Notice on Input Truncation

The review bundle was truncated (`<truncated 120451 bytes>`) partway through `BUILD-LOG.txt` (at the warning on `GDAbelian.lean:1106:0`). Accordingly, this review fully inspects all visible files (`NOTE.md` header, §5 tail, §§6–11 and References; `README.md`; `Check.lean`; `GDAbelian-excerpt.lean`; and the first part of `BUILD-LOG.txt`), but **cannot verify** the following unreceived attachments:

- the remainder of `BUILD-LOG.txt` (specifically the rest of `GDAbelian`, the build of `Check.lean`, `#print axioms` output for `GDAbelian`/`Check`, and the escape-hatch scan);
- `lakefile.toml`, `CITATION.cff`, `.zenodo.json`;
- `REVIEW-RESPONSES.md` and the round-5 referee reports (`reviews/gdab-r1-*.md`, `reviews/ftpow-r1-fable.md`);
- `code/dihedral/` and `code/power/` scripts and outputs;
- upstream `#334` and the internal novelty notes.

All verdicts below distinguish between verified content and unverified truncated material.

---

### Verdicts by Item

#### (a) Theorem 5, 5′, 6, §6, `Check.lean` §6, `GDAbelian.lean` — **FIX** *(minor documentation nits; build tail & upstream `#334` truncated)*
- **Mathematics (§6):** Every step checks out.
  - **Lemmas 5.1–5.4:** Peeling (5.1), 2-step routing off $T \cap B_2(0) = \{0, q_1, r\}$ (5.2), and all five split cases of Lemma 5.3 ($d=7$; $d=6$; $d=5, L \ge 2$ for $(1,3)$ and $(2,2)$ with $q_1$ involution/non-involution; $d=5, L=1$) are complete and valid. Lemma 5.4 and the uniqueness of $\mathbb{Z} \times \mathbb{Z}_2$ as the infinite $d=5$ counterexample are solid.
  - **§6.2 (degrees 2–3):** The Möbius ladder bound $p + q + 1 \le \mathrm{diam}(M_{2m}) = \lfloor (m+1)/2 \rfloor \implies p + q \le m - 2$ (valid for $m \ge 3$) ensures both complementary rim arcs are nonempty and joined by the chord $i+p+q+1 \sim i+p+q+1+m$.
  - **§6.3 (degree 4 peeling):** Watkins' $\kappa \ge \frac{2}{3}(d+1) = 10/3 \implies \kappa = 4$ handles $L \le 2$. Lemma W, all three blocking-set cases of Lemma C ($\{0, q_1\}, \{0, r\}, \{q_1, r\}$), and all pairs of start/end configurations in Lemma D (including the $L=3$, $\varepsilon = 1, \sigma = -2s_1$ check where $s_1 + 2\sigma = -3s_1 = -s_1 + \sigma \in S + S$) are airtight.
  - **§6.5 (Theorem 5′):** Conjugation closure makes $t^{-1}(st) \in S$, giving $s \sim st \sim t$; each vertex still has $\le 3$ blocked partners, forcing $|S| \le 7$ if $\Gamma$ disconnects. No commutativity or finiteness is needed.
- **Lean (`Check.lean` §6, `GDAbelian-excerpt.lean`):** `GDAbelian.main_abelian_cayley` matches the quoted `#334` `main` plus the single abelian-labelling antecedent, and `Check.lean` §6 checks this via the elaborator, restates `theorem5` and `theorem6` against a from-scratch `cay`, and exhibits non-vacuity on $C_5$ and the infinite $\mathrm{Cay}(\mathbb{Z}, \{\pm 1, \pm 2, \pm 3\})$. Minor doc/header nits noted in Findings 4–6; axiom outputs for `GDAbelian`/`Check` and upstream `#334` could not be checked due to truncation.

#### (b) Theorem 7 and Corollary 7′ (§7) — **FIX** *(mathematics sound; dihedral notation clash; `code/dihedral/` outputs truncated)*
- **Weber-lemma wording (§7.4):** Fixed and accurate. Every greedy vector of a rational set function $v$ is rational, and a rational point in the real anticore lies in the real convex hull of greedy vectors by Weber's theorem, hence is a rational convex combination of them (by Carathéodory / rational linear algebra).
- **Newly expanded $f = 1$ case of Lemma 7.3 (§7.4):** Completely clean. $f = 1 \implies K_F = 0, K_0 = A, M_R = 1, v_{R,2} = v_{R,1}/2$, so $(R)$ reduces to $t/r \le \frac{m}{m-1}\frac{h_T - 1}{h_T}$, which holds since $r \ge t + 1$ and $t \le h_T - 1$ give $t/r \le t/(t+1) \le (h_T - 1)/h_T < \frac{m}{m-1}\frac{h_T-1}{h_T}$ (and equals $1 > t/r$ when $h_T = m$). All other cases of Lemmas 7.3 and 7.4 verify cleanly.
- **Corollary 7′ (§7.5):** Finiteness ($|A| < \infty \implies |\mathrm{Dih}(A)| = 2|A| < \infty$), symmetry ($F = F + z$ with $2z = 0$ ensures $(a, 1) \cdot b\tau = (a - b + z, 0) = (a', 0)$ with $a' + (b + z) = a$ and $b + z \in F$, while in $\mathrm{Dih}(A)$ every $b\tau$ is an involution), and connectivity ($\mathrm{Cay}(\mathrm{Dic}(A, z), S)$ and $\mathrm{Cay}(\mathrm{Dih}(A), R \cup F\tau)$ have identical edge sets on $A \times \{0, 1\}$, so connectivity of the former forces $\langle R \cup F\tau \rangle = \mathrm{Dih}(A)$) all check out.
- **Issues:** Dihedral notation clash ($D_m = \mathrm{Dih}(\mathbb{Z}_m)$ of order $2m$ in §7 vs $D_{2p}$ of order $2p$ for Zhou et al. in §7.7; Finding 1). The `code/dihedral/` outputs cited in §7.6 were truncated and could not be checked.

#### (c) Theorem 8 and Corollary 8′ (§8, preliminary) — **FIX** *(mathematics **CORRECT**; notation clash & $n$-bounds in Corollary 8′; `code/power/` outputs truncated)*
Full independent referee check of §8:
- **§8.1 (Model, label convention, classes):** Associativity of $\Gamma(A, k, z)$ holds for all 8 side-triples using $k^2 \equiv 1 \pmod e$ and $kz = z$; inverses are $(b, 1)^{-1} = (-kb - z, 1) = (b^*, 1)$, and $b^{**} = b$. Right multiplication gives side-0 edges $(a,0) \sim (a+r,0)$, side-1 edges $(a,1) \sim (a+kr,1)$ (corresponding to generator $\pm r$ even if $\pm kr \in R$), and cross edges $(a,0) \sim (a+b,1)$ (with generator labels $\{b\tau, b^*\tau\}$). The edge label $b$ (side-1 coord minus side-0 coord) is well-defined on undirected cross edges and preserved by left $A$-translations $(x, i) \mapsto (x+g, i)$ and path reversal; left $(g, 1)$-translations swap $b \leftrightarrow b^*$, preserving the class $\{b, b^*\}$. Left-translation edge orbits are the inverse-pairs $C_R$ and $\Phi$, so the uniform target $w^*_c = |c|(2m-1)/(r+f)$ holds in $\Gamma(A, k, z)$ just as in §7.1.
- **Lemma 8.0 (Subgroups):** Every subgroup of $A$ is $k$-invariant ($ka \in \langle a \rangle$, $k^2 \equiv 1 \pmod e$). For a union of classes $T = T_R \cup T_F\tau$ with $T_F \neq \emptyset$ and $b \in T_F$, $H = W \cup (W + b)\tau$ ($W = \langle T_R, T_F - T_F \rangle$) is closed under multiplication specifically because $b + kb + z = b - b^* \in T_F - T_F \subseteq W$ (using $b^* \in T_F$), and finite nonempty closure implies $H$ is a subgroup; hence $\langle T \rangle = H$, $|\langle T \rangle| = 2|W|$, and $v(T)$ coincides with the $\mathrm{Dih}(A)$ formula on all unions of classes.
- **Lemma 8.A (Alternating snake):**
  - Case (a) ($k \equiv \varepsilon \pmod q$, $\varepsilon = \pm 1$): steps $\varepsilon k$ (even $t$) and $+1$ (odd $t$) give $c_t \equiv t \pmod q$. Valid (including $q = 1$).
  - Case (b) ($q$ even, $\gcd(k, q) = 1 \implies k$ odd): $g = \gcd(k+1, q)$ is even, $h = q/g \ge 1$, $g/2$ super-blocks of length $2h$ total $gh = q$ terms. Within each super-block, even-$t$ steps are $+k$ and odd-$t$ steps are $+1$; the inter-block step occurs at $t = 2(j+1)h - 1$ (odd) and is $-1$, giving $x_{j+1} = x_j + h(k+1) - 2 \equiv x_j - 2 \pmod q$ since $q \mid h(k+1)$. Super-block $j$ covers the two cosets $(-2j) + g\mathbb{Z}_q$ and $(-2j + k) + g\mathbb{Z}_q$ (size $h$ each). Modulo even $g$, $\{-2j : 0 \le j < g/2\}$ hits all $g/2$ even residues and $\{-2j + k : 0 \le j < g/2\}$ hits all $g/2$ odd residues without overlap, covering all $q$ residues mod $q$ exactly once.
  - Deduction from (O): any cyclic section $L'/L$ of order $q$ has $q \mid e$, so $\gcd(k, q) = 1$, and odd $q$ implies $q \mid o$ hence $k \equiv \pm 1 \pmod q$. Airtight.
- **Lemma 8.B (Both families, label convention, per-element vs per-class counts):**
  - Placing size-2 classes $\{b, b^*\}$ adjacently in $(b_1, \dots, b_f)$ ensures every class prefix is an element prefix; summing the per-label greedy increments of the abelian formula $v_{F,i}$ (defined on all subsets of $F$) over $\{b, b^*\}$ telescopes to $v_{F,i}(T_\ell) - v_{F,i}(T_{\ell-1})$, which by Lemma 8.0 equals the group-theoretic greedy increment on $\Phi$. (This also works at $\ell = 1$ when $|\phi_1| = 2$, since $v_{F,i}(\emptyset) = 0$.)
  - Family 1: $P_1$ joins $(u, 0)$ to $(u + b_1, 1)$ (label $b_1$), then steps $k(q_{i+1} - q_i) = k r_{j_i}$ on side 1 (right multiplication by $r_{j_i}$, hence class $c_{j_i}$ even if $\pm kr_{j_i} \in R$), covers $K_0 \times \{0\} \cup (b_1 + K_0) \times \{1\}$ since $kK_0 = K_0$, and ends at $(b_1 + (1+k)u, 1)$ with $(1+k)u \in K_0$. Setting $a_t = a_{t-1} + (1+k)u + b_1 - b_{i_t}$ keeps $a_t \equiv \bar a_t \pmod{K_0}$ and makes the inter-block edge $(a_{t-1} + b_1 + (1+k)u, 1) \sim (a_t, 0)$ have exact label $b_{i_t}$.
  - Family 2: Step 1 (Haar part) uses only cross edges, unchanged from §7.3, ending on side 1. Step 2 with $\sigma = 0$ translates by $g_{t+1} = g_t + v + r_j$ with side-0 joins $+r_j$ (class $c_j$). Step 2 with $\sigma = 1$ uses Lemma 8.A's $(c_t)$ with $g_t = c_t r_j$, alternating $g_t + P$ and $g_t + \mathrm{reverse}(P)$; even-$t$ joins on side 1 have difference $(c_{t+1} - c_t)r_j = \pm kr_j$ (right multiplication by $\pm r_j \in c_j$), odd-$t$ joins on side 0 have difference $\pm r_j$ (class $c_j$), and $c_t$ distinct mod $q$ gives disjoint coverage of $L_j \times \{0\} \cup (L_j + b_1) \times \{1\}$. Endpoint side parity ($\sigma = 1$ if $q$ odd, $\sigma = 0$ if $q$ even) preserves the invariant.
- **§8.4 (Transfer of the blend):** Valid with no hidden gap. Because $(A, R, F)$ is itself a valid instance of Theorem 7 (by Lemma 8.0, $K_0 + K_F = A$), all set-function values on unions of classes, $V_1, V_2, D, N_\lambda, N_{1-\lambda}, \lambda$, and $w^*$ are identical to the $\mathrm{Dih}(A)$ instance. The anticore inequalities needed on $C_R$ and $\Phi$ are a subfamily of Lemmas 7.3–7.4 (and vacuous on $\Phi$ when $|\Phi| = 1$). Both $R = \emptyset$ and $m = 1$ are properly handled, and taking the product of rational convex combinations from Weber's theorem with rational $\lambda$ preserves rationality.
- **Corollary 8′:** Every finite group $\Gamma$ with a cyclic subgroup $C = \langle \rho \rangle$ of index 2 and $|C| = 2^a p^b$ ($p$ odd prime) has $C \trianglelefteq \Gamma$; for $\tau \notin C$, conjugation on $C$ is a power map $x \mapsto x^k$, $z = \tau^2 \in C$ centralises $C$ so $k^2 \equiv 1 \pmod{|C|}$, $\tau$ commutes with $z$ so $kz = z$, and $k^2 \equiv 1 \pmod{p^b}$ forces $k \equiv \pm 1 \pmod{p^b}$ (since $p$ is odd, $\gcd(k-1, k+1) \mid 2$). So $\Gamma \cong \Gamma(C, k, z)$ satisfies (O). The numerical example $A = \mathbb{Z}_{120}, k = 91$ checks out ($91^2 = 8281 = 69 \cdot 120 + 1$, $91 \equiv 1 \pmod{15}$).
- **Honesty of "preliminary" and §8.5 limits:** Clearly and prominently flagged in `NOTE.md` (header, status table, §8 opening, §11 table) and `README.md`. The obstruction in $\mathbb{Z}_{15} \rtimes_4 \mathbb{Z}_2 \cong \mathbb{Z}_3 \times D_5$ is accurately computed ($w^* = (58/3, 29/3)$, rotations-first $(28, 1)$, reflections-first $(14, 15)$).
- **Issues:** Dihedral notation clash ($D_{2^n}$ of order $2^n$ vs $D_m$ of order $2m$) and missing $n \ge 4$ / $n \ge 3$ hypotheses on the presentations of $\mathrm{SD}_{2^n}, M_{2^n}, Q_{2^n}$ in Corollary 8′ (Finding 1), plus a tiny cosmetic `±` in §8.3 (Finding 7). `code/power/` outputs were truncated and could not be checked.

#### (d) Related Work, Concurrent PRs, and Credits — **FIX** *(tone/priority/disclosures good; $D_{2p}$ wording & minor reference nits; internal novelty notes truncated)*
- **PRs #13005 and #14143 (`NOTE.md` §11, `README.md` §2):** Described factually, courteously, and without overclaiming priority. #13005 is treated as independent work; #14143 is explicitly credited as the first public claim of the finite abelian Geodesic Deletion case despite local compilation 1 minute earlier. *(Caveat: exact timestamps and technical descriptions of #13005 and #14143 could not be cross-checked against the truncated internal novelty notes.)*
- **Credits:**
  - **Witte (1982):** Unread status is explicitly and prominently disclosed in four places (`NOTE.md` §7.7, §11 table, References; `README.md` §2). The claim that Witte 1982 Theorem 5.1 covers Theorem 8's groups is mathematically consistent with Lemma 8.0 (every subgroup of $A$ is $k$-invariant, hence normal in $\Gamma$).
  - **Zhou et al. (2020):** Correctly distinguishes even valency (fairness follows) from odd valency (matching edges left uncovered), but imports their order-$2p$ notation $D_{2p}$ without reconciling it with §7's order-$2m$ convention (Finding 1).
  - **Morris–Spiga–Verret (2015) and Godsil (1981):** Appropriately credited; Godsil (1981) is marked `†`.
  - Minor fixes: mark Witte (1982) with `†` in the §11 table and fix `Mader` alphabetical placement in References (Finding 8).

#### (e) Cross-file Consistency — **BLOCKER** *(concrete stale text in `README.md`, plus critical release metadata and build-log tail truncated and unverified)*
- Among the visible files, the theorem status tables in `NOTE.md` and `README.md` agree closely, and the `GDAbelian.lean` line count (3,002 lines) matches across `NOTE.md`, `README.md`, and `GDAbelian-excerpt.lean`.
- However, `README.md` contains stale v1.1.0 text ("the four modules" instead of "the five modules", and omitting Theorems 5–6 in the paragraph beneath the §2 table; Findings 2–3).
- More importantly, because the input was truncated before the end of `BUILD-LOG.txt` and before `lakefile.toml`, `CITATION.cff`, `.zenodo.json`, `REVIEW-RESPONSES.md`, and the round-5 reports, **item (e) cannot be signed off** until those files are inspected (Finding 9).

---

### Numbered Findings

1. **[FIX — `NOTE.md` §7, §7.7, §8 Corollary 8′, §8.5, §11; `README.md` §2] Internal dihedral-group order notation clash, plus missing $n$-bounds in Corollary 8′.**
   - `NOTE.md` §7 (Theorem 7) defines $D_m = \mathrm{Dih}(\mathbb{Z}_m)$ (order $2m$), and §7.7 ($D_6$ with $S = \{\tau, \rho^3, \rho\tau\}$, order 12) and §8.5 ($\mathbb{Z}_{15} \rtimes_4 \mathbb{Z}_2 \cong \mathbb{Z}_3 \times D_5$, order 30) use order $2m$.
   - In contrast, §7.7, §11, and `README.md` §2 write `D_{2p}` for Zhou et al. (2020), where $D_{2p}$ denotes the dihedral group of order $2p$ (i.e. $\mathrm{Dih}(\mathbb{Z}_p)$, not $\mathrm{Dih}(\mathbb{Z}_{2p})$).
   - Likewise, `NOTE.md` §8 Corollary 8′ lists the 2-groups of order $2^n$ with a cyclic subgroup of index 2 as $\mathbb{Z}_{2^n}, \mathbb{Z}_{2^{n-1}} \times \mathbb{Z}_2, D_{2^n}, Q_{2^n}, \mathrm{SD}_{2^n}, M_{2^n}$, where $D_{2^n}$ means order $2^n$ ($\mathrm{Dih}(\mathbb{Z}_{2^{n-1}})$), not order $2^{n+1}$.
   - In that same list in Corollary 8′, specify the valid index ranges ($n \ge 3$ for $Q_{2^n}$ and non-abelian $D_{2^n}$; $n \ge 4$ for $\mathrm{SD}_{2^n}$ and $M_{2^n}$ — for $n = 2$, $2^{n-2}-1 = 0$ is not an automorphism exponent, and for $n = 3$, the two presentations degenerate to $\mathbb{Z}_4 \times \mathbb{Z}_2$ and $D_8$).
   - **Fix:** Pick one convention throughout (or explicitly state the order wherever $D_{\bullet}$ is used, e.g. "dihedral groups of order $2p$" for Zhou et al., and "dihedral group of order $2^n$" / $\mathrm{Dih}(\mathbb{Z}_{2^{n-1}})$ in Corollary 8′) and add $n \ge 3$ / $n \ge 4$ to Corollary 8′.

2. **[FIX — `README.md` §3] Stale "four modules" count.**
   - `README.md` §3 states `` `BUILD-LOG.txt` records a from-scratch build of the four modules ``, contradicting both the `lake build` comment four lines earlier (`FTAbelian.lean`, `GDProduct.lean`, `FTProduct.lean`, `GDAbelian.lean` and `Check.lean`) and `BUILD-LOG.txt` line 2 (`five modules`).
   - **Fix:** Change `four modules` to `five modules`.

3. **[FIX — `README.md` §2] Stale paragraph beneath the results table.**
   - Immediately after the results table, `README.md` §2 still says: `The Lean theorems of Theorems 2 and 3 are stated with Gillibert's own Left to Solve definitions (#334 and #339), copied verbatim into Check.lean.` This omits Theorems 5 and 6 (which are also stated against `#334`'s definitions in `Check.lean`, as §4 describes).
   - **Fix:** Update to include Theorems 5 and 6 (or Theorems 1–3, 5 and 6).

4. **[FIX — `Check.lean` header] Stale file title.**
   - Line 7 reads `# Independent check: Fair Traversal for Cayley graphs of finite abelian groups, and the product theorems` (unchanged from v1.1), omitting Geodesic Deletion for abelian Cayley graphs even though Section 6 is listed a few lines below.
   - **Fix:** Update the header title to reflect all checked theorems (Theorems 1–3, 5 and 6).

5. **[FIX — `GDAbelian.lean` lines 2953–2954 and 2973–2974] Docstrings omit "finite" despite `[Fintype V]`.**
   - `main_abelian_cayley_ge_six` and `main_abelian_cayley_ge_eight` carry `[Fintype V]` (unlike `gd_abelian_card_ge_six` and `gd_abelian_card_ge_eight`), as `NOTE.md` §6.6 carefully notes, yet their docstrings say `Cayley graphs of abelian groups` (omitting `finite`, unlike `ge_four` and `ge_five` right above them).
   - **Fix:** Change to `finite abelian groups` in both docstrings so readers do not mistake them for the infinite-group theorems.

6. **[FIX, minor — `Check.lean` / `GDAbelian.lean`] `gd_abelian_card_four` not directly listed in `#print axioms`.**
   - Both `NOTE.md` (status table, §5) and `README.md` (status table) cite `GDAbelian.gd_abelian_card_four` as the Lean-checked Theorem 4. Its axioms are transitively bounded by `GDAbelian.gd_abelian` and `GDAbelian.main_abelian_cayley`, so this is not a soundness gap, but adding `#print axioms GDAbelian.gd_abelian_card_four` in `Check.lean` (or `GDAbelian.lean`) makes the axiom audit explicit for every theorem named in the status tables.

7. **[FIX, minor — `NOTE.md` §8.3 Family 1 step 2] Redundant `±` in side-1 step.**
   - `consecutive side-1 vertices differ by k(q_{i+1} - q_i) = k · (±r_j)` — since $Q_0$ from Lemma 7.1 is a directed snake with steps $+r_j$, the difference is simply $k \cdot r_j$. Harmless, but cleaner without `±`.

8. **[FIX, minor — `NOTE.md` §11 table and References] Secondary-source `†` uniformity and bibliography alphabetisation.**
   - In the §11 table, `Witte (1982)` is explicitly disclosed as unread, but lacks the `†` marker used for other secondary-source entries (Theorem 7 and Theorem 8 rows).
   - In `NOTE.md` References, `W. Mader (1970)` and `W. Mader (1971)` are placed after `Miraftab–Stavropoulos` and `Morris–Spiga–Verret` instead of before them.

9. **[BLOCKER for full sign-off — Truncated attachments] Unverified release artifacts.**
   - Due to the 120 KB truncation of the input prompt, the following required checks could not be performed and must be verified (either by the second referee or on the untruncated files) before release:
     1. Tail of `BUILD-LOG.txt`: zero errors, no `sorry` warnings, `[propext, Classical.choice, Quot.sound]` for all `GDAbelian` and `Check` theorems, and clean escape-hatch scan.
     2. `CITATION.cff`, `.zenodo.json`, `lakefile.toml`: version `1.2.0`, title consistency, date, authors, and Lean/Mathlib pins.
     3. `REVIEW-RESPONSES.md` and round-5 referee reports: confirmation that all round-5 fixes are logged and reflected.
     4. `code/dihedral/` and `code/power/` outputs vs the counts reported in `NOTE.md` §7.6 and §8.6.
     5. Upstream `#334` verbatim match and internal novelty notes vs the PR #13005 / #14143 timestamps and descriptions in `NOTE.md` §11 and `README.md`.

---

### Overall Verdict

**PUBLISH AFTER FIXES** — The mathematics of Sections 6, 7, and 8 (including the full proof of Theorem 8 and Corollary 8′) is **correct**, and the visible Lean restatements, priority disclosures, and "preliminary" framing are sound and honest. Before tagging and publishing v1.2.0:
1. Apply Findings 1–8 (especially resolving the $D_m$ / $D_{2p}$ / $D_{2^n}$ notation clash, adding the $n$-bounds in Corollary 8′, and fixing the stale `four modules` and §2 text in `README.md`).
2. Verify the truncated files listed in Finding 9 (`BUILD-LOG.txt` tail, `CITATION.cff`, `.zenodo.json`, `lakefile.toml`, `REVIEW-RESPONSES.md`, script outputs, upstream `#334`, and internal novelty notes), which could not be checked from this truncated bundle.

