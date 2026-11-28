# Independent post-publication review: release delta v1.5.2 -> v1.6.0 of gillibert-fair-traversal-abelian

You are a skeptical referee. The repository clone is at v160 (git; compare with `git -C v160 diff v1.5.2 v1.6.0`). Fresh-clone build log: v160/BUILD-LOG.txt. Do NOT modify any file and do not run builds. Read, then report.

What v1.6.0 adds (just published; review it independently): Theorem 9 (NOTE.md section 9) is now Lean-checked also for
k^2 = -1 (mod m) with m even, so Theorem 9 is Lean-checked in every case except GP(10,2). New module FTGPNeg.lean
(879 lines, imports FTGP.lean): GP(m,k) is not a Cayley graph here; the proof symmetrises over the 4m maps
act (t,p,n): (x,s) -> ((-1)^n k^p x + t, s xor p) (`aut`), edge kinds `E`, orbit counts `map_E`, `sum_E`, `weight`,
path symmetrisation `orbit_path`, two-path assembly `assemble2`, the band path `bandL` (m spokes) and low path (1 spoke),
final theorem `FTGPN.ft_gp_neg_even`. Check.lean section 9: `theorem9_neg_even`, elaborator type check,
`gpGraph_isVertexTransitive_neg`, non-vacuity GP(10,3), GP(26,5). Also two docstring fixes deferred from v1.5.1
(FTGP.lean `ft_gp_band` standing hypothesis; Check.lean Dih(Z_5)). Docs: NOTE 9.7, status tables, README, CHANGELOG,
CITATION.cff, .zenodo.json (isNewVersionOf v1.5.2 = 10.5281/zenodo.24620057), BUILD-LOG.txt, lakefile.toml.
Still paper only and preliminary: GP(10,2), Propositions 9.4 and 9.5 (two infinite families with k^2 = -1, m odd).

Questions. Answer each one, citing file and line.
1. **Faithfulness.** Does `ft_gp_neg_even` / `theorem9_neg_even` state Theorem 9's case k^2 = -1, m even faithfully
   with #339's conclusion word for word? Is `gpGraph_isVertexTransitive_neg` the #339 notion?
2. **Proof soundness and match to the paper.** Are `act`/`aut` really automorphisms for k^2 = -1 (map_E, act_adj, ginv,
   cf_inv)? Is the orbit count (2 for rim pairs, 4 for spoke pairs, 0 across) correct, and is `assemble2`'s balance
   equation the right fairness condition? Are the band path (rows {0,1}) and low path correct for m even, and the
   multiplicities A = 4p', B = 2p'+3 (m = 2p'+2) balancing? Is the derivation of 1+k = 2e, gcd(e,p) = 1 right?
   Is NOTE 9.7's description accurate?
3. **Hygiene / vacuity / build.** sorry/axiom/native_decide etc.; instances; #print axioms in BUILD-LOG.txt; all nine
   modules built from scratch.
4. **Paper claims vs code.** Every overstated or unsupported claim (README, NOTE, CHANGELOG, CITATION.cff,
   .zenodo.json); line counts, names, DOIs; is "Lean-checked except GP(10,2)" accurate, and are Props 9.4, 9.5 still
   labelled preliminary/paper only?
5. **Anything else.**
Output: numbered findings with severity (blocker / should-fix / minor / ok) and location. End with one line:
"OK as published", "OK after fixes (v1.6.1)" or "Withdraw".
