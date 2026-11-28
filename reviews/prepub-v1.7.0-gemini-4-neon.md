### Answers to Review Questions

#### 1. Faithfulness
- **`theorem9` statement (`Check.lean:677–681`, `FTGP102.lean:103–109`).** Faithful. `Check.lean:79–83` (`FairFamily`) matches #339's conclusion (`Check.lean:38–44`) character for character, and the elaborator check at `Check.lean:684–691` confirms `@FTGP102.ft_gp_all` has the exact expanded #339 conclusion for `FTGP.gp m k`, which `gpGraph_eq` (`Check.lean:673, 681`) identifies with `gpGraph m k`. By Frucht–Graver–Watkins (1971), the vertex-transitive `GP(m, k)` (`m ≥ 3`, `k ≢ 0, m/2 mod m`) are `k² ≡ ±1 (mod m)` and `(m, k) = (10, ±2 mod 10)`; none of `H`'s three disjuncts admits a degenerate `k ≡ 0` or `k ≡ m/2 (mod m)` for `m ≥ 3`, so `H` covers every vertex-transitive `GP(m, k)` except the open case `k² ≡ −1 (mod m)` with `m` odd.
  - **Docstring error:** `FTGP102.lean:101–102` writes `(Frucht–Graver–Watkins: these are all vertex-transitive GP(m, k))` on `ft_gp_all`, omitting *"except the open case k² ≡ −1 with m odd"* (Finding 1).
- **GP(10, 2) hypothesis form (`FTGP102.lean:105`, `Check.lean:679`).** Correct: `m = 10 ∧ (((k : ℤ) : ZMod m) = 2 ∨ ((k : ℤ) : ZMod m) = -2)` captures all `k ≡ ±2 (mod 10)` (e.g., `k = 2, 8, -2, 12, …`), and lines `113–117` reduce both branches to `gp 10 2` via `gp_neg`.
- **`gp_neg` (`FTGP102.lean:88–99`).** Holds unconditionally as stated (for all `m : ℕ` and `k, k' : ℤ`, without needing `[NeZero m]` or `3 ≤ m`): outer-rim and spoke adjacency do not depend on `k`, and on inner rims `y = x + (-k) ↔ x = y + k` and `x = y + (-k) ↔ y = x + k` hold in every `ZMod m` by `ring`.

#### 2. Soundness
- **Independent re-derivation of `cyc0`, `cyc1`, `cyc2` (`FTGP102.lean:19–27`).** Verified by hand. Each list contains all 20 distinct vertices (`O0..O9` and `I0..I9`), and every consecutive pair—including the closing edge—is an edge of `GP(10, 2)`. Their complement edge sets `M_a = E(GP(10, 2)) \ E(cyc_a)` are three pairwise disjoint perfect matchings partitioning all 30 edges (writing `out x = O_x O_{x+1}`, `inn x = I_x I_{x+2}`, `sp x = O_x I_x`):
  - `M0`: `out {1, 4, 6, 8}`, `inn {2, 5, 6, 9}`, `sp {0, 3}` (10 edges, covers all 20 vertices).
  - `M1`: `out {3, 5, 7, 9}`, `inn {3, 4, 7, 8}`, `sp {1, 2}` (10 edges, covers all 20 vertices).
  - `M2`: `out {0, 2}`, `inn {0, 1}`, `sp {4, 5, 6, 7, 8, 9}` (10 edges, covers all 20 vertices).
  - `M0 ⊔ M1 ⊔ M2 = E(GP(10, 2))`, so `{M0, M1, M2}` is a genuine perfect 1-factorization and every edge lies on exactly two of `cyc0..cyc2`.
- **`step_adj` (`FTGP102.lean:34–52`).** Sound. For `s = t = false`, `stepB` reduces to `y = x + 1 ∨ x = y + 1` → `adjOO` / `.symm`; for `s ≠ t`, `x = y` → `adjOI` / `.symm`; for `s = t = true`, `y = x + 2 ∨ x = y + 2` → `adjII (k := 2)` / `.symm` (with `hk0 : ((2 : ℤ) : ZMod 10) ≠ 0` by `decide` at line 38).
- **`L i` and `countL` (`FTGP102.lean:30–31, 54–85`).** Sound. Rotating a 20-element cycle by `i.val % 20 + 1 ∈ {1, …, 20}` deletes each of the 20 cycle edges once (with `rotate 20 = id` deleting the closing edge `v_19–v_0`), yielding 60 paths on which each edge appears `2 × 19 = 38` times. `chainB` + `step_adj` → `IsChain (gp 10 2).Adj`; `nodupL` + `allL` + `wk_ham` (`FTGPNeg.lean:420–424`) → `IsHamiltonian`; `wk_edges` (`FTGPNeg.lean:415–418`) identifies `(P i).edges = eds (L i)`; `FTGPN.edge_cases` (`FTGP102.lean:81`) gives surjectivity of `E 10 2` onto `(gp 10 2).edgeSet` (injectivity is not even required for `ft_gp_10_2`), so `countL` covers every edge in `(gp 10 2).edgeSet`.
- **`decide` and instances.** All finite checks use kernel `decide` (no `native_decide` / `Lean.ofReduceBool`, confirmed by `#print axioms`). `FTGP102.ft_gp_10_2` and `ft_gp_all` unify directly with `FTCheck.FairFamily` via `exact` (`Check.lean:673, 681`), confirming matching `Fintype`, `DecidableEq`, and `DecidablePred` instances with no hidden instance mismatch.

