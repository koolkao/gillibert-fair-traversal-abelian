# gemini (249 s)

### Summary

| Item | Status | Summary |
|---|---|---|
| **1. `BUILD-LOG.txt`** | **OK** | Clean from-scratch build on Lean v4.33.1 / Mathlib `0df444a`; 0 errors, 71 linter-only warnings, no `sorry`, all 42 `#print axioms` lines report strictly `[propext, Classical.choice, Quot.sound]`; escape-hatch scan, line counts, and hashes check out. |
| **2. `lakefile.toml`, `CITATION.cff`, `.zenodo.json`** | **FIX** | `lakefile.toml` is OK. Metadata files carry two missed Round-7 follow-throughs (Theorem 4 still under `Paper only:` in `.zenodo.json`; `Check.lean` still described as restating only Theorems 2–3 in both files), omit key hypotheses in Theorems 7–8 and `(paper only)` on Theorem 6's degree-5 exception, and drop the "appears to be independent" courtesy for PR #13005. |
| **3. `REVIEW-RESPONSES-new.md` (rounds 5–7)** | **FIX** | All Round 5 findings and Part-1 findings 1–8 are addressed (including P7-16's justified retention of `k · (±r_j)`), but entry 5.11 conflates Mader (1970) with Mader (1971) and misattributes the reference list to Astra; P7-2, P7-7, P7-10, and P7-12 were not fully propagated to metadata / `README.md`. |
| **4. `code/dihedral/` & `code/power/`** | **OK** | Every quoted count matches the `.out` files to the digit, and the scripts genuinely verify what is claimed (with the P7-5 / P7-6 caveats accurately disclosed). |
| **5. Upstream `#334` vs `Check.lean`; novelty notes vs `README.md`** | **OK** *(minor `README.md` fixes noted)* | `#334` matches `GDAbelian.main_abelian_cayley` / `GDProduct.GDPlus` verbatim (plus the faithful abelian-labelling antecedent). PR `#13005` / `#14143` timestamps, scopes, and credits in `README.md` match the internal novelty notes accurately, aside from minor wording leftovers in `README.md` §2. |

---

### Detailed Findings

#### 1. `BUILD-LOG.txt` — **OK**

1. **OK — Build, warnings, axioms, escape hatches, counts, and hashes (`BUILD-LOG.txt`).**
   - From-scratch build (`rm -rf .lake/build && lake build`) on Lean v4.33.1 (`commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6`) and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, finishing with `Build completed successfully (8715 jobs)` and exit code 0.
   - Warning count matches the header verbatim: **71 warnings** total (`FTProduct`: 15, `GDProduct`: 1, `FTAbelian`: 17, `GDAbelian`: 38, `Check`: 0). Every warning is a benign linter notice (`unusedSectionVars`, `unusedVariables`, `unusedSimpArgs`, deprecation, `unreachableTactic`, `unnecessarySeqFocus`, `unusedTactic`). Zero errors and zero `declaration uses 'sorry'` lines.
   - All **42 `#print axioms` lines** across `FTProduct.lean:871`, `GDProduct.lean:572–576`, `FTAbelian.lean:927–928`, `GDAbelian.lean:2997–3002`, and `Check.lean:326–353` report strictly `[propext, Classical.choice, Quot.sound]`, ruling out `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler`, and custom axioms.
   - The `grep -nwE` escape-hatch scan hits only comments/docstrings (`FTAbelian.lean:907` English word `admit`; `FTProduct.lean:8` `"No sorry"`; `Check.lean:38,56` quoted open conjectures `#339` and `#334`); `GDProduct.lean` and `GDAbelian.lean` have zero matches.
   - Line counts (`928 + 576 + 871 + 3002 + 353 = 5730`) match both the final `#print axioms` line numbers and `README.md` §4; SHA-256 digests are complete.
   - *Minor observation (non-blocking):* `README.md` §2 (Theorem 6 row) newly names `GDAbelian.gd_abelian_card_ge_five`, which is not individually printed in `#print axioms` (unlike `GDAbelian.main_abelian_cayley_ge_five` and `GDAbelian.gd_abelian_card_four`). Because `GDAbelian.lean` has no escape hatches and `gd_abelian` / `main_abelian_cayley_ge_five` depend only on the three standard axioms, `gd_abelian_card_ge_five` cannot use extra axioms; adding it to `Check.lean`'s axiom list is purely optional.

---

#### 2. `lakefile.toml`, `CITATION.cff`, `.zenodo.json` — **FIX**

2. **OK — `lakefile.toml` (lines 1–26).**
   - Correctly pins Mathlib to `0df444a360eaa60ab8c11dca51a86af692955474` and declares all five modules (`FTAbelian`, `GDProduct`, `FTProduct`, `GDAbelian`, `Check`) as both `lean_lib` and `defaultTargets`.

3. **FIX — `.zenodo.json` line 11 still places Theorem 4 under `Paper only:` (missed P7-10 fix).**
   - `CITATION.cff` line 22 was updated to `Paper only (as of v1.1): Theorem 1' (...) and, new in v1.1 (Lean-checked in v1.2 by a second proof), Theorem 4:`.
   - `.zenodo.json` line 11 still reads `Paper only: Theorem 1' (...). Theorem 4 (new in v1.1; Lean-checked in v1.2 by the second proof):` — putting a Lean-checked theorem directly under an unqualified `Paper only:` label. Change to `Paper only (as of v1.1):` (or separate Theorem 4 from the `Paper only:` sentence).

4. **FIX — Stale v1.1.0 `Check.lean` description in both `CITATION.cff` (lines 21–22) and `.zenodo.json` (line 11) (missed P7-12 fix).**
   - `CITATION.cff` lines 21–22: `The Lean statements of Theorems 2 and 3 use Gillibert's Left to Solve definitions (#334, #339) verbatim.`
   - `.zenodo.json` line 11: `The Lean statements of Theorems 2 and 3 are restated in an independent check file against Gillibert's Left to Solve definitions (#334, #339), copied verbatim, with non-vacuity examples.`
   - Both omit Theorems 1, 5, and 6 (which P7-12 fixed in `README.md` §2 but missed here). Update both to `Theorems 1–3, 5 and 6` (or adjust the tense to `In v1.1, ...` if describing historical releases).

5. **FIX — Omitted hypotheses and Lean-vs-paper ambiguity in `CITATION.cff` (line 12) and `.zenodo.json` (line 11).**
   - **Theorem 7:** reads `Fair Traversal holds for every connected Cayley graph of a generalized dihedral or generalized dicyclic group` — omits **finite**, immediately after Theorems 6 and 5′ explicitly allow infinite groups. (Compare Round 5 finding 5.2.)
   - **Theorem 8:** reads `Fair Traversal for index-2 extensions A u A tau with tau a tau^-1 = ka, k^2 = 1 mod the exponent and k = +-1 modulo its odd part` — omits **connected Cayley graphs**, **finite**, and **abelian** (for `A`).
   - **Theorem 6:** reads `the same for finite generating sets of size at least 6 in any abelian group, finite or infinite (Lean-checked); degree 5 needs finiteness (Z x Z_2 is the only infinite exception).` Add `(paper only)` to the degree-5 clause so the Lean-vs-paper boundary matches the actual formalization (`≥ 6` Lean-checked; infinite degree-5 exception and uniqueness paper only).

6. **FIX — Courtesy/completeness of concurrent-work descriptions in `CITATION.cff` (line 12) and `.zenodo.json` (line 11).**
   - For Left to Solve PR `#13005`, both files say `elementary abelian 2- and 3-groups and a product rule, which is our Theorem 2, public earlier that day in v1.0.0`, omitting the `appears to be independent work` note that `README.md` includes (and omitting complete graphs). Without noting independence, juxtaposed with "which is our Theorem 2, public earlier that day", the sentence can read less courteously than intended.
   - For PR `#14143`, both files credit it as `a Lean proof of the finite abelian case by a different method, independent of and concurrent with our Theorem 5...` — courteous in tone, though you may optionally align with P7-9 (`earliest public claim we located`, CI pending when checked) if you want strict parity with `README.md` / `NOTE.md` §11.
   - Version (`1.2.0`), publication date (`2026-11-28`), title, license, YAML/JSON syntax, and the `references` / `related_identifiers` DOIs (including `isNewVersionOf` `10.5281/zenodo.24612979` and the `#13005` / `#14143` URLs in `.zenodo.json`) are otherwise accurate.

---

#### 3. `REVIEW-RESPONSES-new.md` (rounds 5–7) — **FIX**

7. **OK — Completeness of Rounds 5–7 responses against Round 5 reports and Part-1 findings 1–8.**
   - Every mathematical and presentation point in `reviews/gdab-r1-astra-6.2.md` and `reviews/gdab-r1-gemini-4-neon.md` is tracked in entries `5.1–5.11` (including Astra's Weber rational-hull correction in `5.1`, finiteness of Corollary 7′ in `5.2`, `[Fintype V]` on `main_abelian_cayley_ge_six` in `5.3`, omitting undefined `r` at `L = 1` in `5.4`, Gemini's Lemma 5.4 / Lemma C / Lemma D / infinite degree-4 counterexample points in `5.5–5.10`, and the Round 5 `"Pierre Gillibert"` typo corrected in `P7-11`).
   - Responses to my Part-1 findings 1–8 (`P7-7`, `P7-8`, `P7-10`, `P7-12–P7-17`) are substantive and adequate. In particular, **`P7-16`** (retaining `k · (±r_j)` in §8.3 because reversing the side-1 half gives steps `−k r_j` while forward/reversed traversal covers both signs) is mathematically sound, and **`P7-15`** (`Check.lean:353` printing `GDAbelian.gd_abelian_card_four` axioms) is verified in `BUILD-LOG.txt`.

8. **FIX — Inaccuracy in Round 5 entry `5.11` (`REVIEW-RESPONSES-new.md`).**
   - `5.11` lists reviewer `Astra, Gemini` for `References offered (Watkins, Mader, Weber, Chen–Quimpo)` and responds `Watkins, Mader and Weber were already cited.`
   - Two factual slips: (a) only Gemini offered that reference list (`gdab-r1-astra-6.2.md` only mentioned Watkins in passing); (b) Gemini cited **Mader (1970)** (*Arch. Math.* 21:331–336, vertex connectivity $\kappa(G) \ge \frac{2}{3}(d+1)$ for vertex-transitive graphs), whereas the repo cites **Mader (1971)** (*Math. Ann.* 191:21–28, minimal edge-connected graphs, for Lemma 3). Those are different papers. Clarify `5.11` accordingly (or cite Mader 1970 alongside Watkins 1970).

9. **FIX — Incomplete propagation of `P7-2`, `P7-7`, `P7-10`, and `P7-12`.**
   - `P7-2`, `P7-10`, and `P7-12` claim fixes across metadata / `README.md`, but findings 3–5 above remain unfixed in `CITATION.cff` / `.zenodo.json`.
   - `P7-7` claims the `D_m` notation clash is fixed in `README.md`, but `README.md` §2 (Theorem 7 row) still reads `(all dihedral groups D_m, dicyclic and generalized quaternion groups)` without specifying order `2m` (or writing `Dih(ℤ_m)`).

---

#### 4. `code/dihedral/` and `code/power/` scripts and outputs — **OK**

10. **OK — Exact match of all quoted counts against `.out` files.**
    - `code/dihedral/exp7.out`: `ok 5558 bad 0` → **5,558 paths** (2,779 connected instances × 2 families).
    - `code/dihedral/exp6_full8.out`: `m 8 checked 44667 bad 0` → **44,667 instances** (exhaustive over all invariant-factor abelian groups of order `2 ≤ m ≤ 8`, since max pairs per group at `m = 8` is `128 × 255 = 32,640 ≪ 10^9`).
    - `code/dihedral/exp6_sampled15.out`: `m 15 checked 37269 bad 0` minus `m 8 checked 10388 bad 0` = **26,881** instances of orders 9–15 (**37,269 in all**), accurately reflecting that `m = 8` is sampled in the capped run (`P7-3`).
    - `code/dihedral/exp8.out`: `dicyclic = dihedral model, instances: 2033` → **2,033 instances**.
    - `code/power/run_t8.out`: `OK 21000 instances, paths per family [21000, 21000]` and `{'triv': 7051, 'nontriv': 474}` → **21,000 instances × 2 families**, nontrivial Lemma 8.A branch hit **474 times**.
    - `code/power/blend_t8.out`: `OK 3000 instances, 44775 inequalities` → **3,000 instances, 44,775 inequalities**.

11. **OK — Script correctness and verification scope.**
    - `code/dihedral/exp6.py`: checks `0 ≤ λ ≤ 1` and all `2^{|C_R|} + 2^{|F|}` inequalities (with equality on the full sets) in exact `Fraction` arithmetic.
    - `code/dihedral/exp7.py`: constructs Family 1 and Family 2 walks, verifies Hamiltonicity (`2m` distinct vertices, every step valid in `Cay(Dih(A), R ∪ Fτ)` via `classify`), and checks exact equality of edge-class counts against the greedy vectors of `v_{R,i}, v_{F,i}`. (Lines 25–27 build a `newidx` that lines 29–32 immediately overwrite; harmless dead code.)
    - `code/dihedral/exp8.py`: verifies `S = S⁻¹` under the `Dic(A, z)` multiplication law `(a,1)(c,0) = (a-c,1)`, `(a,1)(c,1) = (a-c+z,0)` and asserts exact undirected edge-set equality `E1 == E2` with the `Dih(A)` model.
    - `code/power/grp.py`, `exp_t8.py`, `run_t8.py`: implements the exact multiplication table `G.T` of `A ∪ Aτ` with `τaτ⁻¹ = ka`, `τ² = z` (`kz = z`), checks condition `(O)`, verifies `lemmaA` produces `q` residues mod `q` with exact integer steps alternately `±k, ±1`, and checks every generated path for Hamiltonicity, valid group edges `x⁻¹y ∈ S`, and exact equality with the greedy vector computed from `G.span` in `Γ`. As noted in `P7-6`, `c % (10**9)` on `exp_t8.py:53` is mathematically wrong in general but strictly a no-op on the recorded runs (`|c| ≤ qk ≤ 48² = 2304 ≪ 10^9`). (`exp_t8.py:68` is a harmless no-op.)
    - `code/power/blend_t8.py`: checks `0 ≤ λ ≤ 1`, all `2^{|X|} + 2^{|Y|}` blend inequalities in exact `Fraction` arithmetic directly from `G.span`, and `|⟨T⟩| = 2|⟨T_R, T_F − T_F⟩|` on every evaluated set with `T_F ≠ ∅`. Although lines 46 and 50 assert `sl ≥ 0` rather than `sl == 0` at `U = X` and `W = Y`, equality at both full sets is an algebraic identity from the definition of `λ` (and `V1 == V2` cannot occur when `X ≠ ∅`, since `n/|⟨X⟩| + n/|⟨Y⟩| ≤ n < n + 1`).
    - `code/power/nest.py` & `test2.py`: `extend` in `nest.py` is an exact coset-DP for nested realizability (inverse-closure of `Eold` validates translating any nested path of `H_old` starting at `x` to `x · e` for `e ∈ Eold`). `nest.py`'s floating-point LP (`in_hull`) and `test2.py:48` testing the hull of *all* candidate vectors (ignoring `res[L][1]`) are already accurately disclosed under `P7-5`. (`test2.py:9,36–37` contain harmless unused variables `MAXIDX` and `orders`.)

---

#### 5. Upstream `#334` vs `Check.lean`, and Internal Novelty Notes vs `README.md` — **OK** *(minor `README.md` fixes)*

12. **OK — Upstream `#334` (`upstream-stmt-334.lean`) vs `GDAbelian.main_abelian_cayley` / `Check.lean`.**
    - Comparing `upstream-stmt-334.lean` lines 31–40 with `GDAbelian.main_abelian_cayley` (`README.md` §4), `GDProduct.GDPlus`, the Round 5 reports, and `BUILD-LOG.txt`:
      - `IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop := ∀ u v : V, ∃ φ : G ≃g G, φ u = v` is reproduced verbatim; `Check.lean` passes its own verbatim copy to `GDAbelian.main_abelian_cayley` and compiles cleanly (`BUILD-LOG.txt`).
      - The conclusion `∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v → (G.induce {x | x ∉ p.support}).Connected` matches character-for-character (retaining one-vertex geodesics, deletion of both endpoints, and nonemptiness via Mathlib's `SimpleGraph.Connected`).
      - `GDAbelian.main_abelian_cayley` keeps all hypotheses of `#334` (`[Fintype V]`, `G.Connected`, `IsVertexTransitive G`, `3 ≤ Fintype.card V`) and adds only the abelian-labelling existential `(∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S)`. With `[Fintype V]`, `e : V ≃ A`, `G.loopless`, `G.symm`, `G.Connected`, and `Classical.choice`, this adds no unintended weakening and characterizes exactly finite connected abelian Cayley graphs.

13. **OK (with minor FIX) — Internal novelty notes vs `README.md` (`#13005`, `#14143`, and novelty claims).**
    - **PR `#13005`:** `README.md` matches `internal-novelty-notes-not-shipped.md` on author (`@MattGaiser`), timestamp (`27 November 2026, 22:09 UTC`), scope (complete graphs, elementary abelian 2- and 3-groups, Cartesian product rule = Theorem 2), our earlier v1.0.0 timestamps (GitHub `19:51 UTC`, Zenodo `20:49 UTC`), and courteous independence attribution.
    - **PR `#14143`:** `README.md` matches on author (`@amcolex`), timestamp (`23:16 UTC`), scope (all finite abelian Cayley graphs by a different method + reduction), our unpublished compile time (`23:15 UTC`), and credits `#14143` as the earliest public claim located. Search window (`23:10–23:45 UTC`), literature credits (Witte 1982 unread, Zhou et al. 2020, Morris–Spiga–Verret 2015), and Theorem 8 recency-only disclaimer all align.
    - **Minor FIX in `README.md` §2 (Results table):**
      - Theorem 7 row still writes `D_m` without order (see finding 9).
      - Theorem 8 row (`Fair Traversal for Cayley graphs of A ∪ Aτ with τaτ⁻¹ = ka, k² ≡ 1 and k ≡ ±1 modulo the odd part of the exponent...`) omits **connected**, **finite abelian `A`**, and `mod the exponent` after `k² ≡ 1`.
      - *(Optional minor polish)* `README.md` §2 (`#14143 ... gives a Lean proof`) and §5 (`was proved concurrently`) could mention `(CI queued when checked)` for full alignment with `internal-novelty-notes-not-shipped.md` and `P7-9`, though deferring that detail to `NOTE.md §11` while crediting `#14143` generously is acceptable.

---

### Overall Verdict

**PUBLISH AFTER FIXES**

There are no blockers: the Lean build, axioms, escape-hatch scan, `#334` faithfulness, and numerical verification scripts/outputs are all solid. Before tagging v1.2.0, apply the quick text fixes in Findings **3–6**, **8–9**, and **13** (`.zenodo.json`, `CITATION.cff`, `REVIEW-RESPONSES.md`, and `README.md` §2).

