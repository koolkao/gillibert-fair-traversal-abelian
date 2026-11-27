# gemini (354 s)

### Truncation notice (scope of this review)

The input was truncated at `<truncated 45850 bytes>` inside `REVIEW-RESPONSES.md` (Round 1, row 1.4). Consequently, the following attached files were **not visible** and could not be verified:
- `REVIEW-RESPONSES.md` (from Round 1 row 1.4 onward, including Round 3);
- all files under `code/deg4/` (`run_small.sh`, `gen4.py`, `check_lemmas.py`, `geobig.c`, `geobig_5_60.summary`, `geobig_61_200.summary`, `lemmas_5_40.out`, `lemmas_41_64.out`);
- the reference copies of upstream Left to Solve statements `#334` and `#339`;
- the internal novelty-search notes for Theorem 4.

All verdicts below apply to the ten files present in full (`README.md`, `NOTE.md`, `GDProduct.lean`, `FTProduct.lean`, `Check.lean`, `BUILD-LOG.txt`, `lakefile.toml`, `lean-toolchain`, `CITATION.cff`, `.zenodo.json`), with uncheckable cross-references flagged explicitly.

---

### Item-by-item review

#### 1. Mathematics of Theorem 4 (`NOTE.md` §5), Lean paragraphs (§§3, 4, 7), and Corollary 2.1 split — **FIX**

The overall proof of Theorem 4 is **mathematically sound**, and every step except one false sub-claim in Type (ii) checks out:

- **BLUNDER TO FIX — `NOTE.md` §5, Type (ii), subcase $I = \{0, b + c\}$ (lines 364–366):**
  > "A nonzero vector $((2u + v)m, 2v)$ of $\Lambda$ has $\ell^1$-norm at least $\min(2m, m + 2) \ge 4$: if $v = 0$ then $u \neq 0$, and if $v \neq 0$ then $2u + v \neq 0$."

  **Both the implication and the lower bound are false.** Taking $v = 2$, $u = -1$ gives $v \neq 0$ yet $2u + v = 0$, producing $(0, 4) = -(2m, 0) + 2(m, 2) \in \Lambda$ with $\ell^1$-norm $4 < \min(2m, m + 2)$ whenever $m \ge 3$.
  The needed conclusion ($\Lambda$ has no nonzero vector of $\ell^1$-norm $\le 2$) is still true, with a three-way split:
  - $v = 0 \implies u \neq 0 \implies \|((2u+v)m, 2v)\|_1 = |2u|m \ge 2m \ge 4$;
  - $v$ odd $\implies 2u + v$ odd (hence $\neq 0$) $\implies \|((2u+v)m, 2v)\|_1 \ge m + 2 \ge 4$;
  - $v \neq 0$ even $\implies |v| \ge 2 \implies \|((2u+v)m, 2v)\|_1 \ge |2v| \ge 4$.
  So the $\ell^1$-norm is always at least $4 > 2$.

- **Minor notation slip — `NOTE.md` §5, Type (i) (lines 289–290):**
  "The map $\varphi : \mathbb{Z}^2 \to A$, $(x, y) \mapsto xa + yb$, is onto since $\langle a, b\rangle = A$. Let $\Lambda = \ker\varphi$ (a lattice of index $|A|$) and $\pi : \mathbb{Z}^2 \to A$ the induced map." Since $\varphi$ already has domain $\mathbb{Z}^2$ and codomain $A$, $\pi$ is literally $\varphi$ (not a map induced on the quotient $\mathbb{Z}^2/\Lambda$). Just name the map $\pi : \mathbb{Z}^2 \to A$ from the start (and in Case II write $|\mathbb{Z}^2/\Lambda| \ge 5$ rather than $|A| \ge 5$ so the invocation from Type (ii) subcase 3 is notationally seamless).

