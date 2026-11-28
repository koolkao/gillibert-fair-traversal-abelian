### Independent Post-Publication Review: `v1.5.2` → `v1.6.0`

No blockers in the mathematics or Lean formalisation. The new proof module `FTGPNeg.lean` and its `Check.lean` restatement are sound, faithful to `#339`, axiom-clean, and match the paper. There are three concrete documentation omissions/contradictions in the v1.6.0 diff (`README.md`, `NOTE.md`) plus a few minor stale strings that warrant a patch release (`v1.6.1`).

---

### Numbered Findings

#### 1. Faithfulness

1. **`ok` — Exact match to `#339` conclusion and Theorem 9 hypotheses** (`FTGPNeg.lean:775–779`, `Check.lean:78–82, 629–639`, `FTGP.lean:31–36`).
   - `FTGPN.ft_gp_neg_even` proves the exact `#339` conclusion (`FairFamily`) for `FTGP.gp m k` under `hm : 3 ≤ m`, `hev : Even m`, `hk : (m : ℤ) ∣ k * k + 1` (with `[NeZero m]`, automatic for `m ≥ 3` and required by `Fintype (ZMod m)`).
   - Allowing arbitrary `k : ℤ` rather than `1 ≤ k < m, k ≠ m/2` is strictly more general and automatically rules out degeneracies: `m ≥ 3`, `Even m`, and `m ∣ k^2 + 1` force `k ≢ 0 (mod m)` (`k_ne`), `2k ≢ 0 (mod m)` (`twok_ne`, so `k ≢ m/2`), `gcd(k, m) = 1`, `m ≡ 2 (mod 4)`, and in fact `m ≥ 10` (so `|V| = 2m ≥ 20 ≥ 2`).
   - `Check.lean:629–631` restates this via `gpGraph` (defined from scratch in `Check.lean`) as `theorem9_neg_even : FairFamily (gpGraph m k)`, and `Check.lean:634–639` checks `@FTGPN.ft_gp_neg_even` directly against the expanded `#339` type in the elaborator without `Classical` open, confirming even the `DecidablePred` instance in `Finset.univ.filter` agrees definitionally with `FairFamily`.

