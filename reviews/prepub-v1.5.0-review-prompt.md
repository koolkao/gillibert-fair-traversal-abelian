# Independent post-publication review: release delta v1.4.1 -> v1.5.0 of gillibert-fair-traversal-abelian

You are a skeptical referee. The repository clone is at v150 (git; compare with `git -C v150 diff v1.4.1 v1.5.0`). Fresh-clone build log: v150/BUILD-LOG.txt (Lean v4.33.1, Mathlib 0df444a, the Left to Solve CI pin). Do NOT modify any file and do not run builds. Read, then report.

What v1.5.0 adds (just published; review it independently): Theorem 9 (NOTE.md section 9) is now Lean-checked for
every Cayley generalized Petersen graph, i.e. every m >= 3 and k with k^2 = 1 (mod m). New in FTGP.lean (now 1,086
lines; the part after line ~555): `ft_gp_band` (the band word of NOTE 9.2: B square bands and one hexagon band,
m = (2B+3)p, 1+k = (2B+3)e, gcd(e,p)=1, p odd), `ft_gp_of_alt`, `ft_gp_odd` (m odd: d = gcd(1+k,m); d = 1 => k = 1 mod m
=> Lemma 8.A(a); else d >= 3 => bands), `ft_gp_cayley` (even/odd split). Check.lean section 9: `theorem9_odd`,
`theorem9_cayley`, an elaborator type check of `FTGP.ft_gp_cayley`, non-vacuity GP(5,1), GP(15,4) (+ VT of GP(15,4)).
NOTE.md 9.7, status tables, README, CHANGELOG, CITATION.cff, .zenodo.json (isNewVersionOf v1.4.1 = 10.5281/zenodo.24618992),
BUILD-LOG.txt. Still paper only and preliminary: k^2 = -1 with m even, GP(10,2); k^2 = -1 with m odd open.

Questions. Answer each one, citing file and line.
1. **Faithfulness.** Do `ft_gp_odd`, `ft_gp_cayley`, `theorem9_odd`, `theorem9_cayley` state Theorem 9's k^2 = 1 case
   faithfully with #339's conclusion word for word? Are the hypotheses of `ft_gp_band` derived correctly in `ft_gp_odd`
   (gcd, coprimality, oddness, d = 2B+3)?
2. **Proof route vs paper.** Does the Lean band word (sqW, hexW, fullW, the vertex lists sqL/hexL/fullL with
   EO r n = O_{r - n(1+k)}, EI r n = I_{r - n(1+k)}) match NOTE 9.2's construction? Is NOTE 9.7's description accurate?
   Is `key_core` (equal coordinates with rows in [0,d) => same row and p | n - n') correct as stated?
3. **Vacuity / junk / hygiene.** Instances (`Fact`) built only from hypotheses; no sorry/admit/axiom/native_decide etc.;
   #print axioms in BUILD-LOG.txt; the build covers all eight modules.
4. **Paper claims vs code.** Every claim in README.md, NOTE.md, CHANGELOG.md, CITATION.cff, .zenodo.json that the code
   does not support or overstates; line counts, theorem names, DOIs; is the Lean-checked vs paper-only split stated
   plainly everywhere (including older version paragraphs that might now read as current)?
5. **Anything else.**

Output: a numbered report; severity (blocker / should-fix / minor / ok) and exact location for each finding. End with
one line: "OK as published", "OK after fixes (v1.5.1)" or "Withdraw".
