# Independent Post-Publication Review: `gillibert-fair-traversal-abelian` v1.4.1 → v1.5.0

*(Read-only audit of the inline diff, `FTGP.lean`, `NOTE.md` §9, `FTPower.lean` excerpts, and `BUILD-LOG.txt`.)*

---

### 1. Faithfulness

1. **Theorem statements and #339 conclusion — `ok`** (`FTGP.lean:1030-1034, 1073-1077`; `Check.lean:567-583`)
   - `FTGP.ft_gp_odd` (`FTGP.lean:1030-1034`) and `FTGP.ft_gp_cayley` (`FTGP.lean:1073-1077`) take `(m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m)` (plus `ho : Odd m` for `ft_gp_odd`) and `hk : (m : ℤ) ∣ k * k - 1`, and conclude
     `∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧ ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (gp m k).Walk (a i) (b i)), (∀ i, (P i).IsHamiltonian) ∧ ∀ e ∈ (gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k'`.
   - This matches the #339 conclusion word for word (with `k'` for multiplicity to avoid shadowing the Petersen parameter `k`), and is independently verified by the elaborator check `@FTGP.ft_gp_cayley` (`Check.lean:577-583`) and by `theorem9_odd` / `theorem9_cayley : FairFamily (gpGraph m k)` (`Check.lean:567-575`), which rewrite `gpGraph_eq` and supply the `FTGP` proofs directly.
   - Domain check: for `m ≥ 3` and `m ∣ k² - 1`, automatically `gcd(k, m) = 1`, `k ≢ 0 (mod m)`, and `k ≢ m/2 (mod m)` (if `m = 2t` and `k ≡ t`, then `2t ∣ t² - 1` forces `t` odd and `t ∣ 1`, so `m = 2`, impossible). Thus every `(m, k)` in Theorem 9's `k² ≡ 1 (mod m)` case (with `m ≥ 3, 1 ≤ k < m, k ≠ m/2`) is covered, and `[NeZero m]` is implied by `3 ≤ m` (required only for `Fintype (ZMod m)` in the statement).
   - `Check.lean:622-623` also checks `IsVertexTransitive (gpGraph 15 4)` via `gpGraph_isVertexTransitive`.

2. **Derivation of `ft_gp_band` hypotheses in `ft_gp_odd` — `ok`** (`FTGP.lean:1035-1070`)
   - `Fact (∀ a : ZMod m, k • k • a = a)` (`FTGP.lean:1035-1040`) is proved directly from `hk : (m : ℤ) ∣ k * k - 1`.
   - With `d := Int.gcd (1 + k) m` (`1041`), `hd0 : 0 < d` follows from `NeZero.ne m` (`1044`), `m = d * p` (`1045`), and `1 + k = d * e` (`1046`).
   - Coprimality `Int.gcd e p = 1` (`1047-1052`) follows cleanly by cancelling `d > 0` in `Int.gcd ((d : ℤ) * e) ((d : ℤ) * p) = d * Int.gcd e p`, and is converted to `IsCoprime e (p : ℤ)` at `1068`. This works for all signs of `e`, including the boundary case `k = -1` (`e = 0, p = 1`, where `IsCoprime 0 1` holds).
   - Both `Odd d` and `Odd p` follow from `ho : Odd m` (`1053-1054`).
   - Branch `d = 1` (`1055-1064`): `IsCoprime (m : ℤ) (1 + k)` and `(m : ℤ) ∣ (k - 1) * (1 + k)` give `(m : ℤ) ∣ k - 1`. Calling `FTDih.lemmaA k m (by omega) (Or.inl ⟨1, Or.inl rfl, hk1⟩)` (`FTPower.lean:539-545`) matches Lemma 8.A (a) with `ε = 1`, and `ft_gp_of_alt` (`FTGP.lean:1010-1027`) produces the all-spoke (`m`-spoke) Hamiltonian word. (Also note that for odd `m` with `k² ≡ 1`, `d = 1 ↔ k ≡ 1 (mod m)` is exact, since `k ≡ 1` gives `d = gcd(2, m) = 1`.)
   - Branch `d ≠ 1` (`1065-1070`): since `d = 2t + 1` is odd and `d ≠ 1`, `t ≥ 1` and `B := t - 1` gives `d = 2 * B + 3`. All hypotheses of `ft_gp_band` (`986-987`) are discharged without gap.

---

### 2. Proof Route vs Paper

