# Review responses

Rounds 1 and 2 reviewed v1.0.0; rounds 3 and 4 review the v1.1.0 additions. Every finding is listed with what we
did. Full review texts, and the prompts that produced them, are in `reviews/`, unedited. Section numbers of `NOTE.md`
in rounds 1 and 2 refer to v1.0.0 (v1.1.0 inserted §5, so old §5–§7 are now §6–§8).

## Round 1: referee reviews of the mathematics (27 November 2026)

Reviewers: Fable (claude-fable-5-2), then Astra 6.2 (`codex exec`, read-only) and Gemini 4 Neon (`agy`, plan mode),
independently; neither saw the other's report. Astra and Gemini were given the draft write-up, the Left to Solve
statement (#339) and the statement of our main Lean theorem (`reviews/math-review-prompt.md`).

**Verdicts.** All three: Theorems 1, 1′, 2 and 3 **CORRECT**; Astra and Gemini: the Lean main statement is **faithful**
to #339 plus exactly the abelian-labelling hypothesis (same conclusion; the hypothesis characterises connected
abelian Cayley graphs and implies vertex-transitivity).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 1.1 | Fable | Theorem 1′: the translates g_t were used without being defined. | Fixed before the Astra/Gemini round (NOTE.md §2, Theorem 1′, Lemma 2). |
| 1.2 | Fable | Theorem 2: small fixes. | Applied before the Astra/Gemini round. |
| 1.3 | Astra, Gemini | Lemma 4 is stated for all R ⊆ N ∖ F, but the induction starts at \|R\| = 1. (Theorem 1 uses R = S ≠ ∅, and case (a) never produces an empty set, so the application is unaffected.) | Fixed: NOTE.md §2, Lemma 4 now has the base case \|R\| = 0 (the empty vector is the greedy vector of the empty ordering, coefficient 1), and the proof of Theorem 1 notes S ≠ ∅. The Lean `weber` theorem is proved for every R. |
| 1.4 | Astra | "It fails as stated when some ⟨s⟩ is not normal" is too strong: failure to realise a greedy vector disproves only the extension of Lemma 2, not Fair Traversal (two reflections generating a dihedral group give a cycle, which is fair). The D_24 parity obstruction is reported without an instance. | Agreed. NOTE.md §2 now says only that the proof does not extend, gives Astra's cycle example, and drops the unverified D_24 claim. In round 2 the claim that Lemma 2 can fail was given two explicit witnesses, checked by exhaustive search (P1.2). |
| 1.5 | Astra | The parenthetical "non-Cayley, non-edge-transitive families" after Theorem 3 is too broad: K_2 □ K_2 = C_4 is in the stated product class and is both Cayley and edge-transitive. | Agreed. NOTE.md §4 now names one specific family, Petersen □ C_m (m ≥ 3), as neither edge-transitive nor Cayley, with a proof (completed in round 2, P1.3), and says explicitly that C_4 = K_2 □ K_2 is both. |
| 1.6 | Gemini | Z_9 ⋊ Z_3 example: a, b and the action are not defined. | Fixed: NOTE.md gives the presentation ⟨a, b \| a^9 = b^3 = 1, bab^{−1} = a^4⟩, the computation (ab)^3 = a^3, and why ⟨a⟩, ⟨ab⟩ are normal and ⟨b⟩ is not. |
| 1.7 | Gemini | Remark on the trivial range: κ ≥ 2(d+1)/3 needs d ≥ 2 (n ≥ 3); attribution to Watkins vs Mader. | Fixed: the remark now says "degree d ≥ 2" and cites both Watkins (1970) and Mader (1970), with DOIs. |
| 1.8 | Astra | Verification scope: the review excerpt ends at `:= by`, so the axiom report could not be checked from it. | Answered by this package: `BUILD-LOG.txt` is a from-scratch build with the `#print axioms` output, and the full proof is included. |
| 1.9 | Gemini | (Observation) v is submodular for every finite group, not only abelian ones. | Noted; not needed. NOTE.md says v is a graphic-matroid rank, which gives submodularity directly. |
| 1.10 | Astra | Leave priority of the three graph results open; Lemma 4 is classical. | Agreed: NOTE.md §7 says "new as far as we searched" for Theorems 1–3 and credits Weber, Edmonds, Shapley and Derks for Lemma 4. |

