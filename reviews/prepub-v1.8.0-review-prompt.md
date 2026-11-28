# Independent post-publication review: release delta v1.7.1 -> v1.8.0 of gillibert-fair-traversal-abelian

You are a skeptical referee. The repository clone is at v180 (git; compare with `git -C v180 diff v1.7.1 v1.8.0`; you may run python3 code/gp/verify_certs.py from code/gp). Build log: v180/BUILD-LOG.txt. Do NOT modify any file and do not run Lean builds. Read, then report.

What v1.8.0 adds (published; review it independently): in the OPEN case k^2 = -1 (mod m), m odd, Lean-checked Fair
Traversal for all 24 such GP(m,k) with m < 150. New module FTGPCert.lean (506 lines, imports FTGPNeg.lean): Boolean
adjacency `stepB`/`step_adj`, side-change count `sc` with `count_sc` (= number of spokes), generic `low_path` (1 spoke),
`countP_not_add`, and `ft_of_path` (any m >= 3 with k^2 = -1: one Hamiltonian path with 2m <= 3 sc + 1 gives #339's
conclusion via FTGPN.assemble2 with multiplicities 2(m-2) and 3s+1-2m), then 24 certificates `ft_gp_m_k` checked by
`decide`. Check.lean section 9: `gp_17_4_fair`, `gp_5_2_fair`, corrected title; FTGP102.lean: corrected `ft_gp_all`
docstring. code/gp/: gp_open_certs_lt400.{json,md} (47 of 63 pairs with m < 400 certified by explicit paths; 16 listed
as not certified), verify_certs.py, search/ scripts; reviews/gp-general-fable-brainstorm.md. NOTE 9.4 certificates
paragraph, section 11; README, CHANGELOG, CITATION.cff, .zenodo.json (isNewVersionOf v1.7.1 = 10.5281/zenodo.24622409).

Questions. Answer each one, citing file and line.
1. **Faithfulness / soundness.** Is `ft_of_path` stated and proved soundly (hypotheses, the low path, the balance
   2(A r1 + B r2) = 4(A s1 + B s2) with A = 2(m-2), B = 3s+1-2m, positivity)? Is `count_sc` right (side changes =
   spokes for adjacent consecutive vertices)? Do the certificates prove FT for GP(m, k_used) and is k_used vs k
   (GP(m,k) = GP(m,-k)) handled honestly in docs? Is `gp_5_2_fair` (via gp_neg) right?
2. **Certified table.** Does verify_certs.py check what is claimed? Is "47 of 63, all m < 157" accurate (one pair per
   graph, 2 <= k < m/2)? Are the 16 uncertified pairs listed honestly with no claim?
3. **Hygiene / build.** sorry/axiom/native_decide; maxRecDepth options (acceptable?); #print axioms; eleven modules.
4. **Paper claims vs code.** Overstatements; line counts, names, DOIs; are Props 9.4/9.5 still preliminary as
   families; is "open case remains open in general" clear?
5. **Anything else.**
Output: numbered findings with severity (blocker / should-fix / minor / ok) and location. End with one line:
"OK as published", "OK after fixes (v1.8.1)" or "Withdraw".
