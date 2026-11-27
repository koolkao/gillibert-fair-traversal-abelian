# gemini (522 s)

### Overall Summary

No main theorem is false and no soundness bug exists in the Lean formalization. All four theorems (1, 1′, 2, 3), Lemmas 1–4, Corollaries 2.1–2.2, the Johnson-graph trivial-range bound, the LP-duality remark, and the `Petersen □ C_m` claim are mathematically sound, and the Lean proof of Theorem 1 is faithful to Left to Solve PR #339 on the pinned toolchain with clean axioms. There are, however, two mathematical imprecisions/gaps in secondary remarks in `NOTE.md`, an incomplete AI disclosure in `NOTE.md`, an unfinalized `REVIEW-RESPONSES.md`, an attribution/license check needed on PRs #339/#334 and `FTAbelian.lean`, and minor packaging/hygiene items that should be fixed before publication.

---

### Item-by-Item Verdicts

#### 1. Mathematics — **FIX**

All four theorems and their proofs check out; two secondary remarks in `NOTE.md` need tightening.

- **Theorem 1 & Lemmas 1–4 (`NOTE.md` §2):** **Correct.**
  - Equivalence of "connected Cayley graph of a finite abelian group", "connected graph with a vertex-transitive abelian automorphism group", and the abelian-labelling form (`NOTE.md` §1) is valid (an abelian transitive permutation group acts regularly).
  - **Lemma 1** (translation counting): case analysis handles distinct `(i, case)` pairs and involutions `s = -s` correctly (`pc_s = 2 cnt_s`).
  - **Lemma 2** (snake paths): invariant `(*)` holds for `i = 0`, at `r = 1`, and across the induction step for both `d ≠ -d` and `d = -d`, yielding `pc_d(p^L) = g^L_d + g^L_{-d}` at `i = q`.
  - **Lemma 3** (anticore): valid for all `T ⊆ S`, including `T = ∅` and `⟨T⟩ = A`.
  - **Lemma 4** (anticore ⊆ conv(greedy)): the `|R| = 0` base case (empty vector = greedy vector of empty ordering, weight 1) is valid and closes the Round 1 gap; cases `|R| = 1`, `(a)`, and `(b)` are complete and keep weights rational.
  - **Assembly (Theorem 1):** `D n ≥ 2`, and `x_s + x_{-s} = 2(n - 1)/|S|` holds uniformly for both `s ≠ -s` and `s = -s`.
- **FIX — `NOTE.md` §2, Lemma 4 Credit ("it is a graphic-matroid rank"):**
  `v(T) = n - n/|⟨T⟩|` is **not** a matroid rank function on `S` because `v({s})` can exceed `1` (e.g., `v({1}) = n - 1` in `ℤ/n`). It is a **polymatroid** rank function obtained by composing the graphic-matroid rank `r_M` of `Cay(A, S)` with the edge-class union map `T ↦ E_T = ⋃_{s ∈ T} E_s` (monotonicity of `r_M` and `E_{T_1} ∩ E_{T_2} ⊇ E_{T_1 ∩ T_2}` give submodularity). State this precisely so a matroid theorist does not object.
- **Theorem 1′ (`NOTE.md` §2):** **Correct.**
  - The equivalence `⟨s⟩ ⊴ Γ ∀ s ∈ S ⇔ ⟨T⟩ ⊴ ⟨T ∪ {s}⟩ ∀ T ⊆ S, s ∈ S` is valid.
  - Dedekind groups (`abelian` or `Q_8 × Z_2^a × B`, `B` finite abelian of odd order) are accurately stated.
  - `Γ = Z_9 ⋊ Z_3 = ⟨a, b | a^9 = b^3 = 1, b a b^{-1} = a^4⟩`: verified by hand that `4^3 ≡ 1 (mod 9)`, `(ab)^2 = a^5 b^2`, `(ab)^3 = a^5 · a^{16} = a^3`, so `ord(ab) = 9`; both `⟨a⟩` and `⟨ab⟩` have index 3 in a 3-group, hence are normal; `a b a^{-1} = a^6 b ∉ ⟨b⟩`, so `Γ` is not Dedekind; `a, ab` generate `Γ`.
  - Non-abelian Lemma 2 joins: even-to-odd `(g_t e)^{-1} (g_{t+1} e) = (g_t e)^{-1}(g_t e s e^{-1} e) = s`, odd-to-even `g_t^{-1}(g_t s) = s`; since `H ⊴ K` and `e ∈ H`, `g_t H = s^t H` by induction, so the `r` blocks partition `K`.