2. **`ok` — Exact `#339` vertex-transitivity** (`Check.lean:74–75, 643–657`).
   - `gpGraph_isVertexTransitive_neg` proves `IsVertexTransitive (gpGraph m k)` verbatim against `#339`'s definition `∀ u v, ∃ φ : G ≃g G, φ u = v`, for all `m ≥ 3` with `m ∣ k^2 + 1` (even without `Even m`). For `u = (x, s)`, `v = (y, s')`, choosing `g = (y - cf (xor s s') false * x, xor s s', false)` maps `u` to `(y, xor s (xor s s')) = (y, s')`. Connectedness (the remaining `#339` class hypothesis) follows immediately from `FairFamily` (a Hamiltonian walk exists) as well as from the outer rim + spokes.

---

#### 2. Proof Soundness and Match to the Paper

3. **`ok` — Automorphisms `act`/`aut` for `k^2 ≡ -1 (mod m)`** (`FTGPNeg.lean:40–95, 104–236`).
   - `cf p n = (-1)^n k^p` ranges over `{1, -1, k, -k}` (the subgroup `⟨k⟩ ≅ ℤ_4` since `k^2 = -1`).
   - `cf_inv` (`FTGPNeg.lean:184–185`) verifies `cf p (xor n p) * cf p n = 1` in all 4 cases (`(-k)*k = -k^2 = 1`), and `act_ginv` / `ginv_ginv_act` (`188–205`) verify `ginv` is a two-sided inverse to `act`.
   - `map_E` (`65–95`) checks all 12 cases of `(c, p, n) ∈ {.out, .inn, .sp} × Bool × Bool`, including the crucial `c = .inn, p = true` cases where `k(x + k) = kx - 1` and `-k(x + k) = -kx + 1` map inner rims to outer rims.
   - `E_inj` (`129–148`) properly uses `two_ne` (`2 ≠ 0` for `m ≥ 3`) and `twok_ne` (`2k ≠ 0` since `2k^2 = -2 ≠ 0`) to rule out reversed-endpoint collisions; `E_mem` (`151–160`) uses `one_ne` and `k_ne` to rule out self-loops; `edge_cases` (`163–177`) exhausts all edges of `gp m k`; `act_adj` (`208–219`) and `aut` (`222–234`) use `ginv` for the reverse adjacency direction. Sound.

4. **`ok` — Orbit counts and `assemble2` balance equation** (`FTGPNeg.lean:241–259, 277–395`).
   - `sum_E` and `weight` (`241–259`): for fixed `(p, n)` with `kap p c = c'`, `map_E` and `E_inj` give a unique translation `t = y - y0` sending `E c x` to `E c' y`. Counting `(p, n)` gives `4` when `c = c' = .sp`, `2` when both are rims (`.out`/`.inn`), and `0` across—matching `|H| = 4m` acting transitively on the `2m` rim edges (stabiliser 2) and transitively on the `m` spokes (stabiliser 4).
   - `orbit_path` (`301–326`) uses `hP.isTrail.edges_nodup` and injectivity of `Sym2.map (aut g)` via `ind_map` (`277–292`) so each edge of `P` is counted once per `g`, and `sum_wt` (`330–337`) yields `4 * s(P)` on spokes and `2 * r(P)` on rims.
   - `assemble2` (`347–395`) forms `A` copies of the `4m`-orbit of `P1` and `B` copies of the `4m`-orbit of `P2`. Balancing `2(A r₁ + B r₂) = 4(A s₁ + B s₂)` (`hbal`) with `0 < A s₁ + B s₂` (`hpos`, forcing `0 < A + B` hence `0 < r = (A + B) · 4m` and `0 < k' = 4(A s₁ + B s₂)`) produces an exact `#339` fair family.

5. **`ok` — Band path (`bandL`), low path, multiplicities, and arithmetic `1 + k = 2e`, `gcd(e, p) = 1`** (`FTGPNeg.lean:438–875`).
   - Derivation (`785–810`): from `m = 2p` (`p ≥ 2`) and `m ∣ k^2 + 1`, `k` must be odd, so `1 + k = 2e`. For `g = gcd(e, p) > 0`, `2g ∣ 2p = m ∣ k^2 + 1` and `2g ∣ 2e = 1 + k ∣ k^2 - 1`, so `2g ∣ 2`, giving `g = 1`. Clean and completely rigorous.
   - Band path (`438–445, 478–493, 525–639, 722–735, 812–825`): `bandL m k p 0` visits `[O_{-j(1+k)}, I_{-j(1+k)}, I_{1-(j+1)(1+k)}, O_{1-(j+1)(1+k)}]` for `0 ≤ j < p`. Every step is a valid edge (`O→I` spoke, `I→I` inner rim `-k`, `I→O` spoke, `O→O` outer rim `-1`), length is `4p = 2m`, `keyN` + `band_nodup` prove distinctness using `m = 2p`, `1 + k = 2e`, `gcd(e, p) = 1` (row-0 indices lie in `[0, p-1]`, row-1 indices in `[1, p]`, so within each row `|n - n'| < p`), and `band_counts` gives `s₁ = 2p = m` spokes and `r₁ = 2p - 1 = m - 1` rim edges.
   - Low path (`448–455, 496–515, 642–702, 739–767, 827–865`): `oL m m 0 ++ iL m k m (m - 1)` traverses `O_0 … O_{m-1}` (`m - 1` outer rims), crosses spoke `O_{m-1} I_{m-1}`, then traverses `I_{m-1}, I_{m-1+k}, …` (`m - 1` inner rims; `iL_nodup` uses `k^2 = -1` to show `k` is a unit mod `m`). Length is `2m`, `s₂ = 1`, `r₂ = 2m - 2`.
   - Multiplicities (`871–875`): with `m = 2p = 2p' + 2` (`p' ≥ 1`), `A = 4p'`, `B = 2p' + 3`:
     - `2(A r₁ + B r₂) = 2(4p'(2p' + 1) + (2p' + 3)(4p' + 2)) = 32p'^2 + 40p' + 12`,
     - `4(A s₁ + B s₂) = 4(4p'(2p' + 2) + (2p' + 3) · 1) = 32p'^2 + 40p' + 12 > 0`.
     Exact balance.

6. **`minor` — `NOTE.md` §9.7 omits `> 0` on `assemble2`'s balance equation** (`NOTE.md:1680–1682`).
   - Prose says `satisfying 2(A r₁ + B r₂) = 4(A s₁ + B s₂)`, omitting `> 0` (which `FTGPNeg.lean:346, 352–353` explicitly requires via `hpos`). Everything else in §9.7's technical summary (`act`, `aut`, `E`, `map_E`, `sum_E`, `weight`, `orbit_path`, `assemble2`, `bandL`, `A = 4p'`, `B = 2p' + 3`, `Check.lean` names, line counts `1,087` and `879`) matches the code accurately.

---

#### 3. Hygiene / Vacuity / Build

7. **`ok` — Zero escape hatches, clean instances, non-vacuity, full from-scratch build** (`FTGPNeg.lean`, `Check.lean:660–667, 736–741`, `lakefile.toml:2, 32–33`, `BUILD-LOG.txt`).
   - No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, or `partial` in `FTGPNeg.lean` or the `Check.lean` additions (`Check.lean:661, 664` use kernel `decide` on `Even 10`, `Even 26`, not `native_decide`).
   - The only new instances (`DecidableEq K`, `Fintype K`, `FTGPNeg.lean:28–31`) are on the local inductive `FTGPN.K`; `open Classical in` is strictly declaration-scoped.
   - Non-vacuity is checked on `GP(10, 3)` (`gp_10_3_fair`, `gp_10_3_isVertexTransitive`) and `GP(26, 5)` (`gp_26_5_fair`).
   - `lakefile.toml` registers `FTGPNeg` as a `lean_lib` and in `defaultTargets` (9 targets). `BUILD-LOG.txt` logs a clean exit-0 from-scratch build of all 9 modules on Lean `v4.33.1` / Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, with `#print axioms` reporting only `[propext, Classical.choice, Quot.sound]` for `FTGPN.ft_gp_neg_even` (`FTGPNeg.lean:879`, `Check.lean:741`) and all five new `FTCheck` declarations (`Check.lean:736–740`).

---

#### 4. Paper Claims vs Code

8. **`should-fix` — Self-contradictory Theorem 9 row in `README.md` second table** (`README.md:169`).
   - Column 1 of the Theorem 9 row still reads:
     `**Theorem 9** (new in v1.3; k² ≡ 1 **Lean-checked** (m even since v1.4.0, m odd since v1.5.0); the other cases **preliminary, paper only**)`
   - Column 3 of the same row says `k² ≡ −1 with m even **checked** (new in v1.6.0)`. Column 1 needs updating so it no longer marks `k² ≡ −1` with `m` even as preliminary/paper only.

9. **`should-fix` — `FTGPNeg.lean` omitted from the `README.md` Lean-files bullet list** (`README.md:372–416`).
   - `FTGPNeg.lean` is added to the `lake build` comment (`README.md:243`), the `Check.lean` sub-bullets (`414–415`), the repository file table (`453`), and `NOTE.md` §11 (`1799`), but has no bullet of its own in `README.md`'s detailed Lean-files section (between the `FTGP.lean` bullet at line 372 and the `Check.lean` bullet).

10. **`should-fix` — Stale §9.7 section heading in `NOTE.md`** (`NOTE.md:1624`).
    - Heading still reads `### 9.7 The Lean formalisation of Theorem 9 for k² ≡ 1 (m even: v1.4.0; m odd: v1.5.0)`, even though §9.7 now also covers `k² ≡ −1 (mod m), m even (v1.6.0)`.

11. **`minor` — Stale module docstring in `FTGP.lean`** (`FTGP.lean:21`).
    - Line 21 still says `Not covered here (paper only, NOTE.md §9): k² ≡ −1 with m even, and GP(10, 2).` Since `k² ≡ −1` with `m` even is now Lean-checked in `FTGPNeg.lean`, `(paper only, NOTE.md §9)` is stale for that case. (Note: editing `FTGP.lean` changes its sha256 and requires regenerating `BUILD-LOG.txt`.)

12. **`minor` — Historical tense in `CITATION.cff` / `.zenodo.json` v1.5.0 blurb, and pre-existing grouping in `NOTE.md` table** (`CITATION.cff:17`, `.zenodo.json:11`, `NOTE.md:82`, `Check.lean:540–541`).
    - The v1.5.0 sentence in both `CITATION.cff` and `.zenodo.json` still reads `"Still paper only and PRELIMINARY: Theorem 9 for k^2 = -1 mod m with m even, and for GP(10, 2); the case k^2 = -1 mod m with m odd remains open here."` without an `"At v1.5.0"` qualifier (unlike the v1.4.0 sentence right below it, which was dated in v1.5.1).
    - In `NOTE.md:82` (carried over from v1.5.1/v1.5.2), `"Other cases (GP(10, 2); and Propositions 9.4 and 9.5, ...): preliminary (new in v1.3), paper only, with computer checks; one independent referee (Fable)"` inadvertently sweeps Propositions 9.4 and 9.5 (which were proved by Fable and refereed by Astra 6.2 in v1.5.1/v1.5.2) under `"new in v1.3"` and `"one independent referee (Fable)"`.
    - In `Check.lean:540–541`, `"The case k² ≡ −1 with m odd is open."` right after citing Propositions 9.4 and 9.5 could read `"open in general"`.

13. **`ok` — Core claims, line counts, DOIs, and preliminary labels** (`README.md`, `NOTE.md`, `CHANGELOG.md`, `CITATION.cff`, `.zenodo.json`, `BUILD-LOG.txt`).
    - `"Theorem 9 is now Lean-checked in every case except GP(10, 2)"` is accurate: Theorem 9 covers `k² ≡ 1 (mod m)` (`FTGP.ft_gp_cayley`), `k² ≡ −1 (mod m)` with `m` even (`FTGPN.ft_gp_neg_even`), and `GP(10, 2)`.
    - `GP(10, 2)` and Propositions 9.4 and 9.5 remain consistently labelled paper-only and preliminary across `README.md`, `NOTE.md`, `CITATION.cff`, and `.zenodo.json`.
    - Line counts (`FTGP.lean`: 1,087; `FTGPNeg.lean`: 879; `Check.lean`: 741) match `BUILD-LOG.txt` `wc -l`.
    - DOIs are consistent: `v1.5.2` = `10.5281/zenodo.24620057` (`isNewVersionOf` in `.zenodo.json:190`, `CHANGELOG.md:19`, `README.md:109`), and `v1.5.1` = `10.5281/zenodo.24619860` demoted to `references` in `.zenodo.json:185–188`.
    - Deferred v1.5.1 docstring fixes (`FTGP.lean:559–562, 985–986` and `Check.lean:618` `Dih(ℤ_5)`) are all in place.

---

#### 5. Anything Else

14. **`ok` — Deferred fixes and build-log warnings** (`BUILD-LOG.txt`, `README.md:480`).
    - `BUILD-LOG.txt` notes 307 linter warnings across the 9 modules (including `⚠ Built FTGPNeg`), none of which are proof warnings or `sorry`.
    - In `README.md:480`, `"For v1.6.0, the Lean proof ..."` is inserted before `"For v1.3.1, ..."` (chronologically out of order within the Lean-proofs sentences of the attribution paragraph, though clear in meaning).

---

OK after fixes (v1.6.1)