#### 3. Hygiene / Build
- **Escape hatches:** `FTGP102.lean` (lines 1–122) and the `Check.lean` diff contain no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, or `set_option` overrides. `BUILD-LOG.txt` confirms no `declaration uses 'sorry'` and no scan match in `FTGP102.lean`.
- **Axioms (`BUILD-LOG.txt`):** All `#print axioms` lines across all ten modules—including `FTGP102.ft_gp_10_2`, `FTGP102.ft_gp_all`, `FTCheck.theorem9_gp_10_2`, and `FTCheck.theorem9`—report only subsets of `[propext, Classical.choice, Quot.sound]`.
- **From-scratch build (`BUILD-LOG.txt`, `lakefile.toml:2, 35–36`):** All ten modules (`GDProduct`, `FTProduct`, `FTAbelian`, `GDAbelian`, `FTDihedral`, `FTPower`, `FTGP`, `FTGPNeg`, `FTGP102`, `Check`) are listed in `defaultTargets` and built from scratch in a fresh clone on Lean v4.33.1 / Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` (8725 jobs, exit code 0). Note: we rely on the excerpted `BUILD-LOG.txt` summary for the non-axiom linter warnings (308 total, none a proof warning).

#### 4. Paper Claims vs Code
- **"Theorem 9 Lean-checked in full":** Accurate across `NOTE.md` (§9, §9.7, §11, §12, status table), `README.md`, `CHANGELOG.md`, `CITATION.cff`, `.zenodo.json`, and `Check.lean` §9 (all three cases of Theorem 9—`k² ≡ 1`, `k² ≡ −1` with `m` even, and `GP(10, 2)`—are proved and combined in `FTGP102.ft_gp_all` and `Check.lean`'s `theorem9`).
- **Propositions 9.4 and 9.5:** Consistently kept labelled **preliminary** and **paper only** everywhere (`NOTE.md:10, 93, 1435–1436, 1711, 1826`, `README.md:11, 165, 184, 442`, `Check.lean:542`, `CITATION.cff:14`, `.zenodo.json:11`).
- **Line counts, names, DOIs:** `FTGP102.lean` = 122 lines (`wc -l` matches `NOTE.md:1700, 1824`, `README.md:405`); `FTGPNeg.lean` = 879 lines (`NOTE.md:1822`); `Check.lean` = 769 lines (matches `#print axioms` lines 766–769); 9 proof modules + `Check.lean` = 10 modules (`README.md:262`, `BUILD-LOG.txt`). All theorem/lemma names match. DOIs are consistent (`isNewVersionOf` v1.6.1 = `10.5281/zenodo.24621135`, v1.6.0 = `10.5281/zenodo.24620987` moved to `references`, matching `CHANGELOG.md:18` and `README.md:123–124`).
- **Deferred v1.6.1 docstring fixes:** All three applied cleanly (`FTGP.lean:20`, `FTGPNeg.lean:13`, `Check.lean:542`).
- **Two text issues found:** the overstated Frucht–Graver–Watkins parenthetical in `FTGP102.lean:101` (Finding 1), and stale present-tense v1.6.0 status wording in `.zenodo.json:11` and `CITATION.cff:16` (Finding 2).

#### 5. Anything Else
- No soundness or faithfulness holes found in the Lean code. Note that `Check.lean` does not prove `IsVertexTransitive (gpGraph 10 2)` (unlike the `k² ≡ ±1` cases), which is fine because no document claims it and `FairFamily` does not depend on it (Finding 4).

---

### Numbered Findings

1. **[should-fix] `FTGP102.lean:101–102` (`ft_gp_all` docstring):** Writes `(Frucht–Graver–Watkins: these are all vertex-transitive GP(m, k))`, omitting *"except the open case k² ≡ −1 with m odd"*. As written, this misstates the Frucht–Graver–Watkins classification (which also includes odd `m` with `k² ≡ −1 (mod m)`, e.g. `GP(5, 2)`). Align with `NOTE.md:1708–1709` (and refresh `BUILD-LOG.txt` SHA-256/log after editing `FTGP102.lean`).
2. **[minor] `.zenodo.json:11` (`description`) and `CITATION.cff:16` (`abstract`):** The historical `Version 1.6.0 added:` block still uses present tense (`"Theorem 9 is now Lean-checked in every case except GP(10, 2). Still paper only and PRELIMINARY: GP(10, 2), Propositions 9.4 and 9.5."`), directly contradicting the v1.7.0 paragraph immediately above it. Update to dated phrasing like the v1.4.0 and v1.5.0 entries (`"At v1.6.0 still paper only and PRELIMINARY (GP(10, 2) was Lean-checked in v1.7.0): …"`). Similarly, the review credit sentence at the tail of `.zenodo.json:11` and `CITATION.cff:78` still ends at `v1.3.1, v1.4.0 and v1.5.0` (omitting v1.6.0).
3. **[minor] `README.md:184` (summary table, Theorem 9 Lean column):** Lists `FTGP102.ft_gp_10_2`, `FTGP102.ft_gp_all`, and `Check.lean: theorem9`, omitting `theorem9_gp_10_2` (which is listed at `README.md:439` and `CHANGELOG.md:11`).
4. **[ok] `Check.lean:670–682`:** No `IsVertexTransitive (gpGraph 10 2)` proof is included alongside `theorem9_gp_10_2`; none is claimed in the docs, and `FairFamily (gpGraph 10 2)` is unaffected.
5. **[ok] `FTGP102.lean:19–99`, `Check.lean:670–691, 766–769`, `BUILD-LOG.txt`, `lakefile.toml`:** The perfect 1-factorization (`cyc0`–`cyc2`), 60 rotated Hamiltonian paths, `step_adj`, `countL`, `gp_neg`, `ft_gp_10_2`, `ft_gp_all`, `theorem9`, axiom checks, and 10-module clean build are all sound and faithfully match #339.

OK after fixes