- **Verified correct (all details checked):**
  - **Type classification (lines 280–285):** exhaustive (0, 2, or 4 involutions in $S = -S$ of size 4); the six non-vanishing conditions for type (i) match the 12 nonzero vectors of $\ell^1$-norm $\le 2$ in $\mathbb{Z}^2$.
  - **Lattice model, distance formula, monotone lift, $(\star)$ (lines 287–306):** equality in $\ell^1$ triangle inequality forces monotone coordinates; reflections preserve the norm-$\le 2$ exclusion; $(\star)$ follows from subpaths of geodesics being geodesics.
  - **Contact table (lines 308–326):** all 13 $(j - i, \text{step})$ cases for $\delta = (1, 1)$ and $\delta = (1, -1)$ plus axis $\delta$ are complete; $(2,1),(1,2) \Rightarrow L = 1$; $(3,1),(2,2),(1,3) \Rightarrow L = 2$; $(1,-2) \Rightarrow H^p V H^q$ and $(1,-3) \Rightarrow H^p VV H^q$ (and symmetric cases) are all rigorous via $(\star)$.
  - **Collar decomposition and rerouting (lines 328–347):** $N(T) = (T + (-1,1)) \cup (T + (1,-1)) \cup C_0 \cup C_L$ holds for all $L \ge 0$, avoids $T$, forms a closed grid walk, avoids $Z + \Lambda$ when there is no contact, and strictly reduces the number of translates hit by a grid path.
  - **Case II (lines 349–366):**
    - $L \le 2$: Watkins' bound $\kappa(G) \ge 2(d+1)/3 = 10/3 \Rightarrow \kappa(G) = 4$ holds for all connected 4-regular vertex-transitive graphs (including $K_5$), and $|\mathbb{Z}^2/\Lambda| \ge 5$.
    - $L \ge 3$: reduction to $C_n(1, k)$, $k \in \{2, 3\}$, $w = H^p V^{k-1} H^q$; the proof of $m \le n - 2$ works for all $n \ge 5$; the explicit undeleted chains and their joins to $J = \{m+1, \dots, n-1\}$ via $-1$ and $m+1$ cover all $m + 1$ vertices in $[0, m]$ for both $k = 2$ and $k = 3$ (including $p = 0$ or $q = 0$).
  - **Type (ii), first two subcases (lines 368–383):** $I = 0 \Rightarrow C_m \mathbin{\square} C_4$ ($m \ge 3$); $I = \{0, b\} \Rightarrow M \mathbin{\square} K_2$ with $M = K_4$ ($m = 2$) or Möbius ladder ($m \ge 3$). The distance formula $d(0, x) = \min(x, m+1-x)$ ($0 \le x \le m$), $\operatorname{diam} M = \lfloor(m+1)/2\rfloor \le m - 1$ for $m \ge 3$, boundary checks for both remaining arcs, and the joining chord $p + q + 1 \sim p + q + 1 + m$ all hold cleanly (including $p = 0$ or $q = 0$).
  - **Type (ii), third subcase covering map $f$ (lines 384–393):** $f(x, y) = xa + \lceil y/2\rceil b + \lfloor y/2\rfloor c$ works for all $y \in \mathbb{Z}$ (including negative $y$), maps the 4 grid neighbours bijectively to the 4 neighbours in $G$, is constant on cosets of $\Lambda = \langle(2m, 0), (m, 2)\rangle$ (verified for arbitrary $(x, y)$, despite $f$ not being a homomorphism), is surjective, and induces a graph isomorphism $\mathbb{Z}^2/\Lambda \cong G$ by $|A| = 4m = [\mathbb{Z}^2 : \Lambda]$.
  - **Type (iii) (lines 395–405):** $r \in \{3, 4\}$; $r = 4 \Rightarrow Q_4 = C_4 \mathbin{\square} C_4$; $r = 3$ splits cleanly into $K_{4,4}$ (diam 2, $\kappa = 4$) and $K_4 \mathbin{\square} K_2$.
  - **Lean paragraphs (§§3, 4, 7) and Corollary 2.1 split:** accurate. Note that `gdPlus_hamming` ($q \ge 3, d \ge 1$) together with `gdPlus_hypercube` ($q = 2, d \ge 2$) cover all Hamming graphs $H(d, q)$ with $q^d \ge 3$; the $C_m$ base case, tori, rook graphs, and prisms are clearly marked paper-only.