3. **Band word (`sqW`, `hexW`, `fullW`) and vertex lists (`sqL`, `hexL`, `fullL`) vs `NOTE.md` §9.2 — `ok`** (`FTGP.lean:574-600, 679-755, 834-1005`; `NOTE.md` §9.2)
   - With `EO r n = O_{r - n(1+k)}` and `EI r n = I_{r - n(1+k)}` (`574-576`), right-multiplication identities `EO_τ`, `EI_τ`, `EI_ρi` (sending `x ↦ x - k = (r+1) - (n+1)(1+k)`), `EO_ρi` (`r ↦ r - 1`), and `EO_ρ` (`r ↦ r + 1`) (`588-597`) are exact.
   - `sqW m k p` (`679-682`) is `(τ ρ⁻¹ τ ρ⁻¹)^(p-1) τ ρ⁻¹ τ ρ`, which traverses the square band of `NOTE.md` §9.2 on rows `{r, r+1}` backwards from `O_r` through `I_r` to `O_{r+1}`, omits the edge `O_r O_{r+1}`, and takes the connector `ρ` to `O_{r+2}` (using `EO_period` at `752-755` so `EO (r + 2) p = EO (r + 2) 0`).
   - `hexW m k p` (`685-688`) is `(τ ρ⁻¹ ρ⁻¹ τ ρ⁻¹ ρ⁻¹)^p` = `(τ ρ⁻¹ ρ⁻¹)^(2p)` minus its final `ρ⁻¹`, traversing the hexagon band on rows `{d-3, d-2, d-1}` backwards from `O_{d-3}` through `I_{d-3}` to `O_{d-2}`, omitting `O_{d-3} O_{d-2}`.
   - `fullW` / `fullL` (`732-755`) chain `B` square bands on `{0,1}, …, {2B-2, 2B-1}` followed by the hexagon band on `{2B, 2B+1, 2B+2}`, giving `4pB + 6p = 2m` vertices (`929`) and `2pB + 2p = 2p(B+1) = (d-1)m/d` spokes (`947`), satisfying `2m - 1 ≤ 3s` (`1004-1005`, indeed `2m ≤ 3s`).
   - One legitimate simplification relative to `NOTE.md` §9.3: when `d = gcd(1+k, m) = 1` (i.e. `k ≡ 1 mod m`), `NOTE.md` §9.3 replaces `k` by `m - k` and uses bands (`m - 1` spokes), whereas `ft_gp_odd` uses Lemma 8.A (a) (`m` spokes). `NOTE.md` §9.7 documents this route accurately.

4. **Correctness of `key_core` and distinctness (`ne_core`, `fullL_nodup`) — `ok`** (`FTGP.lean:603-664, 834-915`)
   - `key_core` (`603-627`) is completely correct as stated: from `m = d * p`, `1 + k = d * e`, `IsCoprime e p`, `0 < d`, `0 ≤ r, r' < d`, and `r - n(1+k) ≡ r' - n'(1+k) (mod m)`, we get `d ∣ r - r'`, hence `r = r'` (since `|r - r'| < d`), then `d * p ∣ d * ((n' - n) * e)`, cancel `d > 0` to get `p ∣ (n' - n) * e`, and by coprimality `p ∣ n - n'`.
   - `ne_core` (`635-650`) correctly uses `two_dvd_odd` (`629-632`) to handle the `n`-step of `2` in `hexL_nodup` (`876-896`), and `sqL_nodup` / `hexL_nodup` / `fullL_nodup` cleanly separate rows and offsets within `0 < |t| < p` (and work even for `p = 1`, where `mem_sqL`/`mem_hexL` on `i = 0` is empty).

5. **Accuracy of `NOTE.md` §9.7 and `FTGP.lean` Band docstring — `minor`** (`FTGP.lean:560-561`; `NOTE.md` §9.7)
   - `NOTE.md` §9.7 is accurate in all mathematical and structural details; one tiny precision note is that `key_core` operates on the `ZMod m` coordinate directly, while `neO`/`neI` lift it to `EO`/`EI`.
   - In `FTGP.lean:561`, however, the section docstring cites nonexistent lemma names `` (`keyO`, `keyI`) `` (the actual names are `key_core`, `ne_core`, `neO`, `neI`) and writes `fullW B` (omitting `p`; the signature is `fullW m k p B`).

---

### 3. Vacuity / Junk / Hygiene

6. **Instances, axioms, and build hygiene — `ok`** (`FTGP.lean:28, 91, 529, 1035, 1084-1086`; `Check.lean:615-623, 685-691`; `BUILD-LOG.txt`)
   - All `Fact` instances in `FTGP.lean` are constructed solely from unconditional facts (`fact_kz` from `smul_zero`, line `28`) or explicit theorem hypotheses (`1 < m` from `3 ≤ m` at `91`; `k • k • a = a` from `(m : ℤ) ∣ k * k - 1` at `529` and `1035`). No unproved `Fact` is assumed by `ft_gp_even`, `ft_gp_odd`, `ft_gp_cayley`, or their `Check.lean` counterparts.
   - No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, or `partial` appears in `FTGP.lean` or the `Check.lean` diff (`Check.lean:617, 620` use kernel `decide` and `norm_num`).
   - Non-vacuity in `Check.lean:615-623` exercises both branches of `ft_gp_odd`: `gp_5_1_fair` (`d = 1`, Lemma 8.A (a)) and `gp_15_4_fair` (`d = 5, B = 1, p = 3`, one square band + one hexagon band, outside Theorem 8), plus `gp_15_4_isVertexTransitive`.
   - `BUILD-LOG.txt` confirms a clean exit-0 build of all eight modules (`GDProduct`, `FTProduct`, `FTAbelian`, `GDAbelian`, `FTDihedral`, `FTPower`, `FTGP`, `Check`; 11,358 total lines) on Lean v4.33.1 / Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, with `#print axioms` for every new declaration in `FTGP.lean:1084-1086` and `Check.lean:685-691` reporting only `[propext, Classical.choice, Quot.sound]`.