- **FIX — `NOTE.md` §2, "Without normality the argument breaks":**
  The sentence *"When some ⟨s⟩ is not normal (for example a reflection in the dihedral group D_m of order 2m, m ≥ 3), a greedy vector need not be realised by any Hamiltonian path"* gives no witness and reads as though failure occurs for general `m ≥ 3`. In fact, in `D_3`, `D_4`, and `D_5`, **every** greedy vector is realised by a Hamiltonian path (for `D_3, D_5` there are no subgroup chains of length 3; for `D_4` every index-2 subgroup is normal and requires only one cross-edge). The obstruction first appears at `D_6` (order 12): take `S = {r, s^3, rs}` and `L = (r, s^3, rs)`, which gives `(g_r, g_{s^3}, g_{rs}) = (6, 3, 2)`. Any path using all 6 `r`-edges, 3 `s^3`-edges, and 2 `rs`-edges must traverse each of the 3 cosets of `H_2 = ⟨r, s^3⟩` via `(r, s^3, r)` (exiting at `x · s^3` when entered at `x`), after which the two `rs`-crossings send `x ↦ x s^3 r s ↦ (x s^3 r s) s^3 (r s) = x (r s)^2 = x`, closing a cycle instead of visiting the third coset. Include this explicit witness (and avoid suggesting `m = 3, 4, 5` fail).
- **Theorem 2, Corollaries 2.1–2.2, Trivial-Range Remark (`NOTE.md` §3):** **Correct.**
  - Equivalence `GD ⇔ GD+` for connected vertex-transitive graphs on `≥ 3` vertices is sound.
  - Theorem 2's proof handles `1`-vertex geodesics (`P_1` or `P_2` length 0) cleanly because `GD+` covers `1`-vertex geodesics.
  - Corollary 2.1 covers every listed family cleanly, including edge cases (`H(d, 2) = Q_d` for `d ≥ 2`, `K_2 □ K_2 = Q_2 = C_4` for rook graphs with `pq ≥ 3`).
  - Esfahanian (1989) remark: in any bipartite graph a vertex off a geodesic has at most 2 neighbours on it (same bipartition class + geodesic distance `≤ 2` forces indices differing by 2), and `d + 1 ≤ 2d - 3` for `d ≥ 4`. Verified.
  - Corollary 2.2: every prime factor of a connected vertex-transitive graph is vertex-transitive (via Aut-group structure in Hammack–Imrich–Klavžar 2011); case split between a factor of size `≥ 3` and all factors `K_2` (`Q_d`, `d ≥ 2`) is airtight.
  - Trivial-range remark: Watkins (1970) / Mader (1970) indeed gives the sharp `κ ≥ 2(d + 1)/3` for all connected vertex-transitive graphs of degree `d ≥ 2` (since a minimum cut is a union of `m ≥ 2` atomic parts of size `a` with `d ≤ (m + 1)a - 1`), hence `diam(G) + 1 < κ(G)` holds whenever `diam(G) < (2d - 1)/3`. For Johnson graphs `J(n, k)` with `C(n, k) > 3`, `1 ≤ k ≤ n - k`, `diam = k`, `κ = k(n - k)` (edge-transitive), and `k + 1 < k(n - k)` holds for both `k = 1` (`n ≥ 4`) and `k ≥ 2` (`k + 1 < 2k ≤ k(n - k)`).
