# Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)

Partial results on two open conjectures of Luc Gillibert about vertex-transitive graphs, **Fair Traversal** and
**Geodesic Deletion**. Both conjectures remain open. The mathematics is in [`NOTE.md`](NOTE.md).

**Version 1.18.0** added:
- **Theorem 9.14 Lean-checked ((J) all a; (K) all a > 3)** (its Fair Traversal conclusion). (J): every even b ≥ 8
  with 3 ∤ b, every a ≡ 2b − 3 (mod 2b) and every k with bk ≡ ±a (mod m), D = {v(0, t), v(−1, t + 1): t ≡ 2 (mod 4), 2 ≤ t ≤ b − 3}, ends
  depending on b mod 4 (`NOTE.md` Theorem 9.14). New modules `FTGPUnifJ.lean` (generic lemmas, hand-written) and
  `FTGPUnifJ8.lean`, `FTGPUnifJ10.lean`, `FTGPUnifJ14.lean`, `FTGPUnifJ16.lean` (b ≡ 8, 10, 2, 4 (mod 12); `FTGPU.ft_unifJ8`,
  `ft_unifJ10`, `ft_unifJ14`, `ft_unifJ16`), generated from block descriptions of the rule path and touched up by hand,
  symbolic in (n, s), no `decide`; `Check.lean` `family_unifJ` (both signs) with four examples. Generator and spec check
  (the specs equal the rule path for every admissible b ≤ 60, s ≤ 4): `code/gp/gen3/unif/leanJK/`. Builds 5.9–8.4 GB,
  16–97 s per module (BUILD-LOG part 11). (K): every a ≡ 3 (mod 2b) with a > 3, same b and k: new modules
  `FTGPUnifK8.lean`, `FTGPUnifK10.lean`, `FTGPUnifK14.lean`, `FTGPUnifK16.lean` (on `FTGPUnifJ`; `FTGPU.ft_unifK8` …
  `ft_unifK16`), `Check.lean` `family_unifK` (both signs) with four examples; builds 7.9–8.4 GB, 47–74 s. a = 3 in (K)
  is not in Lean (for b ≡ 8 (mod 12) the prescribed (K) ends fail there (not a counterexample to Fair Traversal: GP(73, 27), a = 3, b = 8, is Lean-checked by `family_unifT1`); otherwise a paper proof).
- **Fair Traversal work in this repository is winding down after this release.** Open: b = 20 class 31 (no rule);
  b ≥ 20 in Lean other than through Proposition 9.4 (a = 1) and the uniform families; b = 24 (partial search, unchecked:
  `code/gp/gen3/run18/found3_b24.txt`); Theorem 9.14 (K) at a = 3 in Lean. Details and next steps: `NOTE.md` §9.4, "Open cases
  and next steps".
- Review round 24 (Astra 6.2, Gemini 4 Neon: both ready after fixes, applied; `reviews/v1.18.0-*.md`).

**Version 1.17.0** added:
- **Theorem 9.11 for b = 18, Lean-checked for every odd a with 3 ∤ a** (all 12 classes of a mod 36; open case
  k² ≡ −1, m odd, m = a² + 324): `Check.lean` `family_b18` (both signs 18k ≡ ±a), 12 new generated modules
  `FTGPB18c*.lean` (peak 6.7–9.2 GB each, built one at a time; BUILD-LOG part 10), rules `code/gp/gen3/rules_b18.txt`;
  the classes 7, 25, 31 come from a new *unit* search (`code/gp/gen3/run18/anneal3.c`). Theorem 9.11 now covers
  b = 12, 14, 16, 18.
- **Theorem 9.13 (new; paper proof, Fair Traversal conclusion Lean-checked)**: row-only rules (no dominoes) give a
  Hamiltonian path with m − a spokes, hence Fair Traversal, for (E) a ≡ b + 3, (F) a ≡ b − 3 (mod 2b), b even, 3 ∤ b,
  b ≥ 8; (T1) b ≡ 2 (mod 6), b ≥ 8, a ≡ (b + 1)/3; (T2) b ≡ 0 (mod 6), b ≥ 18, (b − 3)/3 coprime to b,
  a ≡ (b − 3)/3 (mod 2b) (the (T2) rule fails for b = 6).
  Proof by Fable 5.2 (`reviews/gp-uniform-fable-proof-EFT.md`), refereed by Astra 6.2 (correct after five fixes,
  applied; `reviews/gp-uniform-astra-6.2-EFT.md`). Lean: new hand-written modules `FTGPUnifE.lean`, `FTGPUnifF.lean`,
  `FTGPUnifT.lean`, symbolic in b and s (no `decide`), `Check.lean` `family_unifE`, `family_unifF`, `family_unifT1`,
  `family_unifT2` (both signs) with examples. Lean checks a Hamiltonian path with at least (2m − 1)/3 spokes and Fair
  Traversal; the exact count m − a and the identification with the row rule are the paper's (checked numerically by
  the prototypes `code/gp/gen3/unif/protoE.py`, `protoF.py`, `protoT.py`).
- **Theorem 9.14 (new; paper proof, not Lean-checked)**: two uniform domino families, (J) a ≡ 2b − 3 and (K) a ≡ 3
  (mod 2b), for every even b ≥ 8 with 3 ∤ b, except a = 3 in (K) when b ≡ 8 (mod 12). Proof by Fable 5.2
  (`reviews/gp-uniform-fable-proof-JK.md`), refereed by Astra 6.2 (correct after five fixes, applied, including the
  case a = 3 of (K); `reviews/gp-uniform-astra-6.2-JK.md`); computer check for every b ≤ 100, a ≤ 601
  (`code/gp/gen3/run18/`).
- **Computer only (not proved):** rules for 15 of 16 classes of b = 20 and all 20 classes of b = 22 (`rules_b20.txt`,
  `rules_b22.txt`).
- Review round 23 (Astra 6.2, Gemini 4 Neon: both ready after fixes, applied; `reviews/v1.17.0-*.md`).