---

### 4. Paper Claims vs Code

7. **Headline claims, line counts, theorem names, and DOIs — `ok`** (`README.md`, `NOTE.md`, `CHANGELOG.md`, `CITATION.cff`, `.zenodo.json`, `BUILD-LOG.txt`)
   - Line counts match `BUILD-LOG.txt` (`FTGP.lean` = `1,086`, `Check.lean` = `691`, `FTPower.lean` = `1,527`, `FTAbelian.lean` = `928`).
   - Displayed `FTGP.ft_gp_cayley` signature in `NOTE.md` §9.7 and `README.md:343-348` matches `FTGP.lean:1073-1077` verbatim. All theorem names (`ft_gp_even`, `ft_gp_odd`, `ft_gp_cayley`, `ft_gp_band`, `ft_gp_of_alt`, `theorem9_even`, `theorem9_odd`, `theorem9_cayley`, `gpGraph_isVertexTransitive`, `gp_5_1_fair`, `gp_15_4_fair`) match the code.
   - DOIs are consistent across `.zenodo.json:170-178` (`10.5281/zenodo.24618842` demoted to `references`, `10.5281/zenodo.24618992` set to `isNewVersionOf`), `CHANGELOG.md:16, 20`, and `README.md:77-78`.
   - Every v1.5.0 summary and status table (`README.md:6-12, 119, 138, 351, 383`; `NOTE.md:6-9, 66, 1407-1408, 1583, 1693`; `CHANGELOG.md:5-18`; `Check.lean:536-539`) states the Lean-checked vs paper-only split plainly (`k² ≡ 1` Lean-checked; `k² ≡ -1` with `m` even and `GP(10, 2)` paper-only/preliminary; `k² ≡ -1` with `m` odd open).

8. **Stale present-tense wording in older version paragraphs — `minor`** (`.zenodo.json:11`; `CITATION.cff:16, 72-73`; likely also untouched v1.4.0 blocks in `README.md` and `NOTE.md`)
   - In `.zenodo.json:11` and `CITATION.cff:16`, the **Version 1.4.0** paragraph still reads in present tense: *"Theorem 9 is now Lean-checked ... in the case m even, k^2 = 1 mod m ... Still paper only and PRELIMINARY: Theorem 9 for m odd with k^2 = 1 mod m, ..."*. Unlike the v1.3.0 paragraph below it (*"remained paper only (Lean-checked in v1.3.1)"*) and v1.1.0 (*"(as of v1.1)"*), v1.4.0 (and pre-existing v1.3.1: *"Still paper only ... and Theorem 9"*) was not updated to past tense / forward-referenced, so a reader scanning the abstract sees a present-tense statement contradicting the v1.5.0 paragraph above it. Since the `README.md` and `NOTE.md` diffs did not touch their v1.4.0 header paragraphs, those should be checked for the same phrasing.
   - Similarly, `.zenodo.json:11` and `CITATION.cff:72-73` end with *"releases v1.0.0-v1.2.0 independently; v1.3.1 was reviewed by Astra 6.2 and Gemini 4 Neon"*, omitting the v1.4.0 reviews mentioned earlier in the same text.

9. **Internal contradiction in `NOTE.md` §9 status paragraph (pre-existing) — `minor`** (`NOTE.md:1402-1406`)
   - The `Status, stated plainly` paragraph still reads: *"**One** independent referee so far: Fable (Anthropic) ... It had not been refereed by Astra 6.2 or Gemini 4 Neon before this release. It was published in v1.3, labelled preliminary, to give it a dated public record; Astra 6.2 and Gemini 4 Neon reviewed §9 in the v1.4.0 release reviews (`REVIEW-RESPONSES.md` round 11)."* The first two sentences (written for v1.3, including *"before this release"*) contradict the third sentence. (Likewise `NOTE.md` §9.5 still says *"`gp_odd.py` was written for this release"*.)

---

### 5. Anything Else

10. **Minor code-structure and notation nits — `minor`** (`FTGP.lean:536-547, 551-554, 1010-1027`; `Check.lean:616`; `NOTE.md:1413, 1579`; `README.md:336`)
    - `FTGP.lean:536-547` (`ft_gp_even`) duplicates the exact body of `ft_gp_of_alt` (`1016-1027`), and lines `551-554` leave a mid-file `#print axioms` block between two `namespace FTGP` sections. Purely cosmetic.
    - Dihedral notation is slightly mixed across the repository: `NOTE.md:1413, 1579` and `Check.lean:616` write `D_5` for the dihedral group of order 10 (`Γ(ℤ_15, 4, 0) ≅ ℤ_3 × D_5`), whereas `README.md:336` writes `D_8` for order 8. Writing `Dih(ℤ_5)` (matching §7) would remove ambiguity.

---

OK as published