- **Theorem 3 & `Petersen □ C_m` (`NOTE.md` §4):** **Correct** (minor clarification recommended).
  - Mixing-weight algebra for `λ` and `1 - λ` checked from scratch; both numerators are `≥ n_2 - 1 > 0` and `≥ n_1 - 1 > 0` under `1 ≤ d_i ≤ n_i - 1`, so `0 < λ < 1` and rational. Snake A and Snake B multisets have equal size `|F_1||F_2||Aut(G_1)||Aut(G_2)|`, so taking `a` and `b - a` copies works verbatim.
  - `Petersen □ C_m` (`m ≥ 3`): verified! Even at `m = 4` (where `C_4 = K_2 □ K_2` is not prime), `Petersen ≇ K_2`, so `Aut(Petersen □ C_m) = S_5 × D_m` still holds and preserves the two edge classes (hence not edge-transitive). For regularity of `Γ ≤ S_5 × D_m` of order `10m`: `10m = |K_1| · |im(π_2)| ≤ 2m |K_1|` forces `|K_1| ≥ 5`, and `K_1` acts freely on the 10 vertices so `|K_1| ∈ {5, 10}`. `A_5` and `S_5` have no such normal subgroup; in `F_20`, `D_5` has involutions fixing 2 vertices, leaving only `K_1 = C_5` with `F_20 / C_5 ≅ C_4`, forcing `im(π_2) = D_m` to have a `C_4` quotient — impossible since `D_m^{ab}` has exponent 2. (Optional polish: add one clause mentioning `C_4` in `Aut` and that `D_m` has no `C_4` quotient so the sketch is self-contained.)
- **LP-form remark (`NOTE.md` §5):** **Correct.** Checked including involutions: `|E| = n|S|/2`, `Σ_{e ∈ E} y_e = (n/2) Σ_{s ∈ S} w_s`, snake weight is `Σ_{s ∈ S} w_s g^L_s`, and Abel summation with decreasing `w_s` uses `v(S) - x(S) = 0`.

---

#### 2. Statement Faithfulness — **OK**

- **`FTAbelian.main_abelian_cayley` (`FTAbelian.lean:909–918`) vs `#339` (`upstream/statements/gillibert-fair-traversal.lean:34–40`):**
  Quantifiers (`∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V)`), `G.Connected`, `2 ≤ Fintype.card V`, and the entire existential conclusion match `#339` character-for-character. Only `IsVertexTransitive G` is replaced by the abelian-labelling hypothesis.
- **Exactness and satisfiability of the hypothesis:**
  For `G : SimpleGraph V` (`V : Type`), `G.loopless` and `G.symm` force `0 ∉ S` (`zero_not_mem_of`, `FTAbelian.lean:378`) and `S = -S` (`neg_mem_of`, `FTAbelian.lean:372`), and `G.Connected` forces `⟨S⟩ = A` (`closure_eq_top_of_connected`, `FTAbelian.lean:823`). Conversely, any connected finite abelian Cayley graph (`A : Type`) satisfies the hypothesis via `e = Equiv.refl A`. `isVertexTransitive_of_labelling` (`FTAbelian.lean:895`) proves the hypothesis implies `#339`'s `IsVertexTransitive G`. No universe restriction issue (`V : Type` forces finite `A` to have a copy in `Type`).
- **`Check.lean` independence:**
  `FTCheck.IsVertexTransitive` (`Check.lean:40–41`), `FTCheck.FairFamily` (`Check.lean:44–48`), `FTCheck.HasAbelianLabelling` (`Check.lean:52–54`), and `FTCheck.cay` (`Check.lean:88–91`) are all defined from Mathlib primitives without referencing `FTAbelian`'s definitions. `Check.lean:77–80` forces the elaborator to verify definitional type equality with `@FTAbelian.main_abelian_cayley`.
- **No junk values or vacuity:**
  `Walk.IsHamiltonian` is Mathlib's `∀ a, p.support.count a = 1` (proved directly at `FTAbelian.lean:756–761`). All denominators in `vfun` and `ℚ`-casts are guarded by positivity (`hr0`, `hL`, `hh`, `hDpos`, `S_nonempty`), and `r - 1` is guarded by `hr0 : 0 < r`. `cycle5_fair` (`Check.lean:104–112`) proves non-vacuity of `theorem1` on `Cay(ℤ/5, {1, 4})`. *(Optional polish: also add a 3-line check applying `main_339_with_abelian_labelling` directly to `C_5` so non-vacuity of the `#339`-shaped statement is witnessed directly too.)*

