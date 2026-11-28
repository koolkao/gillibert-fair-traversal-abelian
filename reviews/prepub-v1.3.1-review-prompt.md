# Independent pre-publication review: release delta v1.3.0 -> v1.3.1 of gillibert-fair-traversal-abelian

You are a skeptical referee. The repository clone is at /private/tmp/claude-501/-Users-mingkao-dev-lefttosolve/97809adc-a055-42f5-b888-aeef55a036a3/scratchpad/v131 (git; compare with `git -C /private/tmp/claude-501/-Users-mingkao-dev-lefttosolve/97809adc-a055-42f5-b888-aeef55a036a3/scratchpad/v131 diff v1.3.0 HEAD`,
and note that the working tree may have uncommitted doc edits: also run `git -C /private/tmp/claude-501/-Users-mingkao-dev-lefttosolve/97809adc-a055-42f5-b888-aeef55a036a3/scratchpad/v131 status` / `git diff`).
A fresh-clone build log is /private/tmp/claude-501/-Users-mingkao-dev-lefttosolve/97809adc-a055-42f5-b888-aeef55a036a3/scratchpad/v131/BUILD-LOG.txt (Lean v4.33.1, Mathlib 0df444a, the Left to Solve CI pin).
Do NOT modify any file. Read, then report. v1.3.0 is public (github.com/koolkao/gillibert-fair-traversal-abelian,
Zenodo 10.5281/zenodo.24614389); v1.3.1 is NOT public yet.

What v1.3.1 adds: a Lean proof of Theorem 8 (NOTE.md section 8; Fair Traversal for Cayley graphs of
Gamma(A,k,z) = A u A tau, tau a tau^-1 = ka, tau^2 = z, k^2 = 1 mod exp A, kz = z, under condition (O)):
- FTPower.lean (new, 1,522 lines, imports FTDihedral.lean). Main theorems FTDih.ft_pow, FTDih.main_pow_cayley,
  FTDih.main_semidihedral_cayley, FTDih.main_modular_cayley, FTDih.pw_relations.
- Check.lean section 8 (new): #339-form restatements, elaborator type check, rfl checks of the multiplication and
  inverse of FTDih.Pw, and a decide check of the SD_32 model's presentation.
- NOTE.md section 8.8 (new), status tables, section 11 and credits; README.md, CHANGELOG.md (new), CITATION.cff,
  .zenodo.json, BUILD-LOG.txt, lakefile.toml.
Theorem 9 (generalized Petersen graphs, NOTE.md section 9) is unchanged and must remain labelled preliminary and
paper only.

Questions. Answer each one, citing file and line.
1. **Faithfulness of statements.** Does FTDih.main_pow_cayley (and Check.lean main_339_with_pow_labelling) express
   Theorem 8 of NOTE.md section 8 faithfully? Is the Lean (O) hypothesis "exists eps = +-1, forall a, Odd (addOrderOf a)
   -> k * a = eps * a" equivalent to the paper's (O) "k = +-1 modulo the odd part of exp A"? Is FTDih.Pw A k z (data
   A x Bool, the multiplication in FTPower.lean's PwGroup section) really Gamma(A, k, z), and is its Group instance
   only used under the stated hypotheses? Is the conclusion #339's conclusion word for word (compare with the #339
   statement quoted in Check.lean's header)? Are the semidihedral/modular models (k = 2^(n+1) -+ 1 on ZMod 2^(n+2))
   the groups claimed?
2. **Vacuity and junk values.** Could any hypothesis be unsatisfiable or make the statement trivially true? Is the
   labelling hypothesis (G.Adj u v <-> (e u)^-1 * e v in S, any Finset S) sensible for an arbitrary S (loops,
   asymmetry)? Do the non-vacuity checks suffice?
3. **Soundness hygiene.** Search for sorry, admit, axiom, native_decide, implemented_by, extern, unsafe, opaque,
   csimp, macros or notation shadowing Mathlib names in FTPower.lean and Check.lean. Check the #print axioms lines in
   BUILD-LOG.txt.
4. **Pinned risk / build.** Does the lakefile build every module (defaultTargets), and does BUILD-LOG.txt show a
   from-scratch build of all seven modules with exit 0?
5. **Paper claims vs code.** List every claim in README.md, NOTE.md (esp. section 8.8, the status tables, section 11),
   CHANGELOG.md, CITATION.cff and .zenodo.json that the code does not support or that is overstated, e.g. what
   exactly is Lean-checked vs paper (Corollary 8' for abstract groups, the sharper form 8.7, Theorem 9). Check line
   counts and theorem names quoted in the docs against the files. Check version numbers and DOIs for consistency.
6. **Anything else** a referee would flag.

Output: a numbered report. For each finding, give a severity (blocker / should-fix / minor / ok) and the exact
location. End with a one-line verdict: "OK to publish", "OK after fixes" or "Do not publish".