**Version 1.16.0** added:
- **Theorem 9.12 (its Fair Traversal conclusion) Lean-checked for all four classes: cases (C) and (D) for every even b ≥ 4** (a ≡ 1 or 2b − 1 (mod 2b), a ≥ 3,
  every k with bk ≡ ±a): new modules `FTGPUnifG.lean` (shared blocks), `FTGPUnifC.lean`, `FTGPUnifD.lean`, written
  by hand, symbolic in b and s (no `decide`), `Check.lean` `family_unifCD` with eight examples and `family_unif` (all four classes of Theorem 9.12). With (A), (B) of
  v1.15.0, Fair Traversal of GP(a² + b², k), bk ≡ ±a, is Lean-checked for every even b ≥ 4 and every odd a ≥ 3 with
  a ≡ ±1 (mod b). Lean checks the path, at least (2m − 1)/3 spokes (the exact count is the paper's) and Fair Traversal. Numerical check of the Lean
  lists: `code/gp/gen3/unif/leanCD.py`. Build: BUILD-LOG part 9.

**Version 1.15.0** added:
- **Theorem 9.12, cases (A) and (B), Lean-checked for every even b ≥ 4** (a ≡ b ± 1 (mod 2b), every k with
  bk ≡ ±a): new modules `FTGPUnifA.lean`, `FTGPUnifB.lean`, symbolic in b and s (no `decide`), `Check.lean`
  `family_unifA`, `family_unifB` with examples, including (a, b) = (15, 14) (computer-checked until v1.14.0); hence
  also Theorem 9.9 for a = b ± 1, every even b ≥ 4. Lean checks the path, at least m − a spokes and Fair Traversal. Numerical check of the Lean lists: `code/gp/gen3/unif/leanAB.py`. Build: BUILD-LOG part 8. At v1.15.0
  cases (C), (D) were paper proofs (Lean-checked in v1.16.0).

**Version 1.14.0** added:
- **Theorem 9.12 (paper proof; Remark 9.12 of v1.13.0 was a computer check)**: for every even b ≥ 4 and every odd
  a ≥ 3 with a ≡ ±1 (mod b) (classes a ≡ 1, b ± 1, 2b − 1 (mod 2b)), the uniform row-plus-dominoes rule gives a
  Hamiltonian path of GP(a² + b², k), bk ≡ ±a, with at least (2m − 1)/3 spokes, so Fair Traversal holds. Proof by
  Fable (`reviews/gp-uniform-fable-proof-{AB,CD}.md`), refereed by Astra 6.2 (correct after fixes, applied; the rules and paths are unchanged;
  `reviews/gp-uniform-astra-6.2-{AB,CD}.md`); the proof's block lists are machine-checked against the
  rule's path for every even b ≤ 60, s ≤ 8 (`code/gp/gen3/unif/fableAB.py`, `fableCD.py` and outputs). At
  v1.14.0 not Lean-checked for general b (since v1.15.0, v1.16.0 it is). No Lean file changed.

**Version 1.13.0** added:
- **Theorem 9.11 for b = 16, Lean-checked for every odd a** (open case k² ≡ −1, m odd, m = a² + 256): `Check.lean`
  `family_b16` (both signs 16k ≡ ±a), 16 new generated modules `FTGPB16c*.lean` (peak 5.7–8.2 GB each, built one at a time; BUILD-LOG part 7).
- **Remark 9.12 (computer check; a theorem with paper proof since v1.14.0)**: rules uniform in b for the classes a ≡ 1, b ± 1, 2b − 1 (mod 2b),
  checked for every even b with 4 ≤ b ≤ 100 and every a ≥ 3 in these classes up to a ≤ 401 (b ≤ 60) resp. 801
  (62 ≤ b ≤ 100) (`code/gp/gen3/unif/`).

**Version 1.12.1** (review round 18): status lines, Theorem 9.11 proof wording, `family_b14` docstring, hardened
`checkrules.py`. Only a docstring changed in `Check.lean` (rebuilt, BUILD-LOG part 6).

**Version 1.12.0** added:
- **Theorem 9.11: Fair Traversal for even member b = 12 and b = 14, Lean-checked except (15, 14)** (open case k² ≡ −1, m odd):
  `Check.lean` `family_b12` (every odd a with 3 ∤ a), `family_b14` (every odd a with 7 ∤ a, a ≠ 15; (15, 14) is
  computer-checked), every k with b·k ≡ ±a (mod m). 20 new generated modules `FTGPB12c*.lean`, `FTGPB14c*.lean`.
  The row-and-domino rules come from a new simulated-annealing search (`code/gp/gen3/anneal.c`).
- **Computer check for b = 16**: a rule for every odd class of a mod 32 coprime to 16, each checked by the independent path builder
  for every coprime odd a with 3 ≤ a ≤ 401 (`code/gp/gen3/`, `check_all.out`). Not a proof for all a. A uniform rule is open.
- Build: `./seqbuild.sh` builds the new modules too (they peak at 6.49–7.23 GB, BUILD-LOG.txt part 5).

**Version 1.11.1** (review round 17): `family_b*` and `prop9_6''` accept b·k ≡ ±a (mod m); five non-vacuity
examples; wording (Fair Traversal conclusions are Lean-checked; exact spoke counts by computer); build/memory notes.
Only `Check.lean` changed among the Lean files (rebuilt: BUILD-LOG.txt part 4).

**Version 1.11.0** added:
- **Theorem 9.9 Lean-checked for b ≤ 10** (open case k² ≡ −1, m odd; m = a² + b²): `Check.lean` `family_b4`,
  `family_b6`, `family_b8`, `family_b10` (Fair Traversal for every odd a, with 3 ∤ a resp. 5 ∤ a for b = 6, 10, and
  every k with b·k ≡ −a mod m) and `prop9_6'` (b = 2, every k ≡ −a/2). So the Fair Traversal conclusions of Propositions 9.7–9.10 are Lean-checked as
  families. 24 generated modules `FTGPB{b}c{c}.lean`, one per class of a mod 2b, produced by an automatic pipeline
  (`code/gp/lean-gen/`: block inference from the computed paths, then a Lean generator). Also a GP(53, 23) example.
  Build: `./seqbuild.sh` (one Lean process at a time; modules peak at 6.0–7.3 GB). BUILD-LOG.txt: sequential
  from-scratch build of the 36 proof modules, then `Check.lean` rebuilt after two fixes (part 2), and per-module peak
  memory (part 3).

**Version 1.10.1** (corrections, no theorem or Lean file changed): fixes from the Astra 6.2 review of v1.10.0
(scope of the Lean-checked families: the Fair Traversal conclusion, via at least (2m − 1)/3 spokes; stale status lines;
module list) and page-level citations of Witte–Gallian 1984, Marušič 1983 and Bermond–Favaron–Maheo 1989 (`NOTE.md` §12).
Lean files and BUILD-LOG.txt unchanged from v1.10.0.

**Version 1.10.0** added:
- **Propositions 9.4 and 9.6 Lean-checked as infinite families (new module `FTGPFam.lean`):** Fair Traversal for
  GP(k² + 1, k), every even k ≥ 4, and for GP(a² + 4, a(a − 1)/2 + 2) (k ≡ −a/2 mod m), every odd a ≥ 5
  (`Check.lean`: `prop9_4`, `prop9_6`; axioms propext, Classical.choice, Quot.sound). The paper's explicit paths are
  written as lists of parametrised blocks; generic theorems `FTGPF.ft_of_ylist`/`ft_of_zlist` reduce Fair Traversal to
  length 2m + covering + adjacency + spoke count, each proved for all parameters. Generator and checkers:
  `code/gp/lean-gen/`. From-scratch build in BUILD-LOG.txt (12 modules).

**Version 1.9.0** added:
- **Theorem 9.9 (preliminary, paper only; new):** in the open case k² ≡ −1, m odd, Fair Traversal holds whenever
  the even member b of the attached representation m = a² + b² is at most 10 (also for a = 1 and a = b ± 1). New:
  Propositions 9.9 (b = 8) and 9.10 (b = 10), row 0 of crossing cells plus at most four vertical dominoes, explicit ends
  per class of a mod 2b (`NOTE.md` §9.4); checked for all admissible a ≤ 401 (`code/gp/gp_family_b.py`); 16 Fable proofs,
  each refereed by Astra 6.2 (11 CORRECT, 5 CORRECT after local fixes; `reviews/gp-family-b{8,10}-*`).
  **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.**

**Version 1.8.5** added:
- **Proposition 9.8 (preliminary, paper only; new):** Fair Traversal for a fifth infinite family in the open case,
  GP(a² + 36, −a/6), a odd, 3 ∤ a (m = 61, 85, 157, 205, …; b = 6 in m = a² + b²): row 0 of crossing cells, plus a
  vertical domino (a ≡ 11 mod 12) or a 2 × 2 square (a ≡ 1 mod 12), with explicit ends (`NOTE.md` §9.4). Checked for all
  admissible a ≤ 401 (`code/gp/gp_family5.py`); proofs by Fable (four classes), each refereed by Astra 6.2 (three
  CORRECT, one CORRECT after wording fixes; `reviews/gp-family5-*`). OCaml search code in `code/gp/search/ocaml/`.
  **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.**

**Version 1.8.4** added:
- **Proposition 9.7 (preliminary, paper only; new):** Fair Traversal for a fourth infinite family in the open case,
  GP(a² + 16, −a/4), a odd ≥ 5 (m = 41, 65, 97, 137, …; the case b = 4 of m = a² + b²), by an explicit Hamiltonian
  path with m − a spokes (`NOTE.md` §9.4): one rim run of crossing cells for a ≢ 1 (mod 8), two runs for a ≡ 1 (mod 8).
  Constructions from our searches; proofs by Fable (four cases); checked for all odd a ≤ 401 (`code/gp/gp_family4.py`);
  each case refereed by Astra 6.2 (three CORRECT, one CORRECT after fixes; `reviews/gp-family4-astra-6.2-*.md`).
  **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.**

**Version 1.8.3** added:
- **Computer-certified table complete for m < 400:** all 63 graphs of the open case k² ≡ −1, m odd, with m < 400 now
  have explicit certificates (`code/gp/gp_open_certs_lt400.md`; the 16 left open in v1.8.0–v1.8.2 by a two-rim-run
  scheme, `code/gp/search/multirun.c`, rebuilt by `search/emit.py`, re-checked by `code/gp/verify_certs.py`). With
  Theorem 9, Fair Traversal holds for every vertex-transitive GP(m, k) with m < 400 (Lean-checked for m < 150).
- Citations of Mader (1971, Satz 6), Esfahanian (1989, Theorem 1) and Chen–Quimpo (1981) checked against the papers.
  **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.**

**Version 1.8.2** added:
- **Proposition 9.6 (preliminary, paper only; new):** Fair Traversal for a third infinite family in the open case,
  GP(a² + 4, −a/2), a odd ≥ 5 (m = 29, 53, 85, 125, …; the case b = 2 of m = a² + b²), by an explicit Hamiltonian path
  with m − a spokes (`NOTE.md` §9.4). Endpoint formulas from our searches; proof by Fable; checked for all odd a ≤ 151
  (`code/gp/gp_family3.py`); refereed by Astra 6.2 (CORRECT after two wording fixes; `reviews/gp-family3-astra-6.2.md`).
  **Lean unchanged from v1.8.0; BUILD-LOG.txt is the v1.8.0 build.**

**Version 1.8.1** (corrections, no theorem changed): fixes from the Astra 6.2 and Gemini 4 Neon reviews of v1.8.0
(`REVIEW-RESPONSES.md` round 15): `code/gp/verify_certs.py` checks the exact vertex set and the census (the v1.8.0
script accepted malformed paths; all 47 certificates pass); stale "unsettled" statements dated. **Lean unchanged from
v1.8.0; BUILD-LOG.txt is the v1.8.0 build.**

**Version 1.8.0** added:
- **Lean-checked Fair Traversal in the open case** k² ≡ −1, m odd, for every such GP(m, k) with m < 150 (24 graphs;
  `FTGPCert.lean`, new): `FTGPC.ft_of_path` (for any m ≥ 3 with k² ≡ −1, one Hamiltonian path with ≥ (2m − 1)/3 spokes
  gives #339's conclusion) and certificates `FTGPC.ft_gp_m_k` checked by `decide`; `Check.lean`: `gp_17_4_fair`,
  `gp_5_2_fair` (the Petersen graph).
- **Computer-certified table** for m < 400: 47 of the 63 graphs certified by explicit paths (`code/gp/gp_open_certs_lt400.md`,
  re-checked by `code/gp/verify_certs.py`); the 16 others are listed and not claimed. The open case remains open in
  general.
- The `FTGP102.ft_gp_all` docstring and the `Check.lean` §9 title (deferred from v1.7.1). See `CHANGELOG.md`.

**Version 1.7.1** (documentation corrections, no theorem changed): fixes from the Astra 6.2 and Gemini 4 Neon reviews
of v1.7.0 (`REVIEW-RESPONSES.md` round 14). The `FTGP102.ft_gp_all` docstring overstates the classification (its three
cases are all vertex-transitive GP(m, k) *except* the open case k² ≡ −1 with m odd); the statement is correct and the
docstring will be fixed in the next Lean release. **Lean unchanged from v1.7.0; BUILD-LOG.txt is the v1.7.0 build.**

**Version 1.7.0** added:
- **Theorem 9 is now Lean-checked in full.** The last case, GP(10, 2) (the dodecahedron), is `FTGP102.ft_gp_10_2`
  (`FTGP102.lean`, new): three Hamiltonian cycles from a perfect 1-factorization cover every edge twice, so their 60
  edge-deleted paths cover every edge 38 times (checked by `decide`). `FTGP102.ft_gp_all` and `Check.lean`'s `theorem9`
  state all of Theorem 9: GP(m, k), m ≥ 3, satisfies #339's conclusion when k² ≡ 1, or k² ≡ −1 with m even, or m = 10,
  k ≡ ±2. **Still paper only and preliminary:** Propositions 9.4 and 9.5 (the open case k² ≡ −1, m odd). Also three
  docstring corrections deferred from v1.6.1. See `CHANGELOG.md`.

**Version 1.6.1** (documentation corrections, no theorem changed): fixes from the Astra 6.2 and Gemini 4 Neon reviews of
v1.6.0 (`REVIEW-RESPONSES.md` round 13): status lines for Theorem 9, the positivity condition of `assemble2` in
`NOTE.md` §9.7, an `FTGPNeg.lean` entry in the module list. **Lean unchanged from v1.6.0; BUILD-LOG.txt is the v1.6.0
build.** See `CHANGELOG.md`.

**Version 1.6.0** added:
- **Theorem 9 for k² ≡ −1 (mod m) with m even, now Lean-checked** (`FTGPNeg.lean`, new): `FTGPN.ft_gp_neg_even`;
  restated in `Check.lean` §9 as `theorem9_neg_even`, with vertex-transitivity (`gpGraph_isVertexTransitive_neg`) and
  non-vacuity on GP(10, 3) and GP(26, 5). These graphs are not Cayley graphs; the proof symmetrises over the explicit
  group of `NOTE.md` §9.1 (4m automorphisms). **Theorem 9 is now Lean-checked in every case except GP(10, 2).**
  Still paper only and preliminary: GP(10, 2), Propositions 9.4 and 9.5. Also the `FTGP.lean` and `Check.lean`
  docstring corrections deferred from v1.5.1. See `CHANGELOG.md`.

**Version 1.5.2** added:
- **Proposition 9.5 (preliminary, paper only; new):** Fair Traversal for a second infinite family in the open case,
  GP((k² + 1)/2, k), k odd ≥ 3 (m = 5, 13, 25, 41, 61, 85, 113, …), by an explicit alternating sequence (a Hamiltonian
  path through all m spokes; `NOTE.md` §9.4). The rule was read off computer searches; the proof (two interleaved
  rectangular spirals and a lattice-norm bound) is by Fable; checked for all odd k ≤ 401 (`code/gp/gp_family2.py`);
  refereed by Astra 6.2 (CORRECT; `reviews/gp-family2-astra-6.2.md`). One referee so far.
  **Lean unchanged from v1.5.0; BUILD-LOG.txt is the v1.5.0 build.**

**Version 1.5.1** added:
- **Proposition 9.4 (preliminary, paper only; new):** Fair Traversal for the infinite family GP(k² + 1, k), k even ≥ 4
  (m = 17, 37, 65, 101, …), the first infinite family settled here in the open case k² ≡ −1 with m odd: an explicit
  Hamiltonian path with k² − k − 1 ≥ (2m − 1)/3 spokes (`NOTE.md` §9.4). Construction and proof by Fable in a
  brainstorm; checked by `code/gp/gp_fable_family.py` for all even k ≤ 200; refereed by Astra 6.2 (CORRECT;
  `reviews/gp-family-astra-6.2.md`). One referee so far.
- Corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.5.0 (`REVIEW-RESPONSES.md` round 12): dated historical
  status lines, the §9 status paragraph, and the account of the development searches in `NOTE.md` §9.4.
  **Lean unchanged from v1.5.0; BUILD-LOG.txt is the v1.5.0 build** (the Lean files are byte-identical; two docstring
  corrections are deferred to the next Lean release). See `CHANGELOG.md`.

**Version 1.5.0** added:
- **Theorem 9 for every Cayley generalized Petersen graph, now Lean-checked**: for every m ≥ 3 and every k with
  k² ≡ 1 (mod m), GP(m, k) satisfies the conclusion of #339, word for word (`FTGP.ft_gp_cayley`; the new odd case
  `FTGP.ft_gp_odd` uses the band paths of `NOTE.md` §9.2, or Lemma 8.A (a) when k ≡ 1; restated in `Check.lean` §9
  as `theorem9_odd` and `theorem9_cayley`, with non-vacuity on GP(5, 1) and GP(15, 4)).
  **Still paper only and preliminary:** Theorem 9 for k² ≡ −1 with m even, and for GP(10, 2). The case k² ≡ −1 with
  m odd remains open here (nine graphs settled by computer). See `CHANGELOG.md`.

**Version 1.4.1** (corrections, no theorem or Lean file changed): fixes from the Astra 6.2 and Gemini 4 Neon reviews
of v1.4.0 (`REVIEW-RESPONSES.md` round 11): the band construction of `NOTE.md` §9.2 states its hypothesis
gcd(k, m) = 1; the vertex-transitive exception is m = 10, k ≡ ±2; status tables and wording. See `CHANGELOG.md`.

**Version 1.4.0** added:
- **Theorem 9, case m even and k² ≡ 1 (mod m), now Lean-checked** (`FTGP.lean`, new): for every m ≥ 3 even and every k
  with k² ≡ 1 (mod m), the generalized Petersen graph GP(m, k) satisfies the conclusion of #339, word for word
  (`FTGP.ft_gp_even`; restated from scratch in `Check.lean` §9 as `theorem9_even`, with GP(m, k) written out
  directly, vertex-transitivity of these graphs, and non-vacuity on GP(4, 1) and GP(8, 3)). The Lean proof uses the
  reduction of `NOTE.md` §9.1 and, for the all-spoke Hamiltonian path, the alternating sequence of Lemma 8.A
  (`FTPower.lean`) instead of the band paths of §9.2.
  **At v1.4.0 still paper only and preliminary** (m odd Lean-checked since v1.5.0): Theorem 9 for m odd with k² ≡ 1,
  for k² ≡ −1 with m even, and for GP(10, 2).
  The case k² ≡ −1 with m odd remains open here (nine graphs settled by computer). See `CHANGELOG.md`.

**Version 1.3.2** (corrections, no theorem changed): wording fixes from the Gemini 4 Neon review of v1.3.1 inside
`FTPower.lean` (the semidihedral/modular models are those groups for n ≥ 1; `pw_relations` checks defining
relations), an end-to-end non-vacuity example in `Check.lean` (`sd16_complete_fair`: the complete graph on the SD₁₆
model), and metadata links to all earlier versions. See `CHANGELOG.md`.

**Version 1.3.1** added:
- **Theorem 8, now Lean-checked** (`FTPower.lean`): Fair Traversal for every connected Cayley graph of every group
  Γ(A, k, z) = A ∪ Aτ (A finite abelian, τaτ⁻¹ = ka, τ² = z, k² ≡ 1 modulo the exponent of A, kz = z) under condition
  (O), k ≡ ±1 modulo the odd part of the exponent; corollaries for explicit models of the semidihedral and modular
  2-groups (SD₁₆ and M₁₆ and all larger ones); and, with k = −1, the generalized dicyclic groups Dic(A, z) for
  every finite abelian A (Corollary 7′, until now paper only for A not cyclic). The conclusion is #339's, word for
  word (`Check.lean` §8).
  **Still paper only and preliminary:** the sharper form of Theorem 8 (`NOTE.md` §8.7), Corollary 8′ for abstract
  groups (the identification with some Γ(C, k, z) is not formalised), and **Theorem 9** (generalized Petersen graphs;
  unchanged, not formalised). See `CHANGELOG.md`.

**Version 1.3.0** added:
- **Theorem 7, now Lean-checked** (`FTDihedral.lean`): Fair Traversal for every connected Cayley graph of every
  generalized dihedral group Dih(A) (A finite abelian), and of Mathlib's dicyclic groups `QuaternionGroup n` (the
  dicyclic and generalized quaternion groups). The conclusion is #339's, word for word. **Not covered in Lean:** the
  generalized dicyclic groups Dic(A, z) with A not cyclic (paper only, as before);