---

#### 3. Soundness Hygiene — **OK**

- **Escape hatches:** Full line-by-line inspection of `FTAbelian.lean` (928 lines) and `Check.lean` (124 lines) confirms zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `partial`, `opaque`, `csimp`, `Lean.ofReduceBool`, `Lean.trustCompiler`, or custom tactics/options. The two `decide` calls in `Check.lean:105–106` are kernel `decide` (not `native_decide`) and introduce no extra axioms. The two grep hits in `BUILD-LOG.txt` are genuinely inside comments (`Check.lean:29` and `FTAbelian.lean:907`).
- **Axioms:** All 8 `#print axioms` lines in `BUILD-LOG.txt` report solely `[propext, Classical.choice, Quot.sound]`.
- **Genuine from-scratch CI-pin build:** `lean-toolchain` (`v4.33.1`), `lakefile.toml`, and `lake-manifest.json` all pin Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. `BUILD-LOG.txt` shows `rm -rf .lake/build && lake build` compiling both `FTAbelian` (31s) and `Check` (15s) cleanly, with line counts (`928`, `124`) and diagnostic line numbers (`FTAbelian.lean:191–928`, `Check.lean:118–124`) matching the attached sources.
- *(Optional polish: `FTAbelian.lean` produces 17 harmless `unusedSimpArgs`/`unusedSectionVars` linter warnings. Cleaning them up and regenerating `BUILD-LOG.txt` would make the published build warning-free, though this is not a soundness issue.)*

---

#### 4. Claims vs Code — **FIX**

- **What matches:**
  - Lean-checked (Theorem 1) vs paper-only (Theorems 1′, 2, 3) separation is consistent across `README.md`, `NOTE.md`, `CITATION.cff`, and `.zenodo.json`.
  - Every Lean declaration name cited in `NOTE.md` §2 and §6 (`weber`, `inv_list`, `inv_step`, `Inv`, `adm_x`, `sum_count_edgesL`, `fair_traversal_cayley`, `closure_eq_top_of_connected`, `isVertexTransitive_of_labelling`, `main_abelian_cayley`) exists verbatim in `FTAbelian.lean`.
  - Numerical counts (`1605` exhaustive pairs across the exact 21 groups listed, `231` random pairs with `|A| ≤ 30`) match `code/exhaust.py`, `code/exhaust.out`, `code/ftab.py`, and `code/ftab.out`. Spot-checking the small-group counts in `code/exhaust.out` (`Z_2`–`Z_8`, `Z_2^2`, `Z_3^2`) matches by hand.
- **FIX — `REVIEW-RESPONSES.md:3` & missing repo artifacts (`reviews/`, `LICENSE`):**
  `REVIEW-RESPONSES.md:3` states *"Two rounds of review. Every finding is listed with what we did. Full review texts are in `reviews/`, unedited"*, and `README.md` §6–7 / `NOTE.md` §7 reference `reviews/` and Round 2 reviews, but `REVIEW-RESPONSES.md` currently contains only Round 1. Before publishing, append Round 2 to `REVIEW-RESPONSES.md`, commit the unedited Round 1 and Round 2 reports in `reviews/`, and verify `LICENSE` (referenced in `README.md` §7) is present at the repository root.
- **FIX — `README.md` §7 license scope omits `FTAbelian.lean`:**
  `README.md` §7 states that *"the definitions copied from the Left to Solve statement into `Check.lean`, are Gillibert's and are reproduced for reference only; they are not covered by this license."* `FTAbelian.lean:890–918` also copies `IsVertexTransitive` and the `#339` conclusion verbatim; update this sentence to say *"into `FTAbelian.lean` and `Check.lean`"*.
