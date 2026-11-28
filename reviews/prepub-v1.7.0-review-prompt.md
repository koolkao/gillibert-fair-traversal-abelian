# Independent pre-publication review: release delta v1.6.1 -> v1.7.0 (HEAD) of gillibert-fair-traversal-abelian

You are a skeptical referee. The repository clone is at v170 (git; compare with `git -C v170 diff v1.6.1 HEAD`). Fresh-clone build log: v170/BUILD-LOG.txt. Do NOT modify any file and do not run builds (you may run small python checks of the explicit lists). Read, then report.

What v1.7.0 adds (review it independently): Theorem 9 (NOTE.md section 9) is now Lean-checked in full. New module
FTGP102.lean (122 lines, imports FTGPNeg.lean): `ft_gp_10_2` for GP(10,2) via a perfect 1-factorization (three explicit
Hamiltonian cycles cyc0..cyc2; 60 rotated paths L i; Boolean adjacency stepB with `step_adj`; `decide` checks of chains,
nodup, coverage and the edge counts `countL`); `gp_neg` (gp m k = gp m k' when k' = -k mod m); `ft_gp_all` (Theorem 9 in
full: k^2 = 1 mod m; k^2 = -1 mod m with m even; m = 10 and k = +-2 mod 10). Check.lean section 9: `theorem9_gp_10_2`,
`theorem9`, elaborator type check of `ft_gp_all`; docstring fixes deferred from v1.6.1 (FTGP.lean module docstring;
FTGPNeg.lean overview "> 0"; Check.lean section 9 heading). Docs: NOTE 9.7, status tables, README, CHANGELOG, CITATION.cff,
.zenodo.json (isNewVersionOf v1.6.1 = 10.5281/zenodo.24621135), BUILD-LOG.txt, lakefile.toml.
Propositions 9.4 and 9.5 (open case k^2 = -1, m odd) must remain labelled preliminary and paper only.

Questions. Answer each one, citing file and line.
1. **Faithfulness.** Does `theorem9` state Theorem 9 faithfully (all vertex-transitive GP(m,k) except the open case,
   per Frucht-Graver-Watkins: k^2 = +-1 or (m,k) = (10, +-2)), with #339's conclusion word for word? Is the GP(10,2)
   hypothesis form ((k : ZMod m) = 2 or -2 with m = 10) right? Does `gp_neg` hold as stated?
2. **Soundness.** Are the cycles really Hamiltonian cycles of GP(10,2) whose edge sets cover every edge exactly twice
   (re-derive from the lists if you can)? Is `step_adj` sound (stepB implies adjacency)? Do `L i` (rotations by
   i % 20 + 1 of cycle i / 20) give Hamiltonian paths, and does `countL` (each E c x on exactly 38 paths) cover every
   edge (via FTGPN.edge_cases)? Any issue with `decide` (kernel reduction) or with instances?
3. **Hygiene / build.** sorry/axiom/native_decide etc.; #print axioms in BUILD-LOG.txt; all ten modules built from scratch.
4. **Paper claims vs code.** Overstated or unsupported claims; line counts, names, DOIs; "Theorem 9 Lean-checked in
   full" accurate; Props 9.4/9.5 still preliminary.
5. **Anything else.**
Output: numbered findings with severity (blocker / should-fix / minor / ok) and location. End with one line:
"OK to publish", "OK after fixes" or "Do not publish".
