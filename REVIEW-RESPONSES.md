# Review responses

Rounds 1 and 2 reviewed v1.0.0; rounds 3 and 4 review the v1.1.0 additions; rounds 5–7 review the v1.2.0 additions;
round 8 reviews the v1.3.0 additions. Every finding is listed with what we
did. Full review texts, and the prompts that produced them, are in `reviews/`, unedited. Section numbers of `NOTE.md`
in rounds 1 and 2 refer to v1.0.0 (v1.1.0 inserted §5, so old §5–§7 became §6–§8; v1.2.0 inserted §6–§8, so
the v1.1 §6–§8 became §9–§11; v1.3.0 inserted §9, so the v1.2 §9–§11 are now §10–§12).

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

## Round 5: referee reviews of Theorems 5–7 (v1.2 additions, 27 November 2026)

Reviewers: Astra 6.2 and Gemini 4 Neon, independently (`reviews/gdab-r1-review-prompt.md`; reports
`reviews/gdab-r1-astra-6.2.md`, `reviews/gdab-r1-gemini-4-neon.md`). They were given the draft write-ups of the
Geodesic Deletion results (now NOTE.md §6) and of Theorem 7 (now §7), the statement of `main_abelian_cayley`, and the
Left to Solve statements #334 and #339. Both: **CORRECT** on every item (the peeling reduction, the degree-5
exception, the infinite-group remarks, the second degree-4 proof, Theorem 5′, Theorem 7, Corollary 7′, and the
faithfulness of `main_abelian_cayley` to #334). Earlier, Fable had refereed both drafts inside the project (Geodesic
Deletion: fixable gaps, all fixed, including the false claim that d = 5 works for infinite A; Theorem 7: correct, 11
presentation issues, fixed).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 5.1 | Astra | Theorem 7: the Weber-lemma wording "the anticore lies in the *rational* convex hull" is false for real anticores (two elements, all values 1: the whole segment). The application is sound because all data are rational. | **Fixed** (§7.4): Lemma 4 is quoted for rational data, with the real/rational distinction stated. |
| 5.2 | Astra, Gemini | Corollary 7′ should state "finite" (and keep "connected" in the summary). | **Fixed** (§7). |
| 5.3 | Astra, Gemini | `main_abelian_cayley_ge_six` still assumes `[Fintype V]`; the infinite degree-6 result is not that theorem. | **Fixed by labelling:** the infinite case is `gd_abelian_card_ge_six`, which assumes no finiteness; `Check.lean` restates it as `theorem6` with an infinite instance, Cay(ℤ, {±1, ±2, ±3}). §6.6 says the #334-shaped corollaries carry `[Fintype V]`. |
| 5.4 | Astra | Theorem 5′ and Lemma 5.2: for L = 1, omit the undefined r from the forbidden set. | **Fixed.** |
| 5.5 | Gemini | Lemma 5.4 should state "A finite" and \|S\| = 5. | **Fixed.** |
| 5.6 | Gemini | Lemma C, case {q_1, r}, subcase −q_1 = q_1: one alternative gives r = 0, not r ∈ S. | **Fixed.** |
| 5.7 | Gemini | Mention d = 0 next to d = 1; self-containment of the citations of Theorem 2 and of Lemma 4 (Weber); the Möbius ladder uses x ↦ −x. | **Fixed** (§6.2, §7.1, §7.4 now cite Theorem 2 and Lemmas 1 and 4 of this note). |
| 5.8 | Gemini | Lemma D, (A) with (B1′), ε = 1, σ = −2s_1: −3s_1 = −s_1 + σ ∈ S + S directly, without 7s_1 = 0. | **Adopted.** |
| 5.9 | Gemini | Confirm that `IsVertexTransitive` in `GDAbelian.lean` is #334's. | **Checked:** the same text; `Check.lean` passes its own verbatim copy to `GDAbelian.main_abelian_cayley`, and the elaborator accepts it. |
| 5.10 | Gemini | For infinite A, degree 4 fails: Cay(ℤ × ℤ_2, {(±1, 0), (±1, 1)}). | **Adopted** as a remark after Theorem 6, credited. |
| 5.11 | Gemini | References offered (Watkins 1970, Mader 1970, Weber 1988, Chen–Quimpo). | Watkins (1970) and Weber (1988) were already cited, and so is Mader (1970), *Arch. Math.* 21 (the vertex-connectivity bound, in the reference list next to Mader 1971, which we use for Lemma 3). Chen–Quimpo concerns Hamiltonicity, not Fair Traversal; not added. (Corrected in round 7, part 2: an earlier version of this row named Astra too and did not distinguish the two Mader papers.) |

## Round 6: referee review of Theorem 8 (preliminary)

Reviewer: Fable (claude-fable-5-2), fresh context, inside the project (`reviews/ftpow-r1-fable-prompt.md`,
`reviews/ftpow-r1-fable.md`). Verdict **CORRECT**, ten presentation issues. Issues 1–9 (the list of facts used in the
blend, the domain of the identification with Γ quantities, the label convention, the justifications after Lemma 8.A,
(O) as a sufficient condition, Corollary 8′, its examples, the indexing of B̄_j, and v ∈ b_1 + L_{j−1} and class
preservation) are fixed in NOTE.md §8. Issue 10 (Lemma 7.3, case f = 1: the step t/r ≤ (h_T − 1)/h_T needs r ≥ t + 1
and t ≤ h_T − 1 stated) is fixed in §7.4. The referee could not check the computational non-existence claims of §8.2
and §8.5 (not load-bearing) or the logs (`code/power/` now ships the scripts and outputs). Theorem 8 has had no
other independent referee before the pre-publication review below; NOTE.md labels it preliminary.

## Round 7: pre-publication review of the v1.2.0 delta (28 November 2026, about 00:00 UTC)

