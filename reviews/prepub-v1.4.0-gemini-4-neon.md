# Independent Post-Publication Review: `v1.3.2` → `v1.4.0`

## 1. Faithfulness

1. **Definition of `gpGraph` / `FTGP.gp` for all $k \in \mathbb{Z}$ and $m \ge 3$ — `ok`** (`FTGP.lean:28-33`, `Check.lean:541-559`).
   - `FTGP.gp m k := SimpleGraph.fromRel (gpRel m k)` and `FTCheck.gpGraph m k` are proved identical (`Check.lean:556-559`, `gpGraph_eq`) on `ZMod m × Bool` with `(x, false) = O_x`, `(x, true) = I_x`.
   - For $m \ge 3$: outer rim edges are $O_x O_{x+1}$ (2-regular cycle since $1 \not\equiv 0$ and $1 \not\equiv -1 \pmod m$); spokes are $O_x I_x$ (1-regular matching since `false ≠ true`); inner rim edges are `(x, true) ~ (y, true)` iff `x ≠ y ∧ (y = x + (k : ZMod m) ∨ x = y + (k : ZMod m))`.
   - Edge cases of $k \in \mathbb{Z}$:
     - **Negative $k$ and $k = \pm 1$:** `(k : ZMod m)` reduces modulo $m$, and `y = x + k ∨ x = y + k` is symmetric in $k \leftrightarrow -k$, so `gp m (-k) = gp m k = gp m (m - k)` and `gp m (±1)` is the $m$-prism $C_m \square K_2$.
     - **$k \equiv 0 \pmod m$ and $k \equiv m/2 \pmod m$ ($m$ even):** In unconstrained `gp m k`, looplessness (`u ≠ v`) drops inner edges for $k \equiv 0$, and `SimpleGraph` collapses double inner edges into a matching for $k \equiv m/2$ (note `NOTE.md:1399` excludes both by requiring $1 \le k < m, k \ne m/2$). Crucially, under the theorem hypotheses `hm : 3 ≤ m` and `hk : (m : ℤ) ∣ k * k - 1`, **both degenerate cases are impossible**: $m \mid k \implies m \mid 1$, and $m \mid 2k \implies m \mid 2k^2 \equiv 2 \pmod m \implies m \mid 2$, both contradicting $m \ge 3$. Thus every graph covered by `ft_gp_even` / `theorem9_even` / `gpGraph_isVertexTransitive` is a genuine 3-regular generalized Petersen graph $GP(m, k \bmod m)$.
   - Cayley identification (`FTGP.lean:137-183`, `adj_iff`): checked against `FTPower.lean:30-107` (`Pw` multiplication with $z = 0$): `(prot x)⁻¹ * prot y = prot (y - x)`, `(prot x)⁻¹ * pref y = pref (y - x)`, `(pref x)⁻¹ * prot y = pref (k • (y - x))`, `(pref x)⁻¹ * pref y = prot (k • (y - x))`. With $k^2 \equiv 1 \pmod m$ (`kk'`, `FTGP.lean:67-69`) and $m \ge 3$ (`one_ne_zero'`), membership in `{ρ, ρ⁻¹, τ}` matches `gp m k` adjacency exactly.

2. **Faithfulness of `theorem9_even` and `FTGP.ft_gp_even` to #339 — `ok`** (`FTGP.lean:521-525`, `Check.lean:76-80, 562-572`).
   - `FTCheck.FairFamily` (`Check.lean:76-80`) is #339's conclusion verbatim. `theorem9_even` proves `FairFamily (gpGraph m k)` directly from `FTGP.ft_gp_even` after `rw [gpGraph_eq]`, and the elaborator check (`Check.lean:567-572`) confirms `@FTGP.ft_gp_even` has the exact same type (with only alpha-renaming `k` → `k'` to avoid shadowing parameter `k : ℤ`) and canonical `Fintype`/`DecidableEq` instances on `ZMod m × Bool`.
   - Omitting `Connected`, `IsVertexTransitive`, and `2 ≤ card V` from the hypotheses of `theorem9_even` makes the theorem strictly stronger; `[NeZero m]` is mathematically implied by `3 ≤ m` and present only for `ZMod.fintype` synthesis.

