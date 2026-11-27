# Review responses

Two rounds of review. Every finding is listed with what we did. Full review texts, and the prompts that produced them, are in `reviews/`, unedited.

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