- **Theorem 8, sharper form (preliminary, paper):** condition (O) is needed only modulo the odd part of the exponent of
  A/⟨F − F⟩, where Fτ is the set of generators outside A (`NOTE.md` §8.7);
- **Theorem 9 (preliminary, paper; new):** Fair Traversal for the generalized Petersen graphs GP(m, k) with
  k² ≡ 1 (mod m), which are exactly the Cayley ones (Nedela–Škoviera 1995), with k² ≡ −1 (mod m) and m even, and for
  GP(10, 2). The remaining vertex-transitive case (Frucht–Graver–Watkins 1971), k² ≡ −1 with m odd, is **open** here
  except for nine graphs settled by computer, among them the Petersen graph. One independent referee (Fable) before
  the release review (`NOTE.md` §9).

**Version 1.2.0** added:
- **Theorem 5 (Lean-checked):** Geodesic Deletion holds for every connected Cayley graph of a finite abelian group
  with at least three vertices (all degrees), with a new peeling proof that also re-proves Theorem 4 in Lean; **Theorem 6** (finite generating sets
  of size ≥ 6 in any abelian group, finite or infinite; Lean-checked) and **Theorem 5′** (any group with a conjugation-closed generating
  set of size ≥ 8; paper);
- **Theorem 7 (paper):** Fair Traversal for every connected Cayley graph of a generalized dihedral or generalized
  dicyclic group (proof due to Gemini 4 Neon);