3. **`gpGraph_isVertexTransitive` vs #339 — `ok` (with minor completeness note)** (`Check.lean:72-73, 576-586`).
   - `gpGraph_isVertexTransitive` proves `FTCheck.IsVertexTransitive (gpGraph m k)`, which is #339's verbatim definition `∀ u v : V, ∃ φ : G ≃g G, φ u = v`, for all $m \ge 3$ (even or odd) with $m \mid k^2 - 1$.
   - **Minor** (`Check.lean:575-594`): `Check.lean` §9 proves vertex-transitivity to show `gpGraph m k` is in #339's class, while connectedness is proved only inside `FTGP.ft_gp_of_word` (`FTGP.lean:369-380`) and not re-exposed as `gpGraph_connected` in `Check.lean` §9 (though it follows trivially from `theorem9_even`).

4. **Soundness of `Fact` instances — `ok` (minor hygiene note)** (`FTGP.lean:25, 88, 526-531`, `Check.lean:578-583`).
   - Every `Fact` instance is proved from existing hypotheses or unconditional theorems—none leaks an unproved assumption:
     - `FTGP.lean:25`: `instance fact_kz` proves `k • (0 : ZMod m) = 0` via `smul_zero _`.
     - `FTGP.lean:88`: local `have : Fact (1 < m) := ⟨by omega⟩` from `hm : 3 ≤ m`.
     - `FTGP.lean:526-531` and `Check.lean:578-583`: local `haveI : Fact (∀ a : ZMod m, k • k • a = a)` proved from `hk : (m : ℤ) ∣ k * k - 1` via `ZMod.intCast_zmod_eq_zero_iff_dvd`.
   - **Minor** (`FTGP.lean:25`): `fact_kz` is declared as a global `instance` in `namespace FTGP`. Because `Fact` is `Prop`-valued this cannot cause unsoundness or diamond issues, but `local instance` or `private instance` would avoid exporting it to importers.

---

## 2. Vacuity / Junk Values

5. **Non-vacuity and non-triviality of `theorem9_even` — `ok`** (`FTGP.lean:310-383, 521-545`, `Check.lean:589-594`).
   - Hypotheses `3 ≤ m`, `Even m`, `(m : ℤ) ∣ k * k - 1` are satisfiable for all even $m \ge 4$ (with $k = \pm 1$ and, for composite $m$ like $8, 12, 16, 20, \dots$, non-trivial $k \not\equiv \pm 1 \pmod m$).
   - Conclusion is non-trivial: `0 < r` and `0 < k'` rule out empty multisets and zero coverage; Mathlib's `Walk.IsHamiltonian` enforces visiting every vertex of `ZMod m × Bool` exactly once; `gpGraph m k` has $3m \ge 12$ edges (not vacuously empty).
   - Non-vacuity witnesses (`Check.lean:589-594`) suffice: `gp_4_1_fair` checks the minimal valid $m = 4$ (cube $GP(4,1)$), and `gp_8_3_fair` + `gp_8_3_isVertexTransitive` check the smallest non-prism case $GP(8,3)$ (Möbius–Kantor graph, $k \not\equiv \pm 1 \pmod 8$).

---

## 3. Soundness Hygiene