- **FIX (Verify before publish) — Left to Solve PR #334 status & PR authorship (`README.md` §1, `NOTE.md` §1, `Check.lean:17`):**
  `README.md` §1 and `NOTE.md` §1 claim PRs #339 and #334 are *"both merged"* and *"also by Gillibert"*, and `Check.lean:17` writes *"merged in PR #339, author @Gillibert"*. Note that the upstream statement files contain `Credit: @Gillibert` (standard for conjecture attribution, not necessarily the Lean PR author), and your prompt marked PR #339 as `merged` but did not mark #334 as `merged`. Confirm on GitHub that (a) PR #334 is actually merged, and (b) `@Gillibert` was indeed the PR author who wrote both Lean formalizations (otherwise credit the actual Lean formalizer and adjust the license carve-out).

---

#### 5. Novelty and Credits — **FIX**

- **Mathematical credits:** Accurate and well-calibrated across `NOTE.md` §2–5, §7, `README.md` §2, `CITATION.cff`, and `.zenodo.json`: Weber (1988, Thm 14, plus 1978 Cowles DP 471R), Derks (1992), Edmonds (1970), Shapley (1971) for Lemma 4; Mader (1971) and Narayanan–Vartak (1981) for Lemma 3; Witte–Gallian (1984) for the coset snake; Bermond–Favaron–Maheo (1989) for the 4-valent case of Theorem 1; Esfahanian (1989) for hypercubes `Q_d` (`d ≥ 4`); Watkins (1970) and Mader (1970) for `κ ≥ 2(d + 1)/3`; Hammack–Imrich–Klavžar (2011) for product-graph automorphisms. Marking papers checked only via abstracts/secondary sources with `†` is good practice.
- **Credit to Gillibert:** Clear and prominent for the conjectures throughout (subject to the PR #339/#334 Lean-authorship verification in item 4).
- **FIX — Incomplete AI disclosure in `NOTE.md` §7:**
  `README.md` §7, `CITATION.cff`, and `.zenodo.json` clearly disclose that **Claude Code agents (Anthropic)** wrote the proofs, Lean code, scripts, and text (directed by the author), and that Astra 6.2 and Gemini 4 Neon also reviewed the pre-publication package. `NOTE.md` §7 ("Contributions of AI systems") mentions only Gemini 4 Neon, Fable, and Astra 6.2, omitting Claude Code's primary drafting/formalization role and Round 2. Because `NOTE.md` is the standalone mathematical write-up with only the human author in its header, mirror the full disclosure from `README.md` §7 in `NOTE.md` §7.

---

#### 6. Metadata and Packaging — **FIX**

- **`CITATION.cff`:** Valid CFF 1.2.0 YAML (`cff-version`, `type: software`, `license: Apache-2.0`, `date-released: 2026-11-27`, `version: 1.0.0`, `authors`, `keywords`, and all 6 `references` including `{name: "GPT 6 Astra"}` as an entity and `type: data` for Zenodo record `10.5281/zenodo.24598314`).
- **`.zenodo.json`:** Valid JSON and Zenodo metadata structure (`upload_type`, `version`, `creators`, `description`, `keywords`, `related_identifiers`, matching DOIs).
  - Minor check: Zenodo's canonical license ID is lowercase `"apache-2.0"` (though Zenodo normally normalizes SPDX `"Apache-2.0"`). Verify on upload or use `"apache-2.0"` if desired, and ensure the GitHub release tag is `v1.0.0` to match `"version": "1.0.0"`.
- **FIX — Title inconsistency across files:**
  - `CITATION.cff:3` and `.zenodo.json:2`: `Fair Traversal for abelian Cayley graphs (Lean-checked), and product theorems for Gillibert's vertex-transitive graph conjectures`
  - `README.md:1`: omits `vertex-transitive graph`
  - `NOTE.md:1`: omits `(Lean-checked)` and `vertex-transitive graph`
  Align at least `README.md:1` (and ideally `NOTE.md:1`) with `CITATION.cff` / `.zenodo.json`.
- **FIX — Python version in reproducibility instructions (`README.md` §3, `code/run_all.sh:2`):**
  `code/ftab.py:8` uses `math.lcm(*...)`, which requires **Python 3.9+**, not arbitrary Python 3. Update `"Python 3, standard library only"` to `"Python 3.9+, standard library only"`.
- **Lean reproducibility (`README.md` §3, `lakefile.toml`):** `lake exe cache get && lake build` accurately builds `defaultTargets = ["FTAbelian", "Check"]` on the pinned toolchain and prints the axioms.

---

#### 7. Anything Else That Would Embarrass Us After Publication — **FIX**

- **FIX — Pronoun/antecedent error in `NOTE.md` §1:**
  Immediately after discussing *"Gillibert's PR #2 to his repository"*, the next sentence says *"The same repository (v1.2) reports exhaustive and partial computer checks of Fair Traversal and Geodesic Deletion on small vertex-transitive graphs ... (`other-conjectures/RESULTS.md` there)."* Grammatically *"The same repository"* points to Gillibert's repository, whereas `v1.2.0` and `other-conjectures/RESULTS.md` belong to `koolkao/gillibert-equal-halves-counterexample`. Rewrite as *"Our Equal Halves repository (v1.2.0) reports..."*.
- **FIX — Internal scratch artifacts in `code/ftab.py`:**
  - `code/ftab.py:2`: remove the internal session label `"Lane D (27 Nov 2026): "` from the module docstring.
  - `code/ftab.py:34–37`: the `if t % 2 == 1:` and `else:` branches execute the exact same statement (`blocks += [add(q, ts, mods) for q in B]`) because `B` was already reversed on line 33. Simplify to a single line (and drop unused `sys` imports in `code/ftab.py:6` and `code/exhaust.py:6` if touching the scripts).

---

### Overall Verdict: **PUBLISH AFTER FIXES**

### Required Fixes

1. **`NOTE.md` §2 (Lemma 4 Credit):** Replace *"(it is a graphic-matroid rank, see the Notation)"* with an accurate statement that `v` is a polymatroid rank function — the graphic-matroid rank of `Cay(A, S)` evaluated on unions of generator edge-classes `⋃_{s ∈ T} E_s` — hence monotone and submodular.
2. **`NOTE.md` §2 ("Without normality the argument breaks"):** Give the explicit counterexample `D_6` (`S = {r, s^3, rs}`, `L = (r, s^3, rs)`, greedy vector `(6, 3, 2)`) with its 2-line obstruction proof, rather than gesturing loosely at `D_m, m ≥ 3` (where `D_3, D_4, D_5` have no failing greedy vector).
3. **`NOTE.md` §7 ("Contributions of AI systems"):** Add the full AI disclosure matching `README.md` §7 (specifically disclosing Claude Code agents' authorship of the proofs, Lean code, scripts, and text, plus the Round 2 package review).
4. **`NOTE.md` §1:** Fix *"The same repository (v1.2)"* → *"Our Equal Halves repository (v1.2.0)"* so it does not refer to Gillibert's repository.
5. **`REVIEW-RESPONSES.md` & repo contents:** Add Round 2 responses to `REVIEW-RESPONSES.md`, commit the unedited Round 1 and Round 2 review texts under `reviews/`, and confirm `LICENSE` (Apache-2.0) is committed at the repo root.
6. **`README.md` §7 (License):** Change *"copied from the Left to Solve statement into `Check.lean`"* to *"into `FTAbelian.lean` and `Check.lean`"* (covering `FTAbelian.lean:890–918`).
7. **`README.md` §1, `NOTE.md` §1, `Check.lean:17`:** Verify on GitHub that Left to Solve PR #334 is merged and that `@Gillibert` authored both Lean PRs #339 and #334; correct any discrepancy before publishing.
8. **Packaging & script hygiene:** Unify the title across `README.md`, `NOTE.md`, `CITATION.cff`, and `.zenodo.json`; specify `Python 3.9+` in `README.md` §3 and `code/run_all.sh`; remove `"Lane D (27 Nov 2026): "` and the duplicate `if/else` branch from `code/ftab.py` (and re-run `code/run_all.sh` if edited).

*(Optional non-blocking polish: silence the 17 linter warnings in `FTAbelian.lean` and regenerate `BUILD-LOG.txt`; add a 1-clause explanation in `NOTE.md` §4 that `D_m` has no `C_4` quotient; instantiate `main_339_with_abelian_labelling` directly on `C_5` in `Check.lean`.)*