---

#### 2. Statement faithfulness — **OK** *(with one minor docstring fix; upstream files not visible)*

*Caveat: because the reference copies of upstream `#334` and `#339` were truncated, faithfulness is verified against the verbatim copies quoted in `Check.lean` lines 29–36 and 47–54.*

- **`GDProduct.gdPlus_boxProd` (`GDProduct.lean:33,210–211`) and `FTCheck.theorem2` (`Check.lean:150–169`):**
  Exactly "$G_1, G_2$ connected and $G_2$ satisfies #334's conclusion $\Rightarrow G_1 \mathbin{\square} G_2$ does." Universe-polymorphic `{α β : Type*}`, no finiteness or vertex-transitivity, no junk-value hazard (connectedness ensures finite distances, and Mathlib's `SimpleGraph.Connected` includes `Nonempty`, matching GD+). `GDProduct.GDPlus G ↔ GeodesicDeletion G` is verified by `Iff.rfl` (`Check.lean:162`).
- **Labelling of `geodesicDeletion_boxProd` and `gd_boxProd`:**
  Clearly labelled as corollaries with extra hypotheses in `GDProduct.lean` (lines 16–20, 339–344, 360–365), `Check.lean` (lines 171–173), `NOTE.md` (§3, §7), and `README.md` (§2, §4).
  - *Minor nit (`GDProduct.lean:310`):* the docstring of `gdPlus_boxProd_of_both` writes `GD G ∧ GD H → GD (G □ H)` even though the theorem uses `GDPlus`, not the conditional `GD` defined 25 lines later at line 336. Change `GD` to `GDPlus` in that docstring.
  - Note: the docstring claim in `GDProduct.lean:343` that `3 ≤ Fintype.card W` is implied by `hH` and `hgd` is mathematically true (connected graphs on 1 or 2 vertices fail `GDPlus` on a 0- or 1-edge geodesic).
- **`FTProduct.ft_boxProd` (`FTProduct.lean:753–758,811–814`) and `FTCheck.theorem3` (`Check.lean:203–215`):**
  Matches Theorem 3 with #339's `IsVertexTransitive` and conclusion (`FTProduct.FTConcl G ↔ FairFamily G` checked by `Iff.rfl`, `Check.lean:203–204`). Connectedness is omitted as a hypothesis because `FTConcl` entails a Hamiltonian path, and `main_339_boxProd` (`Check.lean:219–229`) correctly states the full #339-to-#339 closure including connectedness. No universe, decidability, or vacuity issue (`r > 0`, `k > 0`, `Walk.IsHamiltonian` requires every vertex once).
- **`main_334_boxProd` (`Check.lean:174–180`):** Accurate restatement of `GDProduct.geodesicDeletion_boxProd` with the verbatim definitions.
- **Non-vacuity examples (`Check.lean`):** `cycle5_fair` ($C_5$), `rook33_geodesicDeletion` ($K_3 \mathbin{\square} K_3$), `gdPlus_hypercube` ($Q_{d+2}$), and `cycle5_box_cycle5_fair` ($C_5 \mathbin{\square} C_5$) are all genuine, non-trivial instantiations.

---

#### 3. Soundness hygiene and `BUILD-LOG.txt` — **OK**

- **Escape hatches:** Zero active occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `opaque`, or `csimp` in `GDProduct.lean`, `FTProduct.lean`, or `Check.lean`. Every use of `decide` (`GDProduct.lean:516,520`; `Check.lean:133,134,232`) is standard kernel-checked `decide` on small finite types (`Fin 2 → Fin 2` and `ZMod 5`), not `native_decide`. (For unattached `FTAbelian.lean`, the grep and `#print axioms` in `BUILD-LOG.txt` show no escape hatches.)
- **Axioms:** All 19 theorems checked in `Check.lean` (lines 245–263) and the per-module `#print axioms` lines in `GDProduct.lean` (572–576), `FTProduct.lean` (871), and `FTAbelian.lean` (927–928) depend only on `[propext, Classical.choice, Quot.sound]`.
- **Build log (`BUILD-LOG.txt`):** Shows `rm -rf .lake/build && lake build` compiling all four targets (`GDProduct`, `FTProduct`, `FTAbelian`, `Check`, 10–13s each, exit code 0) on Lean `v4.33.1` and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` (matching `lean-toolchain` and `lakefile.toml`). Line counts (`928`, `576`, `871`, `263`), `#print axioms` line numbers, and the count of 33 linter warnings all match the attached files. (Cleaning the 1 unused simp arg in `GDProduct.lean:544` and unused `hn₁` in `FTProduct.lean:500` is optional.)

---

#### 4. Claims vs code — **FIX** *(partial: `code/deg4/` outputs not visible)*

- **Unverified / potentially broken file references in `NOTE.md` §5 (lines 415–421):**
  - Line 415 cites `geobig_61_200.out` alongside `.summary`, yet only `geobig_5_60.summary` and `geobig_61_200.summary` are listed as shipped files in the prompt. If `geobig_61_200.out` is not committed in `code/deg4/`, remove the reference to it (cite only `geobig_61_200.summary`).
  - Line 419 mentions `brute4.py` ("its output is not part of this package") — clarify whether `brute4.py` itself is in `code/deg4/` or was also development-only and omitted.
- **Minor ambiguity in `CITATION.cff` (lines 18–20) and `.zenodo.json` (line 12):**
  In `"Geodesic Deletion holds for Hamming graphs and hypercubes (Lean-checked), tori, rook graphs and prisms, and a smallest vertex-transitive counterexample is Cartesian-prime (paper)"`, placing `(paper)` only at the end makes it slightly ambiguous whether tori, rook graphs, and prisms are Lean-checked or paper-only. Reword to make it unambiguous (e.g., `"Hamming graphs and hypercubes (Lean-checked); tori, rook graphs, prisms, and Cartesian-primality of a smallest counterexample (paper only)"`).
- **All other claims match the files:** Lean vs paper split in `README.md` §2 and `NOTE.md` top table, file line counts (`928`, `576`, `871`), theorem names, `Iff.rfl` checks, and non-vacuity examples all match.
- **Could not verify (truncated):** exact numerical counts in `NOTE.md` §5 and `README.md` §3 (`785`, `839,149`, `7,720`, `7,630`, `8.69 · 10^9`, `90`, `50,413`, `2,444`, `1,489,516`, `6,654`) and `code/deg4/run_small.sh`.

---

#### 5. Novelty, credits, and AI disclosure — **OK** *(novelty notes not visible)*

*Caveat: the internal novelty-search notes for Theorem 4 were truncated, so comparison against them could not be performed.*

- **Credits to Gillibert:** Thorough and consistent across `README.md`, `NOTE.md`, `CITATION.cff`, `.zenodo.json`, and all Lean files, including license exclusion of Gillibert's verbatim definitions/statements in `README.md` §7.
- **Credits for Theorem 4 ingredients (`NOTE.md` §8):** Wong–Coppersmith (1974), Fiol et al. (1987), Bermond–Comellas–Hsu (1995), Žerovnik–Pisanski (1993) via Gan–Mokhtar–Zhou (2015), Rosenfeld (1974) / Kong–Rosenfeld (1989, Theorem 6.1), Watkins (1970), and Boesch–Tindell (1984) are appropriately credited, and secondary-only checks are transparently marked with `†`.
- **AI disclosure:** Detailed, consistent across `README.md` §7, `NOTE.md` §8, and `.zenodo.json`, naming all models involved and stating author responsibility. (`CITATION.cff` abstract mentions only Claude Code agents; optionally add a phrase for the other models for consistency with `.zenodo.json`.)

---

#### 6. Metadata and packaging — **FIX**

- **SCHEMA ERROR IN `CITATION.cff` line 72 (Fiol et al. 1987):**
  ```yaml
  volume: C-36
  ```
  In the **CFF 1.2.0 schema**, `reference.volume` has `"type": "integer"`. A string value (`C-36`) **fails CFF 1.2.0 validation** and will break GitHub's "Cite this repository" widget and `cffconvert --validate`. Change `volume: C-36` to `volume: 36`.
- **Minor title mismatch (`CITATION.cff` line 69 vs `NOTE.md` References):**
  `CITATION.cff` has `"Discrete optimization problem in local networks and data alignment"` while `NOTE.md` has `"A discrete optimization problem in local networks and data alignment"` (the published IEEE title starts with `"A "`). Align to `"A discrete optimization problem in local networks and data alignment"`.
- **Everything else in `CITATION.cff` and `.zenodo.json`:** Valid JSON in `.zenodo.json`; title, version (`1.1.0`), publication date (`2026-11-27`), license (`Apache-2.0`), keywords, and 12 references/related identifiers are consistent across all files.
- **Reproducibility:** `lakefile.toml` sets `defaultTargets = ["FTAbelian", "GDProduct", "FTProduct", "Check"]` and pins Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`; `lean-toolchain` pins `leanprover/lean4:v4.33.1`. (`code/deg4/run_small.sh` and `lake-manifest.json` were not visible.)

---

#### 7. Anything else before publication — **FIX**

- Ensure `reviews/` actually contains the final Round 4 pre-publication reviews and prompts before tagging v1.1.0, since `README.md` §6–§7 and `REVIEW-RESPONSES.md` state that the full unedited review texts and prompts for each release are in `reviews/`.
- Verify `lake-manifest.json` is committed and matches `lakefile.toml` (not attached).
- Because the prompt truncated `REVIEW-RESPONSES.md` (Round 3), `code/deg4/*`, upstream `#334`/`#339`, and the novelty notes, do a quick direct check of those four pieces (or re-submit just those truncated files if you want an independent second pass on them).

---

### Overall verdict: **PUBLISH AFTER FIXES**

#### Required fixes before publication

1. **`NOTE.md` §5, Type (ii), subcase $I = \{0, b+c\}$ (lines 364–366):** Fix the false claim `"has ℓ¹-norm at least min(2m, m + 2) ≥ 4: if v = 0 then u ≠ 0, and if v ≠ 0 then 2u + v ≠ 0"` (counterexample: $u = -1, v = 2 \implies (0, 4) \in \Lambda$ with norm $4$). Replace with the three-way case split ($v = 0 \Rightarrow \text{norm} \ge 2m \ge 4$; $v$ odd $\Rightarrow 2u+v$ odd $\Rightarrow \text{norm} \ge m + 2 \ge 4$; $v \neq 0$ even $\Rightarrow \text{norm} \ge |2v| \ge 4$).
2. **`CITATION.cff` line 72 (and line 69):** Change `volume: C-36` to integer `volume: 36` so `CITATION.cff` passes CFF 1.2.0 schema validation (and prepend `"A "` to the Fiol et al. title on line 69 to match `NOTE.md` and the published article). Validate with `cffconvert --validate`.
3. **`NOTE.md` §5, Computer checks (lines 415, 419):** Verify whether `geobig_61_200.out` and `brute4.py` are actually shipped in `code/deg4/`; remove or clarify any reference to files not included in the release.
4. **`CITATION.cff` (lines 18–20) and `.zenodo.json` (line 12):** Reword the Corollary 2.1 sentence so it is unambiguous that tori, rook graphs, and prisms are paper-only, not Lean-checked.
5. **Minor polish (recommended while editing):**
   - `NOTE.md` §5, Type (i) (lines 289–290): drop the duplicate name `φ` and define `π : ℤ² → A` directly (and write `|ℤ²/Λ| ≥ 5` in Case II).
   - `GDProduct.lean` line 310: change `GD` to `GDPlus` in the docstring of `gdPlus_boxProd_of_both` (re-run `lake build` and update `BUILD-LOG.txt` if any `.lean` file is touched).