6. **Escape hatches, shadowing, and axioms — `ok`** (`FTGP.lean:1-551`, `Check.lean:532-595, 649-655`, `BUILD-LOG.txt`).
   - No `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `csimp`, or `partial` in `FTGP.lean` or `Check.lean` §9.
   - No custom notation, macros, or instances shadowing Mathlib. `classical` is used only inside proof bodies (`FTGP.lean:317, 360`), never in statement types.
   - All `#print axioms` lines in `BUILD-LOG.txt` for `FTGP.lean` (`ft_gp_of_word`, `adj_iff`, `lowWord_ham`, `ft_gp_even`) and `Check.lean` §9 (`gpGraph_eq`, `theorem9_even`, `gpGraph_isVertexTransitive`, `gp_4_1_fair`, `gp_8_3_fair`, `gp_8_3_isVertexTransitive`, `FTGP.ft_gp_even`) report only standard axioms (`[propext, Classical.choice, Quot.sound]`, or `[propext, Quot.sound]` for `gpGraph_eq`).

---

## 4. Build

7. **Lake configuration and build log — `ok`** (`lakefile.toml:2, 29-30`, `BUILD-LOG.txt`).
   - `lakefile.toml` defines `[[lean_lib]] name = "FTGP"` and lists all eight modules including `"FTGP"` in `defaultTargets`.
   - `BUILD-LOG.txt` records a from-scratch build on pinned Lean `v4.33.1` / Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, building all eight modules (`GDProduct`, `FTProduct`, `FTAbelian`, `GDAbelian`, `FTDihedral`, `FTPower`, `FTGP`, `Check`), exit code 0 (`8721 jobs`).
   - Line counts match `#print axioms` line numbers and documentation (`FTGP.lean`: 551 lines, `#print axioms` at L548–551; `Check.lean`: 655 lines, §9 `#print axioms` at L649–655).

---

## 5. Paper Claims vs Code

8. **Scope of Lean-checked vs paper-only Theorem 9 cases — `ok`** (`.zenodo.json:11`, `CITATION.cff:14`, `CHANGELOG.md:7-22`, `NOTE.md:6-9, 57, 1391-1398, 1557-1558, 1666-1670`, `README.md:6-14, 105, 325-336, 366`, `FTGP.lean:17`, `Check.lean:536-538`).
   - Every file plainly states that only $m \ge 3$ even with $k^2 \equiv 1 \pmod m$ is Lean-checked, that $m$ odd with $k^2 \equiv 1$, $k^2 \equiv -1$ with $m$ even, and $GP(10, 2)$ remain preliminary and paper only, and that $k^2 \equiv -1$ with $m$ odd remains open (apart from nine computer-settled graphs). No claim overstates the Lean proof.

9. **Accuracy of `NOTE.md` §9.7 proof-route description — `ok`** (`NOTE.md:1528-1558`, `FTGP.lean:137-545`).
   - Matches `FTGP.lean` accurately: `adj_iff` gives the Cayley graph of `Pw (ZMod m) k 0` with `{ρ, ρ⁻¹, τ}`; `ft_gp_of_word` / `ft_cay_of_word` mixes a word having $3 \cdot \#\tau \ge 2m - 1$ with the 1-spoke `lowWord` via `FTDih.assemble` (and `FTDih.transfer`); for even $m$, `FTDih.lemmaA` produces the alternating sequence $c_0, \dots, c_{m-1}$ with steps $\pm k$ (even $t$, inner rim $I_{c_t} \to I_{c_{t+1}}$) and $\pm 1$ (odd $t$, outer rim $O_{c_t} \to O_{c_{t+1}}$), yielding the $m$-spoke Hamiltonian word `aw m k c 0 (m - 1)` visiting $O_{c_0} I_{c_0} I_{c_1} O_{c_1} O_{c_2} \dots$; band paths of §9.2 are not used in Lean.
   - Line counts (551 for `FTGP.lean`, 1527 for `FTPower.lean`, 928 for `FTAbelian.lean`), theorem names, versions (`1.4.0`), and DOIs (`isNewVersionOf` `10.5281/zenodo.24618651` in `.zenodo.json:164-168`, `v1.3.1` `10.5281/zenodo.24616286` moved to `references` at `.zenodo.json:135-137`, matching `README.md:63-65` and `CHANGELOG.md:19, 24`) are all consistent.