Reviewers: Astra 6.2 and Gemini 4 Neon, separately; neither saw the other's report
(`reviews/prepub-v1.2-review-prompt.md`, `reviews/prepub-v1.2-astra-6.2.md`, `reviews/prepub-v1.2-gemini-4-neon.md`).
Both verdicts: **PUBLISH AFTER FIXES**. Both found the mathematics of §§6–8 correct, **including a full referee check of
Theorem 8 and Corollary 8′ by each** (Astra findings 8–12, Gemini item (c)); so Theorem 8 now has three independent
checks (Fable, Astra, Gemini). We keep the "preliminary" label because it has not had the separate round of
mathematical review that Theorems 5–7 had. Gemini's input was truncated after about 188 KB (in `BUILD-LOG.txt`); the
files it could not see were sent to it in a second, separate run (part 2, below).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P7-1 | Astra 3 | Theorem 5′: the detour s, st, t needs s, t ∈ S ∖ {q_1}; q_2 and the three-point ball need L ≥ 2. | **Fixed** (§6.5, §6.1). |
| P7-2 | Astra 4 | Summaries drop hypotheses: Theorem 5 needs ≥ 3 vertices; Theorem 6 is for finite S; the README Theorem 6 row should say which degree-5 parts are paper only. | **Fixed** in NOTE.md header and table, README, CITATION.cff and .zenodo.json; the README row names `gd_abelian_card_ge_five` for the finite degree-5 case. |
| P7-3 | Astra 7 | The two `exp6.py` runs are described imprecisely (the capped run starts at order 2 and is sampled at order 8). | **Fixed** (§7.6): 44,667 (orders ≤ 8, exhaustive); 37,269 in the capped run, 26,881 of orders 9–15. |
| P7-4 | Astra 10 | "For odd q with k ≢ ±1 no alternating sequence exists" reads as a converse and is false (q = 5, k = 2: 0, 2, 1, 3, 4). Astra also gave a short proof of the q = 15, k = 4 obstruction. | **Fixed** (§8.2, §8.6), crediting Astra's argument. |
| P7-5 | Astra 13 | Narrower coverage than reported: `run_t8.py` samples (k, z); `blend_t8.py` checks Lemma 8.0's formula only on evaluated sets; only some k on ℤ_15, ℤ_21 violate (O); `t2.log` comes from an earlier `test2.py` revision; `test2.py` tests the hull of all candidate vectors; `nest.py` is a floating-point LP needing NumPy/SciPy. | **Fixed** (§8.6 states each). |
| P7-6 | Astra 13 | `exp_t8.py` reduces coefficients modulo 10^9 before `A.mul`, unjustified in general. | **Answered:** harmless for the recorded runs (coefficients are far smaller), as Astra notes; the shipped script is the one that produced `run_t8.out`, so it is not edited. |
| P7-7 | Astra 14, Gemini 1 | D_m (order 2m) clashes with Zhou et al.'s D_{2p} (order 2p) and with D_{2^n} in Corollary 8′; "matching edges lie on no path" is too broad. | **Fixed:** "Dih(ℤ_p), of order 2p" in NOTE.md, README and metadata; Corollary 8′ names the groups by order; "receive no coverage from that construction". |
| P7-8 | Gemini 1 | Corollary 8′: give the ranges n ≥ 3 (dihedral, quaternion) and n ≥ 4 (semidihedral, modular). | **Fixed.** |
| P7-9 | Astra 15 | #14143's CI was queued when checked; say "earliest public claim we located". | **Fixed** (NOTE.md §11, README). |
| P7-10 | Astra 17, Gemini 2 | README: "All graphs are finite" (Theorems 2, 6 allow infinite graphs); "four modules"; CITATION.cff still lists Theorem 4 under "Paper only"; the short Theorem 8 announcements omit (O). | **Fixed** (README §1 and §3; CITATION.cff "Paper only (as of v1.1)"; NOTE.md and README announcements mention (O)). |
| P7-11 | Astra 18 | Date the referee count for Theorem 8 and record the release-review outcome; the round-5 Gemini report says "Pierre Gillibert". | **Fixed:** "one independent referee before the release review", with this round recording the two further checks. The conjectures are by **Luc** Gillibert; the round-5 report is kept unedited, and this note corrects it. |
| P7-12 | Gemini 3 | README: the paragraph under the results table names only Theorems 2 and 3 as restated in `Check.lean`. | **Fixed** (Theorems 1–3, 5 and 6). |
| P7-13 | Gemini 4 | `Check.lean` title omits Geodesic Deletion. | **Fixed** (docstring; rebuilt). |
| P7-14 | Gemini 5 | Docstrings of `main_abelian_cayley_ge_six/eight` omit "finite". | **Fixed** (docstrings only; proofs unchanged; rebuilt). |
| P7-15 | Gemini 6 | Print the axioms of `gd_abelian_card_four`, cited for Theorem 4. | **Done** (`Check.lean`; standard axioms). |
| P7-16 | Gemini 7 | §8.3: "k · (±r_j)" has a redundant sign. | **Kept:** the side-1 half of P_1 is traversed backwards (i = h − 1, …, 0), so consecutive differences are −k r_j; the sign covers both directions. |
| P7-17 | Gemini 8 | Mark Witte (1982) with † in the §11 table; alphabetise Mader before Miraftab. | **Fixed.** |
| P7-18 | Gemini 9 | Truncated input: build-log tail, metadata, responses, scripts and outputs, upstream #334 and the internal notes unchecked. | **Sent in part 2** (below). We also checked the build log ourselves: 0 errors, no `sorry`, standard axioms for every printed declaration. |

