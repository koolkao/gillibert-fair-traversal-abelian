# Changelog

Zenodo concept DOI (all versions): [10.5281/zenodo.24605477](https://doi.org/10.5281/zenodo.24605477).

## v1.18.0 (29 November 2026)

- **Theorem 9.14 (J) in Lean for every even b ≥ 8 with 3 ∤ b and every s** (a = (2s + 2)b − 3, i.e. every
  a ≡ 2b − 3 (mod 2b); D = {v(0, t), v(−1, t + 1): t ≡ 2 (mod 4), 2 ≤ t ≤ b − 3}, ends by b mod 4): `FTGPUnifJ.lean`
  (generic lemmas: glue, descending block lists, rim runs `jkRunA`/`jkRunD`; hand-written) and one module per class of
  b mod 12, `FTGPUnifJ8.lean` (b = 12n + 8), `FTGPUnifJ10.lean` (12n + 10), `FTGPUnifJ14.lean` (12n + 14),
  `FTGPUnifJ16.lean` (12n + 16), with `FTGPU.ft_unifJ8`, `ft_unifJ10`, `ft_unifJ14`, `ft_unifJ16`; symbolic in (n, s), no
  `decide`. Generated from block descriptions of the rule path (`code/gp/gen3/unif/leanJK/`: `gen.py`, `mkJ.py`,
  `specJ.py`, `dsl.py`, `rule.py`, `specK.py`, `mkK.py`, `mkcheck.py`, `mkcheckK.py`, `inv.py`, README; `python3 specJ.py`: the specs equal the rule path for every admissible
  b ≤ 60, s ≤ 4, 90 instances) and simplified by hand in a few proof terms. `Check.lean` `family_unifJ8_core` …
  `family_unifJ16_core`, `family_unifJ_core`, `family_unifJ` (both signs) and examples GP(233, 144), GP(389, 274),
  GP(821, 526), GP(1097, 341); axioms propext, Classical.choice, Quot.sound. Lean checks a Hamiltonian path with at
  least (2m − 1)/3 spokes and Fair Traversal; the exact spoke count is the paper's. Builds 5.90–8.36 GB, 16–97 s per
  module, `Check` 7.03 GB / 44 s; a single-file version peaked at 11.9 GB, hence the split into four modules.
- **Theorem 9.14 (K) in Lean for every a ≡ 3 (mod 2b) with a > 3** (a = 2(s + 1)b + 3; b even, b ≥ 8, 3 ∤ b):
  `FTGPUnifK8.lean`, `FTGPUnifK10.lean`, `FTGPUnifK14.lean`, `FTGPUnifK16.lean` (each importing `FTGPUnifJ`;
  `FTGPU.ft_unifK8`, `ft_unifK10`, `ft_unifK14`, `ft_unifK16`), same pipeline (`specK.py`, `mkK.py`; `python3 specK.py
  K<r> <r>`: 72 instances, b ≤ 60, 0 mismatches). `Check.lean` `family_unifK8_core` … `family_unifK16_core`,
  `family_unifK_core`, `family_unifK` (both signs; b even, 3 ∤ b, 8 ≤ b, a % 2b = 3, 3 < a) with four examples; axioms
  standard. Builds 7.89–8.40 GB, 47–74 s per module, `Check` 7.14 GB / 32 s. **a = 3 is not in Lean**: for b ≡ 8 (mod 12) the
  prescribed ends fail (not a counterexample: GP(73, 27) is `family_unifT1`); for the other residues the paper proof
  covers it and the specs match the rule path at a = 3 (s = 0 in a = 2sb + 3 of `specK.py`, not the Lean s), but the
  generated atoms then have negative coefficients (restart point: a separate a = 3 module, `mkK.py` passing `ao = 1`).
- Headline: **Theorem 9.14 Lean-checked ((J) all a; (K) all a > 3)**.
- **Fair Traversal work in this repository is winding down after this release.** NOTE §9.4 now ends with "Open cases
  and next steps": b = 20 class 31 has no rule; b ≥ 20 is not in Lean except through Proposition 9.4 (a = 1) and the uniform families; b = 24 is a
  partial search, unchecked (`anneal3` hits for 14 of 16 classes, `code/gp/gen3/run18/found3_b24.txt`, new; not
  checked by `checkrules.py`); (K) at a = 3 in Lean.
- NOTE: header, status row, Theorem 9.14 (heading and the (J), (K) Lean bullets), §9.4 open cases, §11; README; `run18/README.md`. Review round 24 (Astra 6.2, Gemini 4 Neon: both ready after fixes,
  applied; `reviews/v1.18.0-{astra-6.2,gemini-4-neon}.md`, `REVIEW-RESPONSES.md`). BUILD-LOG part 11; `seqbuild.sh`, lakefile. isNewVersionOf v1.17.0 (10.5281/zenodo.24641895).

## v1.17.0 (29 November 2026), doi:10.5281/zenodo.24641895

- **Theorem 9.11 for b = 18 in Lean, every odd a with 3 ∤ a** (all 12 classes of a mod 36, no exclusions): 12 generated
  modules `FTGPB18c{1,5,7,11,13,17,19,23,25,29,31,35}.lean`, `Check.lean` `family_b18_core`, `family_b18` (both signs)
  and examples GP(373, 269) (a = 7), GP(949, 684), GP(1285, 498). Rules `code/gp/gen3/rules_b18.txt`; the classes 7, 25,
  31, which the v1.12–v1.16 anneals could not solve, were found with a new *unit* ansatz (`code/gp/gen3/run18/anneal3.c`:
  a unit is U(e, t) = {v(e, t), v(−1 − e, t + 1)} or its mirror {v(−1 − e, t), v(e, t + 1)}, e ∈ {0, 1, 2}, the shape of
  the (C)/(D) units of Theorem 9.12). Class 7 uses a rule annealed with a = 7 in the instance set (the first rule failed
  the Lean generator at shift 0: a negative block-count coefficient). `checkrules.py 18 401`: 12 classes, 133
  instances, 0 failures. Builds 6.69–9.16 GB (c25), 84–333 s per module.
- **Theorem 9.13 (new; paper proof, Fair Traversal conclusion Lean-checked)**: row-only rules (D = ∅) for four more families, b even:
  (E) a ≡ b + 3 (mod 2b), 3 ∤ b, b ≥ 8, ends (−2, b − 1), (−1, 1); (F) a ≡ b − 3 (mod 2b), 3 ∤ b, b ≥ 8 (incl.
  a = b − 3), ends (−2, 2), (−1, 1); (T1) b ≡ 2 (mod 6), b ≥ 8, a ≡ c = (b + 1)/3 (mod 2b), ends (−2, b − c), (−1, c);
  (T2) b ≡ 0 (mod 6), b ≥ 18, c = (b − 3)/3 coprime to b, a ≡ c (mod 2b), ends (−2, b − c − 1), (−1, c + 1) (the (T2) rule fails for
  b = 6: b = 6, a = 13, m = 205, k = 32 has a separate 38-cycle). Proof by Fable 5.2 (closed parity formula, Lemma 1;
  all bands zigzag with one defect column; the path is forced), refereed by Astra 6.2: CORRECT AFTER FIXES, five
  errata applied (`reviews/gp-uniform-fable-proof-EFT.md`, `gp-uniform-fable-prompt-EFT.md`,
  `gp-uniform-astra-6.2-EFT.md`; Astra's script `code/gp/gen3/unif/astra_eft_refcheck.py`: path = §6 lists for every
  admissible 8 ≤ b ≤ 60, s ≤ 2). Lean: `FTGPUnifE.lean` (`FTGPU.ft_unifE2`, `ft_unifE4`), `FTGPUnifF.lean`
  (`ft_unifF2`, `ft_unifF4`, `ft_unifF_core`), `FTGPUnifT.lean` (`ft_unifT1`, `ft_unifT2a`, `ft_unifT2b`), hand-written,
  symbolic in (b-parameter, s), no `decide`; `Check.lean` `family_unifE`, `family_unifF`, `family_unifT1`,
  `family_unifT2` (with `_core` forms, both signs) and examples; Lean checks a Hamiltonian path with at least (2m − 1)/3
  spokes and Fair Traversal, the exact count m − a and the identification with the row rule are the paper's. Coordinates
  use k₀ ∈ {k, −k} with bk₀ ≡ −a (mod m). Computer checks before the proof: every admissible
  b ≤ 100, a ≤ 601, 0 failures (`run18/sweep3.sh`, `sweepr.sh`); Python prototypes `code/gp/gen3/unif/protoE.py`,
  `protoF.py`, `protoT.py` (with helpers `ext.py`, `dec.py`; each compares with the independently built rule path and
  exits nonzero on a mismatch).
- **Theorem 9.14 (new; paper proof, not Lean-checked)**: domino families (J) a ≡ 2b − 3 and (K) a ≡ 3 (mod 2b), every
  even b ≥ 8 with 3 ∤ b, except a = 3 in (K) when b ≡ 8 (mod 12). Proof by Fable 5.2, refereed by Astra 6.2: CORRECT
  AFTER FIXES, five errata applied, including the case a = 3 of (K) (`reviews/gp-uniform-fable-proof-JK.md`,
  `gp-uniform-fable-prompt-JK.md`, `gp-uniform-astra-6.2-JK.md`; copies in `code/gp/gen3/unif/`); Astra's check: 103
  paths, all 13 admissible a = 3 cases, 1,922,198 vertex positions matched. Computer check before the proof: every
  b ≤ 100, a ≤ 601 (`run18/sweepU.sh`, `sweepK.sh`).
- Computer only: b = 20, 15 of 16 classes (new by units: 9, 37; missing: 31); b = 22, all 20 classes (new: 3, 5, 7, 9, 13, 31, 39;
  182 instances 3 ≤ a ≤ 401, 0 failures); `rules_b20.txt`, `rules_b22.txt`, `check_all.out`.
- `code/gp/gen3/run18/` (searches, sweeps, outputs, README); `gencheck3.py` no longer prints a stray `written` line.
- NOTE: header, status row, §9.4 (Theorem 9.11 for b = 18, b = 20, 22 remarks, Theorem 9.13, Theorem 9.14), §11;
  README. Review round 23 (Astra 6.2, Gemini 4 Neon: both ready after fixes, applied;
  `reviews/v1.17.0-{astra-6.2,gemini-4-neon}.md`, `REVIEW-RESPONSES.md`). BUILD-LOG part 10; `seqbuild.sh`, lakefile. isNewVersionOf v1.16.0 (10.5281/zenodo.24639933).

## v1.16.0 (29 November 2026), doi:10.5281/zenodo.24639933

- **Theorem 9.12 (C), (D) in Lean for every even b ≥ 4 and every s**, so the Fair Traversal conclusion of Theorem 9.12
  is now Lean-checked for all four classes (path with at least (2m − 1)/3 spokes; the exact count is the paper's):
  `FTGPUnifG.lean` (shared blocks: bands `zup`, `zevA`, `zerD`; band-0 double columns `colC`, `colE`; the 4-chain
  blocks `GCt`, `GDt` carrying the D-domino splices; block lists `rep`, `repD`), `FTGPUnifC.lean` (`FTGPU.ft_unifC0`,
  `ft_unifC2`: a = 2(s + 1)b + 1, k = Λ, b = 4n + 4 resp. 4n + 6) and `FTGPUnifD.lean` (`ft_unifD0`, `ft_unifD2`:
  a = 2(s + 1)b − 1, k = −Λ), written by hand, symbolic in (n, s), no `decide`; `Check.lean`: `family_unifC0_core`,
  `family_unifC2_core`, `family_unifD0_core`, `family_unifD2_core`, `family_unifCD_core`, `family_unifCD` (both signs
  bk ≡ ±a; a ≥ 3, a ≡ 1 or 2b − 1 (mod 2b)), `family_unif` (all four classes: a ≥ 3, a ≡ ±1 (mod b)) and examples GP(97, 22), GP(205, 32), GP(353, 311), GP(1781, 174),
  GP(65, 47), GP(157, 129), GP(289, 38), GP(241, 177). NOTE §9.4 ("Lean-checked (v1.16.0)"), status row, module
  paragraph, not-formalised list; README.
- `code/gp/gen3/unif/leanCD.py`: the Lean lists in Python, checked as Hamiltonian paths for n ≤ 6, s ≤ 4 (126
  instances, `leanCD_6_4.txt`).
- Review round 22 (Astra 6.2, Gemini 4 Neon: both OK after fixes, applied; `reviews/v1.16.0-{astra-6.2,gemini-4-neon}.md`).
- BUILD-LOG part 9; `seqbuild.sh`, lakefile. isNewVersionOf v1.15.0 (10.5281/zenodo.24638827).

## v1.15.0 (29 November 2026), doi:10.5281/zenodo.24638827

- **Theorem 9.12 (A), (B) in Lean for every even b ≥ 4 and every s**: `FTGPUnifA.lean` (generic zigzag bands `zig`,
  class (A): `FTGPU.ft_unifA`, k = Λ) and `FTGPUnifB.lean` (descending blocks `blkD`, `zigD`, `zevD`; class (B):
  `FTGPU.ft_unifB`, k = −Λ), written by hand, symbolic in (n, s) with b = 2n + 4; `Check.lean`:
  `family_unifA_core`, `family_unifA`, `family_unifB_core`, `family_unifB` (both signs bk ≡ ±a) and examples
  GP(41, 9), GP(397, 63), GP(685, 37), GP(4121, 3918), GP(421, 29) ((a, b) = (15, 14), the former computer-checked
  exception of Theorem 9.11), GP(25, 7), GP(137, 37), GP(593, 77), GP(2501, 2246), GP(365, 27). Theorem 9.9 for
  a = b ± 1 is now Lean-checked for every even b ≥ 4 (b = 2: Proposition 9.6). Lean checks the path, at least m − a
  spokes (exactly m − a on paper) and the Fair Traversal conclusion. Review round 21 (Astra 6.2, Gemini 4 Neon: both
  OK after fixes, applied; `reviews/v1.15.0-{astra-6.2,gemini-4-neon}.md`). NOTE §9.4 ("Lean-checked"), status row, README.
- `code/gp/gen3/unif/leanAB.py`: the Lean lists in Python, checked as Hamiltonian paths for n ≤ 6, s ≤ 4.
- BUILD-LOG part 8. isNewVersionOf v1.14.0 (10.5281/zenodo.24637958).

## v1.14.0 (28 November 2026), doi:10.5281/zenodo.24637958

- **Theorem 9.12 (paper proof)**, replacing the computer-check status of Remark 9.12 of v1.13.0: Fair Traversal for
  GP(a² + b², k), bk ≡ ±a, for every even b ≥ 4 and every odd a ≥ 3 with a ≡ ±1 (mod b), via the uniform rules of
  v1.13.0 (cases A, B, C0, C2, D0, D2). NOTE §9.4: statement, the σ/τ reduction, proof outline, and what is proved
  by hand / computer-checked / Lean-checked (nothing new in Lean).
- Full proofs by Fable (no tools) with errata applied: `reviews/gp-uniform-fable-proof-{AB,CD}.md`, prompts
  `reviews/gp-uniform-fable-prompt-{AB,CD}.md`; referee reports (Astra 6.2, read only, CORRECT AFTER FIXES):
  `reviews/gp-uniform-astra-6.2-{AB,CD}.md`.
- Machine check of the proof's block lists against the rule's path (`code/gp/gen2/ftpath.py`):
  `code/gp/gen3/unif/fableAB.py` (`fableAB_60_8.txt`: 522 instances), `fableCD.py` (`fableCD_30_4.txt`,
  `fableCD_60_8.txt`: 493 instances), every even b ≤ 60, s ≤ 8, 0 failures.
- Review round 20 (`REVIEW-RESPONSES.md`): Astra 6.2 referee of the proofs (CORRECT AFTER FIXES, errata applied);
  Gemini 4 Neon review of the delta (`reviews/v1.14.0-gemini-4-neon.md`, "OK after fixes", all applied: v in the
  parity formula of (A), the (D) end-shift wording, the conditions of the σ/τ reduction, group counts, docstrings).
- isNewVersionOf v1.13.0 (10.5281/zenodo.24637091).

## v1.13.0 (28 November 2026), doi:10.5281/zenodo.24637091

- **Theorem 9.11 extended to b = 16 (Lean)**: 16 generated modules `FTGPB16c{1,3,5,…,31}.lean` (`FTGPF.ft_b16c{c}`)
  from `rules_b16.txt` by `famrun.sh`/`mkmods.py`; `Check.lean`: `family_b16_core`, `family_b16` (both signs, every odd
  a, no exclusion; a = 1 via Proposition 9.4), examples GP(265, 83), GP(281, 53), GP(265, 182). BUILD-LOG part 7.
- **Remark 9.12 (computer)**: uniform rules for a ≡ 1, b − 1, b + 1, 2b − 1 (mod 2b); `code/gp/gen3/unif/`
  (`c1rules.py`, `checkc1.py` with output `checkc1_4_40_401.txt`, `ends.c`, `sweep.sh` with outputs
  `sweep_4_60_401.txt`, `sweep_62_100_801.txt`).
- Review round 19 before release (`reviews/v1.13.0-{astra-6.2,gemini-4-neon}.md`, both "OK after fixes", all applied;
  `REVIEW-RESPONSES.md`): status row ((15, 16), (17, 16) Lean), proof of Theorem 9.11 on what `checkrules.py` checks,
  scope of Remark 9.12 (even 4 ≤ b ≤ 100, a ≤ 401 resp. 801), `family_b16` docstrings, `checkc1.py` start parity.
- isNewVersionOf v1.12.1 (10.5281/zenodo.24634962).

## v1.12.1 (28 November 2026), doi:10.5281/zenodo.24634962

- Review round 18 (`reviews/v1.12.0-gemini-4-neon.md`, "OK after fixes"; Astra 6.2 round in v1.12.0): status row of
  Theorem 9 qualified ((15, 14) computer-checked; a = b ± 1 now Lean-checked for b = 12, 14 via Theorem 9.11);
  `rules_b16.txt` named; "every odd class of a mod 32"; proof of Theorem 9.11 states what Lean checks and what the
  computer checks; `family_b14` docstring lists its hypotheses (Check.lean rebuilt, BUILD-LOG part 6);
  `checkrules.py` hardened (b in each rule line must match, duplicate classes rejected, explicit checks instead of
  `assert`). isNewVersionOf v1.12.0 (10.5281/zenodo.24634762).

## v1.12.0 (28 November 2026), doi:10.5281/zenodo.24634762

- **Theorem 9.11 (Lean): Fair Traversal for even member b = 12, 14** in the open case k² ≡ −1, m odd. 20 generated
  modules `FTGPB12c{1,5,7,11,13,17,19,23}.lean`, `FTGPB14c{1,3,5,9,11,13,15,17,19,23,25,27}.lean`
  (`FTGPF.ft_b{b}c{c}`); `Check.lean`: `family_b12_core`, `family_b12`, `family_b14_core`, `family_b14` (both signs),
  examples GP(169, 70), GP(205, 73). Lean excludes only a = 15 for b = 14 (computer-checked).
- New search `code/gp/gen3/`: `anneal.c` (row + vertical dominoes + two ends; simulated annealing on the number of
  components over three values of a per class), `checkrules.py` (independent check with `gen2/ftpath.py`), rule
  tables `rules_b{12,14,16}.txt`, `check_all.out` (b = 16: every class, every coprime odd a with 3 ≤ a ≤ 401), `rules.py`,
  `mkmods.py`, `gencheck3.py`, `addlake.py`, `famrun.sh`; `lean-gen/famdrv.py` reads the gen3 rules with `GEN3=1`.
- `FTGPB14c15`: `set_option maxHeartbeats 4000000` before `spokesb14c15` (first build timed out); `patchgen.py` now emits it before every `spokes` lemma.
- NOTE §9.4: Theorem 9.11 and the b = 16 computer check; status lines. BUILD-LOG.txt part 5. isNewVersionOf v1.11.1 (10.5281/zenodo.24633507).

## v1.11.1 (28 November 2026), doi:10.5281/zenodo.24633507

- Review round 17 (`reviews/v1.11.0-{astra-6.2,gemini-4-neon}.md`; both "OK after fixes"): `Check.lean`: `family_b4` …
  `family_b10` now take b·k ≡ ±a (the old statements are `family_b*_core`), new `prop9_6''` (2k ≡ ±a), examples
  GP(25, 7), GP(61, 11), GP(73, 27), GP(109, 33), GP(53, 23). Wording: the Fair Traversal conclusions of Propositions
  9.7–9.10 are Lean-checked (exact spoke counts by computer); stale status lines in NOTE §9, §9.4, §11 and README;
  README build summary and memory figures (6.0–7.3 GB). Provenance: `famdrv.py` rechecks 12 consecutive parameter values
  from the chosen shift (the 0..14 loop is `infer.py`'s own diagnostic); the four b = 4 modules were generated before
  `patchgen.py` existed and carry no heartbeat options. BUILD-LOG.txt part 4: `Check.lean` rebuild, exit 0.
  isNewVersionOf v1.11.0 (10.5281/zenodo.24633344).

## v1.11.0 (28 November 2026), doi:10.5281/zenodo.24633344

- **Lean: Theorem 9.9 for b ≤ 10.** 24 generated modules `FTGPB{b}c{c}.lean` (b = 4, 6, 8, 10; one per class of a
  mod 2b; `FTGPF.ft_b{b}c{c}`), helper `FTGPFamSteps.lean`; `Check.lean`: `gp_cast`, `prop9_6'` (every k ≡ −a/2),
  `family_b4`, `family_b6`, `family_b8`, `family_b10` (every admissible a, every k with b·k ≡ −a; a = 1 via
  `prop9_4`), GP(53, 23) example (review round 16, G3 and G6).
- `code/gp/lean-gen/`: `infer.py` (paths of the §9.4 rules for six a per class, greedy periodic-block skeleton,
  polynomial fits, recheck for s = 0..14), `famdrv.py` (driver; shifts s so every block count is ≥ 1; unrolls
  constant-count blocks), `genfam.py` (Lean generator), `patchgen.py`, `fixnames.py`, `split_mods.py`, `gencheck.py`.
- `seqbuild.sh`: sequential build. Peak memory per module (tools/memgate.py measure, BUILD-LOG.txt part 3): 6.0–7.3 GB, of which about
  6 GB is the import of `FTGPFam` alone.
- NOTE.md header, §9.4 (Theorem 9.9), §11, status table; README. isNewVersionOf v1.10.1 (10.5281/zenodo.24631695).

## v1.10.1 (28 November 2026), doi:10.5281/zenodo.24631695

- Corrections from the Astra 6.2 review of v1.10.0 (`reviews/v1.10.0-astra-6.2.md`): Propositions 9.4 and 9.6 are
  Lean-checked in their Fair Traversal conclusion (through a path with at least (2m − 1)/3 spokes; the exact spoke
  counts k² − k − 1 and m − a are checked by computer); stale status lines in NOTE.md §9, §9.4 and §11 and in the
  README; README build list and BUILD-LOG description; `FTGPFam.lean` has 820 lines.
- `REVIEW-RESPONSES.md` round 16; reviews in `reviews/v1.10.0-{astra-6.2,gemini-4-neon}.md` (Gemini: OK as published).
- Citations read and made page-level: Witte–Gallian 1984 (§3, p. 295, Theorem 3.3), Marušič 1983 (Corollary 3.2,
  p. 51; new reference), Bermond–Favaron–Maheo 1989 (Main Theorem, p. 143); † removed.
- **Lean unchanged from v1.10.0; BUILD-LOG.txt is the v1.10.0 build.** isNewVersionOf v1.10.0 (10.5281/zenodo.24631015).

## v1.10.0 (28 November 2026), doi:10.5281/zenodo.24631015

- **Lean: Propositions 9.4 and 9.6 for all parameters** (new module `FTGPFam.lean`, 820 lines): `FTGPF.ft_b1`
  (GP(4n² + 16n + 17, 2n + 4)), `FTGPF.ft_b2_A`, `FTGPF.ft_b2_B` (GP(a² + 4, a(a − 1)/2 + 2), a = 4s + 7, 4s + 5);
  generic `ft_of_ylist`, `ft_of_zlist` (a covering list of length 2m with ≥ (2m − 1)/3 spokes gives #339's conclusion
  via `FTGPC.ft_of_path`), block lists `blk` with chain, membership and spoke lemmas. `Check.lean` §9: `prop9_4`,
  `prop9_6` (stated for `gpGraph`), the identity 2k + a = m, non-vacuity on GP(17, 4) and GP(29, 12).
- `code/gp/lean-gen/`: `genb2.py` (generates the b = 2 Lean section), `b1y.py`, `b2x.py` (path checkers),
  `b1ids.py`, `b2ids.py` (the modular identities and their coefficients, sympy).
- NOTE.md §9, §9.4, status table; README. BUILD-LOG.txt: from-scratch build of all 12 modules, exit 0.
  isNewVersionOf v1.9.0 (10.5281/zenodo.24624936).

## v1.9.0 (28 November 2026), doi:10.5281/zenodo.24624936

- **Theorem 9.9 (new; preliminary, paper only):** open case k² ≡ −1, m odd: Fair Traversal whenever the even member b of
  the attached m = a² + b² is ≤ 10 (also a = 1, a = b ± 1). **Propositions 9.9 (b = 8) and 9.10 (b = 10)** (new):
  row 0 of crossing cells plus at most four vertical dominoes, explicit ends per class of a mod 2b (`NOTE.md` §9.4).
- `code/gp/gp_family_b.py` (+ `.out`): checker for b = 6, 8, 10, all admissible a ≤ 401. `code/gp/search/ocaml/`:
  `threepatch.ml`, `extendpatch.ml`. `reviews/gp-family-b{8,10}-*`: 16 Fable prompts and proofs, 16 Astra 6.2 reports
  (11 CORRECT, 5 CORRECT after local fixes).
- **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.** isNewVersionOf v1.8.5 (10.5281/zenodo.24624448).

## v1.8.5 (28 November 2026), doi:10.5281/zenodo.24624448

- **Proposition 9.8 (new; preliminary, paper only):** Fair Traversal for GP(a² + 36, −a/6), a odd, 3 ∤ a (`NOTE.md`
  §9.4), the case b = 6 of the open case: row 0 of crossing cells plus a domino (a ≡ 11 mod 12) or 2 × 2 square
  (a ≡ 1 mod 12) patch, explicit ends; proofs by Fable (`reviews/gp-family5-fable-*.md`); `code/gp/gp_family5.py`
  (+ `.out`) checks all admissible a ≤ 401; each class refereed by Astra 6.2 (`reviews/gp-family5-astra-6.2-*.md`:
  three CORRECT, a ≡ 11 CORRECT after wording fixes, errata in NOTE §9.4). `code/gp/search/ocaml/`: the OCaml searches.
- **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.** isNewVersionOf v1.8.4 (10.5281/zenodo.24623785).

## v1.8.4 (28 November 2026), doi:10.5281/zenodo.24623785

- **Proposition 9.7 (new; preliminary, paper only):** Fair Traversal for GP(a² + 16, −a/4), a odd ≥ 5 (`NOTE.md` §9.4),
  a fourth infinite family in the open case k² ≡ −1, m odd (b = 4 in m = a² + b²). Crossing-set construction with
  explicit ends in four residue classes of a mod 8 (from our searches); proofs by Fable (`reviews/gp-family4-fable-*.md`);
  `code/gp/gp_family4.py` (+ `.out`) checks all odd a ≤ 401; each case refereed by Astra 6.2
  (`reviews/gp-family4-astra-6.2-{A,B,C,D}.md`: A, C, D CORRECT; B CORRECT after fixes, errata in NOTE §9.4).
- **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.** isNewVersionOf v1.8.3 (10.5281/zenodo.24623637).

## v1.8.3 (28 November 2026), doi:10.5281/zenodo.24623637

- **Computer-certified table complete for m < 400:** `code/gp/gp_open_certs_lt400.{json,md}` now certifies all 63
  graphs of the open case k² ≡ −1, m odd (the 16 listed as not certified in v1.8.0–v1.8.2 by method `rim2run`: two
  outer runs of crossing cells; `runs` and `ends` recorded). `python3 code/gp/verify_certs.py` → OK 63 certificates,
  0 not certified. New search scripts `code/gp/search/{multirun.c, fixed.c, ftpath.py, emit.py, sweep1.sh}`.
- `NOTE.md` §9, §9.4, §12; README; citations of Mader (1971, Satz 6, p. 28), Esfahanian (1989, Theorem 1, p. 1588)
  and Chen–Quimpo (1981) checked against the papers (previously secondary); Chen–Quimpo added to the references.
- **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.** isNewVersionOf v1.8.2 (10.5281/zenodo.24622867).

## v1.8.2 (28 November 2026), doi:10.5281/zenodo.24622867

- **Proposition 9.6 (new; preliminary, paper only):** Fair Traversal for GP(a² + 4, −a/2), a odd ≥ 5 (`NOTE.md` §9.4),
  a third infinite family in the open case k² ≡ −1, m odd. One-rim-run construction with explicit ends (from our
  searches); proof by Fable (`reviews/gp-family3-fable-*.md`, with errata); `code/gp/gp_family3.py` (+ `.out`) checks
  all odd a ≤ 151; refereed by Astra 6.2 (`reviews/gp-family3-astra-6.2.md`, CORRECT after two wording fixes).
- **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.** isNewVersionOf v1.8.1 (10.5281/zenodo.24622814).

## v1.8.1 (28 November 2026), doi:10.5281/zenodo.24622814

Corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.8.0 (`reviews/prepub-v1.8.0-*.md`; `REVIEW-RESPONSES.md`
round 15). No theorem changed. **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.**
- `code/gp/verify_certs.py`: checks that each path is exactly the vertex set {O, I} × ℤ_m, `k_used ∈ {k, m − k}`, and
  the census of pairs (the v1.8.0 version accepted malformed paths, e.g. indices ≥ m; all 47 certificates pass).
- NOTE §9 and §9.4, README results table: stale "open except nine graphs" / "not settled" statements dated; line count
  of `FTGP102.lean`; `code/gp/search/README.md`: script paths.
- Deferred to the next Lean release: the `gp_17_4_fair` docstring (its "no all-spoke Hamiltonian path" clause is not
  proved in the package) and the `FTGPCert.lean` header path (`code/gp/search/certify.py`).
- isNewVersionOf v1.8.0 (10.5281/zenodo.24622612).

## v1.8.0 (28 November 2026), doi:10.5281/zenodo.24622612

- **Open case k² ≡ −1, m odd: Lean-checked certificates for all 24 graphs with m < 150** (`FTGPCert.lean`, new, imports
  `FTGPNeg.lean`): `FTGPC.ft_of_path` (any m ≥ 3 with k² ≡ −1: one Hamiltonian path with ≥ (2m − 1)/3 spokes + the
  generic low path `low_path` → fair family by `assemble2`), `stepB`/`step_adj`, `sc`/`count_sc`, and certificates
  `FTGPC.ft_gp_m_k` by `decide`. Axioms: `propext`, `Classical.choice`, `Quot.sound`.
- `Check.lean` §9: `gp_17_4_fair`, `gp_5_2_fair`; corrected §9 title. `FTGP102.lean`: corrected `ft_gp_all` docstring
  (deferred from v1.7.1).
- `code/gp/`: `gp_open_certs_lt400.{json,md}` (47 of 63 certified for m < 400; 16 listed as not certified),
  `verify_certs.py`, `search/` (the search scripts); `reviews/gp-general-fable-brainstorm.md`.
- `NOTE.md` §9.4 (certificates), §11; README, CITATION.cff, .zenodo.json (isNewVersionOf v1.7.1, 10.5281/zenodo.24622409); lakefile.toml;
  BUILD-LOG.txt.

## v1.7.1 (28 November 2026), doi:10.5281/zenodo.24622409

Documentation corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.7.0 (`reviews/prepub-v1.7.0-astra-6.2.md`,
`reviews/prepub-v1.7.0-gemini-4-neon.md`; `REVIEW-RESPONSES.md` round 14). No theorem changed. **Lean unchanged from
v1.7.0; BUILD-LOG.txt is the v1.7.0 build.**
- The `FTGP102.ft_gp_all` docstring says its three cases are "all vertex-transitive GP(m, k)"; correctly, all except the
  open case k² ≡ −1 with m odd (e.g. GP(5, 2)). Recorded in NOTE and README; the docstring and the `Check.lean` §9
  title will be fixed in the next Lean release.
- NOTE §9.7 heading; README results table (`theorem9_gp_10_2`); CITATION.cff and .zenodo.json: the v1.6.0 paragraph
  dated; isNewVersionOf v1.7.0 (10.5281/zenodo.24622208).

## v1.7.0 (28 November 2026), doi:10.5281/zenodo.24622208

- **Theorem 9 is Lean-checked in full.** New `FTGP102.lean` (imports `FTGPNeg.lean`): `FTGP102.ft_gp_10_2` for GP(10, 2)
  by a perfect 1-factorization (three Hamiltonian cycles `cyc0`–`cyc2`, 60 edge-deleted paths, every edge on 38),
  checked by `decide`; `gp_neg` (`gp m k` depends only on ±k mod m); `FTGP102.ft_gp_all` (all three cases). Axioms:
  `propext`, `Classical.choice`, `Quot.sound`.
- `Check.lean` §9: `theorem9_gp_10_2`, `theorem9` (Theorem 9 in full, #339's conclusion), an elaborator check of
  `ft_gp_all`.
- Deferred from v1.6.1: the `FTGP.lean` module docstring, "> 0" in the `FTGPNeg.lean` overview, the `Check.lean` §9
  heading ("open in general").
- `NOTE.md` §9.7, §9, status table, §11, §12; README, CITATION.cff, .zenodo.json (isNewVersionOf v1.6.1,
  10.5281/zenodo.24621135); lakefile.toml; BUILD-LOG.txt.

## v1.6.1 (28 November 2026), doi:10.5281/zenodo.24621135

Documentation corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.6.0 (`reviews/prepub-v1.6.0-astra-6.2.md`,
`reviews/prepub-v1.6.0-gemini-4-neon.md`; `REVIEW-RESPONSES.md` round 13). No theorem changed. **Lean unchanged from
v1.6.0; BUILD-LOG.txt is the v1.6.0 build.**
- README: the Theorem 9 row of the results table (no longer lists k² ≡ −1, m even as paper only); an `FTGPNeg.lean`
  entry in the Lean-files list and the license list; "generate" for the group of §9.1.
- NOTE: §9 and §9.7 headings, the status-table row (Propositions 9.4, 9.5 credited to their own referee, Astra 6.2),
  "> 0" in the balance condition of `assemble2`, §12 row; CITATION.cff and .zenodo.json: the v1.5.0 paragraph dated;
  isNewVersionOf v1.6.0 (10.5281/zenodo.24620987).
- Deferred to the next Lean release: the `FTGP.lean` module docstring (still lists k² ≡ −1, m even as not covered), the
  positivity condition in the `FTGPNeg.lean` overview, the `Check.lean` §9 heading ("open in general").

## v1.6.0 (28 November 2026), doi:10.5281/zenodo.24620987

- **Theorem 9 is Lean-checked for k² ≡ −1 (mod m), m even** (`FTGPNeg.lean`, new, 879 lines, imports `FTGP.lean`):
  `FTGPN.ft_gp_neg_even`. Not a Cayley graph: the proof symmetrises over the 4m automorphisms
  (x, s) ↦ ((−1)^n k^p x + t, s xor p) (`aut`), counts orbits on edge kinds (`sum_E`, `weight`, `orbit_path`), and
  balances the band path (m spokes) against the low path (1 spoke) with multiplicities 4p′ and 2p′ + 3 (`assemble2`).
  Axioms: `propext`, `Classical.choice`, `Quot.sound`. Theorem 9 is now Lean-checked except for GP(10, 2).
- `Check.lean` §9: `theorem9_neg_even`, an elaborator check, `gpGraph_isVertexTransitive_neg`, non-vacuity on
  GP(10, 3) and GP(26, 5) (and vertex-transitivity of GP(10, 3)).
- Deferred from v1.5.1: `FTGP.lean` docstrings (the standing hypothesis k² ≡ 1 of `ft_gp_band`; `key_core`, `neO`,
  `neI`, `fullW m k p B`); `Check.lean` Dih(ℤ_5).
- `NOTE.md` §9.7, status table, §9, §11; README, CITATION.cff, .zenodo.json (isNewVersionOf v1.5.2,
  10.5281/zenodo.24620057); lakefile.toml; BUILD-LOG.txt.

## v1.5.2 (28 November 2026), doi:10.5281/zenodo.24620057

- **Proposition 9.5 (new; preliminary, paper only):** Fair Traversal for GP((k² + 1)/2, k), k odd ≥ 3 (`NOTE.md` §9.4),
  a second infinite family in the open case k² ≡ −1, m odd, by an explicit alternating sequence. Rule read off our DFS
  (`code/gp/gp_family2_dfs.py`); proof by Fable (`reviews/gp-family2-fable-*.md`); `code/gp/gp_family2.py` (+ `.out`)
  checks all odd k ≤ 401; refereed by Astra 6.2 (`reviews/gp-family2-astra-6.2.md`, CORRECT).
- **Lean unchanged from v1.5.0; BUILD-LOG.txt is the v1.5.0 build.** isNewVersionOf v1.5.1 (10.5281/zenodo.24619860).

## v1.5.1 (28 November 2026), doi:10.5281/zenodo.24619860

- **Proposition 9.4 (new; preliminary, paper only):** Fair Traversal for GP(k² + 1, k), k even ≥ 4 (`NOTE.md` §9.4),
  an infinite family in the open case k² ≡ −1, m odd. Construction and proof by Fable (brainstorm,
  `reviews/gp-family-fable-*.md`); `code/gp/gp_fable_family.py` (+ `.out`) checks all even k ≤ 200; refereed by Astra 6.2
  (`reviews/gp-family-astra-6.2.md`, CORRECT). GP(65, 8) leaves the list of unsettled graphs.
- **Lean unchanged from v1.5.0; BUILD-LOG.txt is the v1.5.0 build** (byte-identical Lean files).

Corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.5.0 (`reviews/prepub-v1.5.0-astra-6.2.md`,
`reviews/prepub-v1.5.0-gemini-4-neon.md`; `REVIEW-RESPONSES.md` round 12):
- Deferred to the next Lean release (to keep the Lean files byte-identical): the `ft_gp_band` docstring will state the
  standing hypothesis k² ≡ 1 (mod m) (a section `Fact`), the section overview will name `key_core`, `neO`, `neI` and
  `fullW m k p B`, and `Check.lean` will write Dih(ℤ_5) for D_5. `NOTE.md` uses Dih(ℤ_5) now.
- `NOTE.md` §9.4: the "no alternating sequence" results for (17, 4), (29, 12), (37, 6), (53, 23) are described as
  development searches outside the package, not as checked results. §9 status paragraph and §7.8 dated; §9.5.
- README, NOTE, CITATION.cff, .zenodo.json: older version paragraphs dated ("at v1.4.0 …"); review attributions;
  isNewVersionOf v1.5.0 (10.5281/zenodo.24619136).

## v1.5.0 (28 November 2026), doi:10.5281/zenodo.24619136

- **Theorem 9 is Lean-checked for every Cayley generalized Petersen graph** (k² ≡ 1 (mod m), m ≥ 3):
  `FTGP.ft_gp_cayley`. New in `FTGP.lean` (now 1,086 lines): the odd case `FTGP.ft_gp_odd` — if gcd(1 + k, m) = 1
  then k ≡ 1 and Lemma 8.A (a) applies (`ft_gp_of_alt`); otherwise the band word of `NOTE.md` §9.2 (`ft_gp_band`:
  B square bands and one hexagon band, d = 2B + 3, with (d − 1)m/d spokes). Axioms: `propext`, `Classical.choice`,
  `Quot.sound`.
- `Check.lean` §9: `theorem9_odd`, `theorem9_cayley`, an elaborator check of `FTGP.ft_gp_cayley`'s type, non-vacuity
  on GP(5, 1) and GP(15, 4) (and vertex-transitivity of GP(15, 4)).
- `NOTE.md` §9.7 (the odd case), status table, §9, §11, §12; README, CITATION.cff, .zenodo.json (isNewVersionOf
  v1.4.1, doi:10.5281/zenodo.24618992); BUILD-LOG.txt.
- **Unchanged and still preliminary, paper only:** Theorem 9 for k² ≡ −1 with m even, and for GP(10, 2); k² ≡ −1 with
  m odd is open here (nine computer-settled graphs).

## v1.4.1 (28 November 2026), doi:10.5281/zenodo.24618992

Corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.4.0 (`reviews/prepub-v1.4.0-astra-6.2.md`,
`reviews/prepub-v1.4.0-gemini-4-neon.md`; `REVIEW-RESPONSES.md` round 11). No theorem and no Lean file changed.
- `NOTE.md` §9.2: the band construction now states its hypothesis gcd(k, m) = 1 (it fails for GP(6, 2)); the same
  correction in §9.3 and §9.6. §9: the vertex-transitive exception is m = 10, k ≡ ±2 (mod 10).
- `NOTE.md` §9.7: "same per-edge coverage" instead of "orbit totals are uniform"; which branch of Lemma 8.A needs m
  even; σ renamed φ as in §9.1. Stale lines in §7.8 and the §12 table; §9 status paragraph.
- Witte 1982: the reference no longer mentions Corollary 5.2; §7.7 states Theorem 5.1 for Cayley diagrams.
- README: the Theorem 9 row of the results table (Lean cell), the Check.lean summary; CITATION.cff and .zenodo.json:
  the 1,742-pair check is described as the two congruence families; isNewVersionOf v1.4.0 (10.5281/zenodo.24618842).

## v1.4.0 (28 November 2026), doi:10.5281/zenodo.24618842

- **Theorem 9 is Lean-checked in the case m even, k² ≡ 1 (mod m)** (`FTGP.lean`, new, imports `FTPower.lean`):
  `FTGP.ft_gp_even` — for m ≥ 3 even and m ∣ k² − 1, GP(m, k) (`FTGP.gp m k` on `ZMod m × Bool`) satisfies #339's
  conclusion. Route: GP(m, k) is the Cayley graph of Γ(ℤ_m, k, 0) (`adj_iff`); the spoke-count reduction of
  `NOTE.md` §9.1 (`ft_gp_of_word`, via `FTDih.assemble`); an all-spoke Hamiltonian path from the alternating
  sequence of Lemma 8.A (`FTDih.lemmaA`). Axioms: `propext`, `Classical.choice`, `Quot.sound`.
- `Check.lean` §9: GP(m, k) written out from scratch (`gpGraph`, `gpGraph_eq`), `theorem9_even` with #339's verbatim
  conclusion, an elaborator check of `FTGP.ft_gp_even`'s type, `gpGraph_isVertexTransitive`, and non-vacuity on
  GP(4, 1) and GP(8, 3).
- Witte (1982), Theorem 5.1 (Hamiltonian paths for the groups of Theorems 7 and 8), until now cited from
  Miraftab–Stavropoulos 2022, is now checked against the paper itself (NOTE.md §7.7, §12, references; README;
  CITATION.cff; .zenodo.json). The statement as cited was correct.
- `NOTE.md` §9.7 (new), status table, §9 status paragraph and §11; README, CITATION.cff, .zenodo.json
  (isNewVersionOf v1.3.2, doi:10.5281/zenodo.24618651); lakefile.toml; BUILD-LOG.txt.
- **Unchanged and still preliminary, paper only:** Theorem 9 for m odd with k² ≡ 1, for k² ≡ −1 with m even, and for
  GP(10, 2); the case k² ≡ −1 with m odd is open here (nine computer-settled graphs). Also unchanged: the sharper form
  of Theorem 8 (§8.7) and Corollary 8′ for abstract groups.

## v1.3.2 (28 November 2026), doi:10.5281/zenodo.24618651

Corrections from the Gemini 4 Neon review of v1.3.1 (`reviews/prepub-v1.3.1-gemini-4-neon.md`, `REVIEW-RESPONSES.md`
round 10). No theorem changed.
- `FTPower.lean`: the corollary section's docstrings say the semidihedral/modular models are those groups for n ≥ 1
  (n = 0: C₄ × C₂ and D₈); `pw_relations` is described as checking the defining relations.
- `Check.lean`: end-to-end non-vacuity example `sd16_complete_fair` (complete graph on the SD₁₆ model).
- README, NOTE.md, CITATION.cff, .zenodo.json: v1.3.1 DOI, links to every earlier version, review history, small
  wording fixes.

## v1.3.1 (28 November 2026), doi:10.5281/zenodo.24616286

- **Theorem 8 is Lean-checked** (`FTPower.lean`, 1,524 lines, imports `FTDihedral.lean`): Fair Traversal for every
  connected Cayley graph of every Γ(A, k, z) (A finite abelian, k² ≡ 1 on A, kz = z) under condition (O)
  (`FTDih.main_pow_cayley`, `FTDih.ft_pow`), and for explicit models of the semidihedral and modular groups of
  order 2^(n+3), n ≥ 1 (`main_semidihedral_cayley`, `main_modular_cayley`; n = 0 gives ℤ_4 × ℤ_2 and D_8). With
  k = −1: the generalized dicyclic groups Dic(A, z) for every finite abelian A (Corollary 7′; `main_339_with_dic_labelling`). Conclusion: #339's, word for word. Axioms:
  `propext`, `Classical.choice`, `Quot.sound`.
- `Check.lean` §8: #339-form restatements, an elaborator check of the main type, the multiplication and inverse of
  `Pw A k z` checked by `rfl`, and the defining relations of the SD₃₂ model checked by `decide`.
- `NOTE.md` §8.8 (the formalisation), status tables, §11 and credits updated; README, CITATION.cff and .zenodo.json
  updated; this changelog added. Pre-publication review: Astra 6.2 (`reviews/prepub-v1.3.1-astra-6.2.md`, responses
  in `REVIEW-RESPONSES.md` round 9).
- **Unchanged and still preliminary, paper only:** the sharper form of Theorem 8 (§8.7), Corollary 8′ for abstract
  groups, and Theorem 9 (generalized Petersen graphs, §9; not formalised; k² ≡ −1 with m odd open in general, with nine computer-settled exceptions).

## v1.3.0 (28 November 2026), doi:10.5281/zenodo.24614389

Theorem 7 Lean-checked (`FTDihedral.lean`: generalized dihedral groups, Mathlib's dihedral and dicyclic groups);
sharper form of Theorem 8 (preliminary); Theorem 9, generalized Petersen graphs (preliminary).

## v1.2.0 (28 November 2026), doi:10.5281/zenodo.24613935

Theorem 5 (Geodesic Deletion for all finite abelian Cayley graphs) and Theorem 6, Lean-checked; Theorem 5′;
Theorem 7 (paper); Theorem 8 (preliminary, paper).

## v1.1.0 (27 November 2026), doi:10.5281/zenodo.24612979

Lean proofs of Theorems 2 and 3; Theorem 4 (Geodesic Deletion in degree 4, paper).

## v1.0.0 (27 November 2026), doi:10.5281/zenodo.24605478

Theorem 1 (Fair Traversal for abelian Cayley graphs, Lean-checked); Theorems 2 and 3 (paper).
