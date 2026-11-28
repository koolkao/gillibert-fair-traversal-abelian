# Independent post-publication review: release delta v1.3.2 -> v1.4.0 of gillibert-fair-traversal-abelian

You are a skeptical referee. The repository clone is at v140 (git; compare with `git -C v140 diff v1.3.2 v1.4.0`). Fresh-clone build log: v140/BUILD-LOG.txt (Lean v4.33.1, Mathlib 0df444a, the Left to Solve CI pin). Do NOT modify any file and do not run builds. Read, then report.

What v1.4.0 adds (just published; review it independently): a Lean proof of Theorem 9 (NOTE.md section 9,
Fair Traversal for generalized Petersen graphs GP(m,k)) in the case m >= 3 even, k^2 = 1 (mod m):
- FTGP.lean (new, 551 lines, imports FTPower.lean): `FTGP.gp m k` (GP(m,k) on ZMod m x Bool via SimpleGraph.fromRel),
  `adj_iff` (identity labelling = Cayley graph of Pw (ZMod m) k 0 with S = {rho, rho^-1, tau}), `ft_gp_of_word`
  (reduction of NOTE 9.1: a Hamiltonian word with 3 * #tau >= 2m - 1 gives the #339 conclusion), `ft_gp_even`.
- Check.lean section 9 (new): `gpGraph` written from scratch, `gpGraph_eq`, `theorem9_even`, an elaborator type check,
  `gpGraph_isVertexTransitive`, non-vacuity GP(4,1), GP(8,3).
- NOTE.md section 9.7 (new), status table, section 9 status paragraph, section 11; README.md, CHANGELOG.md, CITATION.cff,
  .zenodo.json (isNewVersionOf v1.3.2 = 10.5281/zenodo.24618651), BUILD-LOG.txt, lakefile.toml. Also: the Witte 1982
  citation (Theorem 5.1) is now marked as read (the paper was obtained).
The other cases of Theorem 9 (m odd with k^2 = 1, k^2 = -1 with m even, GP(10,2)) must remain labelled preliminary and
paper only; k^2 = -1 with m odd is open.

Questions. Answer each one, citing file and line.
1. **Faithfulness.** Is `gpGraph` / `FTGP.gp` exactly GP(m,k) (outer rim O_x O_{x+1}, inner rim I_x I_{x+k}, spokes)
   for every integer k (including k = 0, k = +-1, k = m/2, negative k) and m >= 3? Does `theorem9_even` state Theorem 9
   for m even, k^2 = 1 faithfully, with #339's conclusion word for word? Is `gpGraph_isVertexTransitive` the #339
   notion? Is the `Fact` instance construction inside `ft_gp_even` / `gpGraph_isVertexTransitive` sound (no
   instance leaking an unproved hypothesis)?
2. **Vacuity / junk values.** Could the hypotheses be unsatisfiable, or the conclusion trivial (e.g. r, k' > 0 forced,
   Hamiltonian walks really Hamiltonian)? Do the non-vacuity examples suffice?
3. **Soundness hygiene.** sorry/admit/axiom/native_decide/implemented_by/extern/unsafe/opaque/csimp, notation or
   instances shadowing Mathlib, in FTGP.lean and Check.lean section 9; the #print axioms lines in BUILD-LOG.txt.
4. **Build.** lakefile defaultTargets include FTGP; BUILD-LOG.txt is a from-scratch build of all eight modules, exit 0.
5. **Paper claims vs code.** Every claim in README.md, NOTE.md (9, 9.7, status tables, 11), CHANGELOG.md, CITATION.cff,
   .zenodo.json that the code does not support or overstates; line counts, theorem names, versions and DOIs. In
   particular: is it stated plainly which Theorem 9 cases are Lean-checked and which are paper only? Is the NOTE 9.7
   description of the proof route (alternating sequence of Lemma 8.A for m even, not the band paths) accurate?
6. **Anything else** a referee would flag (e.g. the Witte citation update in NOTE 7.7).

Output: a numbered report. For each finding, give a severity (blocker / should-fix / minor / ok) and the exact
location. End with a one-line verdict: "OK as published", "OK after fixes (v1.4.1)" or "Withdraw".