**Gemini part 2** (`reviews/prepub-v1.2-gemini-part2-prompt.md`, `reviews/prepub-v1.2-gemini-4-neon-part2.md`): the
files it could not see in part 1, in their versions after the round-7 fixes. `BUILD-LOG.txt` (0 errors, no `sorry`,
all 42 axiom reports standard), the scripts and every quoted count, `lakefile.toml`, upstream #334 against the Lean
statement, and the concurrent-work descriptions against our internal notes: **OK**. Verdict PUBLISH AFTER FIXES.

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P7-19 | Gemini | `.zenodo.json` still lists Theorem 4 under "Paper only". | **Fixed** ("Paper only (as of v1.1)", with Theorem 4's Lean status). |
| P7-20 | Gemini | CITATION.cff and .zenodo.json say only Theorems 2 and 3 are restated against #334/#339. | **Fixed** (Theorems 1–3, 5 and 6). |
| P7-21 | Gemini | Metadata omit hypotheses: Theorem 7 "finite"; Theorem 8 "connected", "finite abelian A", (O); Theorem 6's degree-5 clause should say "paper only". | **Fixed** in both files and in the README Theorem 8 row. |
| P7-22 | Gemini | The metadata description of #13005 omits complete graphs and the note that it appears to be independent. | **Fixed;** the #14143 sentence now also says "earliest public claim we located" and that its CI was pending. |
| P7-23 | Gemini | Response 5.11 names Astra and conflates Mader 1970 with Mader 1971. | **Fixed** (row 5.11). |
| P7-24 | Gemini | README Theorem 7 row still writes D_m without its order. | **Fixed** ("Dih(ℤ_m), of order 2m"). |
| P7-25 | Gemini (optional) | Print the axioms of `gd_abelian_card_ge_five`. | **Not added:** it is used by `gd_abelian` and `main_abelian_cayley_ge_five`, whose axiom reports are standard, and `GDAbelian.lean` has no escape hatch; avoiding another rebuild after the reviewed build. |
| P7-26 | Gemini | Harmless dead code in `exp7.py`, `test2.py`, `exp_t8.py:68`; `blend_t8.py` asserts slack ≥ 0 at the full sets, where equality holds algebraically. | **Answered:** the shipped scripts are the ones that produced the outputs and are left unchanged. |

## Round 8: referee review of Theorem 9 (preliminary, v1.3)

Reviewer: Fable (claude-fable-5-2), fresh context, no tools (`reviews/ftgp-r1-fable.md`, prompt
`reviews/ftgp-r1-fable-prompt.md`; its FT-GP.md §1–§4 are `NOTE.md` §9.1–§9.4). **Verdict: CORRECT** for Theorem 9
as stated, with seven minor or cosmetic issues and a list of computational claims it could not check by hand.

| # | Finding | Response |
|---|---|---|
| 8.1 | The "iff" of §1 is loose: fairness holds after symmetrisation; the converse is double counting. | Reworded (§9.1). |
| 8.2 | The standing hypothesis gcd(k, m) = 1 excludes GP(10, 2). | GP(m, k) is now defined in general; coprimality is derived from k² ≡ ±1 and used only in §§9.1–9.2. |
| 8.3 | The parenthetical on m odd was sloppy. | Rewritten: gcd(k ± 1, m) divides k² − 1 and k² + 1, hence 2, hence is 1 (§9.3). |
| 8.4 | k² ≡ −1, m even forces d = 2 and m ≡ 2 (mod 4). | Stated (§9.3). |
| 8.5 | §3 and §4 disagreed on (41, 9). | Fixed; §9.4 lists the nine computer-settled graphs, each with a certificate path in `code/gp/gp_odd.out`. |
| 8.6 | The length of the alternating sequence was implicit. | Defined (c_0, …, c_{m−1}, all of ℤ_m). |
| 8.7 | Notation (k used twice) and scope of the credit line. | Multiplicity renamed μ; the end of §9.3 says that Fair Traversal follows from the band path only with the group of §9.1, i.e. for k² ≡ ±1; "used by neither" dropped. |
| 8.8 | Computational claims unverified by the referee. | `code/gp/gp_band.py 400` rerun for v1.3 (1,742 pairs, all pass); `code/gp/gp_odd.py` written for v1.3 and run (nine certificates, each re-checked independently in the script). The non-existence of alternating sequences for (17, 4), (29, 12), (37, 6), (53, 23) rests on our exhaustive searches and is not used. |

Independent Astra 6.2 and Gemini 4 Neon reviews of Theorem 9 and of the sharper form of Theorem 8 (§8.7) had not been
obtained when v1.3.0 was published (publish-early rule, one referee); both remain labelled preliminary. Round 9 is the
review of v1.3.1, which does not change them.

## Round 9: pre-publication review of v1.3.1 (Theorem 8 in Lean)

Reviewer: Astra 6.2 (gpt-6.2-astra, read-only, reasoning effort high), on the v1.3.0 → v1.3.1 delta in a local clone
(`reviews/prepub-v1.3.1-astra-6.2.md`). **Verdict: OK after fixes**; no soundness blocker. Items 1–3, 5, 7, 8 and 10
were "ok" (statement faithful, (O) equivalent to the paper's congruence, `Pw` is Γ(A, k, z), hypotheses satisfiable,
no escape hatch, fresh build verified against the hashes). A Gemini 4 Neon review of v1.3.1 followed after its publication (round 10).

| # | Finding | Response |
|---|---|---|
| 9.4 | The semidihedral/modular names need n ≥ 1 (n = 0 gives ℤ_4 × ℤ_2 and D_8). | **Fixed** in `FTPower.lean` and `Check.lean` docstrings, NOTE.md §8.8, README, CHANGELOG; the Lean statements (all n) are unchanged. |
| 9.6 | The SD₃₂ check verifies relations only; no end-to-end graph example; "presentation" overstated. | **Fixed (wording):** "defining relations" throughout; §8.8 says there is no end-to-end Lean graph example. Not added in Lean. |
| 9.9 | Dic(A, z) for non-cyclic A is covered by `Pw A (-1) z`; "paper only" is now misleading. | **Fixed:** new `Check.lean` theorem `main_339_with_dic_labelling` (z + z = 0, ε = −1); status tables, §7.8, §8.8, §11, README, CHANGELOG and metadata updated. |
| 9.10 | Stale "Theorem 8 (preliminary)" in §7; CHANGELOG wording for odd m. | **Fixed.** The v1.3.0 paragraphs are kept as history. |
| 9.11 | `.zenodo.json` `isNewVersionOf` pointed at v1.2.0. | **Fixed** (10.5281/zenodo.24614389, v1.3.0). |
| 9.12 | "Reviewed each release" exceeds the archived reviews; "not public until this release" should name v1.2.0. | **Fixed** in README, NOTE.md, CITATION.cff and `.zenodo.json`: reviews dated to v1.0.0–v1.2.0, v1.3.0 (Fable only) and v1.3.1 (Astra). The v1.3.1 recency check is author-reported (Left to Solve PRs, GitHub, Zenodo, 28 Nov 2026). |
| 9.13 | Precision: header "each conclusion" includes `pw_relations`; Lean Lemma A assumes q ∣ k² − 1; "Lemma 0"; "two displayed exceptions"; degree-5 blanket; band summary; 1,742-pair scope. | **Fixed** (all seven). |

## Round 10: Gemini 4 Neon review of v1.3.1 (after its publication) → v1.3.2

Reviewer: Gemini 4 Neon (gemini-4-neon-high, plan mode, no tools; the delta was attached inline because tool calls
failed in its session: `reviews/prepub-v1.3.1-gemini-prompt.md`, report `reviews/prepub-v1.3.1-gemini-4-neon.md`).
**Verdict: OK after fixes.** Items 1–3 ok (faithfulness incl. (O) and Dic(A, z), vacuity, hygiene; FTPower lines
126–1189 were not attached and rest on the build log).

| # | Finding | Response |
|---|---|---|
| 10.4 | The n ≥ 1 caveat and "defining relations" were missed inside the corollary section of `FTPower.lean`, and in `Check.lean` and NOTE.md §8.8. | **Fixed** (docstrings only; rebuilt). |
| 10.5 | `.zenodo.json` description looked truncated. | **Answered:** an artifact of the excerpt; the file parses as JSON and the description is complete. |
| 10.6 | v1.2.0 DOI missing from `related_identifiers`. | **Fixed:** v1.2.0 and v1.3.0 added as references; `isNewVersionOf` is v1.3.1 (10.5281/zenodo.24616286). |
| 10.7 | README "Theorems 1–3, 5 and 6 are restated"; Corollary 8′ label; past tense of the v1.3.0 Dic(A, z) sentence; no end-to-end example in §8; review attribution. | **Fixed:** "Theorems 1–3 and 5–8"; "paper only, preliminary"; "remained paper only (Lean-checked in v1.3.1)"; new `sd16_complete_fair`; attribution updated. |


## Round 11: Astra 6.2 and Gemini 4 Neon reviews of v1.4.0 (after its publication) → v1.4.1

Reviewers, separately and read only: Astra 6.2 (`codex exec`, read-only sandbox, on a clone;
`reviews/prepub-v1.4.0-astra-6.2.md`) and Gemini 4 Neon (plan mode, no tools, the delta and FTGP.lean attached
inline; `reviews/prepub-v1.4.0-gemini-4-neon.md`). Prompt: `reviews/prepub-v1.4.0-review-prompt.md`.
**Verdicts: both "OK after fixes (v1.4.1)".** No proof blocker; faithfulness of `gp`/`gpGraph` for every integer k,
the #339 conclusion, the `Fact` instances, non-vacuity, hygiene and the build were all found ok.

| # | Finding | Response |
|---|---|---|
| A7 | §9.2 / §9.6 / §9.3 claim the band path for every k with gcd(k ± 1, m) ≥ 2; it needs gcd(k, m) = 1 (GP(6, 2): the hexagon closes after 6 of 12 vertices). The 1,742-pair check is described as "the proved cases" in CITATION.cff / .zenodo.json. | **Fixed:** gcd(k, m) = 1 added to §9.2 (with the GP(6, 2) example), §9.3 and §9.6; metadata now say "the two congruence families". Theorem 9 itself is unaffected (k² ≡ ±1 gives gcd(k, m) = 1). |
| A8 | The VT classification lists only (10, 2) although k ranges over 1 ≤ k < m; (10, 8) is the same graph. | **Fixed:** "m = 10, k ≡ ±2 (mod 10)". |
| A9 | §9.7: "orbit totals are uniform" (it is the per-edge coverage); only one branch of Lemma 8.A needs m even; σ vs φ. | **Fixed.** |
| A10, G10, G11 | README results table: Theorem 9's Lean entry was in the first cell, "—" in the Lean cell; the Check.lean summary omitted Theorem 9; NOTE §7.8 "Theorem 9 is not formalised", the §12 row and the §9 status paragraph were stale. | **Fixed.** The v1.4.0 DOI (10.5281/zenodo.24618842) is now listed; `isNewVersionOf` is v1.4.0. |
| A11, G12 | Witte reference says "Theorem 5.1 and Corollary 5.2 used" but only 5.1 is applied; §7.7 wording (graph vs directed diagram). | **Fixed:** the reference names Theorem 5.1 only; §7.7 states 5.1 for Cayley diagrams and the consequence for Cayley graphs. (Astra could not open the publisher's full text; we read the PDF of the paper, pp. 102–103.) |
| G3 | Connectedness of `gpGraph` is not restated in Check.lean. | **Answered:** it follows from `theorem9_even` (a Hamiltonian path exists); not added in a docs-only release. |
| G4 | `FTGP.fact_kz` is a global instance. | **Answered:** it is a `Prop`-valued `Fact` proved by `smul_zero`; harmless. Will be scoped in the next Lean release. |
| G13 | Unused `hm` in `aw_count`; qualified/unqualified names in the displayed signature; CHANGELOG omitted lakefile.toml. | **Answered / fixed:** the unused argument stays (no Lean change in v1.4.1); the display is as in the file (inside `namespace FTGP`); lakefile.toml added to the v1.4.0 changelog entry. |

## Round 12: Astra 6.2 and Gemini 4 Neon reviews of v1.5.0 (after its publication) → v1.5.1

Reviewers, separately and read only: Astra 6.2 (on a clone; `reviews/prepub-v1.5.0-astra-6.2.md`) and Gemini 4 Neon
(no tools, delta, FTGP.lean and NOTE §9 inline; `reviews/prepub-v1.5.0-gemini-4-neon.md`). Prompt:
`reviews/prepub-v1.5.0-review-prompt.md`. **Verdicts: Astra "OK after fixes (v1.5.1)", Gemini "OK as published".**
Both found the statements faithful, the derivation of the band hypotheses in `ft_gp_odd` complete, the Lean band word
equal to §9.2's construction, `key_core` correct, and hygiene and build ok. No proof blocker.

| # | Finding | Response |
|---|---|---|
| A4, G5 | The `ft_gp_band` docstring omits the section hypothesis k² ≡ 1 (a `Fact`; e.g. m = 9, k = 2 meets the displayed arithmetic); the overview cites nonexistent `keyO`/`keyI` and writes `fullW B`. | **Deferred** to the next Lean release (v1.5.1 keeps the Lean files byte-identical to v1.5.0 so that it could be released without a rebuild); recorded in CHANGELOG. The public theorems build the `Fact` from `hk`, so nothing is unsound. |
| A6, G8, G9 | Older version paragraphs (v1.4.0, v1.3.1) read as current in CITATION.cff, .zenodo.json, README and NOTE; NOTE §7.8 mentioned only the even case; the §9 status paragraph said "one referee so far"; metadata review attributions stopped at v1.3.1. | **Fixed:** dated ("at v1.4.0 …; m odd Lean-checked since v1.5.0"), §9 status rewritten, attributions updated. The CHANGELOG entries are historical by design and stay as written. |
| A8 | §9.4 claimed exhaustive non-existence of alternating sequences for four pairs, but the released `gp_odd.py` does not distinguish exhaustion from timeout and omits (53, 23). | **Fixed:** described as development searches outside the package, not claimed as checked; nothing depends on them. |
| G10 | `ft_gp_even` duplicates `ft_gp_of_alt`; a mid-file `#print axioms` block; D_5 vs D_8 notation. | **Answered / fixed:** the duplication stays (v1.4.0 code unchanged for stability); D_5 → Dih(ℤ_5) in NOTE.md now, in `Check.lean` with the next Lean release. |
| A7 | No version-specific v1.5.0 DOI in the tag. | **Answered:** minted after tagging (10.5281/zenodo.24619136), now listed. |

## Round 13: Astra 6.2 and Gemini 4 Neon reviews of v1.6.0 (after its publication) → v1.6.1

Reviewers, separately and read only: Astra 6.2 (on a clone; `reviews/prepub-v1.6.0-astra-6.2.md`) and Gemini 4 Neon
(no tools, delta and FTGPNeg.lean inline; `reviews/prepub-v1.6.0-gemini-4-neon.md`). Prompt:
`reviews/prepub-v1.6.0-review-prompt.md`. **Verdicts: both "OK after fixes (v1.6.1)".** Both found `ft_gp_neg_even` and
`theorem9_neg_even` faithful to #339, the automorphisms and orbit counts (2 / 4 / 0) correct, the band and low paths
and the multiplicities A = 4p′, B = 2p′ + 3 balancing, the gcd argument right, hygiene and the nine-module build ok.
No blocker.

| # | Finding | Response |
|---|---|---|
| A1, G8 | README results-table row for Theorem 9 still called k² ≡ −1, m even paper only in its first cell; NOTE §12 row "the rest preliminary"; FTGP.lean module docstring. | **Fixed** in README and NOTE; the `FTGP.lean` docstring is **deferred** to the next Lean release (Lean files unchanged in v1.6.1). |
| A2, G6 | §9.7 and the FTGPNeg overview omit "> 0" in the balance condition of `assemble2` (A = B = 0 would satisfy the equality). | **Fixed** in NOTE §9.7; the FTGPNeg overview docstring is **deferred**. The Lean lemma has the hypothesis `hpos`. |
| A7, G10 | NOTE §9 / §9.7 headings and the `Check.lean` §9 heading name only k² ≡ 1; "band paths not used for m even" needs "with k² ≡ 1"; NOTE status row credits Props 9.4, 9.5 to the v1.3 Fable referee; README "form" → "generate"; FTGPNeg missing from the README module and license lists. | **Fixed** (docs); the `Check.lean` heading is **deferred**. |
| G9 | No README bullet for `FTGPNeg.lean`. | **Fixed.** |
| G12 | The v1.5.0 paragraph of CITATION.cff/.zenodo.json reads as current; Check.lean "open" → "open in general". | **Fixed** (dated); the Check.lean wording is **deferred**. |

## Round 14: Astra 6.2 and Gemini 4 Neon reviews of v1.7.0 → v1.7.1

Reviewers, separately and read only: Astra 6.2 (on a clone, with an independent re-derivation of the three cycles and
the 60 paths; `reviews/prepub-v1.7.0-astra-6.2.md`) and Gemini 4 Neon (no tools, delta inline;
`reviews/prepub-v1.7.0-gemini-4-neon.md`). **Verdicts: both "OK after fixes".** Both found `theorem9` faithful (all three
clauses, #339's conclusion), the perfect 1-factorization and the 60 paths correct (each edge on 38), `step_adj`,
`countL`, `gp_neg` and the ten-module build sound. No blocker.

| # | Finding | Response |
|---|---|---|
| A1, G1 | The `ft_gp_all` docstring says the three cases are "all vertex-transitive GP(m, k)"; GP(5, 2) is a counterexample (k² ≡ −1, m odd). | **Acknowledged; deferred** (Lean files unchanged in v1.7.1): stated correctly in NOTE and README now; docstring fixed in the next Lean release. The Lean statement is correct. |
| A7 | `Check.lean` §9 title and NOTE §9.7 heading lag. | NOTE **fixed**; `Check.lean` title **deferred**. |
| G2 | v1.6.0 paragraph of CITATION.cff/.zenodo.json in present tense. | **Fixed** (dated). |
| G3 | README results table omits `theorem9_gp_10_2`. | **Fixed.** |
| G4 | No `IsVertexTransitive (gpGraph 10 2)` in Check.lean. | **Answered:** not claimed; GP(10, 2) is vertex-transitive by Frucht–Graver–Watkins (cited). |

## Round 15: Astra 6.2 and Gemini 4 Neon reviews of v1.8.0 → v1.8.1

Reviewers, separately and read only: Astra 6.2 (on a clone; it re-enumerated the 63 pairs, re-checked all 47 paths
against the exact vertex and edge sets, and matched the 24 Lean literals to the JSON; `reviews/prepub-v1.8.0-astra-6.2.md`)
and Gemini 4 Neon (no tools, delta inline; `reviews/prepub-v1.8.0-gemini-4-neon.md`). **Verdicts: both "OK after fixes
(v1.8.1)".** Both found `ft_of_path` sound (low path, balance with A = 2(m − 2), B = 3s + 1 − 2m, positivity),
`count_sc` right, the certificates and `gp_5_2_fair` (via `gp_neg`) correct, the build clean.

| # | Finding | Response |
|---|---|---|
| A1, G3 | `verify_certs.py` accepted malformed paths (no exact vertex-set check; e.g. index 7 in m = 5). | **Fixed:** exact vertex set, `k_used ∈ {k, m − k}`, census check; tested to reject the reported false positive; all 47 published certificates pass. The Lean certificates were never affected. |
| A2 | NOTE §9 and README still called six now-certified graphs unsettled and kept the "nine graphs" account. | **Fixed** (dated / pointed to the table). |
| G6 | The certificates paragraph sits between Proposition 9.5's proof and its Status. | **Answered:** kept (it follows the proposition it uses); the Status paragraph refers to Proposition 9.5 explicitly. |
| A6 | `gp_17_4_fair` docstring claims no all-spoke Hamiltonian path exists (not proved here); the brainstorm's "endpoints are turn cells" is a restriction of its scheme. | **Deferred** (Lean docstring) to the next Lean release; noted in CHANGELOG. Astra's separate exhaustive check confirms the negative for m = 17. |
| A7, G7, G8 | `FTGPCert.lean` header points to `code/gp/certify.py`; development path in `certify.py`; `FTGP102.lean` is 123 lines. | Line counts and `search/README.md` **fixed**; the Lean header is **deferred**. |

## Round 16: Astra 6.2 and Gemini 4 Neon reviews of v1.10.0 (after its publication) → v1.10.1

Astra 6.2 (read-only, with the clone; `reviews/v1.10.0-astra-6.2.md`) and Gemini 4 Neon (no tools, delta inline;
`reviews/v1.10.0-gemini-4-neon.md`). **Verdicts: Astra "OK after fixes (v1.10.1)", Gemini "OK as published".** Both
found `prop9_4`/`prop9_6` faithful to Propositions 9.4/9.6 with #339's conclusion verbatim, the generic reduction
(`nodup_of_all`, `ft_of_ylist`, `ft_of_zlist`, `sc_map`, the superadditive spoke bound) sound, the hypotheses `hm`
satisfiable for every parameter, and the non-vacuity examples real. Astra re-ran `b1y.py` and `b2x.py`.

| # | Finding | Response |
|---|---|---|
| A1 | The paper asserts exact spoke counts; Lean proves a lower bound, which is what Fair Traversal needs. | **Fixed:** proposition headings say the Fair Traversal conclusion is Lean-checked via at least (2m − 1)/3 spokes; exact counts by computer. |
| A5 | Stale status summaries (§9, §9.4 lattice paragraph, §11, README tables, build list, BUILD-LOG description). | **Fixed.** |
| A6 | `FTGPFam.lean` has 820 lines, not 817. | **Fixed.** |
| G3 | `prop9_6` fixes one representative k; a form for every k ≡ −a/2 would mirror `theorem9_even`. | **Deferred to v1.11.0** (Lean change; mathematically equivalent since `gpGraph` reads k only in ZMod m). |
| G6 | Add a non-vacuity example for the a ≡ 3 (mod 4) branch, GP(53, 23). | **Deferred to v1.11.0** (Lean change). |
| G7 | Make the tactic macros local. | **Answered:** they are scoped by `set_option hygiene false in`; renaming deferred. |
| G8.1 | Note that a = 1, 3 are covered elsewhere. | **Fixed** (Proposition 9.6). |
| G8.2 | Theorem 9.9 vs Proposition 9.9 numbering. | **Answered:** kept (theorem and proposition counters are separate in §9.4); no change to avoid breaking citations. |

## Round 17: Astra 6.2 and Gemini 4 Neon reviews of v1.11.0 → v1.11.1

Astra 6.2 (read-only with the clone; expanded the committed block lists at s = 0, 1, 2 in all 24 classes and matched
them to the crossing-rule paths; `reviews/v1.11.0-astra-6.2.md`) and Gemini 4 Neon (no tools, delta inline;
`reviews/v1.11.0-gemini-4-neon.md`). **Verdicts: both "OK after fixes (v1.11.1)".** No soundness blocker: the generator
is outside the trusted base (every generated proof goes through `ft_of_zlist`), the class splits, the a = 1 case and
the per-class shifts cover every admissible a, and the build reports only the standard axioms.

| # | Finding | Response |
|---|---|---|
| G1a | Only b·k ≡ −a is accepted; canonical graphs such as GP(25, 7) (4·7 ≡ +3) are not directly instantiable. | **Fixed:** `family_b*` take b·k ≡ ±a (via `FTGP102.gp_neg`); `prop9_6''` for b = 2. |
| A1, G5a | "Propositions 9.7–9.10 are Lean-checked" overstates: the propositions also give exact spoke counts. | **Fixed:** "their Fair Traversal conclusions are Lean-checked"; exact counts by computer. |
| A1 | Stale status lines (NOTE §9, §9.4, §11; README). | **Fixed.** |
| A3 | Non-vacuity examples for the wrappers. | **Fixed:** GP(25, 7), GP(61, 11), GP(73, 27), GP(109, 33), GP(53, 23). |
| A4 | README implies one uninterrupted build of 37 targets; "within ~6 GB" too low. | **Fixed** (parts 1–4 of BUILD-LOG; 6.0–7.3 GB). |
| A5 | Provenance: the driver rechecks 12 values from the shift; the b = 4 modules lack heartbeat options. | **Fixed** (CHANGELOG). |
| G (minor) | A `family_b2` wrapper and argument-style uniformity. | **Deferred.** |


## Round 19: Astra 6.2 and Gemini 4 Neon reviews of the v1.13.0 delta (before release)

Astra 6.2 (read-only with the clone; re-ran `checkc1.py 4 24 201` and `checkrules.py 16 200`, both exit 0;
`reviews/v1.13.0-astra-6.2.md`) and Gemini 4 Neon (no tools, delta inline; `reviews/v1.13.0-gemini-4-neon.md`),
independently. **Verdicts: both "OK after fixes"**, applied before release. Both: `family_b16_core`/`family_b16` have
the right hypotheses, the split covers every odd a (a = 1 via `prop9_4`, class 1 from a = 33), the conclusion is
#339's `FairFamily`, no `sorry`, standard axioms; `checkc1.py` is independent of the search.

| # | Finding | Response |
|---|---|---|
| A1, G1 | Status row: (15, 16), (17, 16) of Theorem 9.9 (a = b ± 1) are now Lean-checked via `family_b16`. | **Fixed.** |
| A2 | The proof of Theorem 9.11 said `checkrules.py` identifies the Lean list with the rule; it does not compare them. | **Fixed:** the proof now says the Lean conclusion does not depend on how the list was obtained, and that `checkrules.py` independently rebuilds the rule's path (disjointness, exact spoke count). |
| A3, G3 | Remark 9.12 "every even b ≤ 100" omits b ≥ 4 and the finite a-ranges. | **Fixed** in NOTE (header, status row, Remark), README, CITATION.cff, .zenodo.json: even 4 ≤ b ≤ 100, a ≥ 3, a ≤ 401 (b ≤ 60) resp. 801. |
| A4, G2 | `family_b16` docstring lacks "every odd a"; the examples' docstring says "canonical k < m/2" but GP(265, 182) is the other sign. | **Fixed** (docstrings only; `Check.lean` rebuilt, BUILD-LOG part 7). |
| G4 | Remark 9.12 blurs what the two checks verify. | **Fixed:** (i) `checkc1.py` (independent builder: Hamiltonian path, disjoint R, spokes) for 4 ≤ b ≤ 40; (ii) `sweep.sh` (anneal.c's evaluator) for 4 ≤ b ≤ 100. |
| A3, G5 | `c1rules.py` docstring said b ≥ 12. | **Fixed** (checked for 4 ≤ b ≤ 100). |
| A5 | `checkc1.py` with an odd B1 would test odd b. | **Fixed:** starts at the first even b ≥ B1. |

## Round 20: Astra 6.2 referee of the proofs of Theorem 9.12, Gemini 4 Neon review of the v1.14.0 delta (before release)

Astra 6.2 refereed Fable's two proofs (read only, by hand and by re-running the checkers;
`reviews/gp-uniform-astra-6.2-{AB,CD}.md`): **both CORRECT AFTER FIXES**; the fixes are applied as marked errata in
`reviews/gp-uniform-fable-proof-{AB,CD}.md`. Gemini 4 Neon reviewed the v1.14.0 delta (no tools, delta and the new
files inline; `reviews/v1.14.0-gemini-4-neon.md`): **OK after fixes**; it re-derived the statement, the block counts
(including s = 0, b = 4, 6), the checkers and the metadata, and found:

| # | Finding | Response |
|---|---|---|
| G1 | NOTE proof outline: in (A), v = ⌊(j − 1)/b⌋ (rows j = vb + r, 1 ≤ r ≤ b), not ⌊j/b⌋. | **Fixed.** |
| G2 | (D): "before end corrections" is wrong; the rule already contains the shift h(x) between the two ends. | **Fixed:** erratum 5 in the CD proof file, its §4 wording, and the NOTE outline ("except for a few listed cells next to the ends"). The tables (machine-checked) are unchanged. |
| G3 | CD proof file, erratum 4 text clobbered by a find-and-replace. | **Fixed.** |
| G4 | Reduction paragraph: state the conditions for σ (non-flanking cells of each gap) and τ (p, q not flanking a rim run, even sub-intervals). | **Fixed.** |
| G5 | x is the rim position after deleting R₀ only; regular groups are per interior unit (n in C2, D0; n − 1 in C0, D2). | **Fixed.** |
| G6 | "Exposition only" understates Astra's fixes. | **Fixed:** NOTE, README and the proof files list the fixes and say that the rules and paths are unchanged. |
| G7 | Stale docstrings (`c1rules.py`, `fableAB.py`, `fableCD.py`). | **Fixed.** |

## Round 21: Astra 6.2 and Gemini 4 Neon reviews of the v1.15.0 delta (before release)

Astra 6.2 (read only, in the release clone; re-ran `leanAB.py 6 4` and compared the lists with `fableAB.py`:
70/70) and Gemini 4 Neon (no tools, full delta inline): **both OK AFTER FIXES** (`reviews/v1.15.0-astra-6.2.md`,
`reviews/v1.15.0-gemini-4-neon.md`). Neither found a problem in the Lean statements or proofs.

| # | Finding | Response |
|---|---|---|
| A1 | Lean proves at least m − a spokes; Theorem 9.12 states exactly m − a. | **Fixed:** NOTE, README, CHANGELOG, CITATION, .zenodo say Lean checks the path, the lower bound and Fair Traversal. |
| A2 | Stale "a = b ± 1, b ≥ 12 paper only" statements for Theorem 9.9; "every even b" without ≥ 4. | **Fixed** (NOTE §9.4 three places, README not-formalised list, module paragraph). |
| A3 | Zenodo publication_date 28 Nov vs 29 Nov elsewhere. | **Fixed** (2026-11-29). |
| A4 | "differs by k = ±Λ exactly" is false for representatives in [0, m). | **Fixed:** "±Λ ≡ ±k modulo m". |
| A5 | `leanAB.py` passes vacuously under `python3 -O`. | **Fixed:** exits when `__debug__` is false. |
| G1 | `seqbuild.sh` lists modules explicitly. | **Fixed:** FTGPUnifA, FTGPUnifB added before Check. |
| G2 | `family_b14` docstring still calls (15, 14) computer-checked; implicit import. | **Fixed:** docstring points to `family_unifA` (signature unchanged); explicit `import FTGPUnifA`. |
| G3 | `stpA`/`stpB` macros leak to importers. | **Fixed:** `local macro`. |
| G4 | Letter n reused for column counts; build time. | **Fixed** (2c + 1, about 35 s). |
| G5 | Advice for (C), (D). | Recorded for the next version (shared base module, period-4 super-band lemmas, leanCD.py first). |

## Round 22: Astra 6.2 and Gemini 4 Neon reviews of the v1.16.0 delta (before release)

Astra 6.2 (read only, in the release clone; re-ran `leanCD.py 6 4`: 126/126, and compared the ordered spoke
positions of the Lean lists with the paper blocks of `fableCD.py`: all 126 match, including the exact spoke count)
and Gemini 4 Neon (no tools, the three new modules, `leanCD.py` and the doc diff inline): **both OK AFTER FIXES**
(`reviews/v1.16.0-astra-6.2.md`, `reviews/v1.16.0-gemini-4-neon.md`). Neither found a problem in the Lean statements
or proofs.

| # | Finding | Response |
|---|---|---|
| A1 | "Theorem 9.12 Lean-checked in full" overstates: Lean proves ≥ (2m − 1)/3 spokes, the paper states exactly m − a − 4n. | **Fixed:** NOTE (header, theorem heading, not-formalised list), README, CHANGELOG, CITATION, .zenodo and the `Check.lean` docstring now say the *Fair Traversal conclusion* is Lean-checked for all four classes, with the exact count the paper's. |
| A2 | Module headers call [M, m) "R"; in the paper R also contains the D cells. | **Fixed:** "R₀ = [M, m), the outer run; the D cells of R are handled inside the blocks and end pieces" (`FTGPUnifC/D.lean`, NOTE). |
| A3 | k ≡ Λ / −Λ holds for the representative with bk ≡ −a. | **Fixed** (NOTE: the other sign via `gp_neg`). |
| A4 | Present-tense "(C), (D) remain paper proofs" in the v1.15.0 and v1.14.0 history. | **Fixed:** dated ("at v1.15.0 …"; "at v1.14.0 not Lean-checked …") in NOTE, README, CITATION, .zenodo. |
| A5 | D2 outline omits the 2-cell and 1-cell connectors. | **Fixed** (`FTGPUnifD.lean` header, NOTE). |
| G1 | README attributes all of Theorem 9.12 to `family_unifCD`. | **Fixed:** `family_unifA`, `family_unifB`, `family_unifCD`, combined in `family_unif`. |
| G2 | `zig`, `zigD`, `zevD` are from `FTGPUnifA/B`, not `FTGPUnifG`. | **Fixed** (NOTE). |
| G3 | Example docstring mixes the paper's s and the Lean s. | **Fixed:** the examples give a explicitly (a = 2·2·10 + 1, a = 2·2·4 − 1). |
| G4 | Unused `scN_lit`, `c2_aL`; alias `zevD_mem'`. | **Fixed:** removed (`zevD_mem` used directly). |
| G5 | The (C), (D) block separates `family_unifB` from its examples. | **Fixed:** moved after the (A), (B) examples. |
| G6 | Add one wrapper for all of Theorem 9.12. | **Done:** `family_unif` (b ≥ 4 even, a ≥ 3, a ≡ ±1 (mod b), bk ≡ ±a), dispatching on a mod 2b, with one example per class. |
| G7 | Optional: `let` for repeated tails in `GCt_chain`/`GDt_chain`; `all_goals try stp*`. | Not changed (style only; the build is stable). |

## Round 23: Astra 6.2 and Gemini 4 Neon reviews of the v1.17.0 delta (before release)

Astra 6.2 (read only, in the release clone; re-ran `checkrules.py 18 101`: 33/33, expanded `FTGPB18c7.lean` at
s = 0, 1, 2 against the class-7 rule, and ran `astra_eft_refcheck.check` over the full range: 54 E, 54 F, 27 T1,
18 T2 matches) and Gemini 4 Neon (no tools, the doc diff and `Check.lean` inline): **both READY AFTER FIXES**
(`reviews/v1.17.0-astra-6.2.md`, `reviews/v1.17.0-gemini-4-neon.md`). Neither found a problem in the Lean statements
or proofs (no `sorry`, no new axiom; all 17 new examples have the stated modulus and sign). In the same round the
domino families (J), (K), Conjecture 9.14 in the reviewed draft, received a paper proof (Fable 5.2, refereed by Astra
6.2: CORRECT AFTER FIXES) and are now Theorem 9.14 (paper proof, not Lean-checked).

| # | Finding | Response |
|---|---|---|
| A1 | The listed ends need a sign choice: with bk ≡ +a (e.g. (11, 8), k = 117) the E ends give no Hamiltonian path. | **Fixed:** Theorems 9.13 and 9.14 use x(i, j) = i + jk₀ with k₀ ∈ {k, −k}, bk₀ ≡ −a (NOTE, CHANGELOG); the Lean conclusions already cover both signs. |
| A2 | Conjecture 9.14 (J) fails at b = 2 ((5, 2): the end (−3, 5) lies in R₀); the a = 3 exception of (K) is missing from the summaries. | **Fixed:** b ≥ 8 (now Theorem 9.14) and the (K) exception a = 3, b ≡ 8 (mod 12) in NOTE, README, CHANGELOG, CITATION, .zenodo. |
| A3 | Summaries overstate what Lean proves for Theorem 9.13; README should say E, F need even b. | **Fixed:** "its Fair Traversal conclusion Lean-checked (a path with ≥ (2m − 1)/3 spokes); the exact count m − a and the row rule are the paper's" in the NOTE header, status row, §11, README, CHANGELOG, CITATION, .zenodo; README says b even. |
| A4 | Abstracts say 19 of 20 classes for b = 22; "a ≤ 401" should be 3 ≤ a ≤ 401 (the checker skips a = 1; the b = 20, c = 1 rule fails there). | **Fixed:** all 20 classes of b = 22 (182 instances) in CITATION and .zenodo; "3 ≤ a ≤ 401" with the a = 1 remark (Proposition 9.4) in NOTE and CHANGELOG. |
| A5 | The proof outline gives the T1 order for T2. | **Fixed:** separate clauses (T1: X, F, defect, B_{b−2}, band 0, loops; T2: B_h, band 0, B_{b−2}, defect, F, X, loops), following §6 of the proof. |
| A6 | `protoE.py` does not compare with the rule path; the prototypes should fail loudly; the refcheck default runs a subset. | **Fixed:** `protoE.py` now compares with the independently built rule path (`dec.py`, `gen2/ftpath.py`) for b ≤ 40; all three exit 1 on a mismatch; re-run: E 60/60 compared, F 60, T 75, 0 bad. `astra_eft_refcheck.py full` runs the whole range (54/54/27/18, all equal); NOTE says the default is a sample. |
| A7 | Scope of the scans: `empty.out` is even 6 ≤ b ≤ 40 with ends in |i| ≤ 3, |j| ≤ b + 4; "few when 4 | b" should be counts. | **Fixed:** NOTE ("finds within that window exactly"; 74 of 84 classes for b ≡ 2 (mod 4), 34 of 72 for 4 | b, two values per class) and `run18/README.md`. |
| A8 | `run18/README.md` says run from `run18`, but `merge.py` works from `gen3`; class 7 uses `found3_b18_a7.txt`; module headers of classes 7, 25, 31 should credit `anneal3.c`. | **Fixed:** README gives the working directories and the class-7 replacement step; the three module headers are corrected separately (generated-header text only). |
| A9 | README build instructions say 6–7.5 GB per module; `FTGPB18c25` needs 9.16 GB. | **Fixed:** "about 6–9.2 GB of memory each, FTGPB18c25 9.16 GB". |
| G1 | CITATION and .zenodo say 19 of 20 classes of b = 22. | **Fixed** (as A4). |
| G2 | Conjecture 9.14 has no lower bound on b; (J) fails at b = 2. | **Fixed** (as A2: b ≥ 8). |
| G3 | The a = 3 exception of (K) is missing from the summaries. | **Fixed** (as A2). |
| G4 | `.zenodo.json` replaces the v1.15.0 DOI instead of appending. | Kept: as in v1.16.0 and earlier releases, `isNewVersionOf` names only the immediate predecessor (v1.16.0, 10.5281/zenodo.24639933); all versions are linked through the concept DOI 10.5281/zenodo.24605477. |
| G5 | Distinguish what Lean checks from the paper for Theorem 9.13 in the summaries. | **Fixed** (as A3). |
| G6 | Redundant `(hb : 4 ≤ b)` next to `(hb8 : 8 ≤ b)` in `family_unifE`. | Kept: style; harmless (no Lean file changed after the build). |
| G7 | Stale memory estimate in the README build instructions. | **Fixed** (as A9). |
| G8 | Theorem 9.13 and Conjecture 9.14 do not state the domain of a; s undefined in (K); the two "sides" of the interpretation overlap and 3a ≡ −3 has three branches; "(T2) is false for b = 6" can be misread. | **Fixed:** "a ≥ 1 odd in one of the classes (so a ≥ 3)"; (K) a = 2sb + 3; the interpretation lists the classes a ≡ b ± 1, b ± 3 and the (T1), (T2) classes (T2 as one solution of 3a ≡ −3); "the (T2) rule fails for b = 6 (Fair Traversal holds there by Theorem 9.9)". |

## Round 24: Astra 6.2 and Gemini 4 Neon reviews of the v1.18.0 delta (before release)

Astra 6.2 (read only, in the release clone; re-ran all 90 J and 72 K spec comparisons, matched the generated
parameter and path definitions against the eight Lean files, no Lake build) and Gemini 4 Neon (no tools; checked the
ranges, the eight examples and the counts by hand): **both READY AFTER FIXES** (`reviews/v1.18.0-astra-6.2.md`,
`reviews/v1.18.0-gemini-4-neon.md`). Neither found a problem in the Lean statements or proofs (no `sorry`, no new
axiom, both signs covered, K requires 3 < a). Every fix below is in comments, docs or scripts; no Lean statement changed.

| # | Finding | Response |
|---|---|---|
| A1 | "false for b ≡ 8 (mod 12)" in the (K) section of `Check.lean` reads as a counterexample to Fair Traversal (GP(73, 27), a = 3, b = 8, is Lean-checked); the summaries say "a = 3 paper only" without the residue. | **Fixed:** "the prescribed (K) ends fail at a = 3", with GP(73, 27) / `family_unifT1` as the witness that Fair Traversal holds, and "paper proof for b ≢ 8 (mod 12)", in the `Check.lean` comment, `mkcheckK.py`, NOTE (header, status row, (K) bullet, §11), README, CHANGELOG, CITATION, .zenodo, BUILD-LOG. |
| A2 | `specK.py` exits 0 on a failed path check or a mismatch, and counts the instance. | **Fixed:** both now `sys.exit` with a message (nonzero), as `specJ.py`; an instance is counted only after both checks. Re-run: 20 + 20 + 16 + 16 = 72, exit 0. |
| A3 | The b ≥ 20 open case omits Proposition 9.4 (a = 1, every even b; e.g. GP(401, 20)). | **Fixed:** "except through Proposition 9.4 (a = 1) and the uniform families for a ≥ 3" in NOTE §9.4, README, CHANGELOG, CITATION, .zenodo. |
| A4 | The K module headers say s ≤ 4 in the Lean parameter (tested: Lean s = 0..3); J and K headers point to scratchpad paths. | **Fixed** (docstrings of `FTGPUnifJ8/J10/J14/J16.lean`, `FTGPUnifK8/K10/K14/K16.lean`): both ranges stated, paths `code/gp/gen3/unif/leanJK/`. |
| A5 | K modules label `Ap` as (a − 3)/2 but a = 2 Ap + 5; `subK` mutates `gen.AOFF`, so J8 after K8 in one process differs. | **Fixed:** docstring (a − 5)/2 in the four K modules; `gen.py` emits it from the offset, and the offset is an explicit `Sub(..., ao=)` argument (K passes 5, no global mutation). Regenerated J8 after K8 in one process: identical to a fresh run; K8, K16 differ from the previous output only in that docstring. |
| A6 | `mkcheck.py`, `mkcheckK.py` emit `import Check` and redeclare theorems already in `Check`. | **Fixed:** no import lines are emitted; a comment says which section of `Check.lean` the output replaces and which four residue imports it needs. The emitted bodies equal the `Check.lean` sections. |
| A7 | README gives FTGPUnifK14 8.44 GB; the build log has 8.40 GB. | **Fixed.** |
| G1 | "a = 3 paper only" omits b ≢ 8 (mod 12) (status row, §11, README); the status row omits what Lean checks; README hides the a = 3 case inside the formalised list. | **Fixed** (with A1): residue added everywhere; the status row says Lean checks a path with at least (2m − 1)/3 spokes, the exact count and the rule are the paper's; README lists "Theorem 9.14 (K) at a = 3" as its own item under "Not formalised". |
| G2 | K14 memory figure (8.44 vs 8.40 GB). | **Fixed** (as A7). |
| G3 | "s = 0" for (K) means a = 3 in `specK.py` (a = 2sb + 3) but a = 2b + 3 in Lean (a = 2(s + 1)b + 3). | **Fixed:** CHANGELOG, BUILD-LOG and NOTE now say "a = 3 (s = 0 in a = 2sb + 3 of `specK.py`)" and "a = 3 module". |
| G4 | b ≥ 20 summary should mention Proposition 9.4 and "(K) for a > 3"; CHANGELOG "Lean bullet" should be plural. | **Fixed** (with A3); CHANGELOG: "heading and the (J), (K) Lean bullets". |

Lean files changed (comments and docstrings only, to be rebuilt): `Check.lean` (the (J) and (K) section headings, the
a = 3 sentence), `FTGPUnifJ8.lean`, `FTGPUnifJ10.lean`, `FTGPUnifJ14.lean`, `FTGPUnifJ16.lean` (header),
`FTGPUnifK8.lean`, `FTGPUnifK10.lean`, `FTGPUnifK14.lean`, `FTGPUnifK16.lean` (header, `Ap` docstring).