- **Theorem 8 (preliminary, paper):** Fair Traversal for index-2 extensions by a power map τaτ⁻¹ = ka satisfying a
  condition (O) on k, including every finite
  group of order 2^a·p^b with a cyclic subgroup of index 2 (semidihedral, modular, dihedral and generalized
  quaternion 2-groups among them). One independent referee (Fable) before the release review, in which Astra 6.2 and Gemini 4 Neon also checked
  it (`REVIEW-RESPONSES.md`, round 7); treat it as less checked than the rest.

Version 1.1.0 added Lean proofs of Theorems 2 and 3, and Theorem 4 (Geodesic Deletion in degree 4, paper proof).
Versions: v1.0.0 doi:[10.5281/zenodo.24605478](https://doi.org/10.5281/zenodo.24605478), v1.1.0
doi:[10.5281/zenodo.24612979](https://doi.org/10.5281/zenodo.24612979), v1.2.0
doi:[10.5281/zenodo.24613935](https://doi.org/10.5281/zenodo.24613935), v1.3.0
doi:[10.5281/zenodo.24614389](https://doi.org/10.5281/zenodo.24614389), v1.3.1
doi:[10.5281/zenodo.24616286](https://doi.org/10.5281/zenodo.24616286), v1.3.2
doi:[10.5281/zenodo.24618651](https://doi.org/10.5281/zenodo.24618651), v1.4.0
doi:[10.5281/zenodo.24618842](https://doi.org/10.5281/zenodo.24618842), v1.4.1
doi:[10.5281/zenodo.24618992](https://doi.org/10.5281/zenodo.24618992), v1.5.0
doi:[10.5281/zenodo.24619136](https://doi.org/10.5281/zenodo.24619136), v1.5.1
doi:[10.5281/zenodo.24619860](https://doi.org/10.5281/zenodo.24619860), v1.5.2
doi:[10.5281/zenodo.24620057](https://doi.org/10.5281/zenodo.24620057), v1.6.0
doi:[10.5281/zenodo.24620987](https://doi.org/10.5281/zenodo.24620987), v1.6.1
doi:[10.5281/zenodo.24621135](https://doi.org/10.5281/zenodo.24621135), v1.7.0
doi:[10.5281/zenodo.24622208](https://doi.org/10.5281/zenodo.24622208), v1.7.1
doi:[10.5281/zenodo.24622409](https://doi.org/10.5281/zenodo.24622409), v1.8.0
doi:[10.5281/zenodo.24622612](https://doi.org/10.5281/zenodo.24622612), v1.8.1
doi:[10.5281/zenodo.24622814](https://doi.org/10.5281/zenodo.24622814); all versions (concept DOI)
doi:[10.5281/zenodo.24605477](https://doi.org/10.5281/zenodo.24605477).

## 1. The conjectures

From Gillibert's notes (with GPT 6 Astra, dated 17 November 2026) in
[github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert). The formal
statements, also by Gillibert, are Left to Solve PRs #339 and #334 (GuillaumeBAUD-coder/open-math-agents; both
opened by @Gillibert and merged on 27 November 2026). In the conjectures all graphs are finite, simple and undirected (Theorems 2 and 6 also allow infinite graphs).

- **Fair Traversal.** Every finite connected vertex-transitive graph with at least two vertices has a nonempty finite
  multiset of Hamiltonian paths in which every edge occurs equally often: there are positive integers r, k and
  Hamiltonian paths P_1, …, P_r (repetitions allowed) such that every edge lies on exactly k of them. This implies
  Lovász's conjecture in its Hamiltonian-path form.
- **Geodesic Deletion.** In a finite connected vertex-transitive graph G with at least three vertices, deleting the vertex
  set of any geodesic (shortest path) leaves a connected graph.

Gillibert's third conjecture, Equal Halves, is false: see our counterexamples,
[koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample)
(doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314)). Gillibert's PR #2 to his repository adds
a note on that counterexample.

## 2. Results

**Status at a glance.** "Lean" means machine-checked against Gillibert's Left to Solve definitions (`Check.lean`);
"paper" means a written proof refereed independently (`reviews/`); "preliminary" means a paper proof with fewer
independent checks so far, to be read as less certain.

| Result | Lean | Paper | Preliminary |
|---|---|---|---|
| Theorem 1 (FT, abelian Cayley graphs) | yes | yes | |
| Theorem 1′ (FT, ⟨s⟩ normal for all s ∈ S) | | yes | |
| Theorem 2, Corollary 2.1 (GD+ under □; Hamming graphs, hypercubes) | yes (tori, rook graphs, prisms: paper) | yes | |
| Corollary 2.2 | | yes | |
| Theorem 3 (FT under □) | yes | yes | |
| Theorem 4 (GD, 4-regular abelian) | yes | yes | |
| Theorem 5 (GD, all finite abelian Cayley graphs) | yes | yes | |
| Theorem 6 (GD+, any abelian group, \|S\| ≥ 6) | yes (finite degree 5 included; infinite degree-5 statements: paper) | yes | |
| Theorem 5′ (GD+, conjugation-closed S, \|S\| ≥ 8) | | yes | |
| Theorem 7 (FT, generalized dihedral) and Corollary 7′ (dicyclic) | **yes, new in v1.3** (Dic(A, z) for every A: v1.3.1, via Theorem 8 with k = −1) | yes | |
| Theorem 8, Corollary 8′ (FT, power-map extensions) | **Theorem 8: yes, new in v1.3.1** (Corollary 8′: explicit semidihedral and modular models only; for abstract groups paper only, preliminary) | yes | sharper form §8.7 and Corollary 8′ for abstract groups: **yes** |
| Theorem 9 (FT, generalized Petersen graphs) | **k² ≡ 1 (mod m), all Cayley GP graphs: yes** (m even new in v1.4.0, m odd new in v1.5.0); **k² ≡ −1 with m even: yes, new in v1.6.0**; **GP(10, 2): yes, new in v1.7.0** (Theorem 9 in full: `theorem9`) | yes | Propositions 9.4, 9.5: **yes**; 9.4 and 9.6 also Lean-checked as families (v1.10.0) |

GD+ means: deleting the vertices of any geodesic (one-vertex geodesics included) leaves a connected, nonempty graph.
For connected vertex-transitive graphs with at least 3 vertices it is the same as Geodesic Deletion (`NOTE.md` §3).

| | Statement | Lean | Paper |
|---|---|---|---|
| **Theorem 1** | Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices, equivalently every such graph with an abelian subgroup of automorphisms acting transitively on the vertices. | **checked**: `FTAbelian.main_abelian_cayley`; `Check.lean`: `main_339_with_abelian_labelling`, `theorem1` | `NOTE.md` §2 |
| **Theorem 1′** | The same for Cay(Γ, S), Γ any finite group, when ⟨s⟩ is normal in Γ for every s ∈ S (e.g. all Dedekind groups, or Z_9 ⋊ Z_3 with a suitable S). | — | §2 |
| **Theorem 2** | If G_1 and G_2 are connected and G_2 has GD+, then G_1 □ G_2 has GD+. No finiteness or vertex-transitivity is needed. | **checked** (new in v1.1): `GDProduct.gdPlus_boxProd`; `Check.lean`: `theorem2` | §3 |
| **Corollary 2.1** | Geodesic Deletion holds for Hamming graphs, hypercubes, discrete tori, rook graphs and prisms over GD graphs. | Hamming graphs and hypercubes **checked** (`gdPlus_hamming`, `gdPlus_hypercube`); the general families of tori, rook graphs and prisms not stated in Lean (the instance K_3 □ K_3 is, in `Check.lean`) | §3 |
| **Corollary 2.2** | A smallest vertex-transitive counterexample to Geodesic Deletion is Cartesian-prime. | — | §3 |
| **Theorem 3** | If G_1 and G_2 are finite vertex-transitive graphs with at least two vertices that are fair, then G_1 □ G_2 is fair. | **checked** (new in v1.1): `FTProduct.ft_boxProd`; `Check.lean`: `theorem3`, `main_339_boxProd` | §4 |
| **Theorem 4** | Every connected 4-regular Cayley graph of a finite abelian group has GD+, so satisfies Geodesic Deletion. | **checked** (new in v1.2, by the second proof of §6.3): `GDAbelian.gd_abelian_card_four` | §5 (v1.1), §6.3 |
| **Theorem 5** | Every connected Cayley graph of a finite abelian group with at least 3 vertices has GD+, so satisfies Geodesic Deletion (all degrees). | **checked** (new in v1.2): `GDAbelian.main_abelian_cayley`; `Check.lean`: `main_334_with_abelian_labelling`, `theorem5` | §6 |
| **Theorem 6** | GD+ for every connected Cayley graph Cay(A, S) of any abelian group A, finite or infinite, with S finite and \|S\| ≥ 6. Degree 5 needs finiteness (ℤ × ℤ_2 is the only exception). | degree ≥ 6 **checked**: `GDAbelian.gd_abelian_card_ge_six`; `Check.lean`: `theorem6`, `int123_geodesicDeletion`; the finite degree-5 case is `gd_abelian_card_ge_five`; the infinite degree-5 statements and the ℤ × ℤ_2 example are paper only | §6 |
| **Theorem 5′** | GD+ for Cay(Γ, S), Γ any group, S closed under conjugation with \|S\| ≥ 8 (e.g. Cay(S_n, transpositions), n ≥ 5). | — | §6.5 |
| **Theorem 7**, **Corollary 7′** | Fair Traversal for every connected Cayley graph of a generalized dihedral group Dih(A) or a generalized dicyclic group Dic(A, z), A finite abelian (all dihedral groups Dih(ℤ_m), of order 2m, and the dicyclic and generalized quaternion groups). | **checked** (new in v1.3) for every Dih(A) and for Mathlib's `DihedralGroup n` and `QuaternionGroup n`: `FTDih.main_dih_cayley`, `main_dihedralGroup_cayley`, `main_quaternionGroup_cayley`; `Check.lean`: `main_339_with_dih_labelling`, `main_339_with_dihedralGroup_labelling`, `main_339_with_quaternionGroup_labelling`. Dic(A, z) for every finite abelian A (new in v1.3.1): the model Γ(A, −1, z) of Theorem 8, `Check.lean`: `main_339_with_dic_labelling` | §7 (Lean: §7.8, §8.8) |
| **Theorem 8**, **Corollary 8′** | Fair Traversal for every connected Cayley graph of Γ = A ∪ Aτ, A finite abelian, with τaτ⁻¹ = ka, τ² = z, kz = z, k² ≡ 1 modulo the exponent of A and k ≡ ±1 modulo its odd part (condition (O)); so for every finite group of order 2^a·p^b with a cyclic subgroup of index 2. Refereed by Fable, then by Astra 6.2 and Gemini 4 Neon in the v1.2 release review. **Sharper form** (v1.3, **preliminary**, paper): (O) only modulo the odd part of the exponent of A/⟨F − F⟩. | Theorem 8 **checked** (new in v1.3.1): `FTDih.main_pow_cayley`, `ft_pow`; corollaries `main_semidihedral_cayley`, `main_modular_cayley` (explicit models Γ(ℤ_{2^(n+2)}, 2^(n+1) ∓ 1, 0)); `Check.lean`: `main_339_with_pow_labelling`, `main_339_with_semidihedral_labelling`, `main_339_with_modular_labelling`. Not formalised: the sharper form, Corollary 8′ for abstract groups | §8 (sharper form: §8.7; Lean: §8.8) |
| **Theorem 9** (new in v1.3; **Lean-checked in full**: k² ≡ 1 since v1.4.0/v1.5.0, k² ≡ −1 with m even since v1.6.0, GP(10, 2) since v1.7.0) | Fair Traversal for the generalized Petersen graphs GP(m, k) with k² ≡ 1 (mod m) (all Cayley GP graphs), with k² ≡ −1 (mod m) and m even, and for GP(10, 2). Open here in general: k² ≡ −1 with m odd. Settled there: all 63 graphs with m < 400 by explicit certificates (47 in v1.8.0, the rest in v1.8.3; all 24 with m < 150 Lean-checked, v1.8.0), and, since v1.5.1/v1.5.2/v1.8.2, the families GP(k² + 1, k), k even ≥ 4, GP((k² + 1)/2, k), k odd ≥ 3, GP(a² + b², −a/b) for even b ≤ 10 (Propositions 9.6–9.10, Theorem 9.9; preliminary, one referee per case; Propositions 9.4 and 9.6 Lean-checked as families since v1.10.0). One independent referee (Fable) before the v1.4.0 release reviews (Astra 6.2, Gemini 4 Neon). | k² ≡ 1 **checked** (m even new in v1.4.0, m odd new in v1.5.0): `FTGP.ft_gp_even`, `ft_gp_odd`, `ft_gp_cayley`; `Check.lean`: `theorem9_even`, `theorem9_odd`, `theorem9_cayley`, `gpGraph_isVertexTransitive`. k² ≡ −1 with m even **checked** (new in v1.6.0): `FTGPN.ft_gp_neg_even`; `Check.lean`: `theorem9_neg_even`, `gpGraph_isVertexTransitive_neg`. GP(10, 2) **checked** (new in v1.7.0): `FTGP102.ft_gp_10_2`; `Check.lean`: `theorem9_gp_10_2`; all of Theorem 9: `FTGP102.ft_gp_all`, `Check.lean`: `theorem9` | §9 (Lean: §9.7) |

The Lean theorems of Theorems 1–3 and 5–8 (and Corollary 7′), and of Theorem 9 (all cases), are restated in `Check.lean` with Gillibert's own Left to Solve
definitions (#334 and #339), copied verbatim. `GDProduct.lean` also contains two #334-shaped versions of Theorem 2,
`geodesicDeletion_boxProd` and `gd_boxProd`; these are **corollaries with extra hypotheses** (finite vertex-transitive
factors, and in `gd_boxProd` the conditional form of #334 for both factors), not the one-sided theorem.

**Proof idea for Theorem 1.** Let v(T) = n − n/|⟨T⟩| for T ⊆ S. For each ordering of S, a back-and-forth
("snake") Hamiltonian path through the cosets of the growing subgroups uses each generator class {s, −s} exactly
as often as the greedy (marginal) vector of v says, after pairing each generator with its inverse (Lemma 2, new as
far as we searched). The uniform vector x_s = (n − 1)/|S| satisfies x(T) ≤ v(T) (Lemma 3), so by Weber's theorem (core ⊆ Weber set, 1988, applied to the
dual game; Lemma 4) it is a rational convex combination of greedy vectors. Averaging the corresponding snakes over
all translations makes every edge equally used.

**Proof idea for Theorem 5.** Delete the geodesic one end vertex at a time. If G minus the shorter geodesic is
connected, deleting the end vertex x keeps it connected as long as the neighbours of x off the path lie in one
component (Lemma 5.1). For two such neighbours s, t, the route s, s + t, t avoids the path unless s + t is one of
the two path vertices at distance ≤ 2 from x, or t = −s; so it suffices that the graph of "unblocked" pairs on the
d − 1 off-path neighbours is connected. Each neighbour has at most 3 blocked partners, which settles d ≥ 8 by
counting; d = 5, 6, 7 are a short case analysis with one exception at d = 5 (S = {c, ±a, ±(a + c)}, handled
directly; for infinite A it is a genuine counterexample, ℤ × ℤ_2). Degree 4 peels at a suitable end, and degrees 2–3
are cycles, prisms and Möbius ladders.

**Proof idea for Theorem 7.** Write Dih(A) = A ∪ Aτ and S = R ∪ Fτ. Two families of Hamiltonian paths
(rotations first, and reflections first) realise the greedy vectors of two set functions, for every ordering; a
blend λ of the two, chosen so that the rotation totals match, puts the uniform target in the anticore of the blended
function (two inequality lemmas), and Weber's theorem and translation averaging finish as in Theorem 1. Theorem 8
runs the same argument with side 1 carrying k·R, using "alternating snakes" through cyclic quotients.

**Proof idea for Theorem 9.** For k² ≡ ±1 the translations and the map O_x ↦ I_{kx}, I_x ↦ O_{kx} generate a
vertex-transitive group of automorphisms with two edge orbits, rim edges and spokes. Averaging over it, a mixture of
Hamiltonian paths is fair iff its mean number of spokes is (2m − 1)/3; a path with one spoke exists, so it suffices to
find one Hamiltonian path with at least (2m − 1)/3 spokes. With d = gcd(k + 1, m) ≥ 2 (replace k by −k if needed),
rows x mod d split the graph into "bands" of two rows (and one of three if d is odd), each traversed by a cycle
(every other edge a spoke in the two-row bands; 2p spokes among 6p edges in the three-row band); chaining the bands gives a Hamiltonian path with m or (d − 1)m/d ≥ 2m/3 spokes.
GP(10, 2) is edge-transitive. For k² ≡ −1 and m odd no band exists.

**Proof idea for Theorem 4.** A 4-regular abelian Cayley graph without involutions in S is ℤ²/Λ with the grid
adjacency, for a lattice Λ with no nonzero vector of ℓ¹-norm ≤ 2. A geodesic lifts to a monotone staircase. If no
translate of the staircase by Λ touches another one diagonally (a "contact"), the 8-neighbour collar of each translate
is a closed grid walk that avoids all translates, so every path can be rerouted around them. A contact forces either a
geodesic with at most 3 vertices (and the graph is 4-connected) or the circulants C_n(1, 2), C_n(1, 3), checked
directly. Generating sets with involutions give C_m □ C_4, (Möbius ladder) □ K_2, another lattice graph, Q_4,
K_4 □ K_2 or K_{4,4}, handled by Theorem 2 or directly.

Known ingredients are credited in `NOTE.md` §12: Weber (1988) for Lemma 4 (also Edmonds 1970 and Shapley 1971, since v
is submodular), Mader (1971) for Lemma 3 in substance, Bermond–Favaron–Maheo (1989), from which the 4-valent case of
Theorem 1 already follows, and Esfahanian (1989), from which the hypercube case of Theorem 2 (dimension ≥ 4) follows.
For Theorem 4: the lattice (L-shaped tile) model of 4-regular circulants (Wong–Coppersmith 1974; Fiol et al. 1987) and
its distance formula (Žerovnik–Pisanski 1993), the border-connectedness theorem of digital topology (Rosenfeld 1974;
Kong–Rosenfeld 1989), of which our collar lemma is a special case, and the connectivity bounds of Watkins (1970) and
Boesch–Tindell (1984). For Theorem 7: Hamiltonian paths in these Cayley graphs are known (Witte 1982, Theorem 5.1,
checked in the paper itself for v1.4.0), the even-valency case on Dih(ℤ_p) (order 2p) follows from the
Hamilton decompositions of Zhou et al. (2020), and the reduction of dicyclic to dihedral Cayley graphs is implicit in
Morris–Spiga–Verret (2015).

**Concurrent work on Left to Solve.** Left to Solve PR #13005 (@MattGaiser, opened 27 November 2026, 22:09 UTC)
proves Geodesic Deletion for complete graphs and for Cayley graphs of elementary abelian 2- and 3-groups, and a
product rule; the product rule is our Theorem 2, public earlier the same day in v1.0.0 (GitHub 19:51 UTC, Zenodo
20:49 UTC), and #13005 appears to be independent work. Left to Solve PR #14143 (@amcolex, opened 23:16 UTC; CI queued when we checked) gives a Lean
proof of Geodesic Deletion for all finite abelian Cayley graphs by a different method, with a reduction of the
general conjecture to the remaining cases. It is independent of and concurrent with our Theorem 5, whose Lean proof
first compiled at about 23:15 UTC but was not public until v1.2.0; #14143 is the earliest public claim of that
case that we located. Details in `NOTE.md` §12.

## 3. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.33.1) and Mathlib (commit
`0df444a360eaa60ab8c11dca51a86af692955474`, the v4.33.1 release, which Left to Solve CI uses) are pinned by
`lean-toolchain`, `lakefile.toml` and `lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds FTAbelian.lean, GDProduct.lean, FTProduct.lean, GDAbelian.lean, FTDihedral.lean,
                     # FTPower.lean, FTGP.lean, FTGPNeg.lean, FTGP102.lean, FTGPCert.lean, FTGPFam.lean,
                     # FTGPFamSteps.lean, the generated FTGPB*.lean, FTGPUnifA/B/G/C/D/E/F/T/J/J8/J10/J14/J16/K8/K10/K14/K16.lean and Check.lean
                     # (or ./seqbuild.sh: the same, one module at a time, about 6–9.2 GB of memory each, FTGPB18c25 9.16 GB, FTGPUnifK14 8.40 GB; use a machine with ≥ 16 GB)
```

**Building note (v1.11.0):** modules peak at ≈ 6–7.5 GB of memory (6.0–7.3 GB measured), mostly from importing `FTGPFam` (the import alone
measures about 6 GB); build sequentially (`./seqbuild.sh`) on a machine with ≥ 16 GB. Per-module peaks
(`tools/memgate.py measure`) are listed at the end of `BUILD-LOG.txt`.

The build prints `#print axioms` for each main theorem; each must report only
`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of the 36 proof modules and `Check.lean` with the axiom reports.
A scan for `sorry`, `admit`, `axiom`, `native_decide` and similar escape hatches (run by us and by the release
referees; it is not part of the log) finds no active occurrence in any build target; the textual matches are inside
comments.

Numerics (optional; Python 3.9 or later, standard library only; do not run Python with `-O`, which disables the
assertions that do the checking): `sh code/run_all.sh` reproduces `code/ftab.out`, `code/exhaust.out` and
`code/nonnormal_witness.out` in a few minutes. `ftab.py` and `exhaust.py` run the construction of Theorem 1 in exact
rational arithmetic and count the paths through every edge directly. All 1605 pairs (A, S) with
A ∈ {Z_2, …, Z_14, Z_2², Z_2 × Z_4, Z_3², Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6} and S any symmetric
generating set pass, plus 231 random pairs with |A| ≤ 30 (accepted seeded trials, not deduplicated). Pairs are
counted per group presentation and labelled generating set; isomorphic graphs are not merged.
`nonnormal_witness.py` is the exhaustive search behind the two non-normal examples in `NOTE.md` §2. These scripts
are a sanity check, not part of the proof.

For Theorem 4, `code/deg4/` has the generator of all connected 4-regular abelian Cayley graphs of a given order, an
exhaustive geodesic-deletion check (`geobig.c`) and a check of the type (i) lemmas (`check_lemmas.py`).
`sh code/deg4/run_small.sh` (Python 3.9 or later and a C compiler) reproduces the runs for n ≤ 60 and n ≤ 40 in a few
minutes; the saved outputs also cover n ≤ 200 (90 graphs with more than 10^9 geodesics skipped) and n ≤ 64. No
violation was found. These are sanity checks; the proof of Theorem 4 does not use them.

For Theorem 7, `code/dihedral/` checks the two path families (`exp7.py`), the λ-blend inequalities in exact
arithmetic (`exp6.py`) and the dicyclic edge-set identity (`exp8.py`); for Theorem 8, `code/power/` checks the
families and the blend for random power-map extensions (`run_t8.py`, `blend_t8.py`) and nested realisability
(`test1.py`, `test2.py`). The commands and outputs are listed in `NOTE.md` §7.6 and §8.6. All are sanity checks,
not part of the proofs. (Run them from inside their directories.) For Theorem 9, `code/gp/gp_band.py 400` builds
and checks the band path for all 1,742 pairs (m, k) with 3 ≤ m < 400 in the two congruence families of the proof (`gp_band.out`; GP(10, 2) is handled by edge-transitivity), and
`code/gp/gp_odd.py` finds and checks the paths that settle the nine graphs with k² ≡ −1 and m odd (`gp_odd.out`);
`code/gp/gp_fable_family.py 200` checks the path of Proposition 9.4 for every even k ≤ 200 (`gp_fable_family.out`);
`code/gp/gp_family2.py 401` checks the sequence of Proposition 9.5 for every odd k ≤ 401 (`gp_family2.out`);
`code/gp/gp_family3.py 151` checks the path of Proposition 9.6 for every odd a ≤ 151 (`gp_family3.out`);
both take seconds and need only the Python standard library (`NOTE.md` §9.5).

## 4. The Lean statements

- **`FTAbelian.lean`** (928 lines) contains the proof. Its main theorem is

  ```lean
  theorem FTAbelian.main_abelian_cayley :
      ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
        G.Connected →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
          (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
        2 ≤ Fintype.card V →
        ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
          ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
            (∀ i, (P i).IsHamiltonian) ∧
            ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
  ```

  This is the Left to Solve statement of Fair Traversal (PR #339) with `IsVertexTransitive G` replaced by an
  abelian labelling of the vertices. The conclusion is #339's, word for word. `isVertexTransitive_of_labelling`
  proves that the labelling implies vertex-transitivity, so this is a special case of #339, not a different
  question. The labelling forces 0 ∉ S, S = −S and, with connectivity, ⟨S⟩ = A, so it describes exactly the
  connected Cayley graphs of finite abelian groups. `Walk.IsHamiltonian` is Mathlib's: every vertex occurs exactly
  once.
- **`GDProduct.lean`** (576 lines, new in v1.1) proves Theorem 2:

  ```lean
  def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
    ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
      (H.induce {x | x ∉ p.support}).Connected

  theorem GDProduct.gdPlus_boxProd {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}
      (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) : GDPlus (G₁ □ G₂)
  ```

  `GDPlus` is the conclusion of #334 for one graph, word for word. `gdPlus_boxProd` is the faithful one-sided
  theorem. `geodesicDeletion_boxProd` and `gd_boxProd` are corollaries with extra hypotheses (see §2 above and
  `NOTE.md` §3). `gdPlus_hamming` and `gdPlus_hypercube` give the Hamming graphs and hypercubes.
- **`FTProduct.lean`** (871 lines, new in v1.1) proves Theorem 3 as `FTProduct.ft_boxProd`: for finite
  vertex-transitive `G` and `H` with at least two vertices, `FTConcl G → FTConcl H → FTConcl (G □ H)`, where
  `FTConcl` is #339's conclusion word for word and `IsVertexTransitive` is #339's definition.
- **`GDAbelian.lean`** (3,002 lines, new in v1.2) proves Theorems 5 and 6 and re-proves Theorem 4:

  ```lean
  theorem GDAbelian.main_abelian_cayley :
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
        G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
          ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
        ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
          (G.induce {x | x ∉ p.support}).Connected
  ```

  This is #334's `main` with one added antecedent, the abelian labelling; nothing else differs. `gd_abelian` is the
  paper form, and `gd_abelian_card_ge_six` (degree ≥ 6) assumes no finiteness.
- **`FTDihedral.lean`** (2,677 lines, new in v1.3) proves Theorem 7 (`NOTE.md` §7.8):

  ```lean
  theorem FTDih.main_dih_cayley :
      ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
        G.Connected →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ Dih A)
          (S : Finset (Dih A)), ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
        2 ≤ Fintype.card V →
        ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
          ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
            (∀ i, (P i).IsHamiltonian) ∧
            ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
  ```

  `Dih A` is A ⋊ ⟨τ⟩ (τaτ = −a) on A × Bool; `main_dihedralGroup_cayley n` and `main_quaternionGroup_cayley n` state
  the same with a labelling by Mathlib's `DihedralGroup n` or `QuaternionGroup n`. It imports `FTAbelian.lean` for
  Weber's lemma. The generalized dicyclic groups Dic(A, z) with A not cyclic are not covered by this file (they are
  by `FTPower.lean`, below).
- **`FTPower.lean`** (1,527 lines, new in v1.3.1) proves Theorem 8 (`NOTE.md` §8.8):

  ```lean
  theorem FTDih.main_pow_cayley :
      ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
        G.Connected →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (k : ℤ) (z : A),
          (∀ a : A, k • k • a = a) ∧ k • z = z ∧
          (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∀ a : A, Odd (addOrderOf a) → k • a = ε • a) ∧
          ∃ (e : V ≃ Pw A k z) (S : Finset (Pw A k z)), ∀ u v, G.Adj u v ↔ (e u)⁻¹ * e v ∈ S) →
        2 ≤ Fintype.card V →
        ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
          ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
            (∀ i, (P i).IsHamiltonian) ∧
            ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
  ```

  `Pw A k z` is Γ(A, k, z) on A × Bool (τ = ⟨0, 1⟩); the three hypotheses are k² ≡ 1 on A, kz = z and (O).
  `main_semidihedral_cayley n` and `main_modular_cayley n` cover the models of order 2^(n+3) (the semidihedral and
  modular groups for n ≥ 1; ℤ_4 × ℤ_2 and D_8 for n = 0); with k = −1 the model is Dic(A, z).
  It imports `FTDihedral.lean`. The sharper form (§8.7) and Corollary 8′ for abstract groups are not covered.
- **`FTGP.lean`** (1,087 lines, new in v1.4.0, extended in v1.5.0) proves Theorem 9 for k² ≡ 1 (mod m) (`NOTE.md`
  §9.7); for m even `FTGP.ft_gp_even`, for m odd `FTGP.ft_gp_odd`, together `FTGP.ft_gp_cayley` (the parity cases add `Even m` or `Odd m`):

  ```lean
  theorem FTGP.ft_gp_cayley (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (hk : (m : ℤ) ∣ k * k - 1) :
      ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
        ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (gp m k).Walk (a i) (b i)),
          (∀ i, (P i).IsHamiltonian) ∧
          ∀ e ∈ (gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k'
  ```

  `gp m k` is GP(m, k) on `ZMod m × Bool` (`false`: outer, `true`: inner). It imports `FTPower.lean`. Not covered here:
  k² ≡ −1 (m even: `FTGPNeg.lean`, below), and GP(10, 2).
- **`FTGPNeg.lean`** (879 lines, new in v1.6.0) proves Theorem 9 for k² ≡ −1 (mod m) with m even (`NOTE.md` §9.7):
  `FTGPN.ft_gp_neg_even` has the same conclusion as `FTGP.ft_gp_cayley` with hypotheses `3 ≤ m`, `Even m` and
  `(m : ℤ) ∣ k * k + 1`. GP(m, k) is not a Cayley graph here; the proof symmetrises over the 4m automorphisms
  (x, s) ↦ ((−1)^n k^p x + t, s xor p) (`aut`), counts edge orbits (`sum_E`, `weight`, `orbit_path`), and assembles two
  Hamiltonian paths (`assemble2`). It imports `FTGP.lean`.
- **`FTGP102.lean`** (123 lines, new in v1.7.0) proves Theorem 9 for GP(10, 2) (`FTGP102.ft_gp_10_2`: 60 Hamiltonian
  paths from a perfect 1-factorization, each edge on 38, checked by `decide`) and Theorem 9 in full
  (`FTGP102.ft_gp_all`). It imports `FTGPNeg.lean`.
- **`FTGPCert.lean`** (506 lines, new in v1.8.0): `FTGPC.ft_of_path` and 24 certificates (open case, m < 150), each a
  Hamiltonian path checked by `decide` (`NOTE.md` §9.4). It imports `FTGPNeg.lean`.
- **`Check.lean`** restates the results without using the definitions of the proof files (three displayed
  exceptions: `GDProduct.hammingGraph`, `FTDih.Dih` and `FTDih.Pw`, whose multiplications are displayed). It copies #339's
  `IsVertexTransitive` and conclusion (`FairFamily`) and #334's conclusion (`GeodesicDeletion`) verbatim, checks by
  `Iff.rfl` that `GDPlus` and `FTConcl` are these definitions, and proves
  - `main_339_with_abelian_labelling`: #339's statement with all of its hypotheses kept and the labelling added;
  - `theorem1`: Theorem 1 for a Cayley graph `cay A S` (`a ~ b ↔ b - a ∈ S`) written out from scratch, under
    `0 ∉ S`, `S = -S`, `⟨S⟩ = A` and `2 ≤ |A|`;
  - `cycle5_fair`: the hypotheses are satisfiable (the 5-cycle Cay(ℤ/5, {1, 4}));
  - `theorem2`: Theorem 2 with #334's conclusion, and `main_334_boxProd`, the corollary with extra hypotheses;
  - `theorem3`: Theorem 3 with #339's definitions and explicit binders, and `main_339_boxProd`: when G and H satisfy
    all hypotheses and the conclusion of #339, so does G □ H;
  - `main_334_with_abelian_labelling` (new in v1.2): #334's statement with all of its hypotheses kept and the
    labelling added; an elaborator check that `GDAbelian.main_abelian_cayley` has #334's type plus that one
    antecedent; `theorem5` for `cay A S`; `theorem6` for any abelian group with |S| ≥ 6;
  - non-vacuity: `rook33_geodesicDeletion` (K_3 □ K_3), the hypercubes, `cycle5_box_cycle5_fair` (C_5 □ C_5),
    `cycle5_geodesicDeletion` (C_5) and `int123_geodesicDeletion` (the infinite graph Cay(ℤ, {±1, ±2, ±3}));
  - `main_339_with_dihedralGroup_labelling`, `main_339_with_quaternionGroup_labelling` and
    `main_339_with_dih_labelling` (new in v1.3): #339's statement with all of its hypotheses kept and a labelling by
    `DihedralGroup n`, `QuaternionGroup n` or `Dih A` added, elaborator checks of the `FTDih` types, and non-vacuity on
    the complete graphs of D_3 and Q_8;
  - `main_339_with_pow_labelling`, `main_339_with_semidihedral_labelling` and `main_339_with_modular_labelling` (new
    in v1.3.1): #339's statement with all of its hypotheses kept and a labelling by `Pw A k z` (with (O)) or by the
    semidihedral or modular model added, `main_339_with_dic_labelling` for Dic(A, z), non-vacuity on the complete graph of the SD₁₆ model (`sd16_complete_fair`, new in v1.3.2), an elaborator check of `FTDih.main_pow_cayley`'s type, the multiplication
    and inverse of `Pw A k z` checked by `rfl`, and the defining relations of the SD₃₂ model checked by `decide`;
  - `theorem9_even` (new in v1.4.0): Theorem 9 for m even and k² ≡ 1 with #339's conclusion, for GP(m, k) written
    out from scratch (`gpGraph`, identified with `FTGP.gp` by `gpGraph_eq`); `gpGraph_isVertexTransitive` (these
    graphs are in #339's class); non-vacuity on GP(4, 1) (the cube) and GP(8, 3) (the Möbius–Kantor graph);
  - `theorem9_odd` and `theorem9_cayley` (new in v1.5.0): the odd case and all of k² ≡ 1; non-vacuity on GP(5, 1)
    and GP(15, 4);
  - `theorem9_neg_even` and `gpGraph_isVertexTransitive_neg` (new in v1.6.0): k² ≡ −1 with m even; non-vacuity on
    GP(10, 3) and GP(26, 5);
  - `theorem9_gp_10_2` and `theorem9` (new in v1.7.0): GP(10, 2), and Theorem 9 in full with #339's conclusion;
  - and it prints the axioms of every main theorem.

**Not formalised:** Theorems 1′ and 5′, Proposition 9.5 as a family (the case a = b ± 1 of Theorem 9.9 is Lean-checked since v1.15.0 for every even b ≥ 4: `family_unifA`, `family_unifB`; the Fair Traversal conclusion of all of Theorem 9.12 since v1.16.0: `family_unifA`, `family_unifB`, `family_unifCD`, combined in `family_unif`; Theorem 9.13 since v1.17.0: `family_unifE`, `family_unifF`, `family_unifT1`, `family_unifT2`; Theorem 9.14 since v1.18.0: `family_unifJ`, and `family_unifK` for (K) with a > 3; the Fair Traversal conclusions of 9.4, 9.6 are Lean-checked since v1.10.0, of 9.7–9.10 and Theorem 9.9 for b ≤ 10 since v1.11.0: `Check.lean` `prop9_4`, `prop9_6''`, `family_b*`), Theorem 9.14 (K) at a = 3 (paper proof for b ≢ 8 (mod 12); for b ≡ 8 (mod 12) the prescribed ends fail), the sharper form of Theorem 8, Corollary 8′ for abstract groups, the infinite degree-5 statements
of Theorem 6, Corollary 2.2, and the lattice proof of Theorem 4 (paper proofs in `NOTE.md`). This is not a Left to Solve submission, because the Left to Solve
statements are the full conjectures.

## 5. What is new

New as far as we searched (Gillibert's repository and PRs, Left to Solve, Zenodo, GitHub, ProofAtlas and arXiv,
27 November 2026; repeated for Theorem 4; apart from our own v1.0.0 release): Theorems 1, 1′, 2, 3 and 4, Lemma 2, and Corollary 2.2. Lemma 4 is Weber's
theorem and Lemma 3 is known in substance. In Theorem 4 the lattice model and its distance formula are standard and
the collar lemma is a case of a known theorem of digital topology; the contact analysis is new as far as we searched.
Gillibert's notes contain the cases of cycles and complete graphs. Several classical papers were checked through
abstracts and secondary sources only; `NOTE.md` §12 marks them.

For v1.2 (searched again 27 November 2026, 23:10–23:45 UTC): Theorem 5 is not in the literature as far as we
searched but was proved concurrently and independently in Left to Solve PR #14143 (above); the peeling method,
Theorem 6 with the ℤ × ℤ_2 example, Theorem 5′ and Theorem 7 are new as far as we searched (Hamiltonian paths for
the groups of Theorems 7 and 8 are known, Witte 1982, and the dicyclic-to-dihedral reduction is known in substance).
Theorem 8 has had only a recency check.

For v1.3 (28 November 2026): Theorem 9 and the sharper form of Theorem 8 have had only a recency check (Left to Solve
PRs, GitHub, Zenodo; repeated for v1.3.1 on 28 November 2026); the vertex-transitive and Cayley classifications of generalized Petersen graphs are known
(Frucht–Graver–Watkins 1971, Nedela–Škoviera 1995) and are cited, not reproved.

## 6. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics (all theorems with proofs), the Lean summary, novelty, credits and concurrent work |
| `FTAbelian.lean` | the Lean proof of Theorem 1 |
| `GDProduct.lean` | the Lean proof of Theorem 2 and of Corollary 2.1 for Hamming graphs and hypercubes |
| `FTProduct.lean` | the Lean proof of Theorem 3 |
| `GDAbelian.lean` | the Lean proof of Theorems 4 (second proof), 5 and 6 (degree ≥ 6) |
| `FTDihedral.lean` | the Lean proof of Theorem 7 (generalized dihedral groups; dihedral and dicyclic groups of Mathlib) |
| `FTPower.lean` | the Lean proof of Theorem 8 (power-map extensions Γ(A, k, z); semidihedral and modular models) |
| `FTGP.lean` | the Lean proof of Theorem 9 for k² ≡ 1 (mod m) (all Cayley generalized Petersen graphs) |
| `FTGP102.lean` | the Lean proof of Theorem 9 for GP(10, 2), and Theorem 9 in full |
| `FTGPCert.lean` | Lean-checked Fair Traversal for the 24 open-case graphs (k² ≡ −1, m odd) with m < 150 |
| `FTGPNeg.lean` | the Lean proof of Theorem 9 for k² ≡ −1 (mod m), m even (non-Cayley; symmetrisation over 4m automorphisms) |
| `CHANGELOG.md` | what changed in each version |
| `Check.lean` | the independent restatement and the axiom report |
| `BUILD-LOG.txt` | a from-scratch build on the pinned toolchain |
| `code/` | exact-arithmetic checks of Theorem 1's construction, and the search behind the non-normal examples (not needed for the proofs) |
| `code/deg4/` | sanity checks of Theorem 4 (not needed for the proof) |
| `code/dihedral/`, `code/power/` | sanity checks of Theorems 7 and 8 (not needed for the proofs) |
| `code/gp/` | the band-path check of Theorem 9, the checks of Propositions 9.4–9.8 (`gp_fable_family.py`, `gp_family2.py`, `gp_family3.py`, `gp_family4.py`, `gp_family5.py`, `gp_family_b.py`), and the certificate table for the open case with m < 400 (`gp_open_certs_lt400.{json,md}`, `verify_certs.py`, search scripts in `search/`) |
| `REVIEW-RESPONSES.md`, `reviews/` | referee reviews of the mathematics and of this package before publication, and our responses |

## 7. Authorship, AI disclosure, license

- **Author:** Ming-Chih Kao (GitHub @koolkao).
- **AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code agents
  (Anthropic) directed by the author. Brainstorms with Gemini 4 Neon (Google) gave the idea of Theorem 2 and the sketch
  of Theorem 3; Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example and refereed the draft. For
  v1.1, Fable proposed the contact and collar argument of Theorem 4 and the counting form of Theorem 3 used in Lean,
  and Gemini 4 Neon independently proposed another proof of Theorem 4. For v1.2, the peeling proof of Theorems 4–6
  and 5′ and the proof of Theorem 8 are ours; the proof of Theorem 7 was proposed by Gemini 4 Neon in a brainstorm
  and checked and written out by us; Fable refereed Theorems 5–8 inside the project and found the ℤ × ℤ_2 example.
  Astra 6.2 (OpenAI) and Gemini 4 Neon refereed the mathematics (v1.0, Theorem 4, and Theorems 5–7) independently, and reviewed
  releases v1.0.0–v1.2.0 separately before publication (`reviews/`; v1.3.0 had one referee, Fable; v1.3.1 was
  reviewed by Astra 6.2 and Gemini 4 Neon); in those reviews they also supplied the two non-normal examples and the proof for
  Petersen □ C_m in `NOTE.md`. For v1.3, the Lean proof of Theorem 7 was written by a Claude Code agent; Fable proposed
  the band construction of Theorem 9 and the sharper form of Theorem 8 in brainstorms and refereed Theorem 9; the rest
  of Theorem 9 is ours. For v1.5.1, Fable gave the construction and proof of Proposition 9.4 (GP(k² + 1, k), k even)
  in a brainstorm, and Astra 6.2 refereed it; the checker script is ours. For v1.5.2, the sign rule of Proposition 9.5
  was read off our searches, Fable gave the proof in a brainstorm, and Astra 6.2 refereed it. For v1.6.0, the Lean proof of Theorem 9 for k² ≡ −1 with m even was
  written by a Claude Code agent. For v1.7.0, the Lean proof for GP(10, 2) (and the perfect 1-factorization behind
  it, found by computer search) was by a Claude Code agent. For v1.8.0, the certificates, their searches and the Lean
  certificate module were by a Claude Code agent; the rim-run scheme is from a Fable brainstorm. For v1.8.2, the endpoint formulas of Proposition 9.6 came from our
  searches, Fable gave the proof, and Astra 6.2 refereed it. For v1.3.1, the Lean proof of Theorem 8 was written by a Claude Code agent. For v1.4.0, the Lean proof of
  Theorem 9 for m even and k² ≡ 1 was written by a Claude Code agent, and for v1.5.0 the odd case (band paths,
  Fable's construction) also. The author directed
  the work and is responsible for it.
- **Credit:** the conjectures and their Lean statements are Luc Gillibert's.
- **License:** Apache License 2.0 (`LICENSE`) for the code and text in this repository. The conjecture statements
  quoted in `NOTE.md`, and the definitions and statement text copied from the Left to Solve statements into
  `FTAbelian.lean`, `GDProduct.lean`, `FTProduct.lean`, `GDAbelian.lean`, `FTDihedral.lean`, `FTPower.lean`, `FTGP.lean`, `FTGPNeg.lean`, `FTGP102.lean`, `FTGPCert.lean` and `Check.lean`, are Gillibert's and are reproduced for
  reference only; they are not covered by this license.

To cite, see `CITATION.cff`.