10. **Stale Lean column and text in `README.md` second summary table — `should-fix`** (`README.md:124, 126`).
    - In the Theorem 9 row (`README.md:124`), Column 3 (the Lean status column) still reads `—` and Column 4 still reads `§9`, while the v1.4.0 Lean theorem names (`FTGP.ft_gp_even`, `Check.lean`: `theorem9_even`) were placed in Column 1. Compare the Theorem 7 and Theorem 8 rows immediately above it: the Lean status belongs in Column 3 and Column 4 should read `§9 (Lean: §9.7)`.
    - Directly below that table, `README.md:126` still reads `"The Lean theorems of Theorems 1–3 and 5–8 (and Corollary 7′) are restated in Check.lean..."`, omitting Theorem 9 ($m$ even, $k^2 \equiv 1$).

11. **Stale Theorem 9 labels in `NOTE.md` §12 and §9 — `minor`** (`NOTE.md:1396-1397, 1709`).
    - In the §12 novelty table (`NOTE.md:1709`), the row still says `Theorem 9 (preliminary, v1.3)`, whereas the Theorem 8 row directly above it (`NOTE.md:1708`) was updated to `Theorem 8 (Lean-checked in v1.3.1; sharper form preliminary)`.
    - In §9 (`NOTE.md:1396-1397`), `"before this release. We publish it now, labelled preliminary"` is leftover v1.3 wording.

---

## 6. Other Findings

12. **Witte (1982) citation update: unexplained "Corollary 5.2" and wording — `should-fix`** (`NOTE.md:1047-1053, 1791-1792`).
    - `NOTE.md:1792` (References) states `(read in full for v1.4.0; Theorem 5.1 and Corollary 5.2 used)`, yet **Corollary 5.2 is never mentioned anywhere in the body** (`NOTE.md` §7.7, §12, `README.md`, `CHANGELOG.md`, `CITATION.cff`, `.zenodo.json` all cite only Theorem 5.1). Either explain in §7.7 what Corollary 5.2 says and where it is needed (e.g., if Theorem 5.1 has an additional condition that Corollary 5.2 removes, or if Corollary 5.2 is the specialization to the groups here), or remove the dangling mention of Corollary 5.2 from the reference entry.
    - **Minor** (`NOTE.md:1047-1051`): §7.7 first quotes Theorem 5.1 for `"every connected Cayley graph"`, then two sentences later clarifies `"Witte's Theorem 5.1 is stated for Cayley diagrams (directed), which is stronger"`. It would read more cleanly to state the directed version directly (for finite $\Gamma$, noting that a directed Hamiltonian path in $\vec{\mathrm{Cay}}(\Gamma, S)$ for symmetric $S = S^{-1}$ is an undirected Hamiltonian path). The justification that every subgroup of $A$ is closed under $a \mapsto ka$ (for $k \in \mathbb{Z}$) and hence normal in $\Gamma = A \cup A\tau$ (`NOTE.md:1051`) is mathematically correct.

13. **Minor code / metadata nits — `minor`**:
    - `FTGP.lean:504`: `aw_count` takes `(hm : 3 ≤ m)` which is unused in its proof (`ρ_ne_τ` and `ρinv_ne_τ` do not need `hm`).
    - `NOTE.md:1534` and `README.md:328`: the displayed signature mixes qualified `FTGP.ft_gp_even` with unqualified `gp m k` (cosmetic).
    - `CHANGELOG.md:19`: omits `lakefile.toml` from the list of touched files (cosmetic).

---

**Verdict:** OK after fixes (v1.4.1) — the Lean proof, statements, axioms, build, and scope claims are completely sound and need no mathematical or code changes, while the stale `README.md` table/caption (`README.md:124, 126`) and the dangling "Corollary 5.2 used" note for Witte 1982 (`NOTE.md:1792` vs `NOTE.md:1047-1053`) should be cleaned up in a minor documentation patch.