## Round 2: pre-publication reviews of the whole package (27 November 2026)

Reviewers: Astra 6.2 (`codex exec -m gpt-6.2-astra … -s read-only`) and Gemini 4 Neon (`agy --mode plan`), run
separately with `tools/triad_review.py --only astra,gemini`; neither saw the other's report.

- **What they received**, in full and unshortened: README.md, NOTE.md, FTAbelian.lean, Check.lean, BUILD-LOG.txt,
  lakefile.toml, lean-toolchain, lake-manifest.json, CITATION.cff, .zenodo.json, REVIEW-RESPONSES.md (round 1 only),
  code/ftab.py, code/exhaust.py, code/ftab.out, code/exhaust.out, code/run_all.sh, the upstream Left to Solve
  statements #339 and #334, and Gillibert's two source notes (`reviews/prepub-review-prompt.md`). LICENSE and the
  `reviews/` folder were not attached.
- **Verdicts.** Both: **PUBLISH AFTER FIXES**. Both found every theorem correct, the Lean statement faithful
  (conclusion word for word, hypothesis exactly the connected abelian Cayley graphs), and the axioms acceptable.
- **Raw reviews:** `reviews/prepub-astra-6.2.md`, `reviews/prepub-gemini-4-neon.md`.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P1.1 | Astra, Gemini | v is not literally a matroid rank on S (v({s}) can exceed 1); it is the graphic-matroid rank evaluated on the edge classes, a polymatroid rank. | **Fixed** in NOTE.md §2 (Notation and Lemma 4 credit). |
| P1.2 | Astra, Gemini | "A greedy vector need not be realised" without normality had no witness, and the dihedral example did not exhibit one (Gemini: D_3, D_4, D_5 may have no failing vector). | **Fixed.** NOTE.md §2 now gives Astra's S_4 witness with its proof and Gemini's D_6 witness, both confirmed by exhaustive search (`code/nonnormal_witness.py`, `.out`: 344 and 38 Hamiltonian paths from the identity, none with the required counts). The text no longer says anything about general D_m. Gemini's claims about D_3–D_5 were not checked and are not made. |
| P1.3 | Astra (Gemini: optional) | The Petersen □ C_m non-Cayley sketch omitted the decisive step. | **Fixed.** NOTE.md §4 now has the full argument (Astra's, consistent with Gemini's): primeness, Aut = S_5 × D_m, a free kernel of order 5, A ≤ C_5 ⋊ C_4 with A/K ≅ C_4, and no C_4 quotient of D_m. |
| P1.4 | Astra | "Cayley graphs of abelian groups are Hamiltonian" asserts cycles; the snake gives paths. | **Fixed** (NOTE.md §7 table: "construction of Hamiltonian paths"). |
| P1.5 | Astra | The summaries say the snakes realise every greedy vector, losing the pairing qualification. | **Fixed** in NOTE.md (Lemma 2 title, §7), README.md, CITATION.cff and .zenodo.json: "after pairing each generator with its inverse". |
| P1.6 | Astra | Add finiteness and \|V\| ≥ 2 to the short statements. | **Fixed** in README.md §1–2, NOTE.md status table, CITATION.cff and .zenodo.json. |
| P1.7 | Astra | "Vertex-transitive abelian automorphism group" should say "transitive abelian **subgroup** of automorphisms" (Aut(C_5) is not abelian). | **Fixed** in NOTE.md §1, README.md, CITATION.cff and .zenodo.json. (The docstrings inside the Lean files are unchanged, so that the built files are byte-identical to `BUILD-LOG.txt`.) |
| P2.1 | Astra | `cycle5_fair` exercises `theorem1`, not the #339-shaped wrapper. Gemini (optional): add a direct instance of `main_339_with_abelian_labelling`. | **Answered.** `cycle5_fair` shows the Cayley-form hypotheses are satisfiable; the wrapper's hypotheses are equivalent to them (`closure_eq_top_of_connected`, `isVertexTransitive_of_labelling`, and the identity labelling), as both reviewers confirmed. We did not add another Lean instance in this release, to avoid a rebuild under the shared machine's compile gate. |
| P3.1 | Astra | BUILD-LOG footer: the grep output order did not match the command. | **Fixed:** the scan is now one grep per file, regenerated, followed by `wc` and `shasum` of exactly the built files. `lake env lean --version` and the Mathlib checkout revision were appended, as Astra asked for evidence of the runtime version. |
| P3.2 | Astra | README should say "no active occurrence in either build target". | **Fixed** (README §3). |
| P3.3 | Gemini (optional) | 17 linter warnings in FTAbelian.lean. | **Not changed.** They are unused-simp-argument and unused-section-variable notices. `FTAbelian.lean` is kept byte-identical to the development copy that was reviewed. |
| P4.1 | Astra | `ftab.py` builds snakes only for the orderings used by the decomposition, not "for each ordering"; the 231 are accepted trials, not distinct graphs; Z_2 × Z_6 ≅ Z_2² × Z_3 are both counted. | **Fixed** in NOTE.md §5, README.md §3, .zenodo.json and the `ftab.py` docstring and output line (re-run; counts unchanged: 1605 and 231). |
| P4.2 | Astra, Gemini | `run_all.sh` hides a failure of the first script; `math.lcm` needs Python 3.9+; assertions vanish under `-O`. | **Fixed:** `set -e`; README and `run_all.sh` say Python 3.9 or later and not to use `-O`; `ftab.py` docstring says so too. |
| P4.3 | Gemini | `ftab.py`: internal "Lane D" label, a duplicated if/else branch, unused `sys` imports. | **Fixed** (re-run; outputs unchanged except the reworded summary line). |
| P5.1 | Astra | "Gillibert's notes contain … no partial results" is wrong: his GD note proves cycles and complete graphs, gives K_{2,3} and Q_3 examples; his FT note gives a fair family for cycles. | **Fixed.** NOTE.md §1 lists his cases, §3 (Corollary 2.1) credits his base cases, §7 now says we found no prior statement of the general results claimed here, and CITATION.cff / .zenodo.json mention his cases. |
| P5.2 | Astra | Some "is new" wording lacked the "as far as we searched" qualification. | **Fixed** throughout NOTE.md §7. |
| P5.3 | Gemini | NOTE.md §7 omitted Claude Code's primary role. | **Fixed:** NOTE.md §7 now carries the full authorship and AI disclosure, matching README §7, including the round-2 contributions. |
| P5.4 | Gemini | Verify that #334 is merged and that @Gillibert authored #334 and #339. | **Checked** with `gh pr view`: both opened by Gillibert, merged 2026-11-27 10:42 UTC. README §1 says so. |
| P6.1 | Astra, Gemini | REVIEW-RESPONSES had only round 1; `reviews/` and LICENSE not seen. | **Fixed/answered:** this section added; `reviews/` holds the five review texts (Fable's as notes) and both prompts; `LICENSE` (Apache 2.0 full text) is at the root (it was not attached to the review). |
| P6.2 | Astra, Gemini | The license carve-out should also cover the #339 text copied into FTAbelian.lean; provenance of `upstream/`. | **Fixed** (README §7 names both Lean files). The `upstream/` files were attached to the review only and are not shipped. |
| P6.3 | Gemini | Titles differ between README, NOTE, CITATION and Zenodo. | **Fixed:** one title everywhere. |
| P6.4 | Astra | Zenodo record has no `publication_date`. | **Fixed:** `"publication_date": "2026-11-27"`. |
| P6.5 | Gemini | Zenodo license id case ("apache-2.0"). | **Not changed:** our earlier Zenodo records used "Apache-2.0" and were accepted. |
| P7.1 | Gemini | "The same repository (v1.2)" pointed to Gillibert's repository. | **Fixed:** "Our Equal Halves repository (v1.2.0)". |

## Round 3: referee reviews of Theorem 4 and of the Lean statements of Theorems 2 and 3 (27 November 2026)

Reviewers: Astra 6.2 and Gemini 4 Neon, separately (`tools/triad_review.py --only astra,gemini`); neither saw the
other's report. They received the draft proof of Theorem 4 (`GD-DEG4.md`), the statements (proofs omitted) of the
Lean theorems of Theorems 2 and 3, and the upstream statements #334 and #339 (`reviews/gd4-review-prompt.md`).
Raw reviews: `reviews/gd4-astra-6.2.md`, `reviews/gd4-gemini-4-neon.md`.

**Verdicts.** Both: Theorem 4 **CORRECT** (Gemini: "only minor expository compressions; the proof does not rely on
the computer checks for any finite step"). Both: `gdPlus_boxProd` is the faithful one-sided theorem;
`geodesicDeletion_boxProd` and `gd_boxProd` are weaker corollaries (FIXABLE GAP; Gemini: `gd_boxProd` WRONG *as a
statement of the one-sided claim*); `ft_boxProd`: FIXABLE GAP because the excerpt omitted the definition of `FTConcl`
and the section variables.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 3.1 | Astra, Gemini | `geodesicDeletion_boxProd` adds hypotheses (both factors finite and vertex-transitive, \|W\| ≥ 3) to the one-sided claim; `gdPlus_boxProd` is the faithful statement. | **Fixed by labelling.** The docstrings in `GDProduct.lean`, NOTE.md §3 and §7, and README §2 call `gdPlus_boxProd` the one-sided theorem and the other two "corollaries with extra hypotheses". `Check.lean` restates the one-sided theorem as `theorem2` with #334's conclusion copied verbatim, and the corollary as `main_334_boxProd`. |
| 3.2 | Gemini, Astra | `gd_boxProd` assumes `GD` for both factors; the conditional `GD` is vacuous for K_2, whereas GD+ fails for K_2. | **Fixed by labelling,** as in 3.1; the `gd_boxProd` docstring and NOTE.md §3 state the vacuity and that Theorem 2 needs GD+ itself for the second factor. |
| 3.3 | Astra, Gemini | `ft_boxProd`: `FTConcl` and the section variables for V were not shown, so faithfulness to #339 could not be certified. | **Fixed.** `Check.lean` §5 displays the definition of `FTConcl`, checks `FTProduct.FTConcl G ↔ FairFamily G` by `Iff.rfl` (`FairFamily` is #339's conclusion copied verbatim), and states `theorem3` with all binders explicit, plus `main_339_boxProd`. NOTE.md §7 gives the full signature. Both reviewers agreed that omitting connectedness strengthens the theorem (the conclusion of #339 implies it). |
| 3.4 | Gemini | `hW : 3 ≤ card W` in `geodesicDeletion_boxProd` is redundant. | **Noted** in its docstring; kept (harmless). |
| 3.5 | Gemini | Case I: the claim that t_i + (1, 1) lies in T, a diagonal translate or a cap is compressed. | **Fixed:** NOTE.md §5 now checks every collar direction (by the next one or two steps), and shows that the four pieces avoid T and form a closed grid walk. |
| 3.6 | Gemini, Astra | "The finite lemmas were checked by computer" is misleading: the checks are bounded corroboration, not proof, and do not cover the 90 skipped graphs. | **Fixed:** NOTE.md §5 says the case analysis is complete, the checks are a sanity check only and no step relies on them, and reports the ranges and the skipped graphs. |
| 3.7 | Gemini | The letter S is overloaded (generating set, lifted vertex set, step word). | **Fixed:** the lift is z_0, …, z_L with vertex set Z, the step word is w, translates are T. |
| 3.8 | Gemini | Type (iii) mixes projective ("line") and affine ("plane") terms. | **Fixed:** now "a subgroup W of order 4 with S its nontrivial coset" versus "the three missing vectors form a basis". |
| 3.9 | Gemini | The bound ‖z_L − z_0‖₁ ≤ L is implicit. | **Fixed** (triangle inequality stated). |
| 3.10 | Gemini | Möbius ladder: the reduction to a geodesic starting at 0 with rim steps +1 is implicit. | **Fixed** (translation and the automorphism x ↦ −x stated). |
| 3.11 | Gemini | Type (ii): b, c ∉ {±a} and \|A\| ≥ 5 are implicit. | **Fixed** (both stated). |
| 3.12 | Astra | Type (ii), I = {0, b + c}: surjectivity of f follows from the local neighbour images and generation. | **Fixed** (stated). |
| 3.13 | Gemini | Case II, L ≥ 3: edge cases m = n − 2 and k ≢ 0 (mod n). | **Fixed:** k ≢ 0 (mod n) is stated; m = n − 2 is covered (J = {n − 1} is nonempty). |
| 3.14 | Astra, Gemini | Neither knows a reference for the degree-4 result; no priority claim from the reviews. | **Answered:** novelty rests on our full-text search (NOTE.md §8: "new as far as we searched"), which credits the lattice model, the distance formula, the border theorem and the connectivity bounds. |
| 3.15 | Astra | The excerpts do not certify compilation or axioms. | **Answered:** `BUILD-LOG.txt` is a from-scratch build of all four modules with the `#print axioms` output. |
| 3.16 | Gemini (optional) | 4-connectivity has a short atom proof for d = 4. | **Not needed:** we cite Watkins (1970) and, for circulants, Boesch–Tindell (1984). |

## Round 4: pre-publication reviews of the v1.1.0 delta (27 November 2026)

Reviewers: Astra 6.2 and Gemini 4 Neon, separately (`tools/triad_review.py --only astra,gemini`); neither saw the
other's report. They received, in full, every new or changed file of v1.1.0 (README.md, NOTE.md, GDProduct.lean,
FTProduct.lean, Check.lean, BUILD-LOG.txt, lakefile.toml, lean-toolchain, CITATION.cff, .zenodo.json,
REVIEW-RESPONSES.md up to round 3, the `code/deg4/` scripts and outputs), the upstream statements #334 and #339, and our
novelty-search notes for Theorem 4 (`reviews/prepub-v1.1-review-prompt.md`; the only edit to that file is that the
local paths of the three reference attachments are shortened to `attach/…`). Gemini's input was truncated inside
REVIEW-RESPONSES.md, so it did not see round 3, `code/deg4/`, the upstream statements or the novelty notes; it was
then given exactly those files (and the corrected NOTE.md §5 and §8) in a second, separate run
(`reviews/prepub-v1.1-gemini-4-neon-part2.md`, prompt `reviews/prepub-v1.1-gemini-part2-prompt.md`).
Raw reviews: `reviews/prepub-v1.1-astra-6.2.md`, `reviews/prepub-v1.1-gemini-4-neon.md`.

**Verdicts.** Both: **PUBLISH AFTER FIXES**. Both found Theorem 4 sound except one false sub-claim (P4-1.1, found by
both independently), the Lean statements of Theorems 2 and 3 faithful, the corollaries correctly labelled, the
non-vacuity examples genuine, and the build and axioms acceptable.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P4-1.1 | Astra, Gemini | Type (ii), I = {0, b + c}: "if v ≠ 0 then 2u + v ≠ 0" and the bound min(2m, m + 2) are false (u = −1, v = 2 gives (0, 4) ∈ Λ). The needed conclusion (no nonzero vector of norm ≤ 2) is true by a three-case split. | **Fixed:** NOTE.md §5 now splits v = 0 / v odd / v even and nonzero, giving minimum norm 4 (attained by (0, 4)). |
| P4-1.2 | Astra | Case II, L ≥ 3: name the contact's lattice vector λ explicitly. | **Fixed.** The sentence also recalls why axis and ±(1, 1) contacts are excluded. |
| P4-1.3 | Gemini | φ and π name the same map; write \|ℤ²/Λ\| ≥ 5 in Case II so that the reuse from type (ii) reads cleanly. | **Fixed.** |
| P4-1.4 | Astra | The general rook-graph family has no Lean statement, but K_3 □ K_3 does. | **Fixed** in NOTE.md (Corollary 2.1) and README §2: "the general families … not stated in Lean (the instance K_3 □ K_3 is, in `Check.lean`)". |
| P4-2.1 | Astra | The short statements of Theorem 2 (README table, NOTE status table) omit that G_2 is connected; with two isolated vertices as G_2 the short statement is false. | **Fixed** in README §2, NOTE.md status table and §3 (Theorem 2 now says "G_1 and G_2 connected", with Astra's example), and .zenodo.json. The Lean theorem always assumed `h₂ : G₂.Connected`. |
| P4-2.2 | Astra, Gemini | The docstring of `gdPlus_boxProd_of_both` says `GD`, but the theorem is about `GDPlus`. | **Fixed** (docstring only); rebuilt from scratch, `BUILD-LOG.txt` and hashes regenerated. |
| P4-3.1 | Astra, Gemini | Build, axioms, escape-hatch scan. | **OK** (no change). |
| P4-4.1 | Astra | NOTE.md §5 describes `check_lemmas.py` more broadly than it checks: it tests disjointness and grid connectivity of the collar, not the four-piece decomposition; one lattice per symmetry orbit. | **Fixed:** the paragraph now lists exactly what is tested. |
| P4-4.2 | Astra | CITATION.cff and the NOTE.md §8 novelty row say the involution cases reduce to Theorem 2, but I = {0, b + c} uses the lattice argument and K_{4,4} a direct one. | **Fixed** in both. |
| P4-4.3 | Astra | "Not in Mathlib" is stronger than our evidence. | **Fixed:** "This release does not formalise Theorem 4". |
| P4-4.4 | Gemini | CITATION.cff and .zenodo.json: the Corollary 2.1 sentence is ambiguous about which families are Lean-checked. | **Fixed:** "Hamming graphs and hypercubes (Lean-checked) and, paper only, …". The CFF abstract also gives the order cutoffs of the conjectures (Astra). |
| P4-4.5 | Astra, Gemini | `geobig_61_200.out` and `brute4.py` are cited but were not attached. | **Answered/fixed:** both ship in `code/deg4/` (they were not attached); NOTE.md §5 now says that `geobig_61_200.out` lists the 90 skipped graphs and that `brute4.py` is shipped but its development run's output is not. |
| P4-5.1 | Astra | "Found no prior statement" should exclude our own v1.0.0 release. | **Fixed** in NOTE.md §8, README §5 and .zenodo.json. |
| P4-5.2 | Gemini (optional) | The CITATION.cff abstract names only Claude Code. | **Fixed:** it now mentions the roles of Gemini 4 Neon, Fable and Astra 6.2. |
| P4-6.1 | Astra | `gen4.py` emits the order-8 graphs whenever N0 ≤ 8 (even if N1 < 8) and its printed count omits type (iii). | **Fixed:** guard `N0 <= 8 <= N1`, all emitted records counted (785 for n = 5…60, matching `geobig`). The published ranges contain 8 and 16, so earlier outputs are unaffected. |
| P4-6.2 | Astra | `run_small.sh`: a failed producer in the pipeline is not caught; `geobig` and `check_lemmas.py` exit 0 on a violation; `geobig` counted rejected disconnected inputs as checked. | **Fixed:** the generator runs as its own step into a temporary file; `geobig` exits 1 on any violation or rejected input and no longer counts rejected inputs; `check_lemmas.py` exits 1 on any failure. `run_small.sh` was re-run: outputs unchanged (785 graphs, 839,149 geodesics; 50,413 / 2,444). The n = 61…200 run used the earlier `geobig.c`; its log has no rejected input, so its counts stand. |
| P4-6.3 | Gemini | CITATION.cff: `volume: C-36` is not an integer (CFF 1.2.0 schema). | **Fixed:** `volume: 36`. |
| P4-6.4 | Gemini | Fiol et al. title should begin with "A". | **Not changed in that direction:** Crossref (doi:10.1109/TC.1987.1676963) gives "Discrete Optimization Problem in Local Networks and Data Alignment", without "A"; NOTE.md now matches Crossref and CITATION.cff. |
| P4-7.1 | Astra, Gemini | Add the round-4 reviews and responses before tagging. | **Done:** this section and the files in `reviews/`. |
| P4-7.2 | Gemini | Check that `lake-manifest.json` is committed and matches `lakefile.toml`. | **Checked:** unchanged from v1.0.0 (same Mathlib revision; the new `lean_lib` entries do not affect the manifest). |
| P4-7.3 | Astra, Gemini (optional) | Unused simp argument / unused variable linter notices in the new Lean files. | **Not changed:** proofs are kept byte-identical to the reviewed development copies; only docstrings were edited. |
| P4-7.4 | — | Internal labels ("Lane D", references to unshipped files) in the `code/deg4/` script comments. | **Fixed** (comments only). |

**Gemini part 2** (`reviews/prepub-v1.1-gemini-4-neon-part2.md`): the repaired norm argument, the rest of Theorem 4,
`code/deg4/` (logic, exit codes, every saved number), the round-3 responses it could see, and the Theorem 4 credits are
**OK**; verdict PUBLISH AFTER FIXES.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P4-8.1 | Gemini | Case II, L ≤ 2: Watkins' bound needs d ≥ 2. | **Fixed.** |
| P4-8.2 | Gemini | `check_lemmas.py` runs over the degree-4 lattices only; `lemmas_41_64.out` is cumulative within its own range. | **Fixed** (NOTE.md §5). |
| P4-8.3 | Gemini | NOTE.md §8: "a geodesic of C_n(a, b) can have about √(n/2) vertices" reads as an upper bound; it is a lower bound on the diameter, and C_n(1, 2) has geodesics of about n/4 vertices. | **Fixed.** |
| P4-8.4 | Gemini | Internal labels in the `code/deg4/` comments. | **Fixed** (P4-7.4). |
| P4-8.5 | Gemini | `geobig.c` silently skips a malformed header line. | **Fixed:** blank lines are skipped, malformed headers count as rejected inputs (exit 1). `run_small.sh` re-run: unchanged. |
| P4-8.6 | Gemini (optional) | Collar row: name the (4, 8) convention; mention Fiol (1995) for non-cyclic groups. | (4, 8) added. Fiol (1995) not added: we have not read it, and the type (i) model used here is the elementary lattice description proved in §5. |
| P4-8.7 | Gemini | Part 2 could not re-check `Check.lean` against the upstream texts (#334, #339) or rows 3.1–3.4, 3.15. | **Answered:** both were checked in part 1 by both referees (Astra against the attached upstream files; Gemini against the copies in `Check.lean`). We also diffed the upstream files at commit c5a7aa9 against the round-3 copies (identical apart from a trailing newline), and `GeodesicDeletion` and `FairFamily` in `Check.lean` are copied from them character for character. |

