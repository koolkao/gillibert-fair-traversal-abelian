# Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)

Ming-Chih Kao. Version 1.18.0, 29 November 2026 (v1.0.0 and v1.1.0: 27 November 2026; v1.2.0 to
v1.14.0: 28 November 2026; v1.15.0 to v1.17.0: 29 November 2026).

**New in v1.18.0:** **Theorem 9.14 Lean-checked ((J) all a; (K) all a > 3)** (its Fair Traversal conclusion, for
every even b ≥ 8 with 3 ∤ b and every k with bk ≡ ±a (mod m)). (J), every a ≡ 2b − 3 (mod 2b): a hand-written module
of generic lemmas `FTGPUnifJ.lean` and four modules `FTGPUnifJ8.lean`, `FTGPUnifJ10.lean`, `FTGPUnifJ14.lean`, `FTGPUnifJ16.lean`, one per
class b ≡ 8, 10, 2, 4 (mod 12) (b = 12n + 8, 12n + 10, 12n + 14, 12n + 16, a = (2s + 2)b − 3), generated from block
descriptions of the rule path (`code/gp/gen3/unif/leanJK/`, checked against the rule path for every admissible b ≤ 60,
s ≤ 4) and touched up by hand, symbolic in (n, s), no `decide` (`FTGPU.ft_unifJ8`, `ft_unifJ10`, `ft_unifJ14`,
`ft_unifJ16`); `Check.lean` `family_unifJ` (both signs) with four examples. (K), every a ≡ 3 (mod 2b) with a > 3
(a = 2(s + 1)b + 3): four modules `FTGPUnifK8.lean`, `FTGPUnifK10.lean`, `FTGPUnifK14.lean`, `FTGPUnifK16.lean` built
the same way on `FTGPUnifJ` (`FTGPU.ft_unifK8`, `ft_unifK10`, `ft_unifK14`, `ft_unifK16`); `Check.lean` `family_unifK`
(both signs) with four examples. a = 3 in (K) is not in Lean (for b ≡ 8 (mod 12) the prescribed (K) ends fail there (not a counterexample to Fair Traversal: GP(73, 27), a = 3, b = 8, is Lean-checked by `family_unifT1`);
for the other b it is a paper proof). **Fair Traversal
work in this repository is winding down after this release**; the open cases and next steps are listed at the end of
§9.4 ("Open cases and next steps").

**New in v1.17.0:** **Theorem 9.11 now covers b = 18, Lean-checked for every odd a with 3 ∤ a** (all 12 classes of a
mod 36, no excluded value; every k with 18k ≡ ±a (mod m)): 12 new generated modules `FTGPB18c{1,5,7,…,35}.lean`
from the rules `code/gp/gen3/rules_b18.txt`, `Check.lean` `family_b18_core`, `family_b18` with examples GP(373, 269),
GP(949, 684), GP(1285, 498). The classes 7, 25, 31, which the earlier anneals could not solve, were found with a new
*unit* ansatz (`code/gp/gen3/run18/anneal3.c`: pairs of dominoes of the shape of the units of Theorem 9.12).
**Theorem 9.13 (new; paper proof, and its Fair Traversal conclusion Lean-checked):** for four further families with
b even, the row alone (no dominoes) gives a Hamiltonian path with m − a spokes, hence Fair Traversal: (E) a ≡ b + 3 and
(F) a ≡ b − 3 (mod 2b), 3 ∤ b, b ≥ 8; (T1) b ≡ 2 (mod 6), b ≥ 8, a ≡ (b + 1)/3 (mod 2b); (T2) b ≡ 0 (mod 6), b ≥ 18,
c = (b − 3)/3 coprime to b, a ≡ c (mod 2b) (the (T2) rule fails for b = 6). Proof by Fable 5.2, refereed by Astra 6.2
(correct after five fixes, applied; `reviews/gp-uniform-*-EFT.md`). Lean: three new hand-written modules
`FTGPUnifE.lean`, `FTGPUnifF.lean`, `FTGPUnifT.lean`, symbolic in the b-parameter and s (no `decide`), and
`Check.lean` `family_unifE`, `family_unifF`, `family_unifT1`, `family_unifT2` (both signs) with examples; Lean checks a
Hamiltonian path with at least (2m − 1)/3 spokes and Fair Traversal, while the exact spoke count m − a and the
identification of the Lean path with the row rule are the paper's (and checked numerically). **Theorem 9.14 (new; paper
proof, not Lean-checked):** two uniform domino families, (J) a ≡ 2b − 3 and (K) a ≡ 3 (mod 2b), every even b ≥ 8 with
3 ∤ b (in (K) except a = 3 when b ≡ 8 (mod 12)); proof by Fable 5.2, refereed by Astra 6.2 (correct after five fixes,
applied; `reviews/gp-uniform-*-JK.md`). Computer only (no proof): rules for 15 of the 16 classes of b = 20 and all 20
classes of b = 22 (§9.4).

**New in v1.16.0:** **the Fair Traversal conclusion of Theorem 9.12 is now Lean-checked for all four classes: cases (C) and (D) for every even b ≥ 4 and every s**
(a ≡ 1 (mod 2b): a = 2sb + 1, s ≥ 1; a ≡ 2b − 1 (mod 2b): a = 2(s + 1)b − 1, s ≥ 0; every k with bk ≡ ±a (mod m)):
three new hand-written modules, `FTGPUnifG.lean` (shared blocks: ascending and descending bands, band-0 double
columns, the 4-chain blocks of period 4 and block lists), `FTGPUnifC.lean` (`FTGPU.ft_unifC0`, `ft_unifC2`: b ≡ 0, 2
(mod 4)) and `FTGPUnifD.lean` (`ft_unifD0`, `ft_unifD2`), symbolic in b = 4n + 4 or 4n + 6 and s (no `decide`), and
`Check.lean` `family_unifCD` (both signs) with eight non-vacuity examples. The paths are Fable's σ/τ paths of
Theorems C0, C2, D0, D2 (`reviews/gp-uniform-fable-proof-CD.md`) in rim coordinates; `code/gp/gen3/unif/leanCD.py`
checks the same lists numerically. With `family_unifA`, `family_unifB` (v1.15.0), Fair Traversal of GP(a² + b², k),
bk ≡ ±a, is Lean-checked for every even b ≥ 4 and every odd a ≥ 3 with a ≡ ±1 (mod b); Lean checks a Hamiltonian
path with at least (2m − 1)/3 spokes, the exact spoke count m − a − 4n is the paper's (§9.4).

**New in v1.15.0:** **Theorem 9.12, cases (A) and (B), Lean-checked for every even b ≥ 4 and every s** (a ≡ b ± 1
(mod 2b): a = (2s + 1)b ± 1; every k with bk ≡ ±a (mod m)): two new modules `FTGPUnifA.lean`, `FTGPUnifB.lean`
(namespace `FTGPU`), written by hand and symbolic in both parameters (b = 2n + 4 and s; no `decide`), and
`Check.lean` `family_unifA`, `family_unifB` with non-vacuity examples. The Hamiltonian paths are Fable's σ/τ paths of
Theorems A and B (`reviews/gp-uniform-fable-proof-AB.md`) written in rim coordinates as nested blocks of zigzag
bands; `code/gp/gen3/unif/leanAB.py` checks the same lists numerically. Consequences: the pair (a, b) = (15, 14), left
to the computer in Theorem 9.11, and Theorem 9.9 for a = b ± 1 (all even b ≥ 4) are now Lean-checked. At v1.15.0 cases (C)
and (D) (a ≡ 1, 2b − 1 (mod 2b)) had paper proofs with computer checks (Lean-checked in v1.16.0; §9.4).

**New in v1.14.0:** **Theorem 9.12 (paper proof; was Remark 9.12, a computer check):** for every even b ≥ 4 and
every odd a ≥ 3 with a ≡ ±1 (mod b) (the classes a ≡ 1, b − 1, b + 1, 2b − 1 (mod 2b)), the uniform row-plus-dominoes
rule of v1.13.0 gives a Hamiltonian path of GP(a² + b², k) (bk ≡ ±a) with at least (2m − 1)/3 spokes, so Fair
Traversal holds: infinitely many new open-case graphs for every even b ≥ 18. Proof by Fable (no tools), refereed by
Astra 6.2 (correct after fixes, applied: a block length, a column-parity sentence, the rim-parity derivation and a boundary case; the rules and paths are unchanged); the explicit block lists of the proof are machine-checked
against the rule's path for every even b ≤ 60 and s ≤ 8 (`code/gp/gen3/unif/fableAB.py`, `fableCD.py`); at
v1.14.0 not Lean-checked for general b (Lean-checked in v1.15.0, v1.16.0; §9.4). No Lean file changed.

**New in v1.13.0:** **Theorem 9.11 now covers b = 16, Lean-checked for every odd a** (open case k² ≡ −1, m odd,
m = a² + 256, every k with 16k ≡ ±a (mod m); no excluded value): `Check.lean` `family_b16`, 16 new generated modules
`FTGPB16c{1,3,…,31}.lean` (one per odd class of a mod 32), built from the rules `code/gp/gen3/rules_b16.txt` of v1.12.0
by the same pipeline, with non-vacuity examples GP(265, 83), GP(281, 53), GP(265, 182). **Remark 9.12 (computer check,
not a proof):** explicit rules, uniform in b, for the four classes a ≡ 1, b − 1, b + 1, 2b − 1 (mod 2b) (that is,
a⁻¹ ≡ ±1 (mod b)), checked for every even b with 4 ≤ b ≤ 100 and every a ≥ 3 in these classes up to a ≤ 401
(b ≤ 60) resp. a ≤ 801 (62 ≤ b ≤ 100) (§9.4).

**New in v1.12.1** (review round 18, Gemini 4 Neon): status lines, wording of the proof of Theorem 9.11 (what Lean and
what the computer checks), `family_b14` docstring, a hardened `checkrules.py`. No theorem changed.

**New in v1.12.0:** **Theorem 9.11: Fair Traversal for even member b = 12 and b = 14, Lean-checked except (a, b) = (15, 14)** (open case
k² ≡ −1, m odd, m = a² + b²): `Check.lean` `family_b12` (every odd a with 3 ∤ a) and `family_b14` (every odd a with
7 ∤ a, a ≠ 15), for every k with b·k ≡ ±a (mod m); 20 new generated modules `FTGPB12c*.lean`, `FTGPB14c*.lean`, one
per class of a mod 2b, by the v1.11.0 pipeline; (15, 14) is computer-checked. The rules (row 0 of crossing cells, at most five (b = 12) resp. seven (b = 14) vertical dominoes,
two ends, all in torus coordinates near the origin) are new: they were found by a simulated-annealing search
(`code/gp/gen3/anneal.c`) that minimises the number of components of the forced structure over three values of a in
the class at once. **Computer check for b = 16** (not a proof for all a): the same search finds a rule for every
odd class of a mod 32 coprime to 16, and each rule is checked by the independent path builder `code/gp/gen2/ftpath.py` for every
coprime odd a with 3 ≤ a ≤ 401 (a = 1 is Proposition 9.4) (§9.4, table in `code/gp/gen3/`). No paper proofs were written for the new classes;
the Lean modules are the proofs for b = 12, 14. A uniform rule for all b is still open.

**New in v1.11.1** (review round 17): `family_b4` … `family_b10` and the new `prop9_6''` accept both signs, b·k ≡ ±a
(mod m) (via `FTGP102.gp_neg`), so the canonical representatives are covered directly; non-vacuity examples GP(25, 7),
GP(61, 11), GP(73, 27), GP(109, 33), GP(53, 23); wording: Lean checks the Fair Traversal conclusions of the propositions
(the exact spoke counts are checked by computer); stale status lines; README build and memory notes. Only `Check.lean`
changed among the Lean files.

**New in v1.11.0:** **Theorem 9.9 is Lean-checked for b ≤ 10** (the even member b of m = a² + b²): `Check.lean`
`family_b4`, `family_b6`, `family_b8`, `family_b10` state Fair Traversal (#339's conclusion) for GP(m, k), m = a² + b²,
for **every** odd a (3 ∤ a for b = 6, 5 ∤ a for b = 10) and every k with b·k ≡ −a (mod m) (k ↦ −k gives the same
graph); `prop9_6'` does the same for b = 2, a ≥ 5. The Fair Traversal conclusions of Propositions 9.7–9.10 are thereby Lean-checked as families (via paths with at least (2m − 1)/3 spokes; the exact spoke counts and the identification of the generated lists with the crossing-set construction are checked by computer), for
all a in every class, including the small a that their paper proofs exclude. The 24 classes of a modulo 2b are 24
generated modules `FTGPB{b}c{c}.lean`: the Hamiltonian path of the row-and-patch rule of §9.4 is computed for six
values of a in the class, split automatically into fixed and repeated blocks whose entries are polynomials in the class
parameter, and the Lean proof (length, covering, adjacency, spoke bound, for all parameter values) is generated and
checked (`code/gp/lean-gen/`). The Lean proofs use only the rules (crossing sets and ends), not the paper proofs.
Theorem 9.9 remains paper only for a = b ± 1 with b ≥ 12 (Proposition 9.5); b = 2 with a = 1, 3 are GP(5, 2) and
GP(13, 5), Lean-checked as certificates.

**New in v1.10.1** (corrections, no theorem or Lean file changed): fixes from the Astra 6.2 review of v1.10.0 (the
Lean theorems check the Fair Traversal conclusion, through a path with at least (2m − 1)/3 spokes, not the exact spoke
counts of Propositions 9.4 and 9.6; stale status lines in §9, §11 and the README; module list and line count), and
page-level citations of Witte–Gallian (1984), Marušič (1983, new reference) and Bermond–Favaron–Maheo (1989), now
read (§12).

**New in v1.10.0:** **Propositions 9.4 and 9.6 are Lean-checked as infinite families** (`FTGPFam.lean`; restated in
`Check.lean` §9 as `prop9_4` and `prop9_6`): Fair Traversal (statement #339, conclusion word for word) for GP(k² + 1, k),
every even k ≥ 4, and for GP(a² + 4, a·(a − 1)/2 + 2) (k ≡ −a/2), every odd a ≥ 5. The explicit Hamiltonian paths
of the paper proofs are written as lists of parametrised blocks; Lean checks for all parameters that the list has
length 2m, visits every vertex, follows edges and has at least (2m − 1)/3 spokes (generic theorems `ft_of_ylist`,
`ft_of_zlist` on top of `FTGPC.ft_of_path`). Propositions 9.5 and 9.7–9.10 and Theorem 9.9 stay paper only.

**New in v1.9.0:** **Theorem 9.9** (preliminary, paper only): in the open case k² ≡ −1, m odd, Fair Traversal holds
whenever the even member b of the attached representation m = a² + b² is at most 10 (or a = 1, or a = b ± 1). New
ingredients: **Propositions 9.9 (b = 8) and 9.10 (b = 10)**, row 0 of crossing cells plus up to four vertical dominoes,
with explicit ends in each class of a mod 2b; 16 Fable proofs, each refereed by Astra 6.2. Lean files unchanged from
v1.8.0.

**New in v1.8.5:** **Proposition 9.8** (preliminary, paper only; proofs by Fable, each of four classes refereed by
Astra 6.2): Fair Traversal for GP(a² + 36, −a/6), a odd, 3 ∤ a (m = 61, 85, 157, 205, …), the case b = 6, a fifth
infinite family in the open case; row 0 of crossing cells plus, for a ≡ ±1 (mod 12), a domino or 2 × 2 patch. Lean
files unchanged from v1.8.0.

**New in v1.8.4:** **Proposition 9.7** (preliminary, paper only; proofs by Fable, each case refereed by Astra 6.2):
Fair Traversal for GP(a² + 16, −a/4), a odd ≥ 5 (m = 41, 65, 97, 137, …), the case b = 4 of m = a² + b², a fourth
infinite family in the open case; one rim run of a crossing cells for a ≢ 1 (mod 8), two runs (1 and a − 1 cells)
for a ≡ 1 (mod 8). Lean files unchanged from v1.8.0.

**New in v1.8.3:** the computer-certified table for the open case k² ≡ −1, m odd, is now **complete for m < 400**:
all 63 graphs have a certificate (the 16 left open in v1.8.0–v1.8.2 by a two-rim-run scheme, §9.4), so Fair Traversal
holds for every vertex-transitive GP(m, k) with m < 400 (computer-certified; Lean-checked for m < 150). Citations of
Mader (1971), Esfahanian (1989) and Chen–Quimpo (1981) checked against the papers (§12). Lean files unchanged from v1.8.0.

**New in v1.8.2:** **Proposition 9.6** (preliminary, paper only; proof by Fable, refereed by Astra 6.2): Fair Traversal
for GP(a² + 4, −a/2), a odd ≥ 5 (m = 29, 53, 85, 125, …), a third infinite family in the open case k² ≡ −1, m odd
(the case b = 2 of m = a² + b²), by the one-rim-run construction with explicit ends. Lean files unchanged from v1.8.0.

**New in v1.8.1:** corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.8.0 (`REVIEW-RESPONSES.md` round 15):
`code/gp/verify_certs.py` now checks the exact vertex set (the v1.8.0 script accepted malformed paths; all 47 published
certificates pass the stricter check) and the census; stale "unsettled" statements in §9 are dated. Lean files
unchanged from v1.8.0.

**New in v1.8.0:** **Lean-checked Fair Traversal in the open case** k² ≡ −1, m odd, for every such GP(m, k) with
m < 150 (24 graphs; `FTGPCert.lean`): a generic theorem `FTGPC.ft_of_path` (for any m ≥ 3 with k² ≡ −1, one Hamiltonian
path with at least (2m − 1)/3 spokes gives Fair Traversal, via the symmetrisation of `FTGPNeg.lean`) and explicit
certificates checked by `decide`. Computer-certified (exact paths, independently re-checked) for 47 of the 63 graphs
with m < 400 (`code/gp/gp_open_certs_lt400.md`); the other 16 are listed and not claimed. The `ft_gp_all` docstring and
the `Check.lean` §9 title are corrected (deferred from v1.7.1).

**New in v1.7.1:** documentation corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.7.0 (`REVIEW-RESPONSES.md`
round 14). No theorem changed; Lean files unchanged from v1.7.0. Note: the docstring of `FTGP102.ft_gp_all` says the
three cases are "all vertex-transitive GP(m, k)"; correctly, they are all vertex-transitive GP(m, k) **except the open
case k² ≡ −1 with m odd** (e.g. the Petersen graph GP(5, 2)). The Lean statement is correct; the docstring will be fixed
in the next Lean release.

**New in v1.7.0:** **Theorem 9 is now Lean-checked in full.** The last case, GP(10, 2) (the dodecahedron), is
`FTGP102.ft_gp_10_2` (`FTGP102.lean`): a perfect 1-factorization gives three Hamiltonian cycles covering every edge
twice, hence 60 Hamiltonian paths covering every edge 38 times, checked by `decide`. `FTGP102.ft_gp_all` and
`Check.lean` §9 `theorem9` state Theorem 9 in full (k² ≡ 1; k² ≡ −1 with m even; m = 10, k ≡ ±2). Still paper only and
**preliminary**: Propositions 9.4 and 9.5 (the open case k² ≡ −1, m odd). Three docstring corrections deferred from
v1.6.1 are in.

**New in v1.6.1:** documentation corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.6.0 (`REVIEW-RESPONSES.md`
round 13). No theorem changed; Lean files unchanged from v1.6.0 (three docstring corrections are deferred to the next
Lean release).

**New in v1.6.0:** Theorem 9 is now **Lean-checked also for k² ≡ −1 (mod m) with m even** (`FTGPNeg.lean`,
`FTGPN.ft_gp_neg_even`; `Check.lean` §9: `theorem9_neg_even`, `gpGraph_isVertexTransitive_neg`; §9.7). These graphs are
not Cayley graphs; the proof symmetrises over the explicit group H of §9.1. So Theorem 9 is Lean-checked in every case
except GP(10, 2). Still paper only and **preliminary**: GP(10, 2) and Propositions 9.4 and 9.5. Docstring corrections
deferred from v1.5.1 are in.

**New in v1.5.2:** **Proposition 9.5** (preliminary, paper only; proof by Fable, refereed by Astra 6.2): an explicit
alternating sequence, hence a Hamiltonian path through all spokes and Fair Traversal, for GP((k² + 1)/2, k), k odd ≥ 3
(m = 5, 13, 25, 41, 61, 85, 113, …), a second infinite family in the open case. Lean files unchanged from v1.5.0.

**New in v1.5.1:** **Proposition 9.4** (preliminary, paper only; construction due to Fable, refereed by Astra 6.2):
Fair Traversal for the infinite family GP(k² + 1, k), k even ≥ 4, in the open case k² ≡ −1 with m odd. Also
corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.5.0 (`REVIEW-RESPONSES.md` round 12): historical status
lines dated, the §9 status paragraph, and the account of the searches in §9.4. The Lean files are unchanged from
v1.5.0 (two docstring corrections in `FTGP.lean` and `Check.lean` are deferred to the next Lean release; see round 12).

**New in v1.5.0:** Theorem 9 is now **Lean-checked for every Cayley generalized Petersen graph**, i.e. for all
m ≥ 3 and k² ≡ 1 (mod m) (`FTGP.ft_gp_cayley`; m odd: `FTGP.ft_gp_odd`, by the band paths of §9.2 or Lemma 8.A (a);
`Check.lean` §9: `theorem9_odd`, `theorem9_cayley`; §9.7). Still paper only and **preliminary**: Theorem 9 for
k² ≡ −1 with m even, and for GP(10, 2). The case k² ≡ −1 with m odd remains open here.

**New in v1.4.1:** corrections from the Astra 6.2 and Gemini 4 Neon reviews of v1.4.0 (`REVIEW-RESPONSES.md` round
11); no theorem and no Lean file changed. §9.2 now states the hypothesis gcd(k, m) = 1 that the band construction
uses (it fails for GP(6, 2)); the vertex-transitive exception is (m, k) = (10, ±2); §9.7 wording; stale status lines.

**New in v1.4.0:** Theorem 9 is now **Lean-checked in the case m even, k² ≡ 1 (mod m)** (`FTGP.lean`,
`FTGP.ft_gp_even`; restated in `Check.lean` §9 against #339's conclusion; §9.7). At v1.4.0 still paper only and
**preliminary** (m odd Lean-checked since v1.5.0): Theorem 9 for m odd with k² ≡ 1, for k² ≡ −1 with m even, and for GP(10, 2). The case k² ≡ −1 with
m odd remains open here.

**New in v1.3.2:** corrections only (wording inside `FTPower.lean`, the non-vacuity example `sd16_complete_fair` in
`Check.lean` §8, metadata); no theorem changed.

**New in v1.3.1:** Theorem 8 is now **Lean-checked** (`FTPower.lean`, restated in `Check.lean` §8 against #339) for
every group Γ(A, k, z) satisfying (O), including explicit models of the semidihedral and modular 2-groups (§8.8); its
label "preliminary" is lifted for the statement of Theorem 8 itself. Still paper only and **preliminary**: the sharper
form of §8.7, Corollary 8′ for abstract groups (the identification Γ ≅ Γ(C, k, z) is not formalised), and Theorem 9
(§9, unchanged, not formalised).

**New in v1.3.0:** Theorem 7 is now **Lean-checked** for every generalized dihedral group Dih(A) and for Mathlib's
dicyclic groups (`FTDihedral.lean`, restated in `Check.lean` against #339; the generalized dicyclic groups Dic(A, z)
with A not cyclic remain paper only, §7.8); a sharper form of Theorem 8 that needs (O) only modulo the odd part of the
exponent of A/⟨F − F⟩ (§8.7, preliminary, paper); and **Theorem 9** (preliminary, paper): Fair Traversal for the
generalized Petersen graphs GP(m, k) with k² ≡ 1 (mod m), which are all the Cayley generalized Petersen graphs, with
k² ≡ −1 (mod m) and m even, and for GP(10, 2) (§9). The remaining vertex-transitive case, k² ≡ −1 with m odd, is open
here except for nine computer-settled graphs. Sections 9–11 of v1.2 are now §§10–12.

**New in v1.2.0:** Theorem 5, Geodesic Deletion for every connected Cayley graph of a finite abelian group with at
least three vertices, all degrees, **Lean-checked** (`GDAbelian.lean`, restated in `Check.lean` against the definitions of #334), with a new
peeling proof that also gives a second proof of Theorem 4 (now Lean-checked as well); Theorem 6 (finite generating sets of size ≥ 6 in
any abelian group, finite or not; Lean-checked; degree 5 needs finiteness) and Theorem 5′ (any group, conjugation-closed
S, |S| ≥ 8; paper); Theorem 7, Fair Traversal for every connected Cayley graph of a generalized dihedral or
generalized dicyclic group (paper; proof due to Gemini 4 Neon); and, **preliminary** (one independent referee before the release review), Theorem 8,
Fair Traversal for index-2 extensions by a power map τaτ⁻¹ = ka under a condition (O) on k, which covers every finite group of order 2^a·p^b with a cyclic
subgroup of index 2 (§8). §12 describes concurrent work on Left to Solve (PRs #13005 and #14143).

**New in v1.1.0:** Lean proofs of Theorems 2 and 3 (`GDProduct.lean`, `FTProduct.lean`, restated in `Check.lean`
against the Left to Solve definitions), and Theorem 4 (Geodesic Deletion for every connected 4-regular Cayley graph
of a finite abelian group; paper proof, §5).

Status of each result:

| Result | Status |
|---|---|
| **Theorem 1.** Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices | **Lean-checked** (`FTAbelian.lean`, `Check.lean`) and proved here on paper |
| **Theorem 1′.** The same for Cay(Γ, S) when every ⟨s⟩, s ∈ S, is normal in Γ (e.g. Dedekind groups) | paper only |
| **Theorem 2.** If G_1 and G_2 are connected and G_2 has GD+ (the strengthened form of Geodesic Deletion), then G_1 □ G_2 has GD+ | **Lean-checked** (`GDProduct.gdPlus_boxProd`; restated as `theorem2` in `Check.lean`) and proved here |
| **Corollary 2.1.** Geodesic Deletion holds for Hamming graphs, hypercubes, tori, rook graphs and prisms over GD graphs | Hamming graphs and hypercubes **Lean-checked** (`gdPlus_hamming`, `gdPlus_hypercube`); the rest paper only |
| **Corollary 2.2.** A smallest vertex-transitive counterexample to Geodesic Deletion is Cartesian-prime | paper only |
| **Theorem 3.** Fair Traversal is closed under Cartesian products of finite vertex-transitive graphs | **Lean-checked** (`FTProduct.ft_boxProd`; restated as `theorem3` in `Check.lean`) and proved here |
| **Theorem 4.** Geodesic Deletion (as GD+) holds for every connected 4-regular Cayley graph of a finite abelian group | paper (§5, v1.1); **Lean-checked in v1.2** by the second proof of §6.3 (`GDAbelian.gd_abelian_card_four`) |
| **Theorem 5.** Geodesic Deletion (as GD+) holds for every connected Cayley graph of a finite abelian group with at least three vertices | **Lean-checked** (`GDAbelian.main_abelian_cayley`; `Check.lean`: `main_334_with_abelian_labelling`, `theorem5`) and proved here (§6, new in v1.2) |
| **Theorem 6.** GD+ for every connected Cayley graph Cay(A, S), S finite with \|S\| ≥ 6, of any abelian group A, finite or infinite; degree 5 needs finiteness (ℤ × ℤ_2) | degree ≥ 6 **Lean-checked** (`gd_abelian_card_ge_six`; `Check.lean`: `theorem6`); the degree-5 statements paper only (§6) |
| **Theorem 5′.** GD+ for Cay(Γ, S), Γ any group, S conjugation-closed with \|S\| ≥ 8 | paper only (§6.5) |
| **Theorem 7** and **Corollary 7′.** Fair Traversal for every connected Cayley graph of a generalized dihedral or generalized dicyclic group | proved here (§7; proof due to Gemini 4 Neon); **Lean-checked in v1.3** for every Dih(A) and for Mathlib's dicyclic groups `QuaternionGroup n` (`FTDih.main_dih_cayley`, `main_dihedralGroup_cayley`, `main_quaternionGroup_cayley`; `Check.lean` §7); Dic(A, z) for every finite abelian A: **Lean-checked in v1.3.1** for the explicit model Γ(A, −1, z) of Theorem 8 (`Check.lean`: `main_339_with_dic_labelling`; §8.8) |
| **Theorem 8** and **Corollary 8′.** Fair Traversal for index-2 extensions A ∪ Aτ with τaτ⁻¹ = ka (condition (O)); every group of order 2^a·p^b with a cyclic subgroup of index 2 | Theorem 8: **Lean-checked in v1.3.1** (`FTDih.main_pow_cayley`, `ft_pow`; `Check.lean` §8; §8.8) and proved here (§8; refereed by Fable, then by Astra 6.2 and Gemini 4 Neon in the v1.2 release review). Corollary 8′: Lean-checked for the explicit models Γ(ℤ_{2^n}, k, 0) of the semidihedral and modular groups; for abstract groups, paper only. The sharper form of §8.7 (new in v1.3): **preliminary**, paper only |
| **Theorem 9.** Fair Traversal for the generalized Petersen graphs GP(m, k) with k² ≡ 1 (mod m) (all Cayley ones), with k² ≡ −1 (mod m) and m even, and for GP(10, 2) | case k² ≡ 1 (all Cayley GP graphs): **Lean-checked** (m even in v1.4.0, m odd in v1.5.0; `FTGP.ft_gp_cayley`); case k² ≡ −1 with m even: **Lean-checked in v1.6.0** (`FTGPN.ft_gp_neg_even`); `Check.lean` §9; §9.7. GP(10, 2): **Lean-checked in v1.7.0** (`FTGP102.ft_gp_10_2`); all of Theorem 9: `FTGP102.ft_gp_all`, `Check.lean`: `theorem9`. Propositions 9.4 and 9.5 (GP(k² + 1, k), k even, and GP((k² + 1)/2, k), k odd, in the open case; new in v1.5.1 and v1.5.2): 9.4 **Lean-checked in v1.10.0** (`FTGPF.ft_b1`), 9.5 **preliminary**, paper only, with computer checks; Proposition 9.6 (b = 2) **Lean-checked in v1.10.0** (`FTGPF.ft_b2_A`/`_B`); Propositions 9.7–9.10 and Theorem 9.9 for b ≤ 10: **Lean-checked in v1.11.0** (`family_b4` … `family_b10`, `prop9_6'`); Theorem 9.11 (b = 12, 14, 16, 18): **Lean-checked** (b = 12, 14 in v1.12.0, b = 16 in v1.13.0, b = 18 in v1.17.0; `family_b12`, `family_b14`, `family_b16`, `family_b18`; the pair (15, 14), computer-checked in v1.12.0–v1.14.0, is **Lean-checked in v1.15.0** as case (A) of Theorem 9.12); Theorem 9.12 (a ≡ ±1 mod b, every even b ≥ 4; new in v1.14.0, Remark 9.12 in v1.13.0): cases (A), (B) (a ≡ b ± 1 mod 2b) **Lean-checked in v1.15.0** for every even b (`family_unifA`, `family_unifB`), cases (C), (D) (a ≡ 1, 2b − 1 mod 2b) **Lean-checked in v1.16.0** for every even b (`family_unifCD`); Theorem 9.13 (row-only rules for a ≡ b ± 3 (mod 2b), 3 ∤ b, and two classes a ≡ (b + 1)/3, (b − 3)/3 (mod 2b); new in v1.17.0): paper proof (refereed); its Fair Traversal conclusion **Lean-checked in v1.17.0** (`family_unifE`, `family_unifF`, `family_unifT1`, `family_unifT2`; Lean checks a path with at least (2m − 1)/3 spokes, the exact count m − a and the row rule are the paper's); Theorem 9.14 (domino families a ≡ 2b − 3, 3 (mod 2b), b ≥ 8, 3 ∤ b; new in v1.17.0): **paper proof** (refereed); **Lean-checked in v1.18.0** for (J), every a (`family_unifJ`), and for (K), every a > 3 (`family_unifK`); (K) with a = 3: paper proof for b ≢ 8 (mod 12), while for b ≡ 8 (mod 12) the prescribed ends fail; Lean checks a path with at least (2m − 1)/3 spokes, the exact count m − a − 4\|T\| and the rule are the paper's; Theorem 9.9 for a = b ± 1: **Lean-checked in v1.15.0** for every even b ≥ 4 (cases (A), (B) with s = 0) (§9.4) |

None of these settles either conjecture. Both remain open.

## 1. The conjectures

Both conjectures are by **Luc Gillibert** (with GPT 6 Astra, per the byline of his notes, dated 17 November 2026).
His repository is [github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert).
Formal Lean statements, also by Gillibert, are on Left to Solve (GuillaumeBAUD-coder/open-math-agents): PR #339
(`gillibert-fair-traversal`) and PR #334 (`gillibert-geodesic-deletion`), both merged. All graphs here are finite,
simple and undirected.

**Fair Traversal Conjecture** ([source](https://github.com/Gillibert/ConjecturesGillibert/blob/main/fair_traversal_conjecture.tex)).
Every connected vertex-transitive graph G = (V, E) with at least two vertices admits a nonempty finite multiset of
Hamiltonian paths in which every edge occurs equally often. Explicitly, there are positive integers r, k and
Hamiltonian paths P_1, …, P_r, not necessarily distinct, such that every e ∈ E lies on exactly k of them. Gillibert
notes that it implies the Hamiltonian-path form of Lovász's conjecture. A graph with this property is called *fair*
below.

**Geodesic Deletion Conjecture** ([source](https://github.com/Gillibert/ConjecturesGillibert/blob/main/geodesic_deletion_conjecture.tex)).
Let G be a connected vertex-transitive graph with at least three vertices. For every geodesic (shortest path) P of
G, the induced subgraph G − V(P) is connected. All vertices of P, endpoints included, are deleted.

Gillibert's third conjecture, Equal Halves, is false. We gave counterexamples on 28, 30 and 36 vertices
([koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample),
doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314), v1.2.0; Lean disproof merged on Left to
Solve as PR #5576). Gillibert's PR #2 to his repository (merged 27 November 2026) adds a note on that counterexample:
it identifies one witness as an orbital graph of PSL(2, 8), confirms our counts with an independent C# search, and
credits the construction to us. Our Equal Halves repository (v1.2.0) also reports exhaustive and partial computer
checks of Fair Traversal and Geodesic Deletion on small vertex-transitive graphs, with no counterexample found
(`other-conjectures/RESULTS.md` there).

Gillibert's notes also contain small cases, which we use below. The Geodesic Deletion note proves the conjecture for
cycles C_n and complete graphs K_n (n ≥ 3), shows that edge-transitivity cannot replace vertex-transitivity
(K_{2,3}), and that "geodesic" cannot be weakened to "induced path" (Q_3). The Fair Traversal note gives a fair
family for cycles (delete each edge in turn) and proves that Fair Traversal implies Lovász's conjecture.

**Two equivalent forms of Theorem 1's hypothesis.** A finite abelian group A of automorphisms acting transitively on
V acts regularly: if a ∈ A fixes x_0 and x = b(x_0), then a(x) = b(a(x_0)) = x, so a is the identity. Identifying V
with A by a ↦ a(x_0) and putting S = {s : x_0 ~ s(x_0)} makes G the Cayley graph Cay(A, S) (a ~ b iff b − a ∈ S),
with 0 ∉ S (no loops), S = −S (symmetry) and ⟨S⟩ = A (connectivity). So "connected Cayley graph of a finite abelian
group" and "connected graph with an abelian subgroup of automorphisms acting transitively on the vertices" are the
same class. (The full automorphism group need not be abelian: for the 5-cycle it is the dihedral group of order 10.) The Lean
hypothesis (§11) is a third form: a bijection e : V ≃ A onto a finite abelian group and a set S with
u ~ v ⇔ e(v) − e(u) ∈ S.

## 2. Theorem 1: Fair Traversal for abelian Cayley graphs

**Theorem 1.** Let A be a finite abelian group with |A| = n ≥ 2, and let S ⊆ A ∖ {0} satisfy S = −S and ⟨S⟩ = A.
Then Cay(A, S) is fair.

### Notation

The elements of S are indexed individually (s and −s are different indices when s ≠ −s). For T ⊆ S let ⟨T⟩ be
the subgroup generated by T and

  v(T) = n − n/|⟨T⟩|,  so v(∅) = 0 and v(S) = n − 1.

v(T) is n minus the number of components of the spanning subgraph whose edges have labels in T ∪ (−T) (the
components are the cosets of ⟨T⟩). In other words, v(T) = r(E_T), where r is the rank function of the graphic
matroid of Cay(A, S) and E_T is the set of edges with labels in T ∪ (−T). So v is a polymatroid rank function on S
(monotone and submodular), though not itself a matroid rank: v({s}) can exceed 1.

For an ordering L = (s_1, …, s_q) of S (q = |S|), the *greedy vector* is
g^L_{s_i} = v({s_1, …, s_i}) − v({s_1, …, s_{i−1}}). For a vertex sequence p = (p_0, …, p_{n−1}) and d ∈ A let
cnt_d(p) = #{i : p_{i+1} − p_i = d} and pc_d(p) = cnt_d(p) + cnt_{−d}(p) (so pc_d = 2 cnt_d when d = −d).
pc_d is unchanged by translating p and by reversing p.

### Lemma 1 (translation counting)

Let p be a Hamiltonian path (distinct vertices, consecutive differences in S) and e = {u, u + s} an edge, s ∈ S.
Then #{a ∈ A : e is an edge of p + a} = pc_s(p).

*Proof.* {p_i + a, p_{i+1} + a} = {u, u + s} holds iff (a = u − p_i and p_{i+1} − p_i = s) or
(a = u + s − p_i and p_{i+1} − p_i = −s). The translations a obtained from different pairs (i, case) are distinct.
Two from the same case force p_i = p_j, so i = j. From (i, case 1) and (j, case 2) they force
p_j = p_i + s = p_{i+1}, so j = i + 1, and then p_{j+1} = p_j − s = p_i, contradicting distinctness. For the same i
the two cases give translations differing by s ≠ 0. So the count is cnt_s(p) + cnt_{−s}(p). This includes
involutions s = −s, where one step contributes two distinct translations. ∎

### Lemma 2 (snake paths realise the greedy vectors, in paired form)

For every ordering L of S there is a Hamiltonian path p^L of Cay(A, S) with pc_s(p^L) = g^L_s + g^L_{−s} for every
s ∈ S.

*Proof.* Write L = (s_1, …, s_q), H_i = ⟨s_1, …, s_i⟩ (H_0 = {0}) and g_i = g^L_{s_i} = n/|H_{i−1}| − n/|H_i|.
We build lists Q_i, each a Hamiltonian path of Cay(H_i, S ∩ H_i) starting at 0, with the invariant

  (\*) pc_d(Q_i) = (|H_i|/n) · (1 + [d = −d]) · Σ_{l ≤ i, s_l ∈ {d, −d}} g_l  for every d ∈ S.

Put Q_0 = (0). Given Q = Q_{i−1}, running from 0 to e, let s = s_i and r = [H_i : H_{i−1}]. If r = 1, put Q_i = Q
(then g_i = 0). Otherwise H_i is the disjoint union of the cosets H_{i−1} + ts, 0 ≤ t < r, and Q_i is the
concatenation of the blocks B_t = Q + ts (t even) and B_t = reverse(Q) + ts (t odd). B_t lists the coset
H_{i−1} + ts. An even block ends at e + ts and the next block starts at e + (t + 1)s; an odd block ends at ts and the
next starts at (t + 1)s. So Q_i is a Hamiltonian path of H_i. Its consecutive differences are those of Q (negated in
odd blocks) plus r − 1 joins equal to s. Since pc_d is invariant under translation and reversal,
pc_d(Q_i) = r · pc_d(Q) for d ∉ {s, −s} and pc_d(Q_i) = r · pc_d(Q) + (r − 1)(1 + [d = −d]) for d ∈ {s, −s}. As
r − 1 = (|H_i|/n) · g_i and r · |H_{i−1}| = |H_i|, (\*) is preserved. For i = q we have |H_q| = n, and the right
side of (\*) is g^L_d + g^L_{−d}: if d ≠ −d, the indices l with s_l ∈ {d, −d} are exactly the positions of d and
−d; if d = −d, it is 2 g^L_d. Put p^L = Q_q. ∎

Individual directed counts cnt_s(p^L) need not equal g^L_s; only the symmetrised count is used.

### Lemma 3 (the uniform vector lies in the anticore)

Let x_s = (n − 1)/|S| for every s ∈ S. Then x(T) := Σ_{s ∈ T} x_s ≤ v(T) for every T ⊆ S, and x(S) = v(S).

*Proof.* If ⟨T⟩ = A then x(T) ≤ x(S) = n − 1 = v(T). Otherwise let h = |⟨T⟩| < n. Since T ⊆ ⟨T⟩ ∖ {0},
|T| ≤ h − 1. Since S generates A and ⟨T⟩ ≠ A, S ⊄ ⟨T⟩, so |S| ≥ |T| + 1. Hence
|T|/|S| ≤ |T|/(|T| + 1) ≤ (h − 1)/h and x(T) ≤ (n − 1)(h − 1)/h ≤ n(h − 1)/h = v(T). This includes T = ∅. ∎

*Credit.* In substance Lemma 3 is known. It says the constant edge vector lies in the spanning-tree polytope
("uniform density"). Every connected vertex-transitive graph has edge connectivity equal to its degree (Mader 1971, Satz 6, p. 28),
and a short counting step then gives uniform density. The edge-transitive case is Narayanan–Vartak (1981). Our
counting proof is self-contained. Since Hamiltonian paths are spanning trees, uniform density is necessary for
fairness; for vertex-transitive graphs it always holds, so this condition alone can never yield a counterexample.

### Lemma 4 (anticore ⊆ convex hull of the greedy vectors)

Let N be a finite set, v : 2^N → ℚ any set function with v(∅) = 0, F ⊆ N, R ⊆ N ∖ F, and x ∈ ℚ^R with
x(U) ≤ v(F ∪ U) − v(F) for all U ⊆ R and x(R) = v(F ∪ R) − v(F). Then x is a convex combination, with rational
coefficients, of the vectors g^{F,L} (L an ordering of R; g^{F,L}_{l_i} = v(F ∪ {l_1, …, l_i}) − v(F ∪ {l_1, …, l_{i−1}})).

*Proof,* by induction on |R|.
- **|R| = 0.** x is the empty vector, which is the greedy vector of the empty ordering; take coefficient 1.
- **|R| = 1.** x(R) = v(F ∪ R) − v(F) says x is the single greedy vector.
- **|R| ≥ 2, case (a): some U with ∅ ≠ U ⊊ R is tight** (x(U) = v(F ∪ U) − v(F)). Then x|_U satisfies the
  hypotheses for (F, U), and x|_{R∖U} satisfies them for (F ∪ U, R ∖ U), since
  x(W) = x(U ∪ W) − x(U) ≤ v(F ∪ U ∪ W) − v(F ∪ U). Both sets are nonempty and smaller than R. By induction both
  restrictions are rational convex combinations of greedy vectors, and g^{F,L_1} ⊕ g^{F∪U,L_2} = g^{F,L_1 L_2}.
  Multiply out the two combinations.
- **|R| ≥ 2, case (b): no proper nonempty U is tight.** Pick i ≠ j in R and move x along ±(e_i − e_j). The largest
  admissible steps ε₊ = min{slack(U) : i ∈ U, j ∉ U} and ε₋ = min{slack(U) : j ∈ U, i ∉ U} are positive rationals
  (the sets are nonempty because U = {i}, resp. {j}, qualifies). The endpoints x′ = x + ε₊(e_i − e_j) and
  x″ = x − ε₋(e_i − e_j) satisfy the hypotheses (the total is unchanged) and each has a proper nonempty tight set.
  Then x = (ε₋ x′ + ε₊ x″)/(ε₊ + ε₋), and case (a) applies to x′ and x″. ∎

*Credit.* Lemma 4 is known: it is Weber's theorem that the core is contained in the Weber set (R. J. Weber, 1988,
Theorem 14; Cowles Foundation Discussion Paper 471R, 1978), applied to the dual game v*(T) = v(N) − v(N ∖ T). Our
hypothesis is the anticore of v, which is the core of v*, and v* has the same marginal vectors as v up to
reversing the order. Weber's proof is the same split at a tight set; our step (b) replaces his compactness argument
by an explicit segment, which keeps the coefficients rational. See also Derks (1992). No submodularity is needed. Our
v is in fact submodular (it is the graphic-matroid rank evaluated on the edge classes E_T, see the Notation), so
Lemma 4 is also a case of Edmonds' polymatroid greedy theorem (1970) and Shapley's theorem on convex games (1971).

### Proof of Theorem 1

By Lemmas 3 and 4 (with F = ∅, R = S; S ≠ ∅ because n ≥ 2 and ⟨S⟩ = A) there are orderings L_1, …, L_m and rationals
λ_j ≥ 0 with Σ λ_j = 1 and Σ_j λ_j g^{L_j} = x. Let D ≥ 1 be a common denominator and μ_j = D λ_j ∈ ℕ. Take the
multiset containing, for every j and every a ∈ A, μ_j copies of the Hamiltonian path p^{L_j} + a (translation is an
automorphism, so translates of Hamiltonian paths are Hamiltonian paths). It has Dn ≥ 2 members. By Lemmas 1 and 2,
an edge e = {u, u + s} lies on

  Σ_j μ_j pc_s(p^{L_j}) = D Σ_j λ_j (g^{L_j}_s + g^{L_j}_{−s}) = D (x_s + x_{−s}) = 2D(n − 1)/|S|

members. This is independent of e and positive since n ≥ 2. (It is an integer because it counts paths.) ∎

**Lean.** Theorem 1 is proved in `FTAbelian.lean` along exactly these lines: Lemma 4 is `FTAbelian.weber`, Lemma 2 is
`inv_list`/`inv_step` (with invariant `Inv`), Lemma 3 is `adm_x`, Lemma 1 is `sum_count_edgesL`, and the assembly is
`fair_traversal_cayley`. See §11 for the statements.

### Theorem 1′ (paper only)

**Theorem 1′.** Let Γ be a finite group, |Γ| = n ≥ 2, and S = S^{−1} ⊆ Γ ∖ {1} a generating set such that ⟨s⟩ is
normal in Γ for every s ∈ S. Then Cay(Γ, S) (x ~ xs) is fair.

The normality condition is equivalent to ⟨T⟩ ⊴ ⟨T ∪ {s}⟩ for all T ⊆ S and s ∈ S. (⇒: ⟨T⟩ is generated by normal
subgroups, so it is normal in Γ. ⇐: T = {t} shows every s ∈ S normalises ⟨t⟩, and S generates Γ.) Examples:

- every Dedekind group (abelian, or Q_8 × Z_2^a × B with B abelian of odd order), with any S;
- Γ = Z_9 ⋊ Z_3 = ⟨a, b | a^9 = b^3 = 1, b a b^{−1} = a^4⟩ with S = {a^{±1}, (ab)^{±1}}. Here (ab)^3 = a^3, so
  ⟨a⟩ and ⟨ab⟩ have order 9 and index 3 in a group of order 27, hence are normal; ⟨b⟩ is not normal, so Γ is not
  Dedekind. (Example suggested by Fable.)

*Proof.* The proof of Theorem 1 goes through with left translations.
- *Lemma 1:* use the differences p_i^{−1} p_{i+1} and the translates g · p. The same distinctness argument applies,
  and pc_s is invariant under left translation and reversal (reversal inverts differences).
- *Lemma 2:* let H = H_{i−1} ⊴ K = H_i = ⟨H, s⟩, r = [K : H], and let Q be a Hamiltonian path of H from 1 to e.
  Put g_0 = 1, g_{t+1} = g_t e s e^{−1} (t even), g_{t+1} = g_t s (t odd), and B_t = g_t Q (t even),
  B_t = g_t reverse(Q) (t odd). At an even-to-odd join the vertices are g_t e and g_{t+1} e = g_t e s; at an
  odd-to-even join they are g_t and g_{t+1} = g_t s. So every join is a right multiplication by s. Since e ∈ H ⊴ K,
  g_t H = s^t H by induction, and K/H = ⟨sH⟩ has order r, so the blocks cover K exactly once.
- *Lemmas 3, 4* and the final count do not use commutativity. ∎

**Without normality, Lemma 2 can fail.** Lemma 2 needs the cosets of H_{i−1} to be permuted cyclically by s.
Example (suggested by Astra 6.2): in S_4 take S = {a, b, c} with a = (12), b = (34), c = (23), all involutions, and
L = (a, b, c). The subgroup orders are 1, 2, 4, 24, so Lemma 2 would need a Hamiltonian path with exactly 12 a-steps,
6 b-steps and 5 c-steps. None exists. The five c-steps cut such a path into six blocks lying in left cosets of
H = ⟨a, b⟩, each covering a different 4-element coset; twelve a-steps use the whole a-matching, so every block has
steps a, b, a with product aba = b. Successive block starts then differ by right multiplication by bc, which has
order 3, so the fourth block starts where the first did. A second example (suggested by Gemini 4 Neon) is D_6, the
dihedral group of order 12 with rotation ρ of order 6 and a reflection t, with S = {t, ρ³, tρ} and L = (t, ρ³, tρ),
which needs step counts (6, 3, 2). An exhaustive search (`code/nonnormal_witness.py`) confirms that no Hamiltonian
path has these counts in either graph (344 and 38 Hamiltonian paths from the identity, respectively).

This only shows that this proof does not extend; it says nothing against Fair Traversal for these graphs. For
instance, two reflections generating a dihedral group give a cycle, which is fair (delete each edge in turn).

## 3. Theorem 2: Geodesic Deletion is closed under Cartesian products (Lean-checked)

Say a connected graph H has **property GD+** if H − V(Q) is connected **and nonempty** for every geodesic Q of H,
including one-vertex geodesics. For a connected vertex-transitive graph with n ≥ 3 vertices, GD+ is the same as
Geodesic Deletion: a geodesic through all n vertices would make G a path (any further edge would shorten it), and a
vertex-transitive path has at most 2 vertices.

**Theorem 2.** If G_1 and G_2 are connected graphs and G_2 has GD+, then G_1 □ G_2 has GD+. (Connectedness of G_2
is needed: two isolated vertices satisfy the deletion condition, but K_2 times them is two disjoint edges.)

*Proof.* (The idea is due to Gemini 4 Neon; the proof was checked by us and by the referees.) Let
P = ((x_0, y_0), …, (x_L, y_L)) be a geodesic of G = G_1 □ G_2. Each step changes exactly one coordinate and
d_G = d_1 + d_2. Deleting consecutive repetitions from (x_t) gives a walk P_1 of G_1, and from (y_t) a walk P_2 of
G_2; their lengths add up to L = d_1(x_0, x_L) + d_2(y_0, y_L), so both are geodesics (one may be a single vertex).

(i) For a ∈ V(G_1), the indices t with x_t = a form an interval, because P_1 visits a at most once. On it only y
changes, so S_a = {y : (a, y) ∈ V(P)} is empty or the vertex set of a subpath of P_2, which is a geodesic of G_2.
Hence the fibre F_a = {a} × (V(G_2) ∖ S_a) induces a connected graph: G_2 itself if S_a = ∅, and by GD+ otherwise.

(ii) By GD+ for P_2 there is b* ∈ V(G_2) ∖ V(P_2). Every vertex of P has second coordinate in V(P_2), so the whole
copy V(G_1) × {b*} avoids P. It induces a copy of G_1, which is connected, and it meets every fibre F_a in (a, b*).

So G − V(P) = ⋃_a F_a is connected and nonempty. ∎

**Lean.** `GDProduct.gdPlus_boxProd` proves Theorem 2 exactly as stated: `GDPlus` is, word for word, the conclusion
of the Left to Solve statement #334 for one graph (Mathlib's `Connected` includes nonemptiness, so it is GD+), and the
only hypotheses are that G_1 and G_2 are connected and G_2 has GD+; no finiteness or vertex-transitivity is assumed.
The two #334-shaped versions in `GDProduct.lean` are **corollaries with extra hypotheses**, not the one-sided theorem:
`geodesicDeletion_boxProd` assumes both factors finite and vertex-transitive and |V(G_2)| ≥ 3 (and also concludes that
G_1 □ G_2 satisfies the hypotheses of #334), and `gd_boxProd` assumes the conditional form `GD` of #334 ("if
connected, vertex-transitive and with ≥ 3 vertices, then GD+") for **both** factors, both finite and
vertex-transitive, one of them with at least 3 vertices. Note that this conditional `GD` holds vacuously for K_2,
whereas GD+ fails for K_2; Theorem 2 needs GD+ itself for the second factor. See §11.

**Corollary 2.1** (Lean-checked for Hamming graphs and hypercubes: `gdPlus_top`, `gdPlus_hamming`, `gdPlus_Q2`,
`gdPlus_hypercube`; the C_m base case and the general families of tori, rook graphs and prisms are paper only;
`Check.lean` has the instance K_3 □ K_3). Let G_2 be a connected
vertex-transitive graph with at least 3 vertices that satisfies Geodesic Deletion, and G_1 any connected graph. Then G_1 □ G_2 satisfies the conclusion of Geodesic Deletion. Starting from
K_q (q ≥ 3), C_m (m ≥ 3) and Q_2 = C_4, which have GD+ (for K_q and C_m this is in Gillibert's note; C_4 minus a
geodesic is a path or a vertex), and inducting, Geodesic Deletion holds for:
- Hamming graphs H(d, q) = K_q^{□d} with q^d ≥ 3;
- hypercubes Q_d, d ≥ 2;
- discrete tori C_{m_1} □ ⋯ □ C_{m_k}, all m_i ≥ 3;
- rook graphs K_p □ K_q with pq ≥ 3;
- prisms H □ K_2 over connected vertex-transitive H with |H| ≥ 3 satisfying Geodesic Deletion.

*Credit.* The hypercube case Q_d, d ≥ 4, also follows from Esfahanian (1989, Theorem 1, p. 1588, stated for d ≥ 3): Q_d minus at most 2d − 3 vertices is
connected unless some vertex loses all its neighbours, a geodesic has at most d + 1 ≤ 2d − 3 vertices, and since
Q_d is bipartite a vertex off a geodesic has at most 2 neighbours on it. (d ≤ 3 is a finite check.)

**Corollary 2.2.** A vertex-transitive counterexample to Geodesic Deletion with the fewest vertices is
Cartesian-prime.

*Proof.* Let G be such a counterexample and suppose G is not prime. Every prime factor of a connected
vertex-transitive graph is vertex-transitive (Hammack–Imrich–Klavžar, *Handbook of Product Graphs*, 2nd ed., 2011,
via unique prime factorisation and the structure of the automorphism group of a product). If some prime factor H has
at least 3 vertices, write G = G′ □ H. Then H is connected, vertex-transitive and smaller than G. If H satisfies
Geodesic Deletion, it has GD+ and Theorem 2 gives GD for G, a contradiction; otherwise H is a smaller
counterexample, also a contradiction. If every prime factor is K_2, G is a hypercube Q_d with d ≥ 2, which satisfies
Geodesic Deletion by Corollary 2.1. ∎

**Remark (a trivial range).** If diam(G) + 1 < κ(G), Geodesic Deletion holds, since a geodesic has at most
diam(G) + 1 vertices. A connected vertex-transitive graph of degree d ≥ 2 has κ ≥ 2(d + 1)/3 (Watkins 1970; Mader
1970, who proves κ ≥ 2⌊d/3⌋ + 2 for d > 3, as restated in Mader 1971, §0), so Geodesic Deletion holds whenever diam(G) < (2d − 1)/3. Example: every Johnson graph J(n, k) with more than
3 vertices. Take 1 ≤ k ≤ n − k; then diam = k and κ = k(n − k) (Watkins 1970, edge-transitive case). For k = 1,
n ≥ 4 gives k + 1 = 2 < n − 1; for k ≥ 2, k + 1 < 2k ≤ k(n − k).

## 4. Theorem 3: Fair Traversal is closed under Cartesian products (Lean-checked)

**Theorem 3.** If G_1 and G_2 are connected vertex-transitive graphs (n_i ≥ 2 vertices, degree d_i) that are fair,
then G_1 □ G_2 is fair.

*Proof.* (Sketch by Gemini 4 Neon; written out and checked by Fable; checked again by the referees.) Let F_i be a
fair multiset for G_i. Since G_i has n_i d_i/2 edges and each path has n_i − 1, a uniformly chosen member of F_i
contains a given edge with probability p_i = 2(n_i − 1)/(n_i d_i). Choose P_1 = (u_1, …, u_{n_1}) ∈ F_1,
P_2 = (v_1, …, v_{n_2}) ∈ F_2, α ∈ Aut(G_1) and β ∈ Aut(G_2), uniformly and independently.

*Snake A.* Traverse αP_1 in the fibre over βv_1, step along βv_1 βv_2 from the end αu_{n_1}, traverse αP_1
backwards in the next fibre, step along βv_2 βv_3 from αu_1, and so on. This is a Hamiltonian path of G_1 □ G_2.
- It uses a G_1-edge e × {v} iff e ∈ αP_1, which has probability p_1 for every e (for fixed α, because F_1 is fair).
- It uses a G_2-edge {a} × f iff f is an edge of βP_2, say the j-th (its position is unique), and a is the endpoint
  αu_{n_1} or αu_1 fixed by the parity of j. Given (P_2, β), the endpoint is uniformly distributed over V(G_1),
  because α is uniform and Aut(G_1) is transitive. So the probability is p_2/n_1 for every G_2-edge. Only the
  marginal of each endpoint matters, not their joint law.

*Snake B* (roles swapped) uses each G_2-edge with probability p_2 and each G_1-edge with probability p_1/n_2.

Using snake A with weight λ and snake B with weight 1 − λ equalises the two edge classes when
λ p_1 + (1 − λ) p_1/n_2 = λ p_2/n_1 + (1 − λ) p_2, that is,

  λ = [n_1 d_1 (n_2 − 1) − d_2 (n_1 − 1)] / [(n_1 − 1)(n_2 − 1)(d_1 + d_2)],
  1 − λ = [n_2 d_2 (n_1 − 1) − d_1 (n_2 − 1)] / [(n_1 − 1)(n_2 − 1)(d_1 + d_2)].

From 1 ≤ d_i ≤ n_i − 1, the first numerator is at least n_1(n_2 − 1) − (n_2 − 1)(n_1 − 1) = n_2 − 1 > 0 and the
second at least n_1 − 1 > 0, so 0 < λ < 1. λ is rational and all the distributions are uniform on finite sets, so
clearing denominators gives a fair multiset: with λ = a/b, take a copies of the snake-A multiset (one path for each
choice of (P_1, P_2, α, β)) and b − a copies of the snake-B multiset. ∎

**Lean.** `FTProduct.ft_boxProd` proves Theorem 3 for finite vertex-transitive G and H with at least two vertices
each, with hypotheses and conclusion `FTConcl`, which is #339's conclusion word for word (`Check.lean` displays the
definition and checks `FTConcl G ↔ FairFamily G` by `Iff.rfl`). Connectedness is not assumed; it follows from the
conclusion of #339, which provides a Hamiltonian path. The formal proof is the same argument in counting form
(suggested by Fable): each fair family is first averaged over the automorphism group, which makes it *balanced*
(every vertex is the first vertex of the same number of paths, and the last vertex of the same number); snakes are
taken over all pairs of paths; the two snake families are mixed with positive integer weights obtained from the
strict inequalities behind 0 < λ < 1. The paths are handled as lists (`IsHamList`) and converted back to Mathlib walks
at the end.

**Examples.** Theorem 3 applies beyond Theorem 1. Any edge-transitive graph with a Hamiltonian path is fair (average
one Hamiltonian path over the automorphism group), so, for example, the Petersen graph is fair and so is
Petersen □ C_m (m ≥ 3). For m ≥ 3 the graph Petersen □ C_m is neither edge-transitive nor a Cayley graph (proof
below, following the referees' arguments; not needed elsewhere). Not every product covered by Theorem 3 has these
properties: K_2 □ K_2 = C_4 is a Cayley graph and edge-transitive.

*Proof.* Write D_m for the dihedral group of order 2m and view the Petersen vertices as the 2-subsets of {1, …, 5}.
- The Petersen graph is Cartesian-prime (it has no 4-cycle) and shares no prime factor with C_m (for m = 4,
  C_4 = K_2 □ K_2). So every automorphism of the product is a product of automorphisms of the factors, the
  automorphism group is S_5 × D_m, and it preserves the two edge classes. Hence the graph is not edge-transitive.
- Suppose Γ ≤ S_5 × D_m acts regularly, so |Γ| = 10m. Its projection B ≤ D_m is transitive on the cycle, and the
  kernel K = Γ ∩ (S_5 × 1) acts freely on the Petersen vertices. Since |B| ≤ 2m, |K| ≥ 5, and freeness gives
  |K| ∈ {5, 10}. Every involution of S_5 fixes a 2-subset, so K has no involution: |K| = 5, K ≅ C_5 and B = D_m.
- The projection A ≤ S_5 of Γ normalises K, so A ≤ N_{S_5}(C_5) = C_5 ⋊ C_4 of order 20. A is transitive on the 10
  vertices, so |A| ∈ {10, 20}. If |A| = 10, A would act regularly on the 10 vertices, but its involutions fix
  2-subsets; so |A| = 20 and A/K ≅ C_4.
- Then (a, b) ↦ aK is a well-defined surjection from B = D_m onto C_4 (well defined because the kernel of Γ → B is
  K). This is impossible: the abelianisation of D_m has exponent at most 2. ∎

## 5. Theorem 4: Geodesic Deletion for degree-4 abelian Cayley graphs (new in v1.1; Lean-checked in v1.2 via §6.3)

**Theorem 4.** Let A be a finite abelian group and S ⊆ A ∖ {0} with S = −S, |S| = 4 and ⟨S⟩ = A. Then
G = Cay(A, S) has property GD+: for every geodesic P of G (one-vertex geodesics included), G − V(P) is connected
and nonempty. In particular, Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian
group. (Such a graph has at least 5 vertices, since 0 and the four elements of S are distinct.)

The proof uses Theorem 2 for the cases with involutions and a lattice argument for the rest. The finite case
analysis below is complete; the computer checks at the end are a sanity check only, and no step relies on them.

*Credit.* Fable (Anthropic) proposed the contact and collar argument for type (i) and the reduction of type (ii) in a
brainstorm; Gemini 4 Neon independently proposed a different proof. We wrote out and checked every step, and Astra 6.2
and Gemini 4 Neon refereed the proof independently (both: correct). Known ingredients, credited in §12: the lattice
model of 4-regular circulants and its distance formula, and the border-connectedness theorem of digital topology,
of which the collar lemma below is a special case.

### Types

Negation is an involution on S without fixed points except the involutions of A. So the number of involutions in S
is 0, 2 or 4:

- **(i)** S = {±a, ±b} with no involution. Distinctness of the four elements means exactly a, b, 2a, 2b, a + b, a − b ≠ 0.
- **(ii)** S = {±a, b, c} with 2a ≠ 0 and b ≠ c involutions (so b, c ∉ {a, −a}).
- **(iii)** S consists of four involutions.

### Type (i): lattice model

The homomorphism π : ℤ² → A, (x, y) ↦ xa + yb, is onto since ⟨a, b⟩ = A. Let Λ = ker π (a lattice of index |A|). The four grid steps ±e₁, ±e₂ map bijectively onto S, so G ≅ ℤ²/Λ with the grid
adjacency (x ~ y iff y − x ∈ {±e₁, ±e₂} + Λ). The nonzero vectors of ℓ¹-norm at most 2 are ±e₁, ±e₂, ±2e₁, ±2e₂ and
±e₁ ± e₂, so the conditions of type (i) say exactly that **Λ has no nonzero vector of ℓ¹-norm ≤ 2**. A walk of
length ℓ in G lifts step by step to a grid walk of length ℓ, and grid walks project to walks, so

  d_G(π x, π y) = min_{λ ∈ Λ} ‖y − x + λ‖₁.

The rest of the type (i) argument uses only this structure (a lattice Λ ⊆ ℤ² with no nonzero vector of norm ≤ 2 and
the graph ℤ²/Λ), so it also applies to the graph produced in type (ii) below.

**Lifting a geodesic.** Let P = (v_0, …, v_L) be a geodesic. Choose z_0 with π z_0 = v_0 and lift each step: z_{i+1} =
z_i + (the grid step that maps to v_{i+1} − v_i). By the triangle inequality ‖z_L − z_0‖₁ ≤ L, and by the distance
formula ‖z_L − z_0‖₁ ≥ d_G(v_0, v_L) = L. Equality in the ℓ¹ triangle inequality means that each coordinate is
monotone along the lift. A reflection of a coordinate maps Λ to a lattice with the same property and induces a graph
isomorphism, so we may assume that every step is H = e₁ or V = e₂ (a north-east staircase). Write Z = {z_0, …, z_L}
for the lifted vertex set and w ∈ {H, V}^L for the step word. Since every subpath of P is a geodesic,

  (★) ‖(z_j − z_i) − λ‖₁ ≥ j − i for all i < j and all λ ∈ Λ.

Note π^{−1}(V(P)) = Z + Λ, and z_j − z_i has nonnegative coordinates and norm j − i for i ≤ j.

**Contacts.** A *contact* is a quadruple (i, j, δ, λ) with λ ∈ Λ ∖ {0}, δ ∈ ℤ², ‖δ‖_∞ = 1 and z_i + δ = z_j + λ.
Then v_j − v_i = π(δ), so d_G(v_i, v_j) ≤ ‖δ‖₁ ≤ 2, and since P is a geodesic, |i − j| ≤ 2. (i, j, δ, λ) is a contact
iff (j, i, −δ, −λ) is one, so for diagonal δ it suffices to treat δ = (1, 1) and δ = (1, −1).

- *Axis δ* (‖δ‖₁ = 1): then |i − j| ≤ 1 and ‖λ‖₁ = ‖z_i − z_j + δ‖₁ ≤ 2, impossible.
- *δ = (1, 1)*, λ = z_i − z_j + (1, 1). For j ≥ i the vector λ is (1, 1), (0, 1), (1, 0), (−1, 1), (1, −1) or 0, none
  allowed (0 is excluded by definition). For j = i − 1, λ = (2, 1) or (1, 2) (the step from z_j to z_i is H or V);
  for j = i − 2, λ = (3, 1), (2, 2) or (1, 3) (the two steps are HH, HV or VH, or VV). By (★) applied to λ:
  (2, 1) ∈ Λ forbids every two-step window of difference (2, 0) or (1, 1) (distance 1 < 2 from λ), so the H step of
  the contact has no neighbouring step and L = 1; (1, 2) is symmetric. (3, 1) ∈ Λ forbids every three-step window
  of difference (3, 0) or (2, 1) (distance 1 < 3), so the HH of the contact has no neighbouring step and L = 2;
  (2, 2) ∈ Λ forbids every three-step window of difference (2, 1) or (1, 2), and every extension of HV or VH by one
  step has one of these, so L = 2; (1, 3) is symmetric. **So a contact with δ = ±(1, 1) forces L ≤ 2.**
- *δ = (1, −1)*, λ = z_i − z_j + (1, −1). Every case has ‖λ‖₁ ≤ 2 except λ = (1, −2) (j = i + 1, step V),
  (1, −3) (j = i + 2, steps VV), (2, −1) (j = i − 1, step H) and (3, −1) (j = i − 2, steps HH). If (1, −2) ∈ Λ,
  then (−1, 2) ∈ Λ, and a window with exactly two V's and h H's has difference (h, 2), at distance h + 1 < h + 2
  from (−1, 2); by (★) no such window exists, so w has at most one V, and the contact supplies one: w = H^p V H^q.
  In the same way (1, −3) ∈ Λ forbids windows with exactly three V's (distance h + 1 < h + 3 from (−1, 3)), and the
  contact supplies two consecutive V's: w = H^p VV H^q. By symmetry, (2, −1) gives w = V^p H V^q and (3, −1)
  gives w = V^p HH V^q.

**Case I: no contact.** For a translate T = Z + μ (μ ∈ Λ, with points t_i = z_i + μ) let
N(T) = {x ∉ T : ‖x − t‖_∞ = 1 for some t ∈ T} be its 8-neighbour collar. We claim

  N(T) = (T + (−1, 1)) ∪ (T + (1, −1)) ∪ C_0 ∪ C_L,

where C_0 = t_0 + {(−1, 1), (−1, 0), (−1, −1), (0, −1), (1, −1)} is the south-west cap and
C_L = t_L + {(−1, 1), (0, 1), (1, 1), (1, 0), (1, −1)} the north-east cap.

- *The right side avoids T.* A difference of two points of a north-east staircase has both coordinates ≥ 0 or both
  ≤ 0, so it is never ±(−1, 1). Every point of C_0 has a coordinate smaller than t_0's, so it is not in T; likewise
  for C_L and t_L.
- *Every collar point is on the right side.* Let x = t_i + δ. If δ = ±(−1, 1), x is in a diagonal translate.
  If δ = (1, 0): for i = L, x ∈ C_L; if step i + 1 is H, x = t_{i+1} ∈ T; if it is V, x = t_{i+1} + (1, −1). The case
  δ = (0, 1) is symmetric. If δ = (1, 1): for i = L, x ∈ C_L; for i = L − 1, x = t_L + (0, 1) or t_L + (1, 0), both in
  C_L; for i ≤ L − 2, the steps i + 1, i + 2 are HV or VH (x = t_{i+2} ∈ T), HH (x = t_{i+2} + (−1, 1)) or VV
  (x = t_{i+2} + (1, −1)). The cases δ = (−1, 0), (0, −1), (−1, −1) are the same argument for the reversed staircase,
  with C_0.
- *It is grid-connected.* T + (1, −1) is a grid path from t_0 + (1, −1) to t_L + (1, −1); the cap C_L, read in the
  order (1, −1), (1, 0), (1, 1), (0, 1), (−1, 1), is a grid path from there to t_L + (−1, 1); T + (−1, 1) runs back to
  t_0 + (−1, 1); and C_0, read in its order, returns to t_0 + (1, −1). So N(T) is a closed grid walk around T. (For
  L = 0 this is the ordinary 8-point ring.)

N(T) misses Z + Λ: if x = z_i + μ + δ ∈ N(T) equals z_j + λ′, then λ′ = μ would put x in T, and λ′ ≠ μ would make
(i, j, δ, λ′ − μ) a contact. Now take a grid path γ between two points of ℤ² ∖ (Z + Λ). It meets finitely many
translates. If it meets T, let γ_s be its first point in T and γ_e its last. Then γ_{s−1} and γ_{e+1} are outside T
and grid-adjacent to T, hence in N(T); replace the piece of γ between them by a path inside N(T). The new path does
not meet T, its new points avoid Z + Λ, and its other points are unchanged, so it meets fewer translates. Repeating,
we get a grid path that avoids Z + Λ. Hence ℤ² ∖ (Z + Λ) = π^{−1}(V(G) ∖ V(P)) is grid-connected. It is nonempty (it
contains N(Z)), and π maps it onto V(G) ∖ V(P) and grid edges to edges of G, so G − V(P) is connected and nonempty.

**Case II: some contact exists.**

- *L ≤ 2.* At most 3 vertices are deleted. A connected vertex-transitive graph of degree d ≥ 2 has vertex
  connectivity at least 2(d + 1)/3 (Watkins 1970), so κ(G) ≥ 10/3, i.e. κ(G) ≥ 4; and |ℤ²/Λ| ≥ 5, because 0, ±e₁, ±e₂ have
  distinct images (their differences are nonzero vectors of norm ≤ 2). So G − V(P) is connected and nonempty. (For circulants
  the connectivity also follows from Boesch–Tindell 1984.)
- *L ≥ 3.* By the contact table, the lattice vector λ of the contact is ±(1, −2), ±(1, −3), ±(2, −1) or ±(3, −1)
  (contacts with axis δ do not exist and those with δ = ±(1, 1) force L ≤ 2). Exchanging the roles of
  the two coordinates if necessary, (1, −k) ∈ Λ with k ∈ {2, 3} and w = H^p V^{k−1} H^q. Then e₁ ≡ k e₂ mod Λ, so
  ℤ²/Λ is cyclic, generated by e₂: identify it with ℤ_n (n = |ℤ²/Λ| ≥ 5, e₂ = 1, e₁ = k), so G = C_n(1, k), and k ≢ 0
  (mod n) because e₁ ∉ Λ. Translate P to start at 0 and read its vertices as integers before reduction mod n: the
  positions x_0 = 0 < x_1 < ⋯ < x_L are p steps of +k, then k − 1 steps of +1, then q steps of +k, ending at
  m = kp + (k − 1) + kq; consecutive positions differ by at most k.
  * *m ≤ n − 2.* Otherwise let t be the first index with x_t ≥ n − 1. Then t ≥ 1 and x_{t−1} ≤ n − 2, so
    n − 1 ≤ x_t ≤ n − 2 + k ≤ n + 1, and x_t mod n ∈ {−1, 0, 1} is within distance 1 of v_0 = 0. As P is a geodesic,
    t = d_G(v_0, v_t) ≤ 1, so n − 1 ≤ x_1 ≤ k ≤ 3, contradicting n ≥ 5.
  * Hence the deleted vertices are x_0, …, x_L ∈ [0, m] without wrap-around, and J = {m + 1, …, n − 1} is a nonempty
    arc, connected by the ±1 edges.
  * k = 2: the undeleted vertices in [0, m] are 1, 3, …, 2p − 1, chained by +2 and joined to J by 1 − 2 = −1, and
    2p + 2, 2p + 4, …, m − 1, chained by +2 and joined to J by (m − 1) + 2 = m + 1 (either chain may be empty).
  * k = 3: they are the pairs {3j + 1, 3j + 2} (j < p) and {3p + 3 + 3j, 3p + 4 + 3j} (j < q); each pair is an edge,
    consecutive pairs are joined by +3, and the chains reach J by 2 − 3 = −1 and (m − 2) + 3 = m + 1.

  So G − V(P) is connected and nonempty.

### Type (ii): S = {±a, b, c}

B = ⟨b, c⟩ ≅ ℤ_2² (b ≠ c are involutions, so b + c ≠ 0). I = ⟨a⟩ ∩ B has order at most 2, since a cyclic group has
at most one involution. Let m = ord(a) ≥ 3 in the first case and ord(a) = 2m in the other two (m ≥ 2, since 2a ≠ 0).

- *I = 0.* A = ⟨a⟩ ⊕ B and G = C_m □ C_4 (Cay(B, {b, c}) is the 4-cycle 0, b, b + c, c). C_4 = Q_2 has GD+
  (Corollary 2.1), so G has GD+ by Theorem 2.
- *I = {0, b}* (I = {0, c} is the same with b and c exchanged). Then b = ma, c ∉ ⟨a⟩, A = ⟨a⟩ ⊕ ⟨c⟩ and
  G = M □ K_2 with M = Cay(ℤ_{2m}, {±1, m}). If m = 2, M = K_4, which has GD+. If m ≥ 3, M is the Möbius ladder. In
  a Cayley graph of an abelian group a geodesic's step word contains no generator together with its inverse and
  each involution at most once (otherwise reorder and cancel to get a shorter walk). So a geodesic of M uses the chord
  m at most once and its rim steps all go the same way; after translating its start to 0 and, if needed, applying the
  automorphism x ↦ −x, V(P) = [0, p] or V(P) = [0, p] ∪ [p + m, p + m + q]. For 0 ≤ x ≤ m,
  d(0, x) = min(x, m + 1 − x), so diam M = ⌊(m + 1)/2⌋ ≤ m − 1. In the first case p ≤ m − 1 and the rest is the
  rim arc [p + 1, 2m − 1]. In the second, p + q + 1 ≤ diam M gives p + q ≤ m − 2; the rest is the two nonempty arcs
  [p + 1, p + m − 1] and [p + m + q + 1, 2m − 1], joined by the chord from p + q + 1 (in the first arc) to
  p + q + 1 + m (in the second). So M has GD+, and G = M □ K_2 has GD+ by Theorem 2 (K_2 is only the connected factor).
- *I = {0, b + c}.* Then b + c = ma. Define f : ℤ² → A by f(x, y) = xa + ⌈y/2⌉b + ⌊y/2⌋c. A horizontal step changes
  f by ±a, and a vertical step changes it by b or c (in an order depending on the parity of y; b and c are
  involutions), so f maps the four grid neighbours of each point bijectively onto the four neighbours of its image.
  f is constant on the cosets of Λ = ⟨(2m, 0), (m, 2)⟩, since 2ma = 0 and ma + b + c = 2ma = 0. f is onto: its image
  contains 0 and is closed under adding elements of S, which generate A. As |A| = |⟨a⟩|·|B|/|I| = 4m = [ℤ² : Λ], the
  induced map ℤ²/Λ → A is a bijection, and by the local bijection on neighbourhoods it is a graph isomorphism from
  ℤ²/Λ with the grid adjacency onto G. (ℤ²/Λ need not be isomorphic to A as a group; only the graph matters.) A
  nonzero vector ((2u + v)m, 2v) of Λ has ℓ¹-norm at least 4: if v = 0, then u ≠ 0 and the norm is 2m|u| ≥ 4; if v
  is odd, then 2u + v is odd, hence nonzero, and the norm is at least m + 2 ≥ 4; if v ≠ 0 is even, the norm is at
  least |2v| ≥ 4. (The bound 4 is attained by (0, 4) = −(2m, 0) + 2(m, 2).) So Λ has no nonzero vector of norm ≤ 2
  and the type (i) argument applies.

### Type (iii): four involutions

A is an elementary abelian 2-group generated by the four elements of S, so A = F_2^r with r ≤ 4, and r ≥ 3 since
|A| ≥ 5.

- r = 4: S is a basis and G = Q_4 = C_4 □ C_4, which has GD+ by Theorem 2.
- r = 3: S is 4 of the 7 nonzero vectors; let x, y, z be the other 3. If x + y + z = 0, then W = {0, x, y, z} is a
  subgroup of order 4, S = F_2^3 ∖ W is its nontrivial coset, and G = K_{4,4} (W versus S): a geodesic has at most
  3 vertices (diameter 2) and κ(K_{4,4}) = 4, so G − V(P) is connected and nonempty. Otherwise x, y, z is a basis and
  S = {x + y, y + z, x + z, x + y + z}; with u = x + y, v = y + z and t = x + y + z (a basis of F_2^3), S = {u, v, u + v, t}
  and G = Cay(⟨u, v⟩, {u, v, u + v}) □ Cay(⟨t⟩, {t}) = K_4 □ K_2, which has GD+ by Theorem 2. ∎

**Where "geodesic" is used:** the monotone lift; |i − j| ≤ 2 for contacts; (★) in the contact table; the bound
m ≤ n − 2; and, in the Möbius ladder, one chord, rim steps in one direction and p + q + 1 ≤ diam M.

**Computer checks (sanity only; `code/deg4/`).** `gen4.py` lists the connected 4-regular abelian Cayley graphs of
each order n by the classification above (type (i) by the Hermite normal forms of Λ, one per orbit of the 8
symmetries of ℤ²; types (ii) and (iii) explicitly; isomorphic graphs of different types are not merged).
`geobig.c` enumerates every geodesic from vertex 0 (enough by vertex-transitivity) and tests that its deletion leaves
a connected nonempty graph. For n = 5, …, 60: 785 graphs, 839,149 geodesics, no violation (`geobig_5_60.summary`,
reproduced by `run_small.sh`). For n = 61, …, 200: 7,720 graphs, of which 7,630 were checked completely
(8.69 · 10^9 geodesics, no violation) and 90 were skipped because they have more than 10^9 geodesics from 0
(`geobig_61_200.out` lists the 90 skipped graphs; `geobig_61_200.summary` has the totals; this run used the
v1.1 development version of `geobig.c`, which differs from the shipped one only in exit codes and in not counting
rejected disconnected inputs as checked, and no input was rejected). `check_lemmas.py` tests, for every lattice of index n with no nonzero vector of ℓ¹-norm ≤ 2 (that is, every degree-4 quotient; one
per orbit of the 8 grid symmetries) and every geodesic
from 0, that the lift is monotone, that every contact has diagonal δ and |i − j| ≤ 2, that for L ≥ 3 every contact
vector is one of the eight listed with the stated word shape, and, when there is no contact, that the collar misses
Z + Λ and is grid-connected (it does not compare the collar with the four-piece decomposition): no failure for n = 5, …, 40
(50,413 geodesics, 2,444 with a contact; `lemmas_5_40.out`) and n = 41, …, 64 (1,489,516 geodesics, 6,654 with
a contact; `lemmas_41_64.out`); each file's counts are cumulative within its own range. `brute4.py` (shipped; needs pynauty) compares the isomorphism classes
from `gen4.py` with a brute-force enumeration of all abelian groups and generating 4-sets; it agreed for n ≤ 32 when
run during development, but its output is not part of this package. None of these runs is needed for the proof.

**Lean (new in v1.2).** The lattice proof above is not formalised. Theorem 4 is Lean-checked in v1.2 by a
different, shorter proof (peeling; §6.3), as `GDAbelian.gd_abelian_card_four`.

## 6. Theorems 5, 5′ and 6: Geodesic Deletion for abelian Cayley graphs (Lean-checked, new in v1.2)

**Theorem 5.** Let A be a finite abelian group with |A| ≥ 3 and S ⊆ A ∖ {0} with S = −S and ⟨S⟩ = A. Then
G = Cay(A, S) has GD+: for every geodesic P of G (one-vertex geodesics included), G − V(P) is connected and
nonempty. So Gillibert's Geodesic Deletion conjecture holds for every connected Cayley graph of a finite abelian
group, equivalently for every connected graph with an abelian group of automorphisms acting transitively on the
vertices (§1).

**Lean:** `GDAbelian.main_abelian_cayley` (#334's statement with an abelian labelling added) and
`GDAbelian.gd_abelian`; restated in `Check.lean` as `main_334_with_abelian_labelling` and `theorem5` (§11).

**Theorem 6 (infinite abelian groups).** Let A be any abelian group (finite or infinite) and S ⊆ A ∖ {0} finite
with S = −S, ⟨S⟩ = A and d = |S| ≥ 6. Then Cay(A, S) has GD+ for every (finite) geodesic. For d = 5 finiteness is
needed: the proof below works for every A except A ≅ ℤ × ℤ_2 with S = {c, ±a, ±(a + c)}, and there GD fails (remark
after Lemma 5.4). **Lean** for d ≥ 6: `GDAbelian.gd_abelian_card_ge_six`, which assumes no finiteness; restated as
`theorem6` in `Check.lean`, with the instance Cay(ℤ, {±1, ±2, ±3}) (`int123_geodesicDeletion`). The statement for
d = 5 and the example are paper only.

For degree ≤ 4 the infinite case fails: Cay(ℤ, {±1}) (deleting one vertex) and Cay(ℤ × ℤ_2, {(±1, 0), (±1, 1)})
(deleting the geodesic (0, 0), (1, 0), (0, 1), which contains the whole column 0; Gemini 4 Neon's example in its
review).

**Theorem 5′ (conjugation-closed generating sets; paper only).** Let Γ be any group (finite or infinite),
S ⊆ Γ ∖ {1} finite with S = S⁻¹, ⟨S⟩ = Γ, gSg⁻¹ = S for all g ∈ Γ and |S| ≥ 8, and G = Cay(Γ, S) with g ~ gs. Then
G has GD+. Examples: Cay(S_n, all transpositions) for n ≥ 5 (degree n(n − 1)/2 ≥ 10), and Cayley graphs on unions of
conjugacy classes in general.

Theorem 5 for degree 4 is Theorem 4 (§5). This section gives a second, shorter proof of it by the method used for
degree ≥ 5, which is the proof formalised in Lean (§6.3).

### Setting

A is abelian (written additively), S ⊆ A ∖ {0} finite, S = −S, ⟨S⟩ = A, G = Cay(A, S) (x ~ y iff y − x ∈ S), and
d = |S|. Translations x ↦ x + g are automorphisms. A geodesic P = (x_0, …, x_L) has *letters* s_i = x_i − x_{i−1} ∈ S.
Subpaths and translates of geodesics are geodesics, and d(x_i, x_j) = |i − j|.

### Lemma 5.1 (peeling one end; any connected graph)

Let P = (x_0, …, x_L), L ≥ 1, be a geodesic of a connected graph G, T = V(P) and T′ = T ∖ {x_L} (the vertex set of
the geodesic (x_0, …, x_{L−1})). If G − T′ is connected, N(x_L) ∖ T ≠ ∅, and N(x_L) ∖ T lies in one component of
G − T, then G − T is connected and nonempty.

*Proof.* Let y, z ∈ V ∖ T and let W be a walk from y to z in G − T′. If W avoids x_L, it lies in G − T. Otherwise
let y′ be the vertex just before the first visit of W to x_L and z′ the vertex just after the last visit. Both are
neighbours of x_L that are not in T′ and are not x_L, so they lie in N(x_L) ∖ T. The part of W from y to y′ and the
part from z′ to z avoid T, and y′, z′ are joined in G − T by hypothesis. Nonemptiness: N(x_L) ∖ T ≠ ∅. ∎

(Lean: `peel`; the induction along the geodesic is `gd_of_startCond`, and the version that may peel either end is
`gd_of_startAt_either`.)

### Lemma 5.2 (two-step routes at the start of a geodesic)

Let Q = (z_0 = 0, z_1, …, z_L), L ≥ 1, be a geodesic of G starting at 0, with letters q_i, and r = q_1 + q_2 when
L ≥ 2. Put T = V(Q) and V = S ∖ {q_1}.

(a) V = N(0) ∖ T, and the only vertices of T at distance ≤ 2 from 0 are 0, q_1 and (if L ≥ 2) r, because
d(0, z_m) = m.
(b) If s, t ∈ V, t ∉ {s, −s}, and s + t ∉ {q_1, r} (s + t ≠ q_1 if L = 1), then s, s + t, t is a walk in G − T
(s + t is a neighbour of s and of t, is ≠ 0, and is at distance ≤ 2 from 0).
(c) Geodesic facts used below: q_1, q_2 ∈ S; r ∉ S ∪ {0} (d(0, r) = 2); S = −S.

Call {s, t} ⊆ V (s ≠ t) *blocked* if t = −s, or s + t = q_1, or (L ≥ 2 and) s + t = r. For fixed s, each of the
three conditions determines t, so s has at most 3 blocked partners (at most 2 if L = 1). Let Γ be the graph on V
whose edges are the unblocked pairs. By (b), each component of Γ lies inside one component of G − T.

### Lemma 5.3 (Γ is connected, with one exception)

If d ≥ 5, then Γ is connected, except when d = 5, L = 1, q_1 = c is an involution and S = {c, ±a, ±(a + c)}.
(For d ≥ 8 the first paragraph of the proof already gives a contradiction.)

*Proof.* Suppose V = X ⊔ Y with X, Y ≠ ∅ and every pair {x, y} (x ∈ X, y ∈ Y) blocked; say |X| ≤ |Y|. Each x ∈ X
has ≥ |Y| blocked partners, so |Y| ≤ 3 (≤ 2 if L = 1) and |V| = d − 1 ≤ 6 (≤ 4 if L = 1). Hence d ≤ 7, and d = 5
if L = 1. For s ∈ V the possible blocked partners are −s, q_1 − s and r − s.

*d = 7* (|X| = |Y| = 3, L ≥ 2). Every vertex has exactly 3 blocked partners, all on the other side. So no s ∈ V is
an involution and −s ∈ V is on the other side of s; thus V = −V, and since S = −S, q_1 = −q_1. Also q_1 − s is on
the other side of s. So τ(s) = −(q_1 − s) = s + q_1 maps X into X. τ is an involution of X (2q_1 = 0) without fixed
points (q_1 ≠ 0), impossible on the 3-element set X.

*d = 6* (|X| = 2, |Y| = 3, L ≥ 2). For each x ∈ X its three blocked partners are distinct and equal Y:
Y = {−x, q_1 − x, r − x}. Let X = {x, x′}. Then −x is a blocked partner of x′ other than −x′, so −x = q_1 − x′ or
−x = r − x′, i.e. x′ = x + q_1 or x′ = x + r.
- x′ = x + q_1: comparing {−x′, q_1 − x′, r − x′} = {−x − q_1, −x, r − x − q_1} with Y gives
  {−x − q_1, r − x − q_1} = {q_1 − x, r − x}. If −x − q_1 = r − x then r = −q_1 ∈ S, contradicting (c);
  otherwise r − x − q_1 = r − x, so q_1 = 0.
- x′ = x + r: {−x − r, q_1 − r − x, −x} = Y gives {−x − r, q_1 − r − x} = {q_1 − x, r − x}. If −x − r = q_1 − x
  then r = −q_1 ∈ S; otherwise q_1 − r − x = q_1 − x, so r = 0. Both contradict (c).

*d = 5, L ≥ 2, (|X|, |Y|) = (1, 3).* Then V = {x, −x, u, w} with u = q_1 − x, w = r − x, four distinct elements.
Now q_2 ∈ S = {q_1, x, −x, u, w}. q_2 = x gives w = q_1 ∉ V; q_2 = −x gives r = u ∈ S; q_2 = w gives x = q_1 ∉ V.
So q_2 ∈ {q_1, u}.
- q_1 an involution: q_2 = q_1 gives r = 0; q_2 = u gives r = 2q_1 − x = −x ∈ S.
- q_1 not an involution: −q_1 ∈ V. −q_1 = x or −x would put q_1 in V. If −q_1 = w then u = q_1 − x = −r, so
  r = −u ∈ S. If −q_1 = u then x = 2q_1, and q_2 = q_1 gives r = 2q_1 = x ∈ S, q_2 = u = −q_1 gives r = 0.
All cases contradict (c).

*d = 5, L ≥ 2, (|X|, |Y|) = (2, 2).* Each vertex has ≥ 2 blocked partners on the other side.
- If q_1 is not an involution, −q_1 ∈ V. −q_1 needs two distinct blocked partners in V and its candidate
  −(−q_1) = q_1 is not in V, so its blocked partners are 2q_1 and r + q_1: they are distinct, both in V and on the
  other side. Let v be the fourth element of V (on the side of −q_1). Then q_2 ∈ S = {q_1, −q_1, 2q_1, r + q_1, v}:
  q_2 = q_1 gives r = 2q_1 ∈ S; q_2 = −q_1 gives r = 0; q_2 = r + q_1 gives 2q_1 = 0, contradicting that q_1 is not
  an involution. If q_2 = v: v needs a blocked partner 2q_1, so v ∈ {−2q_1, −q_1, r − 2q_1}; v = −2q_1 gives
  r = −q_1 ∈ S, v = −q_1 is excluded, v = r − 2q_1 = q_2 − q_1 gives q_1 = 0. If q_2 = 2q_1: r = 3q_1, the other
  side is {2q_1, 4q_1}; v blocked with 2q_1 forces v = −2q_1 (the other candidates are −q_1, q_1), and v blocked with
  4q_1 forces v ∈ {−4q_1, −3q_1, −q_1}, giving 2q_1 = 0 or q_1 = 0.
- If q_1 is an involution: q_2 ∈ V (q_2 = q_1 would give r = 0). The blocked partners of q_2 are among −q_2 and
  q_1 − q_2 (its third candidate r − q_2 = q_1 is not in V), so q_1 − q_2 ∈ V ⊆ S. Then q_2 − q_1 ∈ S, and
  q_2 − q_1 = q_2 + q_1 = r, contradicting (c).

*d = 5, L = 1, (|X|, |Y|) = (2, 2)* (only two kinds of blocking). Each s ∈ V has exactly the two blocked partners −s
and q_1 − s, both in V and on the other side. So V has no involution and V = −V; hence q_1 = −q_1 =: c and
V = {±a, ±b}. The partner c − a of a differs from a (partners are distinct from s) and from −a (c ≠ 0), so
c − a = ±b, i.e. b = ±(a − c) = ±(a + c), and S = {c, ±a, ±(a + c)}. ∎

(Lean: `core_card` for d ≥ 8; `core_gen` with `split23`, `split33` for d ≥ 6; `core5` with `split13`, `split22`
for d = 5.)

### Lemma 5.4 (the exception)

Let A be finite, S = {c, ±a, ±(a + c)} with |S| = 5 and c an involution, and T = {0, c}. Then V = {±a, ±(a + c)}
lies in one component of G − T.

*Proof.* Let H = {0, c} and call the cosets y + H pairs. For every y, each vertex of y + H is adjacent to each vertex
of y + a + H (the differences are a, a + c, a − c = a + c), and the two vertices of a pair are adjacent (c ∈ S). Let
m be the order of a + H in A/H (finite since A is finite); m ≥ 3, because 2a = 0 would give a = −a and 2a = c would
give −a = a + c, while S has 5 elements. The pairs a + H, 2a + H, …, (m − 1)a + H are different from H = T, and
consecutive ones are completely joined, so their union is connected in G − T. It contains a, a + c and
−a, −a + c = −(a + c) (as (m − 1)a + H = −a + H). ∎

(Lean: `exc_walk`.)

*Remark (finiteness at d = 5).* For infinite A, Lemma 5.4 fails: A = ℤ × ℤ_2, c = (0, 1), a = (1, 0),
S = {c, ±a, ±(a + c)} (G = ℤ[K_2], the lexicographic product). The edge (0, c) is a geodesic, and G − {0, c} splits
into the parts with first coordinate > 0 and < 0 (example found by Fable). It is the only infinite exception (up to isomorphism of the group and generating set): the
exceptional configuration needs ⟨S⟩ = ⟨a, c⟩ = A, and if a + H has infinite order then A ≅ ℤ × ℤ_2 (ka = c would
give 2ka = 0, so k = 0 and c = 0).

### 6.1 Proof of the degree ≥ 5 case (Theorem 5 for d ≥ 5, and Theorem 6)

Induction on L. *L = 0:* G − {0} is connected: every y ≠ 0 is joined to S = N(0) by a shortest path to 0 cut before
0, and S lies in one component because s, t ∈ S with t ∉ {s, −s} are joined by s, s + t, t (s + t ≠ 0), and
"t ∉ {s, −s}" is the complement of a matching on d ≥ 3 vertices, which is connected.

*L ≥ 1:* let P = (x_0, …, x_L). By induction G − T′ is connected (T′ = V(x_0, …, x_{L−1}), a geodesic). Translate
by −x_L: Q = (0, x_{L−1} − x_L, …, x_0 − x_L) is a geodesic from 0 with q_1 = −s_L, q_2 = −s_{L−1} (if L ≥ 2), and
V(Q) = T − x_L. By Lemmas 5.2–5.4, N(0) ∖ V(Q) lies in one component of G − V(Q); translating back, N(x_L) ∖ T lies
in one component of G − T, and it is nonempty (d ≥ 2). Lemma 5.1 gives G − T connected and nonempty. ∎

Finiteness of A is used only in Lemma 5.4 (d = 5), and vertex-transitivity only through the translations. Where
"geodesic" is used: T ∩ B_2(0) = {0, q_1, r} (just {0, q_1} if L = 1) and r ∉ S ∪ {0} (Lemma 5.2), and subpaths of geodesics are geodesics
(the induction). Walks are finite, so the argument for d ≥ 6 is the same for infinite A; this proves Theorem 6.

### 6.2 Degrees 2 and 3

Let |A| ≥ 3. Degree 0 is excluded by connectivity and degree 1 forces A = ℤ_2.
- d = 2: G is a cycle C_n (n ≥ 3; S = {±a}, or two involutions with A = ℤ_2², G = C_4). A geodesic has at most
  ⌊n/2⌋ + 1 < n vertices, and C_n minus it is a nonempty path.
- d = 3: S = {±a, c} (c an involution) or three involutions.
  * c ∉ ⟨a⟩: G ≅ C_n □ K_2 (n = ord a ≥ 3), GD+ by Theorem 2 since C_n has GD+.
  * c ∈ ⟨a⟩: A = ⟨a⟩ ≅ ℤ_{2m}, c = ma, G = Cay(ℤ_{2m}, {±1, m}): K_4 for m = 2 (geodesics have ≤ 2 vertices; K_4
    minus ≤ 2 vertices is connected); for m ≥ 3 the Möbius ladder M (rim = the 2m-cycle of ±1 steps, chords
    x ~ x + m). In an abelian Cayley graph a geodesic word never contains a letter together with its inverse and
    contains each involution at most once (commute and cancel). So a geodesic of M uses at most one chord and its
    rim steps all go one way (after the automorphism x ↦ −x if needed): V(P) = [i, i + p] (a rim arc;
    p ≤ diam M = ⌊(m + 1)/2⌋ ≤ m − 1, so the rest of the rim is a nonempty path) or
    V(P) = [i, i + p] ∪ [i + p + m, i + p + m + q] (arc, chord, arc; same direction). In the second case
    p + q + 1 ≤ diam M gives p + q ≤ m − 2, so the rest of the rim is two nonempty arcs (i + p + 1 … i + p + m − 1)
    and (i + p + m + q + 1 … i + 2m − 1), joined by the chord i + p + q + 1 ~ i + p + q + 1 + m (both ends lie in
    those arcs).
  * three involutions: A = ℤ_2³, G = Q_3 = C_4 □ K_2 (Theorem 2), or A = ℤ_2², G = K_4.

(The Lean proof does degrees 2 and 3 directly, by the same peeling scheme with its own short case analysis:
`gd_abelian_card_two`, `gd_abelian_card_three`.)

### 6.3 Degree 4 by peeling (a second proof of Theorem 4)

Let d = 4 and let P = (x_0, …, x_L) be a geodesic with letters s_i.

*L ≤ 2.* A finite connected vertex-transitive graph of degree 4 is 4-connected (Watkins 1970: κ ≥ 2(d + 1)/3 = 10/3,
and κ ≤ d), it has at least 5 vertices, and |V(P)| ≤ 3.

*L ≥ 3.* Induction on L (the statement for all geodesics of length < L, including nonemptiness). Peel either end:
G − V(P) is connected if G − V(x_0..x_{L−1}) is (induction) and Γ is connected at x_L, or if G − V(x_1..x_L) is and Γ
is connected at x_0. At the start Γ is built from (q_1, q_2) = (s_1, s_2), at the other end from
(q′_1, q′_2) = (−s_L, −s_{L−1}).

**Lemma W (words).** For a set I of k distinct positions, d(0, Σ_{i∈I} s_i) ≥ k. In particular a sum of 2 letters at
distinct positions is not in S ∪ {0}, a sum of 3 is not in {0} ∪ S ∪ (S + S), and a sum of 4 is not 0.
*Proof.* x_L − x_0 = Σ_I s_i + Σ_{not I} s_i, so L = d(x_0, x_L) ≤ d(0, Σ_I s_i) + (L − k). ∎

Here |V| = 3, so Γ is disconnected iff some x ∈ V is blocked with both other elements y, z; then x + y, x + z are two
different elements of B = {0, q_1, r} (r = q_1 + q_2, with r ∉ S ∪ {0} and q_2 ∈ S).

**Lemma C (configurations).** If Γ is disconnected at the start and L ≥ 3, then S has no involution and one of
 (A) S = {±q_1, ±2q_1};
 (B1) q_2 = q_1 and S = {±q_1, ±3q_1};
 (B2) q_2 ∉ {±q_1}, 2(q_1 + q_2) = 0 and S = {±q_1, ±q_2}.
*Proof.* Three cases for {x + y, x + z}.
- {0, q_1}: S = {q_1, x, −x, q_1 − x}. Now −q_1 ∈ S. −q_1 = x or −x would put q_1 in V. If −q_1 = q_1, then
  −(q_1 − x) = x + q_1 ∈ S, and the only possibility is x + q_1 = −x, i.e. q_1 = 2x, but then q_1 − x = x
  (x + q_1 = q_1 − x would give 2x = 0, excluded as y = −x ≠ x). So −q_1 = q_1 − x, x = 2q_1: (A).
- {0, r}: S = {q_1, x, −x, r − x}. If −q_1 = r − x then x = q_1 + r, and q_2 = r − q_1 ∈ S gives q_2 = q_1 (B1, with
  x = 3q_1), or q_2 = −x, i.e. 2r = 0 (B2); q_2 = −q_1 gives r = 0, and q_2 = x gives −q_1 = q_1, impossible as
  −q_1 = r − x ∈ V. −q_1 = ±x is impossible as before. If −q_1 = q_1: q_2 ∈ V forces q_2 = −x (q_2 = x would make
  r − x = q_1, and q_2 = r − x would make x = q_1); then −(r − x) = 2x + q_1 ∈ S forces 4x = 0 (the other options
  give 2x = 0, x = q_1 or r − x = x). So S = {q_1, ±x, q_1 − 2x}, z_2 = q_1 − x, and every third letter gives a
  contradiction with Lemma W: q_1 or x repeats a letter or its inverse, −x gives z_3 = q_1 − 2x ∈ S, q_1 − 2x gives
  z_3 = x ∈ S. So L ≤ 2.
- {q_1, r}: S = {q_1, x, q_1 − x, r − x}. Again −q_1 ∈ S. −q_1 = r − x gives x = r + q_1, q_1 − x = −r ∈ S, so
  r ∈ S, impossible. −q_1 = q_1: then x, q_1 − x, r − x are involutions (the inverse of each must be in S, and the
  other choices give 0 ∈ S, x = q_1, r = 0 or r ∈ S), and q_2 = r + q_1 ∈ S is impossible (each choice gives r = 0,
  r ∈ S or x = q_1). −q_1 = x: S = {±q_1, 2q_1, r + q_1}; −2q_1 ∈ S forces 4q_1 = 0 (then −(r + q_1) ∈ S forces
  2(r + q_1) = 0 and q_2 ∈ S is impossible) or r = −3q_1 (−2q_1 = q_1 would repeat an element, −2q_1 = −q_1 gives
  q_1 = 0). If r = −3q_1, q_2 = −4q_1 ∈ S forces 6q_1 = 0 (5q_1 = 0 gives r = 2q_1 ∈ S, 3q_1 = 0 repeats an
  element, 2q_1 = 0 contradicts −q_1 = x ∈ V); then S ⊂ ⟨q_1⟩ ≅ ℤ_6 and G = Cay(ℤ_6, {±1, ±2}) = K_{2,2,2}, of
  diameter 2, so L ≤ 2. −q_1 = q_1 − x: x = 2q_1, −2q_1 ∈ S forces 4q_1 = 0 (3q_1 = 0 repeats an element; q_1 = 0
  and r = 0 are excluded), then −(r − 2q_1) ∈ S forces 2r = 0 (the alternatives give r = q_1, r = 0 or
  r = −q_1 ∈ S) and q_2 ∈ S is impossible. ∎

**Lemma D.** If L ≥ 3, Γ is connected at the start or at the end.
*Proof.* Suppose both fail. The end configuration is Lemma C for the reversed geodesic: (A′), (B1′), (B2′) with
q′_1 = −s_L, q′_2 = −s_{L−1}. Write ±α for the class of s_1.
- (A) at the start: S = {±s_1, ±2s_1}. By Lemma W no s_j (j ≥ 2) lies in {±s_1}, and no two of them are inverse, so
  s_2 = … = s_L = σ ∈ {±2s_1}. (A′): s_{L−1} + s_L = 2σ = −2q′_1 ∈ S. (B2′) needs q′_2 ∉ {±q′_1}, but q′_2 = q′_1.
  (B1′): 3σ ∈ S; if L ≥ 4, s_{L−2} + s_{L−1} + s_L = 3σ ∈ S; if L = 3, 3σ = εs_1 and s_1 + 2σ = (1 + ε)s_1 − σ,
  which is −σ ∈ S for ε = −1, 0 for ε = 1, σ = 2s_1, and −3s_1 = −s_1 + σ ∈ S + S for ε = 1, σ = −2s_1. All
  contradict Lemma W. By symmetry (reverse P), (A′) at the end is also impossible.
- (B1) and (B1′): s_1 = s_2 = α, s_{L−1} = s_L = β, S = {±α, ±3α} = {±β, ±3β}. β = −α: s_1 + s_L = 0. β = α: three
  letters α (positions 1, 2, L, or 1, 2, 3 if L = 3) sum to 3α ∈ S. β = ±3α (then L ≥ 4, since for L = 3
  s_2 = s_{L−1} forces β = α): 2α + β = −α ∈ S if β = −3α; if β = 3α, {±β, ±3β} = {±3α, ±9α} must equal
  {±α, ±3α}, so 9α ∈ {±α}, giving 8α = 0 (2α + β = 5α = −β ∈ S) or 10α = 0 (α + 2β = 7α = −β ∈ S).
- (B1) and (B2′): the end letters are one from each class; the one in ±α must be α (Lemma W with s_1). L ≥ 4: three
  letters α sum to 3α ∈ S. L = 3: the word is (α, α, γ), γ = ±3α, 2(α + γ) = 0; 2α + γ is −α ∈ S (γ = −3α) or
  5α = −3α = −γ ∈ S (γ = 3α, 8α = 0). (B2) and (B1′) is the mirror image.
- (B2) and (B2′): α = s_1, γ = s_2 in the two classes, 2(α + γ) = 0; letters of the class of α other than s_1 equal
  α, those of the class of γ other than s_2 equal γ. L ≥ 4: the end letters are α and γ at two new positions, and the
  four letters sum to 2(α + γ) = 0. L = 3: the word is (α, γ, α) and 2α + γ = −γ ∈ S.
All cases contradict Lemma W. ∎

With Lemma 5.2 (Γ connected at an end ⇒ the hypothesis of Lemma 5.1 there) and the peeling induction this proves
Theorem 4 again. **In Lean** (`gd_abelian_card_four`): Lemma W is `word_dist`, `w2`, `w3`, `w4`; Lemma C is
`cfg4_of_fail`; Lemma D is `startAt_either_long`. For geodesics with at most three vertices the Lean proof does not
use Watkins' bound: `startAt_short` checks the hypothesis of Lemma 5.1 at the start by explicit walks (cyclic chains
along the multiples of a generator, a chain of pairs {kg, kg + c}, and a local three-step route).

### 6.4 Proof of Theorem 5

Degree 2 and 3: §6.2. Degree 4: Theorem 4 (§5), or §6.3. Degree ≥ 5: §6.1. ∎

### 6.5 Proof of Theorem 5′

The same induction: left multiplications are automorphisms, so Lemma 5.1 and the translation step carry over. For
s, t ∈ S, st is adjacent to s (s⁻¹ · st = t) and to t (t⁻¹ · st = t⁻¹st ∈ S, by conjugation closure). Let Q be a
geodesic from 1 and V = S ∖ {q_1} = N(1) ∖ V(Q). The only vertices of V(Q) within distance 2 of 1 are 1, q_1 and (if
L ≥ 2) r = q_1q_2, so for s, t ∈ V, s, st, t is a walk in G − V(Q) unless st ∈ {1, q_1, r} (omit r when L = 1); the
same holds with ts in place of st. Call {x, y} ⊆ V unblocked if xy or yx
avoids {1, q_1, r}; for fixed x at most 3 values of y have xy ∈ {1, q_1, r}, so every vertex has at most 3 blocked
partners. If V split as X ⊔ Y with every cross pair blocked, then |X|, |Y| ≤ 3, so |S| ≤ 7. No commutativity is used,
and nothing needs Γ finite. L = 0 needs only |S| ≥ 3, since st = 1 iff t = s⁻¹ is still a matching. ∎

(For |S| = 5, 6, 7 the case analysis of Lemma 5.3 uses commutativity; we have not attempted those degrees for this
class.)

### 6.6 Credits, review and Lean summary

The peeling method (Lemma 5.1 with the graph Γ of Lemmas 5.2–5.4) and the second proof of Theorem 4 are ours (Claude
Code agents). Fable (Anthropic) refereed the draft inside the project, found the ℤ × ℤ_2 example (the draft wrongly
claimed d = 5 for infinite A) and re-derived the Möbius ladder case. Astra 6.2 and Gemini 4 Neon then refereed the
whole of §6 independently (both: correct; `reviews/gdab-r1-*.md`).

`GDAbelian.lean` (3,002 lines; only Mathlib) proves, with standard axioms only:

```lean
theorem GDAbelian.main_abelian_cayley :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
        ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected
```

This is #334's `main` with one added antecedent, the abelian labelling, and no other change; `IsVertexTransitive` is
#334's definition. The labelling forces A to be finite (A ≃ V), 0 ∉ S (no loops), S = −S (symmetry) and, with
connectivity, ⟨S⟩ = A, so it describes exactly the connected Cayley graphs of finite abelian groups; the
vertex-transitivity hypothesis is redundant but kept, as in #334. The file also proves `gd_abelian` (the paper form),
`gd_abelian_card_ge_six` (degree ≥ 6, any abelian group: Theorem 6), and #334-shaped corollaries for degree
≥ 4, 5, 6, 8 (`main_abelian_cayley_ge_four` etc.; these carry #334's `[Fintype V]`, so the infinite case is only in
`gd_abelian_card_ge_six`).

## 7. Theorem 7: Fair Traversal for generalized dihedral and generalized dicyclic groups (new in v1.2; Lean-checked in v1.3, and in v1.3.1 for Dic(A, z), §8.8)

Theorem 1′ needs ⟨s⟩ ⊴ Γ for every generator s. A reflection of a dihedral group generates a non-normal subgroup, and
some greedy vectors are then not realisable by Hamiltonian paths (a parity obstruction). This section handles every
generating set of every generalized dihedral group.

*Credit.* The proof (the two realisable families, the λ-blend and the two inequality lemmas) was proposed by
**Gemini 4 Neon** (Google) in a brainstorm. We (Claude Code agents) re-derived every step, checked the constructions
and the inequalities by computer (§7.6) and wrote this version. Fable refereed it inside the project (correct, 11
presentation issues, fixed), and Astra 6.2 and Gemini 4 Neon refereed it independently (both: correct;
`reviews/gdab-r1-*.md`).

**Theorem 7.** Let A be a finite abelian group, Dih(A) = A ⋊ ⟨τ⟩ (τ² = 1, τaτ = −a), and S ⊆ Dih(A) ∖ {1} with
S = S⁻¹ and ⟨S⟩ = Dih(A). Then Cay(Dih(A), S) (x ~ xs) is fair. In particular every connected Cayley graph of every
dihedral group D_m = Dih(ℤ_m) is fair.

**Corollary 7′ (generalized dicyclic groups).** Let A be a finite abelian group, z ∈ A of order 2, and
Dic(A, z) = ⟨A, τ⟩ with τ² = z and τaτ⁻¹ = −a. Every connected Cayley graph Cay(Dic(A, z), S) is fair.

So Fair Traversal holds for every connected Cayley graph of every finite group that has an abelian subgroup A of
index 2 and an element outside A acting on A by inversion (such an element τ has z = τ² ∈ A with z = τzτ⁻¹ = −z, so
the group is Dih(A) or Dic(A, z)). Theorem 8 (§8) extends this to τ acting by suitable power maps.

### 7.1 Model and reduction

m = |A|, n = 2m. Write S = R ∪ Fτ with R = −R ⊆ A ∖ {0} (rotations) and F ⊆ A (reflections bτ, all involutions).
Identify a ↔ (a, 0), aτ ↔ (a, 1). Right multiplication gives the edges
  (a, 0) ~ (a + r, 0), (a, 1) ~ (a − r, 1) for r ∈ R (so both sides carry Cay(A, R)),
  (a, 0) ~ (a + b, 1) for b ∈ F ((aτ)(bτ) = a − b, so this is the same edge seen from side 1).
Left multiplications are automorphisms; left multiplication by g ∈ A is (x, i) ↦ (x + g, i).

Put K_0 = ⟨R⟩, K_F = ⟨F − F⟩ (= ⟨b − b_1 : b ∈ F⟩), M_R = [A : K_0], M_F = [A : K_F], r = |R|, f = |F|. Since
(bτ)(b′τ) = b − b′, ⟨S⟩ ∩ A = K_0 + K_F, so S generates iff F ≠ ∅ and K_0 + K_F = A.

*Classes:* the inverse pairs {s, −s} ⊆ R (size 1 for involutions) form C_R, and the reflection classes are the
singletons {bτ}, b ∈ F. For a Hamiltonian path P let w_c(P) be its number of edges in class c. An edge {u, us} lies
on exactly one left translate gP per class-c edge of P if s² ≠ 1 (g{x, xs} = {u, us} forces g = ux⁻¹), and on exactly
two if s² = 1 (g = ux⁻¹ or usx⁻¹); this is Lemma 1 (§2) read for any group. So it lies on (2/|c|) · w_c(P) of the n
left translates of P. Hence a rational convex combination of Hamiltonian paths whose average class vector is

  w*_c = |c|(2m − 1)/(r + f)

gives a fair multiset (clear denominators and take all left translates). Let Q = conv{w(P)}. If m = 1 the graph is
K_2; assume m ≥ 2.

### 7.2 Lemma 7.1 (directed snake in an abelian group)

Let B be a finite abelian group, (d_1, …, d_s) a sequence generating B, B_i = ⟨d_1, …, d_i⟩. There is a Hamiltonian
path of the "directed" Cayley graph, x_0 = 0, x_t − x_{t−1} = d_{i_t}, in which index i is used
[B : B_{i−1}] − [B : B_i] times.

*Proof.* Given Q_{i−1} on B_{i−1} from 0 to u, let q = [B_i : B_{i−1}] and concatenate the translates
(tu + td_i) + Q_{i−1}, t = 0, …, q − 1: block t lists the coset td_i + B_{i−1} (u ∈ B_{i−1}) and ends at
(t + 1)u + td_i, one step d_i before the start of block t + 1. ∎ (This is the classical coset construction: it is the induction in the
proof of Theorem 3.3 of the survey of Witte and Gallian (1984, p. 295; Holsztyński–Nathanson), a Hamiltonian path in
every Cayley digraph of an abelian group.)

### 7.3 Lemma 7.2 (two families of realisable greedy vectors)

Set functions (T = ∪U for U ⊆ C_R; every set function is 0 at ∅ by definition; for v_{F,i} the formula would give
M_R resp. m there, and the first greedy increments M_R and m below depend on this convention):
  v_{R,1}(U) = 2m − 2[A : ⟨T⟩],      v_{R,2}(U) = M_F − [A : ⟨K_F, T⟩],
  v_{F,1}(T) = 2M_R − [A : ⟨K_0, T − T⟩],  v_{F,2}(T) = 2m − [A : ⟨T − T⟩]   (T ⊆ F nonempty).
For every ordering L_R of C_R and L_F of F there are Hamiltonian paths with class vectors
(g^{L_R}(v_{R,1}), g^{L_F}(v_{F,1})) (Family 1) and (g^{L_R}(v_{R,2}), g^{L_F}(v_{F,2})) (Family 2). Here
B̄_j = (⟨b_1 − b_i : i ≤ j⟩ + K_0)/K_0 (so B̄_1 = 0).

*Family 1 (rotations first).* L_R = (c_1, …, c_a) with representatives r_j, L_F = (b_1, …, b_f).
1. Lemma 7.1 on K_0 with (r_1, …, r_a): Q_0 from 0 to u ∈ K_0, class c_j used [K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]
   times, where K^{(j)} = ⟨r_1, …, r_j⟩.
2. P_1: (Q_0, side 0) from (0, 0) to (u, 0); the edge b_1τ to (u + b_1, 1); then (u + b_1 − Q_0, side 1) to (b_1, 1).
   A step +r_j of Q_0 becomes a side-1 step −r_j, i.e. right multiplication by r_j: same class. P_1 covers
   K_0 × {0} ∪ (K_0 + b_1) × {1}, from (0, 0) to (b_1, 1).
3. In Ā = A/K_0 the elements (b_1 − b_j) + K_0, j ≥ 2, generate (K_0 + K_F = A). Lemma 7.1 gives coset
   representatives a_0 = 0, a_t = a_{t−1} + b_1 − b_{i_t} running through all M_R cosets.
4. Concatenate a_0 + P_1, …, a_{M_R−1} + P_1. The end (a_{t−1} + b_1, 1) and the next start
   (a_t, 0) = (a_{t−1} + b_1 − b_{i_t}, 0) are joined by the reflection b_{i_t}τ.
5. Counts: c_j: 2M_R([K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]) = 2[A : K^{(j−1)}] − 2[A : K^{(j)}]; b_1: M_R; b_j (j ≥ 2):
   [Ā : B̄_{j−1}] − [Ā : B̄_j]. These are the greedy increments of v_{R,1} and v_{F,1}.

*Family 2 (reflections first).* (If R = ∅ then K_F = A and Family 2 is Family 1.)
1. Lemma 7.1 on K_F with d_j = b_1 − b_{j+1} (j = 1, …, f − 1) gives a_0 = 0, a_t = a_{t−1} + b_1 − b_{i_t} running
   through K_F. The blocks a_t + ((0, 0), (b_1, 1)), joined by the reflections b_{i_t}τ, form a Hamiltonian path of
   K_F × {0} ∪ (K_F + b_1) × {1} from (0, 0) to some (w + b_1, 1), with the greedy counts of L_F for
   T ↦ 2|K_F| − [K_F : ⟨T − T⟩] (b_1: |K_F| times). (F ⊄ K_F in general; only F ⊆ b_1 + K_F.)
2. Add c_1, …, c_a in turn: L_j = ⟨K_F, r_1, …, r_j⟩, q_j = [L_j : L_{j−1}]. The current path P covers
   L_{j−1} × {0} ∪ (L_{j−1} + b_1) × {1} from (0, 0) to (v, σ), so v ∈ L_{j−1} if σ = 0 and v ∈ b_1 + L_{j−1} if
   σ = 1. If q_j ≥ 2:
   * σ = 0: concatenate (tv + tr_j) + P, t < q_j, joined by side-0 steps +r_j;
   * σ = 1: alternate tr_j + P (t even, (tr_j, 0) → (v + tr_j, 1)) and tr_j + reverse(P) (t odd), joined by side-1
     steps (t even) and side-0 steps (t odd), all in class c_j.
   Translations by A and reversal preserve classes, so the new path has q_j copies of the old counts plus q_j − 1
   joins of class c_j. It starts at (0, 0) and ends on side 0 if σ = 0 or q_j is even, on side 1 otherwise, so the
   hypothesis of the next stage holds. If q_j = 1 nothing is done.
3. At the end L_a = K_F + K_0 = A. F-counts are multiplied by M_F (giving the increments of v_{F,2}), and c_j is used
   (q_j − 1)[A : L_j] = [A : L_{j−1}] − [A : L_j] times (increments of v_{R,2}). ∎

### 7.4 Blending and Weber's theorem

Let P_{R,i} = conv{g^{L_R}(v_{R,i})} (ground set C_R) and P_{F,i} = conv{g^{L_F}(v_{F,i})} (ground set F). The two
orderings are independent, so P_{R,i} × P_{F,i} ⊆ Q (i = 1, 2), and by convexity, for λ ∈ [0, 1],
(λP_{R,1} + (1 − λ)P_{R,2}) × (λP_{F,1} + (1 − λ)P_{F,2}) ⊆ Q. For v^λ = λv_1 + (1 − λ)v_2 the greedy vectors
satisfy g^L(v^λ) = λg^L(v_1) + (1 − λ)g^L(v_2), so conv{g^L(v^λ)} ⊆ λP_1 + (1 − λ)P_2.

By Lemma 4 (§2; Weber's theorem), a rational vector x with x(T) ≤ v(T) for all T and x(E) = v(E), for a rational set
function v, is a convex combination of the greedy vectors of v with rational coefficients. (The real anticore lies in
the real convex hull of the greedy vectors; it need not consist of rational points, but all data here are rational.)
So w* ∈ Q, with rational coefficients, once λ ∈ [0, 1] is rational and chosen with v^λ_R(C_R) = w*(C_R) and

  (R) w*(U) ≤ v^λ_R(U) for all U ⊊ C_R,   (F) w*(T) ≤ v^λ_F(T) for all T ⊊ F.

(The F-total then matches automatically: both families have 2m − 1 edges.)

*R = ∅* (Haar graphs): Family 1 alone (λ = 1): v(T) = 2m − m/h_T, h_T = |⟨T − T⟩| ≥ |T|; for every T ⊊ F nonempty,
t/f ≤ t/(t + 1) ≤ h_T/(h_T + 1) and v(T) − w*(T) ≥ (m − m/h_T + h_T)/(h_T + 1) > 0. So assume r ≥ 1.
Common forms used below (h_R = |K_0|, h_F = |K_F|): N_λ = m(2r − r/h_F − f/h_F) + f and
N_{1−λ} = 2m(f − f/h_R − r/h_R) + r.

*λ.* With V_1 = v_{R,1}(C_R) = 2m − 2M_R and V_2 = v_{R,2}(C_R) = M_F − 1, λ = N_λ/D and 1 − λ = N_{1−λ}/D, where
  D = (r + f)(2m − 2M_R − M_F + 1) > 0 (2m − 2M_R ≥ m > M_F − 1, as h_R = |K_0| ≥ 2),
  N_λ = r(2m − 1) − (r + f)(M_F − 1) = r(2m − M_F) − f(M_F − 1),
  N_{1−λ} = f(2m − 1) − (r + f)(2M_R − 1) = f(2m − 2M_R) − r(2M_R − 1).
N_λ > 0: trivial if M_F = 1; else f ≤ h_F = |K_F| and N_λ ≥ (2h_FM_F − M_F) − h_FM_F + f = M_F(h_F − 1) + f.
N_{1−λ} > 0: if M_R = 1, N_{1−λ} ≥ (2m − 2) − (m − 1); else f ≥ 2 and, with r ≤ h_R − 1,
N_{1−λ} ≥ (2M_R + 1)(h_R − 1).

**Lemma 7.3 (R).** Let U ⊊ C_R be nonempty, T = ∪U, t = |T|, q = r − t ≥ 1, h_T = |⟨T⟩| ≥ t + 1. Since
w*(U) = (t/r)w*(C_R), (R) ⇔ N_λ · rΔ_1 ≥ N_{1−λ} · rΔ_2 with
  rΔ_1 = 2m(q − r/h_T) + 2tM_R > 0 (q − r/h_T ≥ t(q − 1)/(t + 1) ≥ 0 as h_T ≥ t + 1),
  rΔ_2 = t(M_F − 1) − rM_F(1 − 1/c), c = [⟨K_F, T⟩ : K_F].
- f = 1: K_F = 0, K_0 = A, M_R = 1, v_{R,2} = v_{R,1}/2, so v^λ_R is a multiple of v_{R,1} and (R) reads
  t/r ≤ v_{R,1}(U)/v_{R,1}(C_R) = (m − m/h_T)/(m − 1) = (m/(m − 1)) · (h_T − 1)/h_T. This holds because
  r ≥ t + 1 (U ⊊ C_R) and t ≤ h_T − 1 (T ⊆ ⟨T⟩ ∖ {0}), so t/r ≤ t/(t + 1) ≤ (h_T − 1)/h_T. (If ⟨T⟩ = A the
  right-hand side is 1 > t/r.)
- [K_0 : ⟨T⟩] = 1: then ⟨K_F, T⟩ = A and v^λ_R(U) = v^λ_R(C_R) ≥ w*(U).
- Otherwise (f ≥ 2, so h_F ≥ 2 and σ := f/h_F ≤ 1): N_λ = m(2r − r/h_F − σ) + f > m(3r/2 − 1), N_{1−λ} < 2fm, and if
  rΔ_2 > 0 (which forces t − r(1 − 1/c) > 0), N_{1−λ}rΔ_2 < 2σm²(t − r(1 − 1/c)).
  * q ≥ 2: rΔ_1 ≥ 2mt(q − 1)/(t + 1) (h_T ≥ t + 1), so N_λrΔ_1 > 2m²t(q − 1)(3(t + q)/2 − 1)/(t + 1) ≥ 2m²t.
  * q = 1: R ∖ T is one involution, [K_0 : ⟨T⟩] = 2, 2M_R = m/h_T, rΔ_1 = m(2 − (t + 2)/h_T) ≥ mt/(t + 1).
    c ≥ 2: t − r(1 − 1/c) ≤ (t − 1)/2 (≤ 0 if t = 1), and N_λrΔ_1 > m²t(3t + 1)/(2(t + 1)) > m²(t − 1).
    c = 1: ⟨T⟩ ≤ K_0 ∩ K_F, so M_F = [K_0 : K_0 ∩ K_F] ≤ 2. M_F = 1 gives rΔ_2 = 0. M_F = 2: rΔ_2 = t, f ≤ m/2,
    N_{1−λ} < m², m ≥ 2(t + 1), N_λ = (t + 1)(2m − 2) − f ≥ (2t + 1/2)m, so N_λrΔ_1 ≥ m²t(4t + 1)/(2(t + 1)) > m²t. ∎

**Lemma 7.4 (F).** (r ≥ 1.) Let T ⊊ F be nonempty, t = |T|, q = f − t ≥ 1, h_T = |⟨T − T⟩| ≥ t. Then
(F) ⇔ N_{1−λ} · fΓ_2 ≥ N_λ · fΓ_1, where
  fΓ_2 = m(2q − f/h_T) + tM_F > 0,  fΓ_1 = t(2M_R − 1) − f(2M_R − M_R/c) ≤ (t − q)M_R − t,
c = [⟨K_0, T − T⟩ : K_0]; fΓ_2 > 0 because 2q − f/h_T ≥ 2q − 1 − q/t ≥ 0 and tM_F > 0. If t ≤ q, fΓ_1 < 0. If
t > q ≥ 1 (so t ≥ 2, f ≥ 3) and fΓ_1 > 0: with ρ = r/h_R ≤ 1 − 1/h_R, N_λ < 2rm gives N_λfΓ_1 < 2ρ(t − q)m²;
N_{1−λ} = 2m(f − f/h_R − ρ) + r with f − f/h_R − ρ ≥ (f − 1)(1 − 1/h_R) > 0, and fΓ_2 ≥ m(2q − 1 − q/t) with
2q − 1 − q/t > 0 (t > q), give N_{1−λ}fΓ_2 > 2m²(f − f/h_R − ρ)(2q − 1 − q/t). The difference of the two brackets is
decreasing in ρ; at ρ = 1 − 1/h_R it is (1 − 1/h_R)[(t + q − 1)(2q − 1 − q/t) − (t − q)], which is 0 for q = 1 and
positive for q ≥ 2. With the strict inequalities, N_{1−λ}fΓ_2 > N_λfΓ_1. ∎

Lemmas 7.2–7.4 and §7.4 prove Theorem 7. ∎

### 7.5 Proof of Corollary 7′

Write S = R ∪ Fτ; (bτ)⁻¹ = (b + z)τ, so F = F + z. In the model (a, 0) = a, (a, 1) = aτ, right multiplication gives
(a, i) · r = (a ± r, i) and (a, 0) · bτ = (a + b, 1), (a, 1) · bτ = (a − b + z, 0); the last edge is
(a′, 0) ~ (a′ + b′, 1) with a′ = a − b + z and b′ = b + z ∈ F. So Cay(Dic(A, z), S) has exactly the edge set of the
Dih(A) model with the same R and F, i.e. it is the graph Cay(Dih(A), R ∪ Fτ) on the same vertex set A × {0, 1}. It is
connected because Cay(Dic(A, z), S) is, so R ∪ Fτ generates Dih(A), and Theorem 7 applies. Examples: the dicyclic
groups Dic_n and the generalized quaternion groups Q_{2^k}. ∎

The reduction is known in substance: every Cayley graph of a generalized dicyclic group is a Cayley graph of the
generalized dihedral group on the same A (implicit in Morris, Spiga and Verret 2015, Lemma 3.2, with Godsil's
automorphism ι; they do not state it in this form). The edge-set computation above is a self-contained proof.

### 7.6 Computer checks (sanity checks, not part of the proof; `code/dihedral/`)

- `exp7.py 24 3000 1` builds the Family 1 and Family 2 paths for random A (|A| ≤ 24), R, F and orderings and checks
  that each is Hamiltonian with class counts equal to the stated greedy vectors: 5,558 paths, 0 failures
  (`exp7.out`).
- `exp6.py` checks λ ∈ [0, 1] and (R), (F) for every subset, in exact rational arithmetic. `exp6.py 8`: every abelian
  group of order ≤ 8, every symmetric R and every nonempty F with K_0 + K_F = A, 44,667 instances, 0 failures
  (`exp6_full8.out`; the counts printed are cumulative). `exp6.py 15 8 3000 1`: a separate sampled run over orders 2 to 15 with |F| ≤ 8 and at most 3,000
  random candidate pairs per group (the cap is applied before the generation filter, so this run is sampled already
  at order 8): 37,269 accepted instances in all, 26,881 of them of orders 9 to 15 (`exp6_sampled15.out`), 0 failures.
- `exp8.py` checks the edge-set identity of Corollary 7′ on 2,033 random instances (|A| ≤ 24, all z of order 2):
  identical edge sets (`exp8.out`).
- Our census check (Equal Halves repository v1.2.0, `other-conjectures/RESULTS.md`) found every connected
  vertex-transitive graph on at most 47 vertices fair (by linear programming, with each solution re-checked), which
  includes every connected Cay(Dih(A), S) with |A| ≤ 23.

### 7.7 Credits and remarks

- **Hamiltonian paths are known.** Witte (1982), Theorem 5.1: if Γ has an index-2 subgroup all of whose subgroups are
  normal in Γ, every Cayley diagram (directed) of Γ has a Hamiltonian path; for a symmetric generating set this is a
  Hamiltonian path of the Cayley graph. This covers Dih(A), Dic(A, z) and the groups
  of Theorem 8, so Lovász's conjecture for these groups is known. We checked the statement in the paper itself for v1.4.0 (until v1.3.2 we
  had cited it from Miraftab and Stavropoulos 2022). Its hypothesis holds here with N = A: every subgroup of A is
  closed under a ↦ ka, hence normal. The new content of Theorem 7 is the edge-class counts and
  the equal-weight combination.
- **Even valency on Dih(ℤ_p), of order 2p.** Zhou, Xu, Cui, Feng and Ding (2020) proved that every connected Cayley
  graph on the dihedral group of order 2p (their D_{2p}), p prime, has a Hamilton decomposition (in odd valency, Hamilton cycles plus a perfect matching). In even valency this
  gives fairness at once (§10, "Hamilton decompositions give fairness"), so that case of Theorem 7 follows from their
  theorem, though it does not seem to have been stated. Odd valency does not follow: the leftover matching edges receive no coverage from that
  construction.
- With f = 1 the graph is Cay(A, R) □ K_2 (also covered by Theorem 1); with R = ∅ it is a Haar graph H(A, F).
- The parity obstruction (from the same brainstorm; not used in the proof and not checked here): orderings that put a
  rotation of even order between two reflections can have unrealisable greedy vectors (Gemini 4 Neon's example: D_6,
  S = {τ, ρ³, ρτ}). The proof never uses such orderings.

### 7.8 The Lean formalisation of Theorem 7 (new in v1.3)

`FTDihedral.lean` (2,677 lines; it imports `FTAbelian.lean` for Weber's lemma `FTAbelian.weber`) proves Theorem 7
for every finite abelian group A, and Corollary 7′ for Mathlib's dicyclic groups:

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

The conclusion is #339's, word for word; the hypothesis `IsVertexTransitive G` of #339 is replaced by a labelling of
the vertices by Dih(A), so that G ≅ Cay(Dih(A), S) with x ~ xs, and `isVertexTransitive_of_group_labelling` shows
that any group labelling implies #339's `IsVertexTransitive`. `Dih A` is our own structure on A × Bool with
⟨a, i⟩⟨b, j⟩ = ⟨a ± b, i xor j⟩ (−b iff i), i.e. A ⋊ ⟨τ⟩ with τaτ = −a; `dihZMod n : Dih (ZMod n) ≃* DihedralGroup n`
matches it with Mathlib for cyclic A. `main_dihedralGroup_cayley n` states the theorem for Mathlib's `DihedralGroup n`
(order 2n) and `main_quaternionGroup_cayley n` for Mathlib's `QuaternionGroup n` (the dicyclic group of order 4n; the
generalized quaternion groups when n is a power of 2), through the vertex bijection of §7.5.

The route is that of §§7.1–7.4 with different bookkeeping: the players are the elements of S, not inverse classes
(counts are compared through count(s) + count(s⁻¹)); Weber's lemma is applied once, on all of S, to the blended game
λv₁ + (1 − λ)v₂, whose greedy vectors are λ times a Family 1 vector plus (1 − λ) times a Family 2 vector, because
greedy vectors are linear in the game and split over rotations and reflections; v is written by its explicit formula,
so no subgroups of Dih(A) are used; and the case f = 1 of Lemma 7.3 is absorbed (there the second difference is
−1/2 times the first, so it is ≤ 0).

`Check.lean` §7 restates the results with #339's definitions: `main_339_with_dihedralGroup_labelling` and
`main_339_with_quaternionGroup_labelling` (#339 with all of its hypotheses kept and a labelling by Mathlib's
`DihedralGroup n` or `QuaternionGroup n` added; these use no definition from `FTDihedral.lean`),
`main_339_with_dih_labelling` (the same for `Dih A`, whose multiplication is displayed and checked by `rfl`),
elaborator checks that the three `FTDih` theorems have exactly the displayed types, and non-vacuity on the complete
graphs of D_3 and Q_8. All report only `propext`, `Classical.choice` and `Quot.sound` (`isVertexTransitive_of_group_labelling`:
`propext` and `Quot.sound`; `BUILD-LOG.txt`).

**Not covered in Lean (v1.3.0):** the generalized dicyclic groups Dic(A, z) for A not cyclic, and Theorem 9. In
v1.3.1 the explicit model Γ(A, −1, z) = Dic(A, z) (z + z = 0) is covered for every finite abelian A by the Lean proof
of Theorem 8 (`Check.lean`: `main_339_with_dic_labelling`, §8.8); the vertex-bijection argument of §7.5 is not needed
there. Theorem 9 was not formalised in v1.3 (the case k² ≡ 1 is formalised since v1.4.0 for m even and since v1.5.0
for m odd, §9.7). The Lean proof was written by a Claude Code agent; it was first compiled
as a single 3,584-line file containing a verbatim copy of `FTAbelian.lean`, which is replaced here by an import.

## 8. Theorem 8: Fair Traversal for index-2 extensions by a power map (new in v1.2; Lean-checked in v1.3.1)

**Status in v1.3.1.** Theorem 8 as stated below is now **Lean-checked** (§8.8). The sharper form (§8.7) and
Corollary 8′ for abstract groups remain paper only and preliminary. The status paragraph below is that of v1.2.

**Status, stated plainly (v1.2).** Paper proof (Claude Code agents) plus computer checks. **One** independent referee so far:
Fable (Anthropic), in a fresh context, found it **correct** with ten presentation issues; issues 1–9 are fixed in the
text below, and issue 10 (a missing sub-case of the case f = 1 in Lemma 7.3) is fixed in §7.4 (report:
`reviews/ftpow-r1-fable.md`). It had not been refereed
by Astra 6.2 or Gemini 4 Neon before this release; in the pre-publication review of the release itself both checked
it in full and found it correct (`reviews/prepub-v1.2-*.md`, `REVIEW-RESPONSES.md` round 7). We publish it now, labelled preliminary, to give it a dated public record; treat it as
less checked than Theorems 1–7.

Theorem 8 extends Theorem 7 and Corollary 7′ from τ acting by inversion to τ acting by a power map a ↦ ka.

**Theorem 8.** Let A be a finite abelian group with exponent e, k an integer with k² ≡ 1 (mod e), and z ∈ A with
kz = z. Let Γ = Γ(A, k, z) = A ∪ Aτ be the group with τaτ⁻¹ = ka (a ∈ A) and τ² = z. Assume

  (O) k ≡ 1 or k ≡ −1 modulo the odd part o of e.

Then for every S ⊆ Γ ∖ {1} with S = S⁻¹ and ⟨S⟩ = Γ, Cay(Γ, S) (x ~ xs) is fair.

(O) holds automatically when o is a prime power (k² ≡ 1 mod p^b forces k ≡ ±1 mod p^b), and for k = ±1 (k = −1 is
Theorem 7 and Corollary 7′; k = 1, Γ abelian, is in Theorem 1).

**Corollary 8′.** Fair Traversal holds for every connected Cayley graph of
- every finite group Γ with a cyclic subgroup C = ⟨ρ⟩ of index 2 such that |C| = 2^a p^b (p an odd prime,
  a, b ≥ 0). Indeed, for τ ∉ C, conjugation by τ is an automorphism of C, hence a power map ρ ↦ ρ^k; z := τ² ∈ C
  centralises C, so k² ≡ 1 (mod |C|); τ commutes with τ², so kz = z; thus Γ = Γ(C, k, z), and k² ≡ 1 mod p^b forces
  k ≡ ±1 mod p^b. In particular every finite 2-group with a cyclic subgroup of index 2: ℤ_{2^n},
  ℤ_{2^{n−1}} × ℤ_2, the dihedral and generalized quaternion groups of order 2^n (n ≥ 3), the semidihedral groups
  SD_{2^n} = ⟨ρ, τ | ρ^{2^{n−1}}, τ², τρτ⁻¹ = ρ^{2^{n−2}−1}⟩ and the modular groups
  M_{2^n} = ⟨ρ, τ | ρ^{2^{n−1}}, τ², τρτ⁻¹ = ρ^{2^{n−2}+1}⟩ (n ≥ 4; all of order 2^n);
- more generally every Γ(A, k, z) with (O), e.g. A = ℤ_120 with k = 91 (k ≡ 3 mod 8, k ≡ 1 mod 15;
  k² = 8281 ≡ 1 mod 120), or A = ℤ_8 × ℤ_2 × ℤ_15 with the same k.

Condition (O) is sufficient for the method; without it the method can fail (§8.5). We do not know whether Fair
Traversal fails there (our census found every vertex-transitive graph on at most 47 vertices fair).

### 8.1 Model

m = |A|, n = 2m; identify a ↔ (a, 0), aτ ↔ (a, 1). Multiplication: (a, 0)(b, 0) = (a + b, 0),
(a, 0)(b, 1) = (a + b, 1), (a, 1)(b, 0) = (a + kb, 1), (a, 1)(b, 1) = (a + kb + z, 0). (This is a group: θ = k· is an
automorphism of A with θ² = id and θ(z) = z.) Write S = R ∪ Fτ with R = −R ⊆ A ∖ {0} and F ⊆ A. Right
multiplication gives the edges

  (a, 0) ~ (a + r, 0),  (a, 1) ~ (a + kr, 1)   (r ∈ R),       (a, 0) ~ (a + b, 1)   (b ∈ F).

The edge of (a, 1) by bτ is {(a, 1), (a + kb + z, 0)} = {(a′, 0), (a′ + b*, 1)} with a′ = a + kb + z and
b* = −kb − z; since (bτ)⁻¹ = b*τ and S = S⁻¹, F is closed under b ↦ b* (an involution: b** = k²b + kz − z = b). So the
edge set is that of the Dih(A) model of §7.1 except that side 1 carries Cay(A, kR) instead of Cay(A, R). Left
multiplication by (g, 0) is the translation (x, i) ↦ (x + g, i), an automorphism.

*Label convention:* the edge (a, 0) ~ (a + b, 1) has label b (side-1 coordinate minus side-0 coordinate) and lies in
the class {b, b*}. Translations (x, i) ↦ (x + g, i) and reversal preserve labels and classes.

Classes (left-translation orbits of edges): C_R = the pairs {r, −r} ⊆ R (a class contains the side-0 edges labelled
±r and the side-1 edges with difference ±kr, even if ±kr is itself in R), and the reflection classes {b, b*} ⊆ F (size
1 when bτ is an involution, 2 otherwise). As in §7.1 (the translation count holds in any group), a rational convex
combination of Hamiltonian paths with average class vector w*_c = |c|(n − 1)/|S| gives a fair multiset. r = |R| and
f = |F| (element counts), |S| = r + f.

**Lemma 8.0 (subgroups).** Every subgroup of A is k-invariant. Let T = T_R ∪ T_Fτ be a union of classes and
W = ⟨T_R, T_F − T_F⟩ ≤ A. If T_F = ∅, ⟨T⟩ = ⟨T_R⟩; otherwise, for any b ∈ T_F, ⟨T⟩ = W ∪ (W + b)τ and
|⟨T⟩| = 2|W|.

*Proof.* ka ∈ ⟨a⟩. Let T_F ≠ ∅, b ∈ T_F, H = W ∪ (W + b)τ. H ⊆ ⟨T⟩: T_R ⊆ ⟨T⟩, c − c′ ∈ ⟨T⟩ for c, c′ ∈ T_F (since
(c, 1) = (c − c′, 0)(c′, 1)), and (w + b)τ = w · bτ. H is a subgroup: (w, 0)(w′, 0), (w, 0)(w′ + b, 1) ∈ H;
(w + b, 1)(w′, 0) = (w + b + kw′, 1) ∈ H (kW = W); (w + b, 1)(w′ + b, 1) = (w + kw′ + b + kb + z, 0) =
(w + kw′ + (b − b*), 0) ∈ H since b* ∈ T_F (T is a union of classes). T ⊆ H (c = (c − b) + b). ∎

So for every union of classes, v(T) = n − n/|⟨T⟩| is given by exactly the formula of the Dih(A) model with the same
(A, R, F) (§7.3), and k does not enter. In particular ⟨S⟩ = Γ iff F ≠ ∅ and K_0 + K_F = A, where K_0 = ⟨R⟩ and
K_F = ⟨F − F⟩; M_R = [A : K_0], M_F = [A : K_F]. Note b − b* ∈ K_F, so F ⊆ b_1 + K_F and
⟨Fτ⟩ = K_F ∪ (K_F + b_1)τ.

### 8.2 Lemma 8.A (alternating snake)

Let q ≥ 1 and k an integer with gcd(k, q) = 1. Call a sequence c_0 = 0, c_1, …, c_{q−1} of integers *alternating* if
c_{t+1} − c_t ∈ {k, −k} for even t and ∈ {1, −1} for odd t, and the c_t are distinct mod q.
(a) If k ≡ ±1 (mod q), an alternating sequence exists. (b) If q is even, an alternating sequence exists.

*Proof.* (a) If k ≡ ε (mod q), ε = ±1, take steps εk (even t) and +1 (odd t): c_t ≡ t.
(b) k is odd. Let g = gcd(k + 1, q) (even) and h = q/g. Take g/2 super-blocks; super-block j (j = 0, …, g/2 − 1) is
x_j, x_j + k, x_j + (k + 1), x_j + (k + 1) + k, …, x_j + (h − 1)(k + 1), x_j + (h − 1)(k + 1) + k, i.e. h pairs
(+k, +1) with the last +1 omitted, and super-block j + 1 starts one step −1 after the last element of super-block j:
x_{j+1} = x_j + (h − 1)(k + 1) + k − 1 = x_j + h(k + 1) − 2 ≡ x_j − 2 (mod q) (as q | h(k + 1)). Each super-block has
even length 2h, so the steps alternate k-type / 1-type and start with +k. Super-block j covers the residues
x_j + ⟨k + 1⟩ (even positions) and x_j + k + ⟨k + 1⟩ (odd positions) of ℤ_q, h elements each (⟨k + 1⟩ = gℤ_q has h
elements). gℤ_q has the g cosets i + gℤ_q (0 ≤ i < g); x_j ≡ −2j covers the even i and x_j + k (k odd, g even) the
odd i, each exactly once for 0 ≤ j < g/2. So all q residues are covered once. ∎

(For some odd q with k ≢ ±1 no alternating sequence exists, e.g. q = 15, k = 4 (exhaustive search during
development, and a short argument in the release review, `reviews/prepub-v1.2-astra-6.2.md`, finding 10; not
load-bearing). This is not a converse: q = 5, k = 2 has the alternating sequence 0, 2, 1, 3, 4. This is where (O) is
used.)

Under (O), every cyclic quotient L′/L of order q of subgroups L ≤ L′ ≤ A satisfies (a) or (b): q divides e (the
exponent of a section divides e), so gcd(k, q) = 1 (k² ≡ 1 mod e); if q is odd, q | o and k ≡ ±1 mod q.

### 8.3 Lemma 8.B (two realisable families)

Let L_R be an ordering of C_R (representatives r_1, …, r_a) and L_Φ an ordering of the reflection classes, written as
an ordering b_1, …, b_f of F in which the two elements of each class of size 2 are adjacent. Then there are
Hamiltonian paths with class vectors (g^{L_R}(v_{R,1}), g^{L_Φ}(v_{F,1})) (Family 1) and
(g^{L_R}(v_{R,2}), g^{L_Φ}(v_{F,2})) (Family 2), where v_{R,i}, v_{F,i} are the set functions of Lemma 7.2 and the
greedy vectors are taken over classes. (v_{R,i} and v_{F,i} are defined by the dihedral formulas on all subsets; by
Lemma 8.0 they coincide on unions of classes with U ↦ v(U), U ↦ v(U ∪ Fτ) − v(Fτ), T ↦ v(R ∪ Tτ) − v(R),
T ↦ v(Tτ), which is all that the greedy vectors over classes and §8.4 use.)

In both families the paths below have, *per element* b ∈ F (by label), exactly the reflection counts of the dihedral
construction for the element ordering (b_1, …, b_f); summing over a class {b, b*} (adjacent in the ordering) gives the
class increment of v_{F,i}, because the class-prefix sets are element-prefix sets. Rotation counts are per class.

*Family 1 (rotations first).*
1. Lemma 7.1 on K_0 with (r_1, …, r_a): Q_0 = (q_0 = 0, …, q_{h−1} = u), h = |K_0|, steps r_j, class c_j used
   [K_0 : K^{(j−1)}] − [K_0 : K^{(j)}] times.
2. P_1 = (q_0, 0), …, (q_{h−1}, 0), then (u + b_1 + k(u − q_i), 1) for i = h − 1, …, 0. The edge (u, 0) ~ (u + b_1, 1)
   is the reflection b_1; consecutive side-1 vertices differ by k(q_{i+1} − q_i) = k · (±r_j), a side-1 edge of
   class c_j. The side-1 vertices are distinct and form b_1 + K_0 (kK_0 = K_0). P_1 covers
   K_0 × {0} ∪ (b_1 + K_0) × {1} and ends at (b_1 + (1 + k)u, 1), with (1 + k)u ∈ K_0.
3. In Ā = A/K_0 the classes of b_1 − b_j (j ≥ 2) generate (K_0 + K_F = A). Lemma 7.1 in Ā gives indices i_1, i_2, …
   such that ā_0 = 0, ā_t = ā_{t−1} + (b_1 − b_{i_t}) runs through Ā. Put a_0 = 0,
   a_t = a_{t−1} + (1 + k)u + b_1 − b_{i_t}; then a_t ≡ ā_t mod K_0.
4. Concatenate a_0 + P_1, a_1 + P_1, …: block t − 1 ends at (a_{t−1} + b_1 + (1 + k)u, 1), which is joined to
   (a_t, 0) by the reflection edge with label b_{i_t}. Block t covers (a_t + K_0) × {0} ∪ (a_t + b_1 + K_0) × {1};
   these are disjoint for distinct ā_t and cover A × {0, 1}.
5. Counts, as in §7.3 (side 1 of each block repeats the rotation counts of Q_0): c_j:
   2M_R([K_0 : K^{(j−1)}] − [K_0 : K^{(j)}]); b_1: M_R; b_j (j ≥ 2): [Ā : B̄_{j−1}] − [Ā : B̄_j], with
   B̄_j = (⟨b_1 − b_i : i ≤ j⟩ + K_0)/K_0.

*Family 2 (reflections first).*
1. Haar part, verbatim Family 2 step 1 of §7.3 (it uses only the edges (a, 0) ~ (a + b, 1), which are the same here):
   a path P of K_F × {0} ∪ (K_F + b_1) × {1} from (0, 0), alternating between the sides, so it ends on side 1.
2. Add c_1, …, c_a in turn: L_j = ⟨K_F, r_1, …, r_j⟩, q = [L_j : L_{j−1}], L_j/L_{j−1} cyclic generated by
   r_j + L_{j−1}, on which multiplication by k is an automorphism. The current P covers
   L_{j−1} × {0} ∪ (L_{j−1} + b_1) × {1}, from (0, 0) to (v, σ), so v ∈ L_{j−1} if σ = 0 and v ∈ b_1 + L_{j−1} if
   σ = 1. If q = 1 do nothing. Otherwise:
   * σ = 0: blocks g_t + P, g_0 = 0, g_{t+1} = g_t + v + r_j (side-0 joins (g_t + v, 0) ~ (g_t + v + r_j, 0)); the
     g_t ≡ t r_j cover L_j/L_{j−1}. Ends on side 0.
   * σ = 1: take an alternating sequence (c_t) for (q, k) (Lemma 8.A, using (O)) and g_t = c_t r_j. Block t is
     g_t + P for even t (from (g_t, 0) to (g_t + v, 1)) and g_t + reverse(P) for odd t (from (g_t + v, 1) to
     (g_t, 0)). Even t: the join (g_t + v, 1) ~ (g_t + v ± kr_j, 1) = (g_{t+1} + v, 1) is a side-1 edge of class c_j;
     odd t: the join (g_t, 0) ~ (g_t ± r_j, 0) = (g_{t+1}, 0) is a side-0 edge of class c_j. The g_t are distinct
     mod L_{j−1}, so the blocks cover L_j × {0} ∪ (L_j + b_1) × {1}. The new path starts at (0, 0) and ends on side 1
     if q is odd (last block forward), on side 0 if q is even.
   Counts: q copies of the old counts plus q − 1 joins of class c_j, as in §7.3.
3. At the end L_a = K_F + K_0 = A. ∎

### 8.4 Blending

As in §7.4, with ground sets C_R and the reflection classes Φ. By Lemma 8.0 the set functions v_{R,i}, v_{F,i}, the
numbers V_1, V_2, D, N_λ, N_{1−λ}, λ and the target totals are exactly those of the Dih(A) model with the same
(A, R, F) (r, f element counts; w*(T) = |T|(2m − 1)/(r + f) for every union T of classes). The anticore conditions
needed here, (R) for unions U ⊊ C_R and (F) for unions T ⊊ F of classes, are among those proved in Lemmas 7.3 and
7.4: (A, R, F) is itself an instance of Theorem 7 (F ≠ ∅ arbitrary, K_0 + K_F = A, the same rotation classes, the same
w*(T)), and Lemmas 7.3–7.4 are statements about (A, R, F) alone, for all U ⊊ C_R and all T ⊊ F; unions of reflection
classes are a subfamily. Both families have 2m − 1 edges, so the totals match. With Lemma 8.B and Lemma 4 (§2) applied
to v^λ_R on C_R and v^λ_F on Φ, w* is a rational convex combination of class vectors of Hamiltonian paths; take all
left translates. (R = ∅: Family 1 alone, as in §7.4; m = 1: K_2.) ∎

### 8.5 Limits of the method

- Γ = ℤ_15 ⋊_4 ℤ_2 ≅ ℤ_3 × D_5, S = {τ, ρ^{±1}} (two 15-cycles, steps +1 and +4, joined by the matching
  (a, 0) ~ (a, 1)): (O) fails. The reflections-first greedy vector (14, 15) is not realisable, the rotations-first one
  (28, 1) is, and the target (58/3, 29/3) is not in the hull of the realisable greedy vectors. So any proof for this
  graph must use Hamiltonian paths that are not of the nested type used here. The graph is still fair (census).
- Non-power θ (e.g. ℤ_3² with θ = diag(1, −1), i.e. ℤ_3 × S_3, or θ on ℤ_2³ not fixing ⟨R⟩): rotations-first
  orderings can fail when ⟨R⟩ is not θ-invariant, and the hull of the realisable greedy vectors can miss the target
  (`test1.py`: 62 of 3,600 sampled S on order 18, `t1_18.log`; numerical, like `test2.py`).
- Dedekind groups are already covered by Theorem 1′.

### 8.6 Computer checks (sanity checks, not part of the proof; `code/power/`)

- `run_t8.py 21000 1` (wrapping `exp_t8.py`) builds Family 1 and Family 2 exactly as above for random Γ(A, k, z)
  with (O) (A ∈ ℤ_6, ℤ_8, ℤ_9, ℤ_10, ℤ_12, ℤ_16, ℤ_18, ℤ_20, ℤ_24, ℤ_36, ℤ_40, ℤ_48, ℤ_4 × ℤ_2, ℤ_4², ℤ_5²,
  ℤ_8 × ℤ_2, ℤ_12 × ℤ_2, ℤ_16 × ℤ_2, every admissible k and z), random R and F (F closed under *), and random
  orderings: 21,000 instances × 2 families, every path Hamiltonian in Cay(Γ, S) (edges checked by group
  multiplication) with class counts equal to the greedy vector of v(T) = n − n/|⟨T⟩| computed from the group; the
  non-trivial case (b) of Lemma 8.A was used 474 times (`run_t8.out`).
- `blend_t8.py 3000 1`: exact rational check of 0 ≤ λ ≤ 1 and of (R), (F) on all unions of classes, with v computed
  from the group, and of Lemma 8.0's order formula on every set at which v is evaluated in those inequalities: 3,000
  random instances (including ℤ_15 and ℤ_21 with choices of k that violate (O)), 44,775 inequalities, 0 failures
  (`blend_t8.out`). In `run_t8.py`, all admissible k and z for the listed A form the sampling pool; the log does not
  record coverage by parameter.
- `test2.py` (an independent dynamic program for nested realisability, `nest.py`, whose hull test is a
  floating-point linear program in SciPy/HiGHS, so this check is numerical and needs NumPy and SciPy; it tests the
  target against the hull of all candidate greedy vectors, which equals the hull of the realisable ones only when
  every ordering is realisable, as in the (O) cases): for ℤ_8 (k = 3, 5), ℤ_12 (5, 7),
  ℤ_16 (7, 9), ℤ_24 (5, 7, 11, 13, 17, 19), ℤ_8 × ℤ_2 (3, 5), ℤ_12 × ℤ_2 (5, 7), all z, 30–40 random S each: every
  rotations-first and reflections-first ordering is realisable and the target lies in the hull; ℤ_15 (k = 4, 11) and
  ℤ_21 (k = 8, 13), which violate (O), have reflections-first failures, in cases outside (O). Logs: `t2.log` (ℤ_8,
  ℤ_12, ℤ_15, ℤ_16, from an earlier revision of `test2.py` whose case list included these groups; that run then
  stopped with an error while constructing a later group) and `t2b.log` (ℤ_24, ℤ_8 × ℤ_2,
  ℤ_12 × ℤ_2, ℤ_21). (Paths in its traceback are shortened.)

*Credit.* The proof of Theorem 8 is ours (Claude Code agents); Fable refereed it (above). Lean: §8.8 (v1.3.1).

### 8.7 A sharper form (new in v1.3; preliminary)

Lemma 8.A, and with it (O), is used at one place only: Family 2, step 2, at a stage j with σ = 1 and
q_j = [L_j : L_{j−1}] odd. (Even q_j uses case (b) of Lemma 8.A, which needs only gcd(k, q_j) = 1; stages with σ = 0 and
stages with q_j = 1 use no alternating sequence; Family 1 uses Lemma 7.1 only.) Since K_F = L_0 ≤ L_{j−1} ≤ L_j ≤ A,
the cyclic group L_j/L_{j−1} is a section of A/K_F, so q_j divides the exponent of A/K_F (and gcd(k, q_j) = 1 because q_j
divides e). If k ≡ ε (mod o_F), ε = ±1, where o_F is the odd part of the exponent of A/K_F, then k ≡ ε (mod q_j) for
every odd q_j, and case (a) of Lemma 8.A applies. This holds for every ordering of C_R, which is what Lemma 4 needs.
Hence:

**Theorem 8 (sharper form).** In Theorem 8, condition (O) may be replaced, for the given S = R ∪ Fτ, by

  (O_S) k ≡ 1 or k ≡ −1 modulo the odd part of the exponent of A/⟨F − F⟩.

In particular Cay(Γ(A, k, z), S) is fair for every admissible k (k² ≡ 1 mod e, kz = z) whenever A/⟨F − F⟩ is a
2-group, e.g. when ⟨F − F⟩ = A, or when R = ∅ (then ⟨S⟩ = Γ forces ⟨F − F⟩ = A).

Two further remarks, not needed for the statement: σ stays 1 only while every non-trivial stage so far has odd q_j
(after a stage with even q_j the path ends on side 0, and every later stage is a σ = 0 stage); and an odd q_j that is
a prime power needs no hypothesis, since k² ≡ 1 (mod p^b) forces k ≡ ±1 (mod p^b). (O_S) does not help for the
generalized Petersen graphs of §9: there F = {0}, so ⟨F − F⟩ = 0 and (O_S) is (O).

*Status.* The observation was made in a Fable brainstorm and checked by us; it is a reading of the proof in §8.3, not
a new construction, and the computer checks of §8.6 do not test it separately. It is labelled preliminary with the
rest of Theorem 8.

### 8.8 The Lean formalisation of Theorem 8 (new in v1.3.1)

`FTPower.lean` (1,527 lines; it imports `FTDihedral.lean`, and through it `FTAbelian.lean`) proves Theorem 8 for the
explicit groups Γ(A, k, z):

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

The conclusion is #339's, word for word. `Pw A k z` is our structure on A × Bool with
⟨a, 0⟩⟨b, j⟩ = ⟨a + b, j⟩, ⟨a, 1⟩⟨b, 0⟩ = ⟨a + kb, 1⟩, ⟨a, 1⟩⟨b, 1⟩ = ⟨a + kb + z, 0⟩, that is Γ(A, k, z) with
τ = ⟨0, 1⟩; its multiplication and inverse are defined for all k and z, and form a group when kka = a for all a (k² ≡ 1
modulo the exponent) and kz = z, the two hypotheses stated. The third hypothesis is (O): there is ε = ±1 with ka = εa
for every element a of odd order, i.e. k ≡ ε modulo the odd part of the exponent. As in §7.8, the vertex-transitivity
hypothesis of #339 is replaced by the labelling, and `isVertexTransitive_of_pow_labelling` shows that the labelling
implies #339's `IsVertexTransitive`. Corollaries: `main_semidihedral_cayley n` and `main_modular_cayley n` for
Γ(ℤ_{2^(n+2)}, 2^(n+1) ∓ 1, 0), of order 2^(n+3), where (O) is automatic (`O_of_two_group`); for n ≥ 1 these are the
semidihedral and modular groups (n = 1: SD₁₆ and M₁₆), and for n = 0 they are ℤ_4 × ℤ_2 and the dihedral group of
order 8; `pw_relations` checks that the defining relations hold in these models. With k = −1 the model is the
generalized dicyclic group Dic(A, z) (z + z = 0; z = 0 gives Dih(A)) and (O) holds with ε = −1, so Corollary 7′ is
Lean-checked for every finite abelian A (`Check.lean`: `main_339_with_dic_labelling`).

The route is that of §§8.1–8.4 with the bookkeeping of §7.8: the data bijection `toD : Pw A k z ≃ Dih A` transports
the dihedral game, the type sets and the inequalities of `FTDihedral.lean` unchanged (power maps fix every
subgroup, Lemma 8.0); Family 1's second block and Family 2's alternating snake (Lemma 8.A, with the explicit super-block
formula c_t = j(h(k + 1) − 2) + i(k + 1) + pk for q even; the Lean lemma assumes q | k² − 1, which holds throughout
Theorem 8, in place of the paper's gcd(k, q) = 1) are built in Γ itself; Weber's lemma is applied in the
Dih model and the greedy vectors are pulled back along `toD`.

`Check.lean` §8 restates the results with #339's definitions: `main_339_with_pow_labelling`,
`main_339_with_semidihedral_labelling` and `main_339_with_modular_labelling` (#339 with all of its hypotheses kept and
the labelling added), an elaborator check that `FTDih.main_pow_cayley` has exactly the displayed type, the
multiplication and inverse of `Pw A k z` displayed and checked by `rfl`, the defining relations of
the model Γ(ℤ_16, 7, 0) of SD₃₂ (ρ of order 16, τ² = 1, τρτ⁻¹ = ρ⁷) checked by `decide`,
`main_339_with_dic_labelling` (Dic(A, z) = Γ(A, −1, z)), and (new in v1.3.2) the end-to-end example
`sd16_complete_fair`: the complete graph on the SD₁₆ model Γ(ℤ_8, 3, 0) is fair. All main theorems report only
`propext`, `Classical.choice` and `Quot.sound` (`pw_relations` and `isVertexTransitive_of_pow_labelling`: `propext`
and `Quot.sound`; `BUILD-LOG.txt`).

**Not covered in Lean:** the sharper form of §8.7, and Corollary 8′ for abstract groups (that every finite group
with a cyclic subgroup of index 2 and order 2^a p^b is isomorphic to some Γ(C, k, z) with (O) is not formalised;
only the explicit models are). The Lean proof was written by a Claude Code agent; it was first compiled as a single
4,894-line file containing verbatim copies of `FTAbelian.lean` and of the Theorem 7 modules, which are replaced here
by an import.

## 9. Theorem 9: Fair Traversal for generalized Petersen graphs (new in v1.3; Lean-checked in full: k² ≡ 1 in v1.4.0/v1.5.0, k² ≡ −1 with m even in v1.6.0, GP(10, 2) in v1.7.0)

**Status, stated plainly.** Paper proof (Claude Code agents) with computer checks. Before its first release (v1.3)
one independent referee, Fable (Anthropic), in a fresh context and by hand, found Theorem 9 as stated **correct**, with
seven minor or cosmetic issues, all fixed below (`reviews/ftgp-r1-fable.md`; its §1–§4 are §9.1–§9.4 here). It was
published in v1.3, labelled preliminary, to give it a dated public record; Astra 6.2 and Gemini 4 Neon then reviewed §9
in the v1.4.0 and v1.5.0 release reviews (`REVIEW-RESPONSES.md` rounds 11 and 12). **Lean:** the case k² ≡ 1 (mod m) is formalised (§9.7; m even in v1.4.0, m odd in v1.5.0), and
so is k² ≡ −1 with m even (v1.6.0) and GP(10, 2) (v1.7.0): Theorem 9 is Lean-checked in full. In the open case,
the Fair Traversal conclusions of Propositions 9.4 and 9.6 are Lean-checked as families since v1.10.0
(`FTGPFam.lean`), those of Propositions 9.7–9.10 and Theorem 9.9 for b ≤ 10 since v1.11.0 (`FTGPB*.lean`); Proposition 9.5
remains preliminary and paper only; the case a = b ± 1 of Theorem 9.9 is Lean-checked for every even b ≥ 4 since
v1.15.0 (cases (A), (B) of Theorem 9.12 with s = 0, `family_unifA`, `family_unifB`).

GP(m, k) (m ≥ 3, 1 ≤ k < m, k ≠ m/2) has outer vertices O_x and inner vertices I_x (x ∈ ℤ_m), outer rim edges
O_xO_{x+1}, inner rim edges I_xI_{x+k} and spokes O_xI_x. GP(m, k) = GP(m, m − k) (the same edge set). To keep k for
the parameter, the multiplicity of Fair Traversal is called μ in this section. Frucht, Graver and Watkins (1971)
proved that GP(m, k) is vertex-transitive iff k² ≡ ±1 (mod m) or m = 10, k ≡ ±2 (mod 10) (GP(10, 2) = GP(10, 8), the
dodecahedron), and Nedela and Škoviera (1995)
that it is a Cayley graph iff k² ≡ 1 (mod m). If k² ≡ ±1 then gcd(k, m) = 1, which §§9.1–9.2 use.

For k² ≡ 1, GP(m, k) is the Cayley graph Cay(Γ(ℤ_m, k, 0), {τ, ρ, ρ⁻¹}) of §8 (O_a = (a, 0), I_a = (a, 1),
R = {±1}, F = {0}). Theorem 8 covers it only under (O), and §8.7 does not help (F = {0}); for example GP(15, 4), with
Γ ≅ ℤ_3 × Dih(ℤ_5), is the graph of §8.5, whose reflections-first greedy vector is not realisable. The construction below
is elementary and does not use §§7–8.

**Theorem 9.** Fair Traversal holds for GP(m, k)
- whenever k² ≡ 1 (mod m), that is, for every generalized Petersen graph that is a Cayley graph;
- whenever k² ≡ −1 (mod m) and m is even;
- for GP(10, 2) (the dodecahedron).

The remaining vertex-transitive case, k² ≡ −1 (mod m) with m odd (m = 5, 13, 17, 25, 29, …; every prime factor of
m is then ≡ 1 mod 4), is **open** here in general. Settled: the families GP(k² + 1, k), k even, GP((k² + 1)/2, k), k odd, GP(a² + b², −a/b) for b = 2, 4, 6, 8, 10 (Propositions
9.4–9.10 and Theorem 9.9; their Fair Traversal conclusions Lean-checked for Propositions 9.4, 9.6 (v1.10.0) and 9.7–9.10, Theorem 9.9 for b ≤ 10 (v1.11.0); Proposition 9.5 preliminary, paper only), and, by explicit certificates (§9.4; 47 graphs in v1.8.0, all 63 since v1.8.3), every graph with m < 400,
the 24 with m < 150 Lean-checked.

### 9.1 Reduction to one number (k² ≡ ±1)

Let H be the group of permutations of the vertices generated by the translations O_x ↦ O_{x+1}, I_x ↦ I_{x+1} and
by φ: O_x ↦ I_{kx}, I_x ↦ O_{kx}. Then φ is an automorphism: O_xO_{x+1} ↦ I_{kx}I_{kx+k} (an inner rim edge),
I_xI_{x+k} ↦ O_{kx}O_{kx+k²} = O_{kx}O_{kx±1} (an outer rim edge) and O_xI_x ↦ I_{kx}O_{kx} (a spoke). (For k² ≡ 1, φ
is left multiplication by τ in Γ(ℤ_m, k, 0).) So H is transitive on the vertices and has exactly two orbits on the
edges: the 2m rim edges and the m spokes. For a Hamiltonian path P and an H-orbit O of edges, the multiset
{h(P) : h ∈ H} covers every edge of O exactly |H|·|P ∩ O|/|O| times (orbit counting). A Hamiltonian path has 2m − 1
edges; if it has s spokes it has 2m − 1 − s rim edges. Hence the H-symmetrisation of a rational mixture of
Hamiltonian paths with average spoke count s̄ is fair iff s̄/m = (2m − 1 − s̄)/(2m), i.e.

  s̄ = (2m − 1)/3,

and so a fair multiset exists as soon as some rational mixture has s̄ = (2m − 1)/3. The path

  P_low = O_0, O_1, …, O_{m−1}, I_{m−1}, I_{m−1+k}, …, I_{m−1+(m−1)k}

(the inner rim is one m-cycle, as gcd(k, m) = 1) has 1 spoke, and 1 ≤ (2m − 1)/3. So **Fair Traversal (with some
μ ≥ 1) holds for GP(m, k), k² ≡ ±1, as soon as some Hamiltonian path has at least (2m − 1)/3 spokes**: mix it with
P_low with rational weights, symmetrise over H and clear denominators.

### 9.2 Band paths (gcd(k, m) = 1 and gcd(k + 1, m) ≥ 2)

Assume gcd(k, m) = 1 (true when k² ≡ ±1; without it the construction can fail: for GP(6, 2), d = 3 and the
hexagon band below closes after 6 of the 12 vertices). Let d = gcd(k + 1, m) ≥ 2 and p = m/d. The row of O_x and of I_x is x mod d. An outer rim step +1 raises the row by 1
and an inner rim step +k lowers it by 1 (k ≡ −1 mod d). The subgroup ⟨1 + k⟩ = dℤ_m has p elements. If d is odd
then m is odd (if m is even, k is odd since gcd(k, m) = 1, so d is even), so 2 is a unit and ⟨2(1 + k)⟩ = dℤ_m too.

*Square band* on rows {i, i + 1}, entered at O_x with x ≡ i: the closed walk

  O_x, O_{x+1}, I_{x+1}, I_{x+1+k}, O_{x+1+k}, O_{x+2+k}, I_{x+2+k}, …

(period: outer step +1, spoke, inner step +k, spoke; advance 1 + k). Over p periods its outer vertices are
x + j(1 + k) and x + 1 + j(1 + k), and its inner vertices x + 1 + j(1 + k) and x + (j + 1)(1 + k) (0 ≤ j < p): exactly
the 4p vertices of rows i and i + 1, each once. So it is a cycle (a 4-cycle if p = 1), half of whose 4p edges are
spokes, and in it O_x is adjacent to O_{x+1} and to I_x.

*Hexagon band* (d odd) on rows {i, i + 1, i + 2}: O_x, O_{x+1}, O_{x+2}, I_{x+2}, I_{x+2+k}, I_{x+2+2k}, O_{x+2+2k}, …
(advance 2(1 + k)). Over p periods it visits the 6p vertices of the three rows once: a cycle with 2p spokes, in which
O_x is adjacent to O_{x+1} and to I_x.

*Chain.* Take the bands on rows {0, 1}, {2, 3}, …, {d − 2, d − 1} if d is even, and {0, 1}, …, {d − 5, d − 4} and the
hexagon {d − 3, d − 2, d − 1} if d is odd (for d = 3, the hexagon alone). Start at O_0. In a band entered at O_x (x in
its lowest row), go round its cycle from O_x through I_x to O_{x+1}, leaving out the edge O_xO_{x+1}; then take the
outer edge O_{x+1}O_{x+2} into the next band, which is entered at O_{x+2}. The entries are O_0, O_2, O_4, … with
x < d ≤ m, so nothing wraps round. The result is a Hamiltonian path that contains every spoke of the square bands and
2p spokes of the hexagon:

  spokes = m (d even),   spokes = (d − 1)m/d ≥ 2m/3 (d odd, d ≥ 3).

Both are at least (2m − 1)/3. ∎

(Examples, checked by hand by the referee: GP(4, 1) = Q_3 gives the 8-cycle O_0 O_1 I_1 I_2 O_2 O_3 I_3 I_0 minus one
rim edge; GP(8, 3) has d = 4, p = 2; GP(15, 4) has d = 5 and a path with 12 ≥ 29/3 spokes.)

### 9.3 Proof of Theorem 9

*k² ≡ 1.* Then (k − 1)(k + 1) ≡ 0 (mod m); if gcd(k + 1, m) = gcd(k − 1, m) = 1 then m | 1, which is impossible, so
gcd(k + 1, m) ≥ 2 or gcd(k − 1, m) ≥ 2. In the second case replace k by m − k (the same graph, and
gcd(m − k + 1, m) = gcd(k − 1, m)). §9.2 gives a Hamiltonian path with at least (2m − 1)/3 spokes, and §9.1 gives Fair
Traversal.

*k² ≡ −1, m even.* Then k is odd and gcd(k + 1, m) ≥ 2. In fact gcd(k + 1, m) divides k² − 1 and (as m | k² + 1)
k² + 1, hence divides 2: so d = 2, m ≡ 2 (mod 4), and the band path is a single square band, a Hamiltonian cycle that
alternates rim edges and spokes, minus one rim edge. It has m spokes, and §9.1 applies.

*GP(10, 2).* The dodecahedron is arc-transitive, in particular edge-transitive, and has a Hamiltonian path; averaging
one Hamiltonian path over the automorphism group gives a fair multiset (§10, "Edge-transitive graphs"; with |Aut| = 120
each of the 30 edges is covered 120·19/30 = 76 times). ∎

(If k² ≡ −1 and m is odd, gcd(k ± 1, m) divides k² − 1 and k² + 1, hence 2, hence is 1: there are no bands. The band
path exists for every GP(m, k) with gcd(k, m) = 1 and gcd(k + 1, m) ≥ 2 or gcd(k − 1, m) ≥ 2, but Fair Traversal follows from it only
with the group H of §9.1, that is, for k² ≡ ±1.)

### 9.4 The case k² ≡ −1, m odd (open; partial results)

Here every prime factor of m is ≡ 1 (mod 4). If ℤ_m has an *alternating sequence* (c_0 = 0, c_1, …, c_{m−1}, all
distinct mod m, so all of ℤ_m, with c_{t+1} − c_t = ±k for even t and ±1 for odd t; compare Lemma 8.A), then
O_{c_0} I_{c_0} I_{c_1} O_{c_1} O_{c_2} I_{c_2} … is a Hamiltonian path with all m spokes. Our depth-first searches
found one for (m, k) = (5, 2), (13, 5), (25, 7), (41, 9), (61, 11), (85, 13). Separate searches during development,
whose code and output are not part of this package, reported none for (17, 4), (29, 12), (37, 6), (53, 23); we do not
claim this as a checked result (the released `code/gp/gp_odd.py` does not distinguish exhaustion from its time limit,
and does not run (53, 23)). Nothing in Theorem 9 or in the nine certificates below depends on it. For (17, 4), (29, 12) and (37, 6) a pruned depth-first search finds Hamiltonian
paths with 15 ≥ 11, 24 ≥ 19 and 31 ≥ 73/3 spokes. So, by §9.1, **Fair Traversal holds (computer-assisted) for
GP(5, 2) (the Petersen graph), GP(13, 5), GP(17, 4), GP(25, 7), GP(29, 12), GP(37, 6), GP(41, 9), GP(61, 11) and
GP(85, 13)**, each certified by an explicit path in `code/gp/gp_odd.out`. It is open here in general. (As of v1.5.2 the graphs
GP(53, 23), GP(65, 18), GP(73, 27), GP(85, 38), GP(89, 34) and GP(97, 22) below m = 100 were not settled; since v1.8.0 all
of them are, by the certificates below, Lean-checked in `FTGPCert.lean`.)
(Our census, §7.6, covers every vertex-transitive graph on at most 47 vertices, so GP(m, k) for m ≤ 23.)

**Proposition 9.4 (new in v1.5.1; its Fair Traversal conclusion Lean-checked for every k in v1.10.0, `FTGPF.ft_b1`, `Check.lean` `prop9_4`; Lean checks a path of this form with at least (2m − 1)/3 spokes, which is what Fair Traversal needs; the exact count is checked by computer).** Let k ≥ 4 be even and m = k² + 1 (so m is odd and
k² ≡ −1 mod m). Then GP(m, k) has a Hamiltonian path with k² − k − 1 ≥ (2m − 1)/3 spokes, so by §9.1 **Fair
Traversal holds for GP(k² + 1, k), k even, k ≥ 4** (m = 17, 37, 65, 101, …; k = 2 is the Petersen graph, settled
above). This is the first infinite family in the open case settled here.

*Construction* (due to Fable; indices mod m). Put q = k + 1 and L = (k − 1)(k − 2)/2. Blocks, each in path order:
R_t = I_x, O_x, O_{x+1}, I_{x+1} with x = k − 3 + tq (2 spokes); T_j = O_{jq−1}, O_{jq}, I_{jq}, I_{jq+k}, I_{jq+2k},
O_{jq+2k} (2 spokes); T′_{k−2} = the first four vertices of T_{k−2}. The path is

  I_{−2}, I_{k−2}, R_1, …, R_{L−1}, I_{−1}, I_{k−1}, O_{k−1}, T_1, T_3, …, T_{k−3}, O_{−3}, O_{−2}, T_0, T_2, …, T_{k−4},
  T′_{k−2}, I_{k−3}, O_{k−3}, O_{k−2}.

*Edges.* Inside blocks this is immediate. Junctions: R_t → R_{t+1} since (x + 1) + k = x + q; T_j → T_{j+2} since
jq + 2k + 1 = (j + 2)q − 1; I_{−2} → I_{k−2} → I_{2k−2} = first vertex of R_1; R_{L−1} → I_{−1} since
Lq = (k² − 1)(k − 2)/2 ≡ 2 − k; I_{−1} → I_{k−1} → O_{k−1} → O_k = O_{q−1} (start of T_1); T_{k−3} ends at
O_{(k−3)q+2k} and (k−3)q + 2k + 1 = k² − 2 ≡ −3; O_{−3} → O_{−2} → O_{−1} (start of T_0); T′_{k−2} ends at
I_{(k−2)q+k} = I_{−3}, and −3 + k = k − 3.

*Every vertex once.* q is a unit (q(1 − k) ≡ 2, m odd); write each column x as x = qy. With h = (k² + k + 2)/2 one
has qh ≡ k, q² ≡ 2k, qk ≡ k − 1, q(2k − 1) ≡ k − 3 and q(h − k) ≡ 1, and the columns used fall into the y-intervals
[0, 2k − 2] (columns jq, k − 1, jq + 2k), [2k − 1, h − 2] (k − 3 + tq), [h − 1, h + k − 2] (−1, jq + k) and
[h + k − 1, k²] (k − 2 + tq), which partition {0, …, m − 1}; at each column both O and I occur exactly once.

*Spokes.* R_1, …, R_{L−1} give 2 each; the split R_0 (I_{k−2} near the start with the last three vertices) gives 1;
T_0, …, T_{k−3} give 2 each; T′_{k−2} gives 1; column k − 1 gives 1: in all 2(L − 1) + 1 + 2(k − 2) + 1 + 1 =
k² − k − 1, and 3(k² − k − 1) − (2m − 1) = (k − 4)(k + 1) ≥ 0. ∎

*Status.* Construction and proof by Fable (Anthropic) in a Lane D brainstorm (no tools; prompt and answer in
`reviews/gp-family-fable-prompt.md`, `reviews/gp-family-fable-brainstorm.md`); checked by `code/gp/gp_fable_family.py`
for every even k ≤ 200 (`gp_fable_family.out`); refereed by Astra 6.2 (read only, by hand and by re-running the
checker; `reviews/gp-family-astra-6.2.md`): **CORRECT**, no prior result found for this family (Bannai 1978 and Alspach
1983 give Hamiltonicity only). One referee so far; preliminary.

**Proposition 9.5 (new in v1.5.2; preliminary, paper only).** Let k = 2s + 1 ≥ 3 be odd and m = (k² + 1)/2 =
s² + (s + 1)² (so m is odd and k² ≡ −1 mod m). Then ℤ_m has an alternating sequence, so GP(m, k) has a Hamiltonian
path through all m spokes, and by §9.1 **Fair Traversal holds for GP((k² + 1)/2, k), k odd, k ≥ 3** (m = 5, 13, 25,
41, 61, 85, 113, …; this contains six of the nine computer-settled graphs above, among them the Petersen graph).

*The sequence.* Signs e_0, …, e_{m−2}: R_0 = (+)^k; then for i = 1, …, s − 1, with cur the sign of R_{i−1} and
a = −cur, the block A_{i−1} = (a, cur) repeated s − i times followed by the run R_i = (a)^(k+1−2i); finally one sign
opposite to that of R_{s−1}. Put c_0 = 0 and c_{t+1} = c_t + e_t·k (t even), c_t + e_t (t odd). Examples:
k = 5: +++++ −+ −−−− +; k = 7: +++++++ −+−+ −−−−−− +− ++++ −.

*Proof (sketch; full text in `reviews/gp-family2-fable-proof.md`).* Lift to ℤ² with c = u + kv (k-steps move v, 1-steps
move u) and rotate: p = u + v, q = v − u, so c = (s + 1)p + sq. After the first step the walk groups into (u, v)-pairs:
equal-sign pairs move (p, q) by (±2, 0), opposite-sign pairs by (0, ±2). Hence the odd-time points, written
((p − 1)/2, (q − 1)/2), trace the inward rectangular spiral of [0, s] × [0, s − 1] (run lengths s, s − 1, s, s − 2,
s − 1, …), and the even-time points, written (p/2, q/2), trace (0, 0) followed by the inward spiral of [1, s] × [0, s];
the two spirals have s(s + 1) and s² + s + 1 cells, so all m lifted points are distinct (p has the time's parity) and
satisfy 0 ≤ p ≤ k, 0 ≤ q ≤ k − 1. Two points with equal c differ by Δ in the lattice
Λ = {Δp ≡ Δq (mod 2), (s + 1)Δp + sΔq ≡ 0 (mod m)}, which has index 2m and the orthogonal basis (k, −1), (1, k) of
norm k² + 1; the bounds give |Δ|² < 2(k² + 1), so Δ ∈ {0, ±(1, k), ±(k, −1)}; ±(1, k) violates |Δq| ≤ k − 1, and
±(k, −1) would join the only point with p = 0, the origin, to (k, −1), which has q < 0. So Δ = 0. ∎

**Proposition 9.6 (new in v1.8.2; its Fair Traversal conclusion Lean-checked for every a in v1.10.0, `FTGPF.ft_b2_A`, `FTGPF.ft_b2_B`, `Check.lean` `prop9_6`; Lean checks a path of this form with at least (2m − 1)/3 spokes, which is what Fair Traversal needs; the exact count is checked by computer).** Let a ≥ 5 be odd, m = a² + 4 and k ≡ −a/2 (mod m)
(so 4k² ≡ a² ≡ −4, k² ≡ −1; in lattice terms the case b = 2 of m = a² + b²). Then GP(m, k) has a Hamiltonian path with
m − a spokes, and m − a ≥ (2m − 1)/3 (3(m − a) − (2m − 1) = a² − 3a + 5 > 0), so by §9.1 **Fair Traversal holds for
GP(a² + 4, k), a odd ≥ 5** (m = 29, 53, 85, 125, 173, …). (a = 1 and a = 3 give GP(5, 2) and GP(13, 5), Lean-checked by `gp_5_2_fair` and the certificates of `FTGPCert.lean`.)

*Construction* (the "one rim run" scheme of `reviews/gp-general-fable-brainstorm.md`, §2, with r = a). The cells
R = {m − a, …, m − 1} are crossing cells (spokes not used); every other cell is a spoke cell. Outer edges: the run
O_{m−a−1}, O_{m−a}, …, O_{m−1}, O_0, and the consecutive pairs (x, x + 1) of the cells 1, …, m − a − 2 except two
unpaired cells p (odd) < q (even): (1, 2), …, (p − 2, p − 1), (p + 1, p + 2), …, (q − 2, q − 1), (q + 1, q + 2), …,
(m − a − 3, m − a − 2). Inner edges: on the inner cycle 0, k, 2k, … each crossing cell uses both of its edges and each
spoke cell one (between consecutive crossing cells R₁, R₂ with spoke cells t₁, …, t_n: R₁t₁, t_nR₂, t₂t₃, t₄t₅, …). With
(p, q) = (1, (a² − 3a + 4)/2) for a ≡ 3 (mod 4) and ((a² − 3a)/2, (a² − 3a)/2 + 3) for a ≡ 1 (mod 4) this edge set is a
single Hamiltonian path from O_p to O_q.

*Proof (sketch; full text and errata in `reviews/gp-family3-fable-proof.md`).* Since 2k ≡ −a, the inner cycle moves
between "rows" of a consecutive residues; the gaps between consecutive crossing cells on it are a − 1 (a − 2 times) and
a + 1 (twice), all even, so the inner matching exists and is forced. Contracting, the path is the walk alternating the
inner matching σ and the outer pairing τ; in closed form it is a two-phase zigzag through the rows that visits every
spoke cell before stopping at q, in both residue classes of a mod 4. The outer crossing vertices lie on the rim run and
each inner crossing vertex on a through-pair of σ, so no cycle is left over. ∎

*Status.* The endpoint formulas were found by our search over (p, q) (`code/gp/search/`); the proof is by Fable in a
no-tools brainstorm (`reviews/gp-family3-fable-prompt.md`, `reviews/gp-family3-fable-proof.md`); `code/gp/gp_family3.py
151` checks the construction for every odd a ≤ 151 (`gp_family3.out`); refereed by Astra 6.2 (read only, by hand and by
re-running the checker, including the endpoints; `reviews/gp-family3-astra-6.2.md`): **CORRECT after fixes** (two
wording corrections, recorded as errata), no prior result found. One referee so far; preliminary.

**Proposition 9.7 (new in v1.8.4; its Fair Traversal conclusion Lean-checked for every a in v1.11.0, `Check.lean` `family_b*`).** Let a ≥ 5 be odd, m = a² + 16 and k ≡ −a/4 (mod m)
(so 16k² ≡ a² ≡ −16, k² ≡ −1; the case b = 4 of m = a² + b²). Then GP(m, k) has a Hamiltonian path with m − a spokes,
and m − a ≥ (2m − 1)/3 (3(m − a) − (2m − 1) = a² − 3a + 17 > 0), so by §9.1 **Fair Traversal holds for GP(a² + 16, k),
a odd ≥ 5** (m = 41, 65, 97, 137, 185, 241, 305, …). Together with Proposition 9.5 ((a, b) = (3, 4) and (5, 4)) this
settles every m = a² + 16 with a odd.

*Construction* (crossing-set scheme; it extends the one-rim-run scheme of Proposition 9.6). Choose crossing cells R and
two end cells p, q ∉ R; every cell outside R uses its spoke. On the rim (x → x + 1) each maximal run of R cells is
traversed together with its two neighbouring spoke cells, and the other spoke cells are paired consecutively within each
block between runs, skipping p and q; on the inner cycle (x → x + k) each maximal chain of R cells is joined to its two
neighbouring spoke cells and the other spoke cells are paired consecutively. Then all degrees are 2 except at O_p, O_q.
The choices (residues mod m) are:
- a ≡ 3, 5, 7 (mod 8): R = {m − a, …, m − 1} (one rim run) and (p, q) = (1, 2), (1, −2 − k), (−2 + 3k, −1 + k)
  respectively;
- a ≡ 1 (mod 8): with s = −a − 2k, R = {m − 1} ∪ {s, …, s + a − 2} (row 0 of the torus with all but its last cell moved
  two rows down: runs of lengths 1 and a − 1) and (p, q) = (k − 3, s − 2).

In each case the edge set is a single Hamiltonian path from O_p to O_q with m − a spokes.

*Proof (sketch; full texts in `reviews/gp-family4-fable-proof-{A,B,C,D}.md`).* Identify ℤ_m with ℤ²/⟨(a, 4), (−4, a)⟩
by (i, j) ↦ i + jk (rim horizontal, inner cycle vertical), with the fundamental domain of a − 4 short columns
(height a) and 4 tall columns (height a + 4) above row 0. The inner matching σ pairs rungs in each column, and the top
cell of each column through the crossing cell to row 1 of the next. The rim visits the rows in an order determined by
a mod 4 (it drops four rows at each wrap), so the τ-phase of each row is explicit (a mod 8). Pairs of rows form 2 × a
strips in which the σ/τ walk is a single zigzag; consecutive strips link into two strands, and the walk from O_p runs
through a few explicit short-row and row-1/row-(a − 1) steps, the two strands, and ends at O_q after covering all
m − a spoke cells. Case (D) re-derives σ for the two runs. ∎

*Status.* The constructions were found by our searches (the one-run scheme works for a ≢ 1 (mod 8) with the ends
above; for a ≡ 1 (mod 8) a two-run search, `code/gp/search/multirun.c`, gave the split-and-shift rule);
`code/gp/gp_family4.py 401` checks all four cases for every odd 5 ≤ a ≤ 401 (`gp_family4.out`). Proofs by Fable in
no-tools sessions (case (A) first; (B)–(D) with the (A) proof as template; prompts in `reviews/gp-family4-fable-prompt*.md`);
each case refereed by Astra 6.2 (read only, by hand and by comparing the written walks with the checker for three values
of a; `reviews/gp-family4-astra-6.2-{A,B,C,D}.md`): (A), (C), (D) **CORRECT**; (B) **CORRECT after fixes**: its proof
needs a ≥ 13, so a = 5 (m = 41) is covered only by the checker (and by Proposition 9.5), not by the written proof; and in
its §4 "everything else" means the turn cells other than p, q (errata to `gp-family4-fable-proof-B.md`). The written
proofs need a ≥ 11 in (A) (a = 3 is Proposition 9.5), a ≥ 7 in (C) and a ≥ 9 in (D). No prior result found (Astra's
search: Alspach 1983 gives Hamiltonicity only). One referee per case; preliminary.

**Proposition 9.8 (new in v1.8.5; its Fair Traversal conclusion Lean-checked for every a in v1.11.0, `Check.lean` `family_b*`).** Let a ≥ 5 be odd with 3 ∤ a, m = a² + 36 and
k ≡ −a/6 (mod m) (so k² ≡ −1; the case b = 6 of m = a² + b²). Then GP(m, k) has a Hamiltonian path with at least
m − a − 4 ≥ (2m − 1)/3 spokes, so by §9.1 **Fair Traversal holds for GP(a² + 36, k)** (m = 61, 85, 157, 205, 325, …).
(For a = 5, 7 this is also Proposition 9.5, (a, b) = (5, 6), (7, 6).)

*Construction* (the crossing-set scheme of Proposition 9.7, now with a small "patch" of extra crossing cells). Write
x(i, j) = i + jk (mod m) (torus coordinates: rim horizontal, inner cycle vertical) and R₀ = {m − a, …, m − 1} (row 0).
- a ≡ 5 (mod 12): R = R₀, ends (p, q) = (x(−2, 4), x(1, 4)); m − a spokes.
- a ≡ 7 (mod 12): R = R₀, ends (x(1, 0), x(−2, −1)); m − a spokes.
- a ≡ 11 (mod 12): R = R₀ ∪ {x(0, 0), x(0, 1)} (a vertical domino), ends (x(−2, −1), x(−2, 3)); m − a − 2 spokes.
- a ≡ 1 (mod 12): R = R₀ ∪ {x(−1, 7), x(0, 7), x(−1, 8), x(0, 8)} (a 2 × 2 square), ends (x(−2, 4), x(−1, 2));
  m − a − 4 spokes.
(3(m − a − 4) − (2m − 1) = a² − 3a + 25 > 0.) Without the patch the one-run scheme has no valid ends for a ≡ ±1
(mod 12): some σ-bands then have even translation and close into 4-cycles; the patch flips their phase.

*Proof (sketch; full texts in `reviews/gp-family5-fable-proof-{5,7,11,1}.md`).* As for Proposition 9.7, with a − 6 short
columns (height a) and 6 tall columns (height a + 6) above row 0, the rim dropping six rows at each wrap, strips of two
rows with a zigzag lemma linked into strands, and an explicit walk from O_p through the remaining rows (and the patch)
that covers every turn cell before stopping at O_q. ∎

*Status.* Rules found by our searches (OCaml searches over "row + patch" sets, `code/gp/search/ocaml/`); `code/gp/gp_family5.py
5 401` checks all four cases for every admissible a ≤ 401 (`gp_family5.out`); proofs by Fable (no tools, one session per
class, with the refereed (A) proof of Proposition 9.7 as template; prompts `reviews/gp-family5-fable-prompt-*.md`);
each class refereed by Astra 6.2 (read only, by hand and by comparing the written walks with the checker for three
values of a; `reviews/gp-family5-astra-6.2-*.md`): a ≡ 5, 7, 1 (mod 12) **CORRECT**; a ≡ 11 **CORRECT after fixes**
(wording only: a sign in one excluded lattice vector, one "rim successor" that is a pair through a crossing run, the
strip-type statements exclude the split strip A₀, and the last iteration of one loop uses the separately stated wrap;
errata to `gp-family5-fable-proof-11.md`). The written proofs need a ≥ 17 (a ≡ 5) and a ≥ 19 (a ≡ 7); a = 5, 7 are
covered by the checker and by Proposition 9.5. One referee per class; preliminary.

**Propositions 9.9 and 9.10 (new in v1.9.0; their Fair Traversal conclusions Lean-checked for every a in v1.11.0, `Check.lean` `family_b8`, `family_b10`): b = 8 and b = 10.** Let b ∈ {8, 10}, a odd with
gcd(a, b) = 1, m = a² + b², k ≡ −a/b (mod m), x(i, j) = i + jk, R₀ = {m − a, …, m − 1} (row 0) and
v(i, j) = {x(i, j), x(i, j + 1)} (a vertical domino). With R = R₀ ∪ (patch) and ends (p, q) as follows (by a mod 2b), the
crossing-set edge set of Proposition 9.7 is a single Hamiltonian path of GP(m, k) with m − |R| ≥ (2m − 1)/3 spokes, so
**Fair Traversal holds for GP(a² + 64, −a/8) and GP(a² + 100, −a/10)**:

| b | a mod 2b | patch | ends (p, q) as (i, j) |
|---|---|---|---|
| 8 | 3, 5, 7, 9, 11, 13 | none | (0,5),(1,3); (−2,2),(1,1); (−2,4),(1,2); (−2,−1),(1,0); (0,7),(1,1); (−2,5),(1,2) |
| 8 | 15 | v(−1,3), v(0,4) | (0,7),(1,1) |
| 8 | 1 | v(−1,3), v(0,2), v(2,−2) | (0,−3),(0,−1) |
| 10 | 3, 7, 9, 11, 13 | none | (−1,3),(0,6); (−2,2),(−1,1); (−2,6),(1,2); (−2,−1),(1,0); (0,9),(1,1) |
| 10 | 17 | v(−1,7) | (−1,3),(1,8) |
| 10 | 19 | v(−1,3), v(0,0), v(0,4) | (−2,−1),(0,7) |
| 10 | 1 | v(−1,3), v(0,2), v(2,−2), v(−1,−2) | (−2,8),(−1,6) |

The patch has at most 4 dominoes, so m − |R| ≥ m − a − 8 and 3(m − a − 8) − (2m − 1) = a² − 3a + b² − 23 > 0 for b ≥ 8.

*Status.* Patches found by OCaml searches over "row + dominoes" sets (`code/gp/search/ocaml/`: `threepatch.ml`,
`extendpatch.ml`), ends by enumeration; `code/gp/gp_family_b.py` checks b = 6, 8, 10 for every admissible a ≤ 401
(`gp_family_b.out`: 133, 200 and 160 values). Proofs by Fable, one no-tools session per class (16 classes; template the
refereed b = 6, a ≡ 1 proof; `reviews/gp-family-b{8,10}-fable-{prompt,proof}-*.md`), each refereed by Astra 6.2 (read
only, by hand and by comparing the written walk with the checker for three values of a;
`reviews/gp-family-b{8,10}-astra-6.2-*.md`): b = 8: seven classes **CORRECT**, a ≡ 11 **CORRECT after fixes**; b = 10:
a ≡ 9, 13, 17, 19 **CORRECT**, a ≡ 1, 3, 7, 11 **CORRECT after fixes**. The fixes are local (a parity sub-case in the
derivation of the τ-phase table, whose printed entries are right; qualifiers on strip-type statements; coverage
bookkeeping); in every class the written walk was confirmed. The written proofs exclude only small a: b = 8, a = 3, 5,
7, 9 (m = 73, 89, 113, 145) and b = 10, a = 3, 7, 9 (m = 109, 149, 181); each of these is covered by the checker, and
also by the Lean certificates for m < 150 or by Proposition 9.5 ((9, 8), (9, 10)). One referee per class; preliminary.

**Theorem 9.9 (new in v1.9.0; Lean-checked for b ≤ 10 in v1.11.0: `Check.lean` `prop9_6'`, `family_b4`, `family_b6`, `family_b8`, `family_b10`; the cases a = b ± 1 with b ≥ 12 rest on Proposition 9.5, paper only, and are Lean-checked since v1.15.0 by `family_unifA`, `family_unifB` (Theorem 9.12 (A), (B) with s = 0, a path with m − a spokes)).** Let k² ≡ −1 (mod m), m odd, and let m = a² + b² be the
primitive representation attached to k (k ≡ ±a/b, b even, a odd). If b ≤ 10, or a = 1, or a = b ± 1, then Fair
Traversal holds for GP(m, k).

*Proof.* b = 2: Proposition 9.6 for a ≥ 5, and (a, b) = (1, 2), (3, 2) are the Petersen graph and Proposition 9.5.
b = 4, 6: Propositions 9.7 and 9.8 (with Proposition 9.5 for (3, 4), (5, 4), (5, 6), (7, 6)). b = 8, 10: Propositions
9.9 and 9.10. a = 1: Proposition 9.4 (GP(b² + 1, b)). a = b ± 1: Proposition 9.5. ∎

So, as far as the preliminary propositions go, the open case reduces to the graphs whose even member b is ≥ 12 (and
a ≠ 1, b ± 1). The constructions suggest a uniform rule — the patch for a ≡ ±1 (mod 2b) grows by about one domino as b
grows by 2, with a common core v(−1, 3) — but we have no proof for general b from these rules. (Theorem 9.12, v1.14.0, gives
other rules, uniform in b, for a⁻¹ ≡ ±1 (mod b), with a paper proof for every even b ≥ 4.)

**Theorem 9.11 (new in v1.12.0, b = 16 added in v1.13.0, b = 18 in v1.17.0; Lean-checked: `Check.lean` `family_b12`, `family_b14`, `family_b16`, `family_b18`; the pair (a, b) = (15, 14), computer-checked until v1.14.0, is Lean-checked since v1.15.0 by `family_unifA`, case (A) of Theorem 9.12).** Let k² ≡ −1 (mod m), m odd,
with attached representation m = a² + b², b ∈ {12, 14, 16, 18}. Then Fair Traversal holds for GP(m, k).

*Proof.* For each class c of a mod 2b (8 classes for b = 12, 12 for b = 14, 16 for b = 16, 12 for b = 18) the crossing set is R = row 0 (rim
positions m − a, …, m − 1) plus the vertical dominoes v(i, j) = {x(i, j), x(i, j + 1)}, x(i, j) = i + j·k, listed in
`code/gp/gen3/rules_b12.txt`, `rules_b14.txt`, `rules_b16.txt` and `rules_b18.txt` (at most five dominoes for b = 12, seven for b = 14, eight for b = 16, nine for b = 18; ends p, q also listed); spokes m − |R| ≥
(2m − 1)/3. Lean checks, for every a in the class, that the generated parametrised vertex list (the path of the rule) is a
Hamiltonian path with at least (2m − 1)/3 spokes (`FTGPF.ft_b{b}c{c}`, generated by `code/gp/lean-gen/famdrv.py` with
`GEN3=1`), and §9.1 gives Fair Traversal; the Lean conclusion does not depend on how the list was obtained. Separately,
and independently of the Lean files, `checkrules.py` rebuilds the path of each rule from scratch and checks the
disjointness of R and the exact spoke count m − |R| (3 ≤ a ≤ 401; for b = 18: 12 classes, 133 instances, 0 failures, `run18/check18.out`); it does not compare that path with the Lean list. a = 1 is Proposition 9.4 (Lean). The one excluded value, (a, b) = (15, 14) (m = 421, the generated
blocks of class 15 start at a = 43), is covered by its class rule, checked by `code/gp/gen3/checkrules.py`
(computer only); since v1.15.0 it is Lean-checked as case (A), s = 0, of Theorem 9.12 (`family_unifA`,
example GP(421, 29) in `Check.lean`). ∎

**b = 16: computer check in v1.12.0, Lean proof in v1.13.0.** The v1.12.0 computer check is kept: for b = 16 and every class
odd c of a mod 32, `anneal.c` finds a row-plus-dominoes rule (`rules_b16.txt`), and `checkrules.py`
rebuilds and checks the path with `gen2/ftpath.py` for every a ≥ 3 of the class up to 401 (`check_all.out`), so
every GP(m, k) in the open case with even member b = 16 and odd member a ≤ 401 is certified (a = 1: Proposition 9.4).
For all a this needed, per class, the Lean pipeline; v1.13.0 supplies it (`FTGPB16c*.lean`, `family_b16`; the class
a ≡ 1 (mod 32) starts at a = 33, and a = 1 is Proposition 9.4). *Search method.* Cost = (number of components − 1) of the forced σ/τ structure, summed over
a0, a0 + 2b, a0 + 4b (same torus coordinates); moves add, remove or shift a domino in the window |i| ≤ 3,
|j| ≤ b + 4, or move an end, keeping ends valid; a hit is a configuration with cost 0 on all three values. Every rule
found this way was stable on all tested a, including a < b. The annealing cost also adds 0.05 per domino, and local
shifts may move a domino slightly outside the initial window.

**b = 18 (v1.17.0) and the unit ansatz.** The classes 7, 25, 31 of b = 18, which the anneals of v1.12–v1.16 could
not solve, were found by `code/gp/gen3/run18/anneal3.c`, which may insert, besides
single dominoes, a *unit* U(e, t) = {v(e, t), v(−1 − e, t + 1)} or its mirror {v(−1 − e, t), v(e, t + 1)}, e ∈ {0, 1, 2}
(the shape of the (C)/(D) units of Theorem 9.12); `units2dom.py` writes the units as dominoes. For class 7 the first
rule failed the Lean generator at shift 0 (a negative block-count coefficient); a rule annealed with a = 7 in the
instance set (`found3_b18_a7.txt`) passes. The 12 modules `FTGPB18c*.lean` build with peaks of 6.69–9.16 GB
(`FTGPB18c25`) in 84–333 s each (BUILD-LOG part 10).

**b = 20, 22: computer only (no Lean, no proof).** The same searches give rules for 15 of the 16 classes of a mod 40
coprime to 20 (new by units: 9, 37; missing: 31) and for all 20 classes mod 44 coprime to 22 (new: 3, 5, 7, 9,
13, 31, 39; b = 22: 182 instances, 0 failures), each checked by `checkrules.py` for every 3 ≤ a ≤ 401 of the class (a = 1 is Proposition 9.4; the checker skips it, and the b = 20, c = 1 rule fails there) (`code/gp/gen3/rules_b20.txt`,
`rules_b22.txt`, `check_all.out`). The b = 22 classes 39 and 13 come from a units-every-4 ansatz (`unif/famfirst.sh`): class 39: D = {v(−1, t), v(0, t + 1):
t = 1, 5, …, 17}, ends (−3, −1), (−2, 22); class 13: D = {v(0, t), v(−1, t + 1): t = 0, 4, …, 20}, ends (−3, −1), (0, −1).
A scan of all classes for b = 14..30 (`run18/pat/famscan.txt`) shows this ansatz fits 74 of 84 classes when b ≡ 2 (mod 4) and 34 of 72 when 4 | b (two tested values of a per class).

**Theorem 9.12 (new in v1.14.0; in v1.13.0 Remark 9.12, a computer check). Paper proof, refereed (Astra 6.2: correct
after fixes, all applied); the block lists of the proof are machine-checked for even b ≤ 60; cases (A) and (B)
Lean-checked for every even b in v1.15.0, cases (C) and (D) in v1.16.0 (Lean: the path, at least (2m − 1)/3 spokes, Fair Traversal).** Let b ≥ 4 be even and a ≥ 3 odd with a ≡ ±1 (mod b), i.e. a ≡ 1, b − 1, b + 1 or 2b − 1 (mod 2b)
(equivalently a⁻¹ ≡ ±1 (mod b)). Let m = a² + b² and let k satisfy bk ≡ ±a (mod m) (so k² ≡ −1 and m is odd).
Then GP(m, k) has a Hamiltonian path with m − a − 4n ≥ (2m − 1)/3 spokes, where n = 0 for a ≡ b ± 1, n = ⌊b/4⌋ for
a ≡ 1 and n = ⌊(b − 2)/4⌋ for a ≡ 2b − 1 (mod 2b); so by §9.1 **Fair Traversal holds for GP(m, k)**.
(a = 1 is Proposition 9.4.)

The path is the row-plus-dominoes rule below, uniform in b. With x(i, j) = i + jk, R₀ = row 0 = {m − a, …, m − 1},
v(i, j) = {x(i, j), x(i, j + 1)} and ends E = (p, q) in torus coordinates, R = R₀ ∪ (the dominoes) and

- (A) a ≡ b + 1 (mod 2b): no dominoes, E = (1, b + 1), (−2, b);
- (B) a ≡ b − 1 (mod 2b): no dominoes, E = (−2, b − 2), (−1, 2);
- (C) a ≡ 1 (mod 2b): the units v(0, t), v(−1, t + 1) for every t ≡ 2 (mod 4) with 2 ≤ t ≤ b − 2; E = (−2, 1),
  (1, 0) if 4 | b (case C0), else E = (−2, −1), (1, −1) (case C2);
- (D) a ≡ 2b − 1 (mod 2b): the units v(−1, t), v(0, t + 1) for every t ≡ 3 (mod 4) with 3 ≤ t ≤ b − 3; E = (−2, b − 1),
  (−1, 1) if 4 | b (case D0), else E = (−2, b + 1), (1, 0) (case D2).

So |R| = a + 4n, and 3(m − a − 4n) − (2m − 1) ≥ a² − 3a + b² − 3b + 1 > 0 since 4n ≤ b. Only the sign bk ≡ −a needs
a proof: k ↦ −k is an isomorphism GP(m, k) ≅ GP(m, −k).

*Reduction (the scheme of Propositions 9.6–9.10).* Call the cells outside R spoke cells. On the inner cycle (step k)
each maximal run of R-cells, together with the two spoke cells flanking it, is traversed by the path (the two
flanking cells become σ-partners through the run), and the remaining spoke cells of each gap between two runs are
paired consecutively; this inner pairing σ exists (and is forced) iff every gap has even length (≥ 2). On the rim
(step 1) the same is done with the two ends p, q deleted: p, q are distinct spoke cells that do not flank a rim
R-run, and deleting them must leave sub-intervals of even length in their gaps (so that consecutive pairing stays
along rim edges); this gives the outer pairing τ, with p and q unpaired. Every spoke cell then has one σ-partner, one τ-partner
(p, q: none) and its spoke. The resulting edge set is a Hamiltonian path of GP(m, k) with m − |R| spokes as soon as the
walk that starts at p and alternates σ and τ visits every spoke cell before it stops (necessarily at q): the vertices
of R lie on the runs, which the walk passes through, and since σ ∪ τ has maximum degree 2 and the walk from the
degree-one cell p cannot repeat, covering all m − |R| spoke cells leaves no cycle. So the theorem amounts to the
statement that, in each case, *the σ/τ walk from one end covers every spoke cell*.

*Proof (outline; the full texts with the referee's errata applied are `reviews/gp-uniform-fable-proof-AB.md` and
`reviews/gp-uniform-fable-proof-CD.md`).* Write a = (c − 1)b ± 1 with c = 2s + 2 in (A), (B) and a = cb ± 1 with
c = 2s (C), c = 2s + 2 (D). Use the fundamental domain 𝔇 = [−a, 0) × [0, a) ∪ [−b, 0) × [a, N) of the torus
ℤ²/⟨(a, b), (−b, a)⟩, N = a + b (for a > b; the case a = b − 1 of (B) uses the same data, re-identified, and is traced
separately). Rows j < a have a cells, rows j ≥ a have b cells. The rim leaves row j at its right end into row ρ(j),
ρ(j) = j − b (j ≥ b), j + a (j < b), so the rows form *chains*, one per residue r of j mod b, of length
Λ = b + (c − 1)a in (A), (B) and Λ = b + ca in (C), (D), except two chains of length Λ − a in (B) and (D). On the
inner cycle the gaps between consecutive cells of R₀ have even length a − 1 or N − 1, so away from the dominoes σ is
the vertical domino tiling of each column from row 2 up plus the *jump pairs* {(i, 1), top(i)} across row 0,
top(i) = (i, −1) reduced into 𝔇. A
*band* is a pair of rows (j, j + 1) σ-paired column by column. Writing ε(x) for the parity of the rim position x of a
spoke cell (x counted after deleting R₀ only; each unit of two dominoes deletes the first and the last cell of each of two
consecutive chains, which flips the parity of the rank on those two chains only), the band tables give, in every band, one right-pointing cell per
column, alternately top and bottom (*zigzag lemma*): the walk then sweeps the band column by column, and an odd-width
band is left on the side opposite to its entry. Explicitly ε(i, j) ≡ i + j + v in (A), i + j + v + 1 in (B)
(v = ⌊(j − 1)/b⌋ in (A), ⌊j/b⌋ in (B); whether odd or even cells point right depends on the side of p and q), and in (C), (D), except for a few listed cells next to the ends, (i; v, r) points right iff i + v + η(r) is odd, with
η(r) = 1 for r ≡ 3, 0 (mod 4) and 0 otherwise (rank formula: a surviving cell has zero-based rank
x − d(x) − h(x) among the surviving cells, h(x) the number of ends before x, d(x) = 1 if its chain lost its first and
last cells to dominoes; odd rank points right). The walk is then a concatenation of explicit blocks:

- (A): band 0 (columns 1 − a … −1); for r = 2, 4, …, b − 2 the bands of chain pair (r, r + 1), short band first, then
  2s + 1 long bands; the 4-cell link (−b, N − 1), (−a, 1), (−1, b + 1), (−1, b), then the bridge across R₀; the bands
  (wb, wb + 1), w = c − 1, …, 1, stopping at q. Count 2(a − 1) + (b − 2)Λ + 4 + (2Λ − 2a − 2) = bΛ = m − a.
- (B): the bands E_v = (vb + b − 2, vb + b − 1) leftwards from p, the bridge across R₀, the bands F_v = (vb, vb + 1),
  band 0 leftwards, a 2-cell link, then the bands of chain pairs r = b − 4, …, 2, ending at q.
  Count 2Λ′ + 2Λ′ + 2a + (b − 4)Λ = m − a (Λ′ = b + (c − 2)a).
- (C), (D): one *regular group* of 4Λ − 4 cells per interior unit (n groups in C2, D0; n − 1 in C0, D2, where the last unit
  is absorbed into the end blocks), sweeping the bands of rows (vb + t, vb + t + 1) and
  (vb + t + 2, vb + t + 3) for all v (in (D) with u = t − 1 for t), spliced in columns −b and −1 by the two dominoes,
  each of which replaces two vertical σ-pairs by a bridge j ~ j + 3 (two forms in (D): descending if b ≡ 2 (mod 4),
  ascending if 4 | b); plus end blocks: the remaining bands, band 0, short links near (−b, a) and (−1, 1), and,
  where the last domino meets row 0 (C0 at t = b − 2, D2 at u = b − 4), a link through the inner R-run of length 3
  (−b, N − 2), (−b, N − 1), (−a, 0), whose outer neighbours (−b, N − 3), (−a, 1) form a σ-pair. Counts: m − a − 4n in
  each of C0, C2, D0, D2.

Each transition between blocks is checked by the parity rule, and the count shows that the walk covers all spoke
cells. ∎

*What is proved by hand, what is computer-checked, what is Lean-checked.*
- **By hand (paper proof):** the whole theorem, for every even b ≥ 4 and every a in the four classes. Proofs by Fable
  (Anthropic) in two no-tools sessions (prompts `reviews/gp-uniform-fable-prompt-{AB,CD}.md`; the (C), (D) session had
  the (A), (B) proof as template), refereed by Astra 6.2 (read only, by hand and by re-running the checkers;
  `reviews/gp-uniform-astra-6.2-{AB,CD}.md`): both **CORRECT AFTER FIXES** (a block length in a table, the end-cell direction
  convention, the rim-parity derivation, the length-3 R-run, a column-parity sentence, the notation of the totals;
  the rules and the paths are unchanged), applied as marked errata in the two proof files, together with two
  clarifications from the Gemini 4 Neon review of v1.14.0. One referee; preliminary.
- **Computer-checked:** (i) `code/gp/gen3/unif/fableAB.py`, `fableCD.py` build the cell sequence of each block list
  of the proof and check that it *equals*, cell for cell, the σ/τ walk of the rule, rebuilt from scratch by
  `code/gp/gen2/ftpath.py`, for every even 4 ≤ b ≤ 60 and s ≤ 8 (A, B: 522 instances; C0, C2, D0, D2: 120, 112,
  135, 126 instances; 0 failures; `fableAB_60_8.txt`, `fableCD_60_8.txt`; `fableCD.py` was also shown to reject
  perturbed lists). (ii)
  `checkc1.py` (independent of the search) rebuilds each rule's path with `ftpath.py` and checks that it is a
  Hamiltonian path with m − |R| ≥ (2m − 1)/3 spokes, for every even 4 ≤ b ≤ 40 and every a ≥ 3 of the class up to 401
  (1029 instances, `checkc1_4_40_401.txt`); (iii) `sweep.sh` evaluates the rules with the evaluator of `anneal.c`
  (one Hamiltonian path) for every even b ≤ 60, a ≤ 401 and every even 62 ≤ b ≤ 100, a ≤ 801. No failure.
- **Lean-checked (v1.15.0): cases (A) and (B) for every even b ≥ 4 and every s ≥ 0** — the Hamiltonian path, the
  lower bound of m − a spokes (the paper gives exactly m − a) and the Fair Traversal conclusion (`FTGPU.ft_unifA`,
  `FTGPU.ft_unifB`; `Check.lean` `family_unifA`, `family_unifB`: every a ≡ b ± 1 (mod 2b) and every k with
  bk ≡ ±a (mod m); axioms propext, Classical.choice, Quot.sound). The modules are written by hand and are symbolic in
  b = 2n + 4 and s (no `decide`; each builds in about 35 s). The path is the σ/τ path of Theorem A resp. B in rim
  coordinates: the vertex of a cell is its rim position x ∈ [0, m), with q = 1 and R = [m − a, m). Then the two
  cells of a direct σ-pair differ by ±Λ ≡ ±k modulo m, and a σ-pair through one inner R cell (band 0) takes two such
  steps in the same direction; every τ-step is ±1 modulo m, or runs through the outer R run.
  The path is a concatenation of zigzag bands (`zig`: 2c + 1 columns y, y + D, ascending; `zigD`, `zevD`: descending,
  2c + 1 resp. 2c columns), band-0 double columns, the A′/B′ cells and the outer R run, nested two deep (bands inside
  the chain pairs r = 2ρ + 2). Coverage is an interval case split with `omega`; the band index comes from
  ρ = (y − y₀)/(2Λ) (`Nat.div_add_mod`). Steps are linear identities in ZMod m after rewriting every atom into two
  basis atoms, using m = M + a ≡ 0, and k² ≡ −1 from Λ² + 1 = ((2s + 1)² + 1)·m. `code/gp/gen3/unif/leanAB.py`
  checks the same lists numerically (length 2m, every vertex once, every step an edge, ≥ (2m − 1)/3 spokes).
- **Lean-checked (v1.16.0): cases (C) and (D) for every even b ≥ 4 and every s** (C: a = 2sb + 1, s ≥ 1; D:
  a = 2(s + 1)b − 1, s ≥ 0) — the Hamiltonian path, a spoke count ≥ (2m − 1)/3 and the Fair Traversal conclusion
  (`FTGPU.ft_unifC0`, `ft_unifC2`, `ft_unifD0`, `ft_unifD2` for b = 4n + 4, 4n + 6; `Check.lean` `family_unifCD`:
  every a ≥ 3 with a ≡ 1 or 2b − 1 (mod 2b) and every k with bk ≡ ±a (mod m), and `family_unif`, all four classes; axioms propext, Classical.choice,
  Quot.sound). Here Λ = b + ca (c = 2s resp. 2s + 2); for the representative with bk ≡ −a, k ≡ Λ in (C) (bΛ = m − a)
  and k ≡ −Λ in (D) (bΛ = m + a) (the other sign is handled by GP(m, k) ≅ GP(m, −k), `gp_neg`), and
  Λ² + 1 = (c² + 1)·m. The interval [M, m) is the outer run R₀; the D cells of R are handled inside the blocks and
  end pieces. The method is that of (A), (B): it reuses the bands `zig`, `zigD`, `zevD` of `FTGPUnifA/B.lean` and
  adds in `FTGPUnifG.lean` the bands `zup`, `zevA`, `zerD` (ascending or descending, entered at either chain),
  ascending and descending band-0 double columns through two inner R cells (`colC`, `colE`), and the two 4-chain blocks of
  period 4 that carry the D-domino splices: `GCt` on [B, B + 4Λ) (a jump B → B + 3Λ, a descending band on chains
  3, 4, a descending band on chains 1, 2, a jump B + Λ − 1 → B + 4Λ − 1; used in C0, C2, D2) and `GDt` (its mirror,
  used in D0); `rep`/`repD` repeat a block n times, ascending or descending. Each block is proved once (cells,
  length, spokes, chain); the four paths are then short concatenations (C2: band, outer run, 9 cells, n + 1 blocks
  `GCt`, band 0; C0: band, run, 9 cells, n blocks, a 3-chain end piece, band 0; D0: two bands around the descending
  run, n blocks `GDt`, 9 cells, band 0; D2: the band `zig`, 2 cells, the band `zevA`, 1 cell, 11 cells, run, 9 cells, descending
  band 0, 12 cells, n blocks `GCt`, a band). The block index for coverage is (y − y₀)/(4Λ); links that depend on n (into and out of the
  block lists) are checked as natural-number identities, the others in ZMod m in a two-atom basis as before.
  `code/gp/gen3/unif/leanCD.py` checks the same lists numerically (126 instances, n ≤ 6, s ≤ 4, `leanCD_6_4.txt`).
  For b ≤ 16 the conclusion was already Lean-checked by other routes (Theorem 9.9 for b ≤ 10, Theorem 9.11 for
  b = 12, 14, 16, with different rules).

The rules were found by computer (the units by a parity ("staggering") calculus proposed by Fable, the ends by
exhaustive search over a small window, `unif/ends.c`, then read off as formulas; `c1rules.py` generates them).
Uniform rules for the other classes are open: there the parity calculus does not predict the number of dominoes that
the search needs (but see Theorem 9.13, row-only rules for four more families, and Theorem 9.14, two domino families).

**Theorem 9.13 (new in v1.17.0). Paper proof, refereed (Astra 6.2: correct after fixes, all applied), and
Lean-checked (a Hamiltonian path with at least (2m − 1)/3 spokes, and Fair Traversal; the exact count m − a and the
identification with the row rule are the paper's).** Let b ≥ 8 be even, a ≥ 1 odd in one of the classes below (so
a ≥ 3), m = a² + b² and bk ≡ ±a (mod m). Coordinates are x(i, j) = i + jk₀ with k₀ ∈ {k, −k} the representative with
bk₀ ≡ −a (mod m) (with the other sign the listed ends do not work, e.g. (a, b) = (11, 8), k = 117; GP(m, k) = GP(m, −k)).
In each of the following four cases the row alone, R = R₀ = row 0 (no dominoes, D = ∅), with the listed ends
gives a Hamiltonian path of GP(m, k) with m − a ≥ (2m − 1)/3 spokes, so **Fair Traversal holds for GP(m, k)**:

- (E) 3 ∤ b, a ≡ b + 3 (mod 2b): ends (−2, b − 1), (−1, 1);
- (F) 3 ∤ b, a ≡ b − 3 (mod 2b) (a = b − 3 included): ends (−2, 2), (−1, 1);
- (T1) b ≡ 2 (mod 6), a ≡ c = (b + 1)/3 (mod 2b): ends (−2, b − c), (−1, c);
- (T2) b ≡ 0 (mod 6), b ≥ 18, c = (b − 3)/3 coprime to b (equivalently b ≡ 0, 6 (mod 18)), a ≡ c (mod 2b):
  ends (−2, b − c − 1), (−1, c + 1).

The (T2) rule **fails for b = 6** (Astra 6.2: b = 6, a = 13, m = 205, k = 32, the σ/τ structure has a separate 38-cycle;
also for a = 25, 37; Fair Traversal itself holds there by Theorem 9.9). As in Theorem 9.12 only bk ≡ −a needs a proof (GP(m, k) ≅ GP(m, −k)), and
3(m − a) − (2m − 1) = a² − 3a + b² + 1 > 0.

*Interpretation.* A scan of every class of a mod 2b coprime to b, for every even 6 ≤ b ≤ 40, asking whether D = ∅
admits two ends in the window |i| ≤ 3, |j| ≤ b + 4 that make the σ/τ structure one path for three values of the class
(`code/gp/gen3/run18/empty1.sh`, `empty.out`), finds within that window exactly: the classes a ≡ b ± 1 (mod 2b)
(Theorem 9.12 (A), (B)) and a ≡ b ± 3 (mod 2b) (3 ∤ b; (E), (F)); the class of (T1), a ≡ (b + 1)/3 (mod 2b) (so
3a ≡ 1, a⁻¹ ≡ 3 (mod b)), and that of (T2), a ≡ (b − 3)/3 (mod 2b), b ≥ 18 (one of the solutions of 3a ≡ −3 (mod b));
and three sporadic classes, b = 8 (a ≡ 13), b = 10 (a ≡ 3), b = 14 (a ≡ 23).

*Proof (outline; the full text with the referee's errata applied is `reviews/gp-uniform-fable-proof-EFT.md`).* Write
a = wb + γ, 0 < γ < b (w = 2s + 1, γ = 3 in (E); w = 2s and γ = b − 3, (b + 1)/3, (b − 3)/3 in (F), (T1), (T2)), and
use the fundamental domain 𝔇 of Theorem 9.12 (it works also for a < b); write a row j as (v, r), j = vb + r. The rows
form chains, one per residue r mod b, and n(r) ∈ [1, b], the position of chain r in rim order, satisfies n(r)γ ≡ r
(mod b). **Lemma 1 (parity, closed form):** a non-R cell (i, (v, r)) has rim position of parity
ε ≡ i + v + w·n(r) + ⌊n(r)γ/b⌋ (mod 2) (a chain's length is congruent to its number of long rows, and the rows
r < γ that add a long row are exactly the wraps of 0, γ, 2γ, … mod b). With the two ends, a paired cell points right
(its τ-partner is its rim successor) iff π = ε + [region I] is even, and in every rule π ≡ i + v + r + off(r) with off
constant on blocks of rows bounded at even r: off(r) = [r ≥ 2] (E), 0 (F), [γ < r < 2γ] (T1), [h ≤ r < 2h] (T2,
b = 3h), each with exactly one *defect* cell, (−1, b − 1), (−1, 2), (−1, 2γ − 1), (−1, 2h), that points right against
the formula. Hence **every band is zigzag** (one right-pointing cell per column) except for the one defect column,
and band 0 (the jump pairs across R₀) is zigzag as well. A sweep of a zigzag band of odd width leaves it on the other
row, of even width on the same row, so the walk from one end is **forced**: a fixed sequence of band chains (E: band
0, the defect column, the chains F_v of r = 0, then G_2, …, G_{b−2}; F: band 0, U, the defect column, F, H, then K_{b−6},
…, K_2; T1: X, F, the defect column, B_{b−2}, band 0, then loops of three band chains; T2: B_h, band 0, B_{b−2}, the
defect column, F, X, then loops of three band chains), whose lengths add up to
m − a, ending at the other end. ∎ The proof (no tools) is by Fable 5.2 (Anthropic) (prompt
`reviews/gp-uniform-fable-prompt-EFT.md`), with a vertex list (§6 of the proof) parametrised in b and s.

*Referee.* Astra 6.2 (`reviews/gp-uniform-astra-6.2-EFT.md`): **CORRECT AFTER FIXES**, five errata, applied as
**[Erratum k]** in the proof file: (1) (T2) needs b ≥ 18 (the b = 6 counterexample above; the proof had left b = 6
open); (2) the pointing criterion holds for paired cells only and must exclude the ends and the defect column; (3) the
band count has an exception at r = 0 (the chain F_v = B_0^v has w, not w + 1, width-a bands; row 1 belongs to band 0);
(4) the terminal chain of each rule omits column −1 of v = 0 (the defect block), length 2Λ − 2, and the full-chain exit
applies before it only; (5) the second region test of (T2) needs h ∤ r. The rules, paths and the §6 lists are
unchanged. Astra's own script (`code/gp/gen3/unif/astra_eft_refcheck.py`) rebuilds σ and τ from scratch and compares
the path vertex by vertex with the §6 lists for every admissible 8 ≤ b ≤ 60 with s = 0, 1, 2 (E 54, F 54, T1 27,
T2 18 cases, all equal; `python3 astra_eft_refcheck.py full`; the default run is a sample), and the three hand traces
of the proof. One referee; preliminary as a paper proof.

*Computer checks before the proof.* Every admissible even b ≤ 100 and every a ≤ 601 of each class, by the evaluator of
`anneal.c` (one Hamiltonian path): 0 failures (E, F: `run18/sweep3.sh`, `sweep3_4_100_601.txt`; T1, T2:
`run18/sweepr.sh`, `jobsGH.txt`, `sweepGH_601.txt`). Python prototypes of the Lean vertex lists (`code/gp/gen3/unif/protoE.py`,
`protoF.py`, `protoT.py`) check them as Hamiltonian paths and, for b ≤ 40 (E, F) resp. b ≤ 60 (T), s ≤ 4, as equal
(vertex by vertex, up to reversal) to the rule's σ/τ path rebuilt independently by `gen2/ftpath.py` (E 60, F 60,
T 75 instances, 0 mismatches; each script exits nonzero on a mismatch).

- **Lean-checked (v1.17.0), every b and every s of each family.** `FTGPUnifE.lean`: `FTGPU.ft_unifE2` (b = 6n + 8),
  `ft_unifE4` (b = 6n + 10), a = (2s + 1)b + 3; `FTGPUnifF.lean`: `ft_unifF2`, `ft_unifF4` (b = 6β + 8, 6β + 10),
  a = (2s + 1)b − 3, combined in `ft_unifF_core`; `FTGPUnifT.lean`: `ft_unifT1` (b = 6β + 8, a = 2sb + (b + 1)/3),
  `ft_unifT2a` (b = 18j + 18), `ft_unifT2b` (b = 18j + 24), a = 2sb + (b − 3)/3. `Check.lean`: `family_unifE_core`,
  `family_unifE`, `family_unifF_core`, `family_unifF`, `family_unifT1_core`, `family_unifT1`, `family_unifT2_core`,
  `family_unifT2` (every a of the class and every k with bk ≡ ±a (mod m)), with non-vacuity examples (e.g. GP(185, 68),
  GP(89, 55), GP(73, 27), GP(349, 213)). Written by hand, symbolic in the b-parameter and s, no `decide`; the method
  and the bands (`zig`, `zigD`, `zevD`, `zup`, `zevA`, `zerD`, `colC`) are those of Theorem 9.12; axioms propext,
  Classical.choice, Quot.sound. Builds: 6.50 GB / 87 s (E), 6.72 GB / 133 s (F), 7.67 GB / 207 s (T), `Check` 6.45 GB /
  92 s (BUILD-LOG part 10).

**Theorem 9.14 (new in v1.17.0). Paper proof, refereed (Astra 6.2: correct after fixes, all applied); Lean-checked in
v1.18.0 (the path, at least (2m − 1)/3 spokes, Fair Traversal): (J) for every a, (K) for every a > 3.** Let b ≥ 8 be even with 3 ∤ b, a ≥ 1 odd, m = a² + b², bk ≡ ±a (mod m), with coordinates
x(i, j) = i + jk₀, bk₀ ≡ −a (mod m), as in Theorem 9.13. Let R = R₀ ∪ U, U the cells of the dominoes D.

- (J) a ≡ 2b − 3 (mod 2b): D = {v(0, t), v(−1, t + 1): t ≡ 2 (mod 4), 2 ≤ t ≤ b − 3} (the (C) units of Theorem 9.12),
  ends (−3, 5), (0, 5) if b ≡ 2 (mod 4) and (−2, −1), (1, 0) if 4 | b;
- (K) a ≡ 3 (mod 2b), i.e. a = 2sb + 3: D = {v(−1, t), v(0, t + 1): t ≡ 1 (mod 4), 1 ≤ t ≤ b − 3}, ends (−2, b),
  (−1, −1) if b ≡ 2 (mod 4), (−2, b + 1), (−1, −1) if b ≡ 4 (mod 12) and (−3, −1), (0, b + 1) if b ≡ 8 (mod 12), where
  s ≥ 1 is needed (for a = 3 the end (−3, −1) lies in the last domino, so these ends cannot work).

Then R with these ends gives a Hamiltonian path of GP(m, k) with m − |R| = m − a − 4|T| ≥ (2m − 1)/3 spokes (T the set
of t), so **Fair Traversal holds for GP(m, k)** in every case except (K) with a = 3 and b ≡ 8 (mod 12), which this rule does not cover.

*Proof (outline; full text with the referee's errata: `reviews/gp-uniform-fable-proof-JK.md`).* The method of Theorem
9.13: Lemma 1 for the rim parity, plus a Lemma T for τ in the presence of domino runs and ends (with the referee's added
hypothesis that no end is a rim neighbour of a crossing run); the dominoes add σ-*quads* in columns −b and −1; every
band is zigzag apart from listed defect columns; regular band chains are linked by the three domino bridges, and the
walk visits explicit block lists, separately for K2, K4, K8 (b ≡ 2 (mod 4), 4, 8 (mod 12)) and J0, J2 (4 | b,
b ≡ 2 (mod 4)), each split by b mod 12; the counts give m − a − |U|. The case a = 3 of (K) (w = 0) was outlined by Fable
and completed by the referee with explicit single-band column ranges (Erratum 4). Proof by Fable 5.2 (Anthropic), no tools
(prompt `reviews/gp-uniform-fable-prompt-JK.md`). Referee: Astra 6.2 (`reviews/gp-uniform-astra-6.2-JK.md`), **CORRECT
AFTER FIXES**: (1) Lemma T needs the hypothesis that no end is a rim neighbour of a maximal crossing run; (2) the parity
tables omit the end values (now listed); (3) exceptions to two linking rules (K2 at r = b − 6; J2's split quad Q′(2) and
truncated B_4); (4) the a = 3 case of (K), completed; (5) scope and counting statements (|U| = 2|D| = 4|T|). Astra
built σ and τ directly and compared 103 paths (J 54, K 49, every residue of b mod 12, all 13 admissible (K) cases with
a = 3) vertex by vertex with the expanded block lists: all Hamiltonian, 1,922,198 vertex positions matched. One referee;
preliminary.

*Computer check (before the proof).* The evaluator of `anneal.c` (one Hamiltonian path), every such b ≤ 100 and every
a ≤ 601 of the class: 0 failures apart from a = 3 in (K), b ≡ 8 (mod 12) (`run18/sweepU.sh`, `pat/sweepU2_601.txt`;
`run18/sweepK.sh`, `pat/sweepK_601.txt`, `pat/sweepK8_601.txt`). For b = 2 the (J) rule is meaningless (for (a, b) =
(5, 2) the end (−3, 5) lies in R₀), hence b ≥ 8.

- **(J) Lean-checked (v1.18.0), every b and every s.** `FTGPUnifJ.lean` (125 lines, hand-written: a glue lemma,
  descending block lists, rim runs `jkRunA`, `jkRunD`) and one module per class of b mod 12: `FTGPUnifJ8.lean`
  (`FTGPU.ft_unifJ8`, b = 12n + 8), `FTGPUnifJ10.lean` (`ft_unifJ10`, b = 12n + 10), `FTGPUnifJ14.lean` (`ft_unifJ14`,
  b = 12n + 14), `FTGPUnifJ16.lean` (`ft_unifJ16`, b = 12n + 16), each with a = (2s + 2)b − 3, s ≥ 0, and k with
  bk ≡ −a (mod m); so b ≡ 2 (mod 12) starts at 14 and b ≡ 4 (mod 12) at 16, which with b ≥ 8 is every b of (J). Each
  module writes the rule path as blocks (the bands `zevA`, `zup`, `zerD`, `zevD`, double columns `colC`, rim runs,
  literal pieces, the period-4 units repeated by `rep`/`repD`), symbolic in (n, s), no `decide`; the ends depend on
  b mod 4 as listed above, and the split by b mod 12 follows the block structure of the proof. The modules were
  generated by `code/gp/gen3/unif/leanJK/gen.py` (driver `mkJ.py`) from the block descriptions `specJ.py`, which
  `python3 specJ.py` expands and compares vertex by vertex (up to reversal) with the rule path rebuilt by
  `gen2/ftpath.py` for every admissible b ≤ 60 and s ≤ 4 (90 instances, 0 mismatches), and then simplified by hand
  in a few proof terms; the Lean conclusion does not depend on the scripts. `Check.lean`: `family_unifJ8_core` …
  `family_unifJ16_core`, `family_unifJ_core` (every even b ≥ 8, 3 ∤ b, every a ≡ 2b − 3 (mod 2b), bk ≡ −a) and
  `family_unifJ` (both signs bk ≡ ±a), with examples GP(233, 144), GP(389, 274), GP(821, 526), GP(1097, 341)
  ((a, b) = (13, 8), (17, 10), (25, 14), (29, 16)); axioms propext, Classical.choice, Quot.sound. As for Theorems
  9.12 and 9.13, Lean checks a Hamiltonian path with at least (2m − 1)/3 spokes and Fair Traversal; the exact count
  m − a − 4|T| and the identification with the rule are the paper's (and checked numerically). Builds: 5.90 GB / 16 s
  (`FTGPUnifJ`), 7.75 GB / 42 s (J8), 7.90 GB / 52 s (J10), 8.14 GB / 86 s (J14), 8.36 GB / 97 s (J16), `Check`
  7.03 GB / 44 s (BUILD-LOG part 11); a single-file version peaked at 11.9 GB, hence the split.
- **(K) Lean-checked (v1.18.0) for every a > 3, every b and every s.** `FTGPUnifK8.lean`, `FTGPUnifK10.lean`,
  `FTGPUnifK14.lean`, `FTGPUnifK16.lean` (1,786, 1,877, 2,304 and 1,918 lines; `FTGPU.ft_unifK8`, `ft_unifK10`,
  `ft_unifK14`, `ft_unifK16`, b = 12n + 8, 12n + 10, 12n + 14, 12n + 16), each importing `FTGPUnifJ`, with
  a = 2(s + 1)b + 3, s ≥ 0, i.e. every a ≡ 3 (mod 2b) with a > 3, and k with bk ≡ −a (mod m); same method, generated by
  `gen.py` (driver `mkK.py`) from the block descriptions `specK.py` (`python3 specK.py K<r> <r>`, r = 8, 10, 14, 16:
  equal to the rule path for every admissible b ≤ 60 and 1 ≤ s ≤ 4 in the numbering of `specK.py`, 72 instances,
  0 mismatches) and differing from the generator output in a few lines. `Check.lean`: `family_unifK8_core` …
  `family_unifK16_core`, `family_unifK_core` and `family_unifK` (both signs; hypotheses b even, 3 ∤ b, b ≥ 8,
  a % 2b = 3, 3 < a), with examples GP(1289, 479), GP(1949, 589), GP(3677, 1309), GP(4745, 3258) ((a, b) = (35, 8),
  (43, 10), (59, 14), (67, 16)); axioms propext, Classical.choice, Quot.sound. Builds (`lake build`):
  7.90 GB / 67 s (K8), 7.89 GB / 47 s (K10), 8.40 GB / 73 s (K14), 8.13 GB / 74 s (K16), `Check` with (J) and (K)
  7.14 GB / 32 s (BUILD-LOG part 11).
  **a = 3 is not in Lean.** For b ≡ 8 (mod 12) the prescribed ends fail at a = 3 (see above; this is not a
  counterexample to Fair Traversal: GP(73, 27), a = 3, b = 8, is Lean-checked by `family_unifT1`). For the other
  residues the paper proof covers a = 3, and the specs equal the rule path at a = 3 (s = 0 in a = 2sb + 3 of
  `specK.py`) for K10, K14, K16, but the generated Lean atoms then have negative coefficients; a separate a = 3 module
  (`mkK.py` passing `ao = 1` to `gen.Sub`) is the place to restart.

**Open cases and next steps (v1.18.0).** Fair Traversal work in this repository is winding down after v1.18.0. What
remains open for k² ≡ −1, m odd, m = a² + b²:

- b = 20: class 31 (a ≡ 31 (mod 40)) has no rule; the other 15 classes have computer-checked rules (`rules_b20.txt`),
  not Lean-checked.
- b ≥ 20 is not in Lean except through Proposition 9.4 (a = 1, every even b) and the uniform families for a ≥ 3 (Theorem 9.12
  for a ≡ ±1 (mod b), Theorem 9.13, Theorem 9.14 ((J); (K) for a > 3)); the b = 20 and b = 22 rules (all 20 classes of b = 22, computer-checked) are not in Lean.
- b = 24: a partial search, unchecked: `run18/anneal3` hits for 14 of the 16 classes (none for 41, 43;
  `code/gp/gen3/run18/found3_b24.txt`), not converted to rules and not checked by `checkrules.py`.
- Theorem 9.14 (K) at a = 3 in Lean (b ≢ 8 (mod 12)); Proposition 9.5 as a family; a construction for every (a, b).

Next steps: an a = 3 module for (K), b ≢ 8 (mod 12) (`mkK.py` passing `ao = 1` to `gen.Sub`);
the units-every-4 ansatz of the b = 22 classes 13 and 39 as further uniform families (`run18/pat/famscan.txt`: it fits
74 of 84 classes for b ≡ 2 (mod 4), 14 ≤ b ≤ 30, two tested a per class; no proof); more `anneal3` runs on b = 20
class 31 and on b = 24, then `checkrules.py` and the Lean generator `famdrv.py`.

**Certificates (new in v1.8.0).** For each GP(m, k) with k² ≡ −1, m odd and m < 400 (63 graphs, one k per graph up
to k ↔ −k) we searched for a Hamiltonian path with at least (2m − 1)/3 spokes, using Propositions 9.4 and 9.5, the
"one rim run" scheme of a Fable brainstorm (`reviews/gp-general-fable-brainstorm.md`, §2: one outer run of crossing
cells, all other cells spoke cells, forced inner matching; it works for many but not all (a, b), e.g. not for
m = 97 = 9² + 4² or 157 = 11² + 6²), and randomised depth-first search. **47 of the 63 graphs are certified**
(`code/gp/gp_open_certs_lt400.md`, paths in `gp_open_certs_lt400.json`, re-checked by `verify_certs.py`; searches in
`code/gp/search/`: `certify.py`, and `deep.py` for GP(97, 22)), including
every graph with m < 157; the 16 others were left uncertified in v1.8.0–v1.8.2. **v1.8.3: all 16 are certified** by a
*two-rim-run* scheme (two outer runs of crossing cells, of lengths r₁ + r₂ = T, all other cells spoke cells, inner and
outer pairings forced as in the one-run scheme, two ends; `code/gp/search/multirun.c` enumerates T, the split, the
position of the second run and the ends; `search/emit.py` rebuilds and checks each path; method `rim2run` in the
table, with `runs` and `ends` recorded). So **all 63 graphs with m < 400 are certified**, with spoke counts between
152 and 370 against the bound ⌈(2m − 1)/3⌉ (e.g. GP(353, 42) = (17, 8): runs of 40 and 57 cells, 256 ≥ 235 spokes). By §9.1
each certificate gives Fair Traversal. **For m < 150 all 24 certificates are Lean-checked** (`FTGPCert.lean`,
506 lines): `FTGPC.ft_of_path` turns one such path (adjacency by a Boolean test `stepB`, spokes counted as side changes
`sc`, `count_sc`) into the #339 conclusion by `FTGPN.assemble2`, mixing it with the one-spoke low path with
multiplicities 2(m − 2) and 3s + 1 − 2m; each `FTGPC.ft_gp_m_k` checks its path by `decide`. In lattice terms every
such graph is a primitive representation m = a² + b² (the torus ℤ²/⟨(a, b), (−b, a)⟩); Propositions 9.4 and 9.5 are
b = 1 and a = b + 1 (9.4 Lean-checked as a family since v1.10.0, as is 9.6, b = 2); a construction for all (a, b) is open.

*Status.* The sign rule was read off depth-first-search solutions (`code/gp/gp_family2_dfs.py`) by a Claude Code agent;
the proof is by Fable (Anthropic) in a no-tools brainstorm (`reviews/gp-family2-fable-prompt.md`,
`reviews/gp-family2-fable-proof.md`); `code/gp/gp_family2.py 401` checks the sequence for every odd k ≤ 401
(`gp_family2.out`); refereed by Astra 6.2 (read only, by hand and by re-running the checker;
`reviews/gp-family2-astra-6.2.md`): **CORRECT**, no prior result found. One referee so far; preliminary.

### 9.5 Computer checks (sanity checks, not part of the proof of Theorem 9; `code/gp/`)

- `python3 gp_band.py 400` builds the band path of §9.2 for every 3 ≤ m < 400 and every 1 ≤ k < m with k² ≡ ±1
  (mod m) and gcd(k + 1, m) ≥ 2 or gcd(k − 1, m) ≥ 2 (replacing k by m − k when needed), and checks that it is a
  Hamiltonian path of GP(m, k) with exactly m (d even) or (d − 1)m/d (d odd) spokes, at least (2m − 1)/3:
  `OK 1742 pairs` (`gp_band.out`, 0.4 s). These 1,742 pairs (k and m − k counted separately) are all pairs with
  3 ≤ m < 400 and either k² ≡ 1 (1,678 pairs) or k² ≡ −1 with m even (64 pairs); the other 126 pairs with k² ≡ −1
  (m odd) are the open case.
- `python3 gp_odd.py` produces and independently checks the paths of §9.4 for the nine settled graphs
  (`gp_odd.out`, a few seconds; standard library only).
- `python3 gp_fable_family.py 200` builds and checks the path of Proposition 9.4 for every even 4 ≤ k ≤ 200
  (`gp_fable_family.out`).
- `gp_band.py` was written for the project by a Claude Code agent from Fable's construction; `gp_odd.py` was written
  for v1.3; `gp_fable_family.py` for v1.5.1.
- `python3 gp_family2.py 401` checks the alternating sequence of Proposition 9.5 for every odd 3 ≤ k ≤ 401
  (`gp_family2.out`); `gp_family2_dfs.py` is the depth-first search whose solutions suggested the rule (v1.5.2).

### 9.6 Credits and remarks

- The band construction for odd m with k² ≡ 1 was given by **Fable** (Anthropic) in a brainstorm; we generalised it to
  every m and every k with gcd(k, m) = 1 and gcd(k + 1, m) ≥ 2, proved §9.1 and §9.3, and checked it by computer. Fable then refereed
  the result in a fresh context (above).
- Hamiltonicity of generalized Petersen graphs is classical (Alspach 1983† classified the Hamiltonian ones); Fair
  Traversal asks for more, an equal-coverage family, and the reduction of §9.1 turns it into a bound on the number
  of spokes. We found no earlier statement of Theorem 9 (recency check: Left to Solve, GitHub, Zenodo, 28 November
  2026); no separate literature search was made.

### 9.7 The Lean formalisation of Theorem 9 (k² ≡ 1: v1.4.0/v1.5.0; k² ≡ −1, m even: v1.6.0; GP(10, 2) and Theorem 9 in full: v1.7.0)

`FTGP.lean` (1,087 lines; it imports `FTPower.lean`) defines GP(m, k) as `gp m k : SimpleGraph (ZMod m × Bool)`
(`(x, false)` = O_x, `(x, true)` = I_x; generated by O_x → O_{x+1}, I_x → I_{x+k}, O_x → I_x) and proves
(`ft_gp_even` and `ft_gp_odd` are the same with the extra hypothesis `Even m` or `Odd m`)

```lean
theorem FTGP.ft_gp_cayley (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (hk : (m : ℤ) ∣ k * k - 1) :
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (gp m k).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k'
```

The conclusion is #339's, word for word (with k' for the multiplicity). Route:
- `adj_iff`: under the identity labelling, `gp m k` is the Cayley graph of Γ(ℤ_m, k, 0) = `FTDih.Pw (ZMod m) k 0`
  with S = {ρ, ρ⁻¹, τ} (this is where k² ≡ 1 is used);
- `ft_gp_of_word` (§9.1): one Hamiltonian word with 3·#τ ≥ 2m − 1, mixed with the one-spoke word `lowWord`, gives a
  point of the realisable hull with the same per-edge coverage on rim edges and spokes (the paired value
  x(s) + x(s⁻¹) is constant on S); `FTDih.assemble` (§7–§8 machinery) turns it into a
  fair multiset;
- the all-spoke word: for m even, the second branch of Lemma 8.A (`FTDih.lemmaA`, an alternating sequence c_0, …, c_{m−1} of ℤ_m with
  steps ±k and ±1) gives the Hamiltonian path O_{c_0} I_{c_0} I_{c_1} O_{c_1} O_{c_2} … with m spokes (as in §9.4).
  The band paths of §9.2 are not used for m even with k² ≡ 1.
- m odd (v1.5.0, `ft_gp_odd`): let d = gcd(1 + k, m) (odd). If d = 1 then m ∣ k − 1, and the first branch of
  Lemma 8.A (k ≡ 1) gives the all-spoke path (`ft_gp_of_alt`). Otherwise d ≥ 3, d = 2B + 3, m = dp, 1 + k = de with
  gcd(e, p) = 1 and p odd, and `ft_gp_band` builds the band word of §9.2: B square bands on rows {2b, 2b + 1}, each
  traversed backwards by (τ ρ⁻¹ τ ρ⁻¹)^(p−1) τ ρ⁻¹ τ ρ (the last letter is the connector), then the hexagon band on the
  last three rows, (τ ρ⁻¹ ρ⁻¹)^(2p) without its last letter. With EO r n = O_{r − n(1+k)} and EI r n = I_{r − n(1+k)},
  the vertex list is explicit (`fullL`), and `key_core` shows that EO r n = EO r' n' (rows 0 ≤ r, r' < d) forces
  r = r' and p ∣ n − n' (and likewise for EI); this gives distinctness, and the length 2m gives coverage. The word has
  2p(B + 1) = (d − 1)m/d spokes, and 3 · 2p(B + 1) ≥ 2m − 1.
- `ft_gp_cayley`: the two cases together.

`Check.lean` §9 writes GP(m, k) out from scratch (`gpGraph`, symmetric adjacency; `gpGraph_eq` identifies it with
`FTGP.gp`), proves `theorem9_even`, `theorem9_odd` and `theorem9_cayley : FairFamily (gpGraph m k)` with #339's verbatim
conclusion, proves that these
graphs are vertex-transitive in #339's sense (`gpGraph_isVertexTransitive`, via the Cayley labelling), and checks
non-vacuity on GP(4, 1) (the cube), GP(8, 3) (the Möbius–Kantor graph), GP(5, 1) and GP(15, 4) (k ≢ ±1, one square
and one hexagon band; Γ(ℤ_15, 4, 0) ≅ ℤ_3 × Dih(ℤ_5) is outside Theorem 8). All report only `propext`,
`Classical.choice` and `Quot.sound` (`BUILD-LOG.txt`).

**k² ≡ −1 (mod m), m even (v1.6.0).** `FTGPNeg.lean` (879 lines; imports `FTGP.lean` for `gp`) proves

```lean
theorem FTGPN.ft_gp_neg_even (m : ℕ) [NeZero m] (k : ℤ) (hm : 3 ≤ m) (hev : Even m) (hk : (m : ℤ) ∣ k * k + 1) :
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (gp m k).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (gp m k).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k'
```

GP(m, k) is not a Cayley graph here, so the proof symmetrises over the group H of §9.1 directly. H is written as the
4m maps `act (t, p, n) : (x, s) ↦ ((−1)^n k^p x + t, s xor p)`, each an automorphism (`aut`). Every edge is `E c x`
for a kind c ∈ {outer rim, inner rim, spoke}; `map_E` computes the image kind, and `sum_E`/`weight` show that for edges
f, e the number of g ∈ H with g·f = e is 2 if both are rim edges, 4 if both are spokes, and 0 otherwise (this is the
orbit counting of §9.1, with |H| = 4m, 2m rim edges, m spokes). `orbit_path` sums this over the edges of a path, and
`assemble2` turns two Hamiltonian paths with spoke counts s₁, s₂, rim counts r₁, r₂ and multiplicities A, B satisfying
2(A r₁ + B r₂) = 4(A s₁ + B s₂) > 0 into a fair family (these parts use only k² ≡ −1). For m = 2p even, 1 + k = 2e with
gcd(e, p) = 1, the paths are the square band of §9.2 on rows {0, 1} (`bandL`; m spokes, m − 1 rim edges) and the low
path O_0 … O_{m−1} I_{m−1} I_{m−1+k} … (1 spoke, 2m − 2 rim edges), with A = 4p′, B = 2p′ + 3 (m = 2p′ + 2).
`Check.lean` §9 restates it as `theorem9_neg_even : FairFamily (gpGraph m k)`, proves vertex-transitivity
(`gpGraph_isVertexTransitive_neg`, via the maps `act`), and checks non-vacuity on GP(10, 3) and GP(26, 5).

**GP(10, 2) (v1.7.0).** `FTGP102.lean` (123 lines; imports `FTGPNeg.lean`) proves `FTGP102.ft_gp_10_2` with the same
conclusion for `gp 10 2`. Instead of averaging over Aut (order 120), it uses a perfect 1-factorization of the
dodecahedron: three perfect matchings whose complements `cyc0`, `cyc1`, `cyc2` are Hamiltonian cycles, so every edge
lies on exactly two of the cycles. Deleting each of the 20 edges of each cycle gives 60 Hamiltonian paths (`L i`), and
every edge lies on exactly 2 · 19 = 38 of them. Adjacency along the lists, distinctness, coverage and the 30 edge counts
are checked by `decide` (adjacency via a Boolean test `stepB` and `step_adj`; every edge is some `E c x` by
`FTGPN.edge_cases`). `ft_gp_all` combines the three cases (with `gp_neg`: `gp m k` depends only on ±k mod m), and
`Check.lean` states **`theorem9`**: for m ≥ 3, if k² ≡ 1 (mod m), or k² ≡ −1 (mod m) with m even, or m = 10 and k ≡ ±2
(mod 10), then `FairFamily (gpGraph m k)`. By Frucht–Graver–Watkins these are all vertex-transitive GP(m, k) except
the open case k² ≡ −1 with m odd.

**Lean-checked families (v1.10.0, `FTGPFam.lean`):** Proposition 9.4 (`FTGPF.ft_b1`: GP(4n² + 16n + 17, 2n + 4),
i.e. GP(k² + 1, k), k = 2n + 4) and Proposition 9.6 (`FTGPF.ft_b2_A`, `FTGPF.ft_b2_B`: GP(a² + 4, a(a − 1)/2 + 2) for
a = 4s + 7 and a = 4s + 5), restated in `Check.lean` as `prop9_4` and `prop9_6` (with non-vacuity on GP(17, 4) and
GP(29, 12)). Method: the path is a list of pairs (y, side) for the vertex (q·y, side), with q = k + 1 for 9.4 (the
column map of its proof) and q = 1 for 9.6; it is built from blocks whose entries are polynomials in the parameter
and the block index. `ft_of_ylist`/`ft_of_zlist` need only that the list has length 2m and contains every pair
(y < m, side) (so it is duplicate-free), that consecutive entries are adjacent (each adjacency is a polynomial
identity modulo m, proved by `linear_combination`), and that it has at least (2m − 1)/3 side changes. The Lean
text of the b = 2 section was generated by `code/gp/lean-gen/genb2.py` from the block description checked by
`code/gp/lean-gen/b2x.py` (and b = 1 by hand; `b1y.py`).
**Not formalised:** Proposition 9.5 as a family (the case a = b ± 1 of Theorem 9.9 is Lean-checked since v1.15.0 by
`family_unifA`, `family_unifB`, through Theorem 9.12 rather than Proposition 9.5; instances with m < 150
are Lean-checked as certificates, `FTGPCert.lean`, v1.8.0); Propositions 9.7–9.10 and Theorem 9.9 for b ≤ 10 are
Lean-checked in their Fair Traversal conclusion since v1.11.0 (`family_b4` … `family_b10`).

## 10. Remarks

- **LP form.** By LP duality, a vertex-transitive graph G is fair iff for every Aut(G)-invariant edge weighting y some
  Hamiltonian path has total weight ≥ (n − 1) · (mean edge weight). Lemma 3 together with the snake (order the
  generators by decreasing weight) is exactly this certificate for every translation-invariant y.
- **Edge-transitive graphs** (Hamming, Johnson, Kneser and all distance-transitive graphs) are fair iff they have a
  Hamiltonian path. For them Fair Traversal is equivalent to Lovász's question for the class.
- **Hamilton decompositions give fairness.** If G splits into Hamilton cycles, deleting each edge of each cycle in
  turn gives a multiset in which every edge lies on exactly n − 1 paths. Bermond, Favaron and Maheo (1989) proved
  that every connected 4-valent Cayley graph of an abelian group is Hamilton-decomposable, so the 4-valent case of
  Theorem 1 already follows from their theorem (this consequence does not seem to have been stated). Odd degrees and
  general even degrees are not covered by that route.
- **Numerical check.** `code/ftab.py` and `code/exhaust.py` run the whole construction of Theorem 1 in exact rational
  arithmetic: the anticore inequalities of Lemma 3 for every set of generator classes, the Lemma 4 decomposition, a
  snake path for each ordering that the decomposition uses (checked to be a Hamiltonian path with the greedy counts),
  translation averaging with integer multiplicities, and a direct count of the paths through every edge. The
  exhaustive run covers every symmetric generating set S of each of the group presentations Z_2, …, Z_14, Z_2²,
  Z_2 × Z_4, Z_3², Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6: 1605 pairs (A, S) in all, counted per
  presentation and per labelled generating set (isomorphic graphs are not merged, and the isomorphic presentations
  Z_2 × Z_6 and Z_2² × Z_3 are both run). The random run is 231 accepted seeded trials with |A| ≤ 30 (not
  deduplicated). All pass. The scripts order the generator classes {s, −s} rather than the individual elements of S;
  this is Lemma 2 for an ordering of S that puts s and −s next to each other. The scripts are a sanity check, not part
  of the proof. `code/nonnormal_witness.py` is the exhaustive search for the two examples after Theorem 1′.

## 11. The Lean formalisation (Theorems 1–9)

`FTAbelian.lean` (928 lines; Lean v4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, the version Left to
Solve CI uses) proves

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

This is the Left to Solve statement `OMA.S_gillibert_fair_traversal.main` (PR #339) with the hypothesis
`IsVertexTransitive G` replaced by the abelian-labelling hypothesis; the conclusion is the same, word for word.
`isVertexTransitive_of_labelling` shows that the labelling implies `IsVertexTransitive G`, so the theorem covers a
subclass of #339's graphs. The labelling forces 0 ∉ S (no loops) and S = −S (symmetry), and with connectivity it
forces ⟨S⟩ = A (`closure_eq_top_of_connected`); conversely every connected Cayley graph of a finite abelian group has
such a labelling. So the hypothesis describes exactly the class of Theorem 1.

`Check.lean` restates the results without using the definitions of `FTAbelian.lean`: it copies #339's
`IsVertexTransitive` and conclusion verbatim, proves the #339 statement with all of #339's hypotheses kept and the
labelling added (`main_339_with_abelian_labelling`), states Theorem 1 for a Cayley graph `cay A S` written out from
scratch (`theorem1`), checks non-vacuity on the 5-cycle Cay(ℤ/5, {1, 4}) (`cycle5_fair`), and prints the axioms of
every main theorem. All report only `propext`, `Classical.choice` and `Quot.sound` (`BUILD-LOG.txt`).

`GDProduct.lean` (576 lines) proves Theorem 2 and the Lean part of Corollary 2.1:

```lean
def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
  ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
    (H.induce {x | x ∉ p.support}).Connected

theorem GDProduct.gdPlus_boxProd {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}
    (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) : GDPlus (G₁ □ G₂)
```

`gdPlus_boxProd` is the faithful one-sided theorem. `geodesicDeletion_boxProd` and `gd_boxProd` are corollaries with
extra hypotheses (see §3); `gdPlus_top`, `gdPlus_hamming` and `gdPlus_hypercube` give K_q (q ≥ 3), the Hamming graphs
H(d, q) (d ≥ 1, q ≥ 3) and the hypercubes Q_d (d ≥ 2), where `hammingGraph d q` joins two words of `Fin d → Fin q`
iff their Hamming distance is 1.

`FTProduct.lean` (871 lines) proves Theorem 3:

```lean
theorem FTProduct.ft_boxProd {V W : Type} [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
    (G : SimpleGraph V) (H : SimpleGraph W)
    (hGv : IsVertexTransitive G) (hHv : IsVertexTransitive H) (hV : 2 ≤ Fintype.card V)
    (hW : 2 ≤ Fintype.card W) (hG : FTConcl G) (hH : FTConcl H) : FTConcl (G □ H)
```

(In the file, V and its instances are section variables.) `IsVertexTransitive` is #339's definition and `FTConcl` is
#339's conclusion, verbatim.

`Check.lean` restates both against the definitions copied verbatim from #334 and #339: `theorem2` (the conclusion of
#334 passes from a connected G_2 to G_1 □ G_2 for every connected G_1), `main_334_boxProd` (the corollary with
extra hypotheses), `theorem3`, and `main_339_boxProd` (when G and H satisfy all hypotheses and the conclusion of #339,
so does G □ H). It checks by `Iff.rfl` that `GDPlus` and `FTConcl` are those verbatim definitions, and it checks
non-vacuity on the rook graph K_3 □ K_3 (`rook33_geodesicDeletion`), the hypercubes, and C_5 □ C_5
(`cycle5_box_cycle5_fair`). All main theorems report only `propext`, `Classical.choice` and `Quot.sound`
(`BUILD-LOG.txt`).

`GDAbelian.lean` (3,002 lines, new in v1.2) proves Theorems 5 and 6 and, by the peeling proof, Theorem 4; its
statements are displayed in §6.6. `Check.lean` §6 restates them against #334's definitions: it proves
`main_334_with_abelian_labelling` (#334's statement, all of its hypotheses kept and the labelling added, conclusion
verbatim), checks by the elaborator that `GDAbelian.main_abelian_cayley` has exactly the type of #334's `main` with
one added antecedent, states `theorem5` for the from-scratch Cayley graph `cay A S` of a finite abelian group and
`theorem6` for any abelian group with |S| ≥ 6, and checks non-vacuity on the 5-cycle (`cycle5_geodesicDeletion`) and
on the infinite graph Cay(ℤ, {±1, ±2, ±3}) (`int123_geodesicDeletion`). All report only `propext`,
`Classical.choice` and `Quot.sound` (`BUILD-LOG.txt`).

`FTDihedral.lean` (2,677 lines, new in v1.3) proves Theorem 7 for every Dih(A) and Corollary 7′ for Mathlib's
dicyclic groups; its statements and its `Check.lean` restatements are in §7.8.

`FTPower.lean` (1,527 lines, new in v1.3.1) proves Theorem 8 for every Γ(A, k, z) with (O); its statements and its
`Check.lean` restatements are in §8.8.

`FTGP.lean` (1,087 lines, new in v1.4.0, extended in v1.5.0) proves Theorem 9 for k² ≡ 1 (mod m); its statement and its `Check.lean`
restatements are in §9.7.

`FTGPNeg.lean` (879 lines, new in v1.6.0) proves Theorem 9 for k² ≡ −1 with m even; see §9.7.

`FTGP102.lean` (123 lines, new in v1.7.0) proves Theorem 9 for GP(10, 2) and states Theorem 9 in full; see §9.7.

`FTGPCert.lean` (506 lines, new in v1.8.0) proves Fair Traversal for all 24 GP(m, k) with k² ≡ −1, m odd, m < 150
(certificates); see §9.4.

`FTGPFam.lean` (820 lines, new in v1.10.0) proves Fair Traversal for the families of Propositions 9.4 and 9.6 for all
parameters (`ft_b1`, `ft_b2_A`, `ft_b2_B`; generic `ft_of_ylist`, `ft_of_zlist`); see §9.7.

`FTGPFamSteps.lean` and the 24 generated modules `FTGPB{b}c{c}.lean` (new in v1.11.0; b = 4, 6, 8, 10, one per class of
a modulo 2b) prove Fair Traversal for GP(a² + b², k(s)), a = a₀ + 2b·s, for every s (`FTGPF.ft_b{b}c{c}`); `Check.lean`
combines them into `family_b4` … `family_b10` (every a and every k with b·k ≡ −a). They were produced by
`code/gp/lean-gen/famdrv.py` from the rules of §9.4 (`infer.py`: blocks and polynomial fits, rechecked for s = 0..14;
`genfam.py`: Lean text); the Lean kernel checks the generated proofs for all s.

`FTGPUnifA.lean` and `FTGPUnifB.lean` (new in v1.15.0, written by hand, 418 and 492 lines) prove cases (A) and
(B) of Theorem 9.12 for every even b ≥ 4 and every s (`FTGPU.ft_unifA`, `FTGPU.ft_unifB`), symbolic in both parameters;
`Check.lean` `family_unifA`, `family_unifB` state them for every a ≡ b ± 1 (mod 2b) and every k with bk ≡ ±a (§9.4).

`FTGPUnifG.lean`, `FTGPUnifC.lean` and `FTGPUnifD.lean` (new in v1.16.0, written by hand, 620, 615 and 680 lines)
prove cases (C) and (D) of Theorem 9.12 for every even b ≥ 4 and every s (`FTGPU.ft_unifC0`, `ft_unifC2`,
`ft_unifD0`, `ft_unifD2`), symbolic in both parameters; `Check.lean` `family_unifCD` states them for every a ≥ 3 with
a ≡ 1 or 2b − 1 (mod 2b) and every k with bk ≡ ±a (§9.4).

The generated modules `FTGPB12c*`, `FTGPB14c*` (v1.12.0), `FTGPB16c*` (v1.13.0) and `FTGPB18c*` (12 modules, new in
v1.17.0) prove Theorem 9.11 class by class by the same pipeline (`code/gp/lean-gen/famdrv.py` with `GEN3=1`);
`Check.lean` combines them into `family_b12` … `family_b18` (both signs, generated by `code/gp/gen3/gencheck3.py`).

`FTGPUnifE.lean`, `FTGPUnifF.lean` and `FTGPUnifT.lean` (new in v1.17.0, written by hand, 809, 911 and 1,579 lines)
prove the Fair Traversal conclusion of Theorem 9.13 (a Hamiltonian path with at least (2m − 1)/3 spokes; `FTGPU.ft_unifE2`, `ft_unifE4`, `ft_unifF2`, `ft_unifF4`, `ft_unifT1`, `ft_unifT2a`, `ft_unifT2b`),
symbolic in the b-parameter and s; `Check.lean` `family_unifE`, `family_unifF`, `family_unifT1`, `family_unifT2` state
them for every a of the class and every k with bk ≡ ±a (§9.4).

`FTGPUnifJ.lean` (generic lemmas, hand-written) and `FTGPUnifJ8.lean`, `FTGPUnifJ10.lean`, `FTGPUnifJ14.lean`,
`FTGPUnifJ16.lean` (new in v1.18.0; 1,583, 1,741, 2,311 and 2,470 lines, generated from block descriptions by
`code/gp/gen3/unif/leanJK/` and touched up by hand) prove the Fair Traversal conclusion of Theorem 9.14 (J)
(`FTGPU.ft_unifJ8`, `ft_unifJ10`, `ft_unifJ14`, `ft_unifJ16`, b ≡ 8, 10, 2, 4 (mod 12)), symbolic in (n, s);
`Check.lean` `family_unifJ` states it for every a ≡ 2b − 3 (mod 2b), every even b ≥ 8 with 3 ∤ b and every k with
bk ≡ ±a (§9.4). `FTGPUnifK8.lean`, `FTGPUnifK10.lean`, `FTGPUnifK14.lean`, `FTGPUnifK16.lean` (new in v1.18.0, same
pipeline) prove (K) for every a ≡ 3 (mod 2b) with a > 3 (`FTGPU.ft_unifK8` … `ft_unifK16`); `Check.lean`
`family_unifK` (both signs).

Theorems 1′ and 5′, Proposition 9.5 as a family (Propositions 9.4 and 9.6 are Lean-checked since v1.10.0, Propositions 9.7–9.10 and Theorem 9.9 for b ≤ 10 since v1.11.0, Theorem 9.9 for a = b ± 1 and every even b since v1.15.0, the Fair Traversal conclusion of Theorem 9.12 for all four classes since v1.16.0, of Theorem 9.13 since v1.17.0, of Theorem 9.14 since v1.18.0 ((K) for a > 3)), Theorem 9.14 (K) for a = 3 (paper proof for b ≢ 8 (mod 12); for b ≡ 8 (mod 12) the prescribed ends fail), the sharper form of Theorem 8 (§8.7), Corollary 8′ for abstract groups, the infinite degree-5 statements of Theorem 6,
Corollary 2.2 and the lattice proof of Theorem 4 are not formalised.

This is not a Left to Solve submission: the Left to Solve statements are the full conjectures, which remain open.
(`main_abelian_cayley` would fit a reduction step of #334 that assumes an abelian labelling; see §12 for the
concurrent Left to Solve PR #14143, which proves that case.)

## 12. Novelty, credits and concurrent work

We searched Gillibert's repository and its PRs, Left to Solve (PRs and issues), Zenodo, GitHub code and repositories,
ProofAtlas and arXiv (27 November 2026, repeated for Theorem 4 at about 21:20 UTC and for Theorems 5–7 between 23:10
and 23:45 UTC) and found no prior statement of the general results claimed here, apart from our own v1.0.0 release of
Theorems 1–3 and the concurrent Left to Solve PRs described at the end of this section (Theorem 8 has had only a
recency check, not a separate literature search). Gillibert's notes contain the statements, the cases of cycles and complete graphs,
the examples K_{2,3} and Q_3, and the implication FT ⇒ Lovász (see §1); Corollary 2.1 uses his base cases. Some of
the classical papers below were checked only through abstracts, Crossref and secondary statements (marked †); for
Theorem 4 we read the relevant parts of the Bermond–Comellas–Hsu survey (§3), Gan–Mokhtar–Zhou and Kong–Rosenfeld (Theorem 6.1). In v1.8.3 we read Mader (1971), Esfahanian (1989) and
Chen–Quimpo (1981) in full (previously secondary) and made the pointers below precise; in v1.10.1 we read
Witte–Gallian (1984), Marušič (1983) and Bermond–Favaron–Maheo (1989) (previously secondary).

| Claim | Verdict |
|---|---|
| Theorem 1 | **new as far as we searched**. The 4-valent case follows from Bermond–Favaron–Maheo (1989, Main Theorem, p. 143: every 4-regular connected Cayley graph of a finite abelian group decomposes into two Hamiltonian cycles); edge-transitive cases are trivial. The new step (as far as we searched) is Lemma 2 (the coset snake realises every greedy vector, after pairing each generator with its inverse), combined with Weber/Edmonds. |
| Theorem 1′ | **new as far as we searched** |
| Lemma 1 | standard (averaging over a regular group) |
| Lemma 2 | **new as far as we searched**. The coset snake itself is the classical inductive construction of Hamiltonian paths in connected Cayley graphs of abelian groups (Witte–Gallian 1984, §3, p. 295: a Hamiltonian cycle in every Cayley graph of an abelian group, "the proof is easy", and Theorem 3.3 with its inductive proof, a Hamiltonian path in every Cayley digraph of an abelian group; Marušič 1983, Corollary 3.2, p. 51: every connected Cayley graph of an abelian group of order at least 3 is Hamiltonian); tracking its generator counts is new as far as we searched. Chen–Quimpo (1981, Theorems 4–5) characterise the abelian Cayley graphs with a Hamiltonian path between every two vertices (exactly those that are neither cycles nor bipartite); this says nothing about generator counts, so it does not give fairness. |
| Lemma 3 | **known in substance**: Mader (1971, Satz 6: a connected vertex-transitive d-regular graph has edge connectivity d) plus counting; Narayanan–Vartak (1981)† for edge-transitive graphs |
| Lemma 4 | **known**: Weber (1988), Theorem 14, applied to the dual game (we read the 1978 discussion paper); also Edmonds (1970)† and Shapley (1971)† since v is submodular; Derks (1992)† |
| Theorem 2 and Corollaries 2.1, 2.2 | **new as far as we searched**. Hypercubes Q_d, d ≥ 4, follow from Esfahanian (1989, Theorem 1). Product-graph facts: Hammack–Imrich–Klavžar (2011)†. |
| Theorem 3 | **new as far as we searched**. The product snake is folklore; mixing two automorphism-averaged snakes is new as far as we searched. |
| Theorem 4 | **new as far as we searched**. No statement on deleting a geodesic (or any long path) from a 4-regular circulant or grid torus was found; fault-tolerance and restricted-connectivity results for circulants (Bermond–Comellas–Hsu 1995 survey, §3) delete a bounded number of vertices, while every C_n(a, b) has geodesics with at least about √(n/2) vertices (the diameter is at least that, by counting a ball), and C_n(1, 2) has geodesics with about n/4. The tori C_m □ C_n were already covered by Theorem 2. |
| Lattice model of type (i) | **known, standard**: 4-regular circulants as ℤ²/Λ with the grid adjacency (the L-shaped tile model of double-loop networks: Wong–Coppersmith 1974†, Fiol–Yebra–Alegre–Valero 1987†, as described in the Bermond–Comellas–Hsu survey); the distance formula d(0, πv) = min_λ ‖v − λ‖₁ is eq. (17) of Gan–Mokhtar–Zhou (2015), attributed there to Žerovnik–Pisanski (1993)†. Monotone lifts of geodesics are implicit in minimum distance diagrams. |
| Collar lemma (Case I) | **known in substance**: a special case of the border-connectedness theorem of digital topology (Rosenfeld 1974†; Kong–Rosenfeld 1989, Theorem 6.1), in the (4, 8) adjacency convention: the complement of a staircase is one 4-component, and N(T) is its border. Our proof is self-contained. |
| Contacts, rerouting and Case II of type (i); types (ii) and (iii) | **new as far as we searched**. Types (ii) and (iii) are reduced by elementary group theory to Theorem 2 (C_m □ C_4, Möbius ladder □ K_2, Q_4, K_4 □ K_2), to the type (i) argument (I = {0, b + c}), or to a direct argument (K_{4,4}). |
| 4-connectivity (Case II, L ≤ 2) | **known**: Watkins (1970); for circulants also Boesch–Tindell (1984)†. |
| Theorem 5 (all finite abelian Cayley graphs) | **not in the literature as far as we searched**, but **proved concurrently and independently** in Lean by a different method in Left to Solve PR #14143 (see below). Elementary abelian 2- and 3-groups: also PR #13005. |
| Peeling method (Lemmas 5.1–5.4) and the second proof of Theorem 4 | **new as far as we searched**; #14143 uses a different method. Deleting a ball of radius 1 (Hamidoune–Lladó–López 2011†) and structure connectivity κ(G; P_k) for bounded k and specific networks are different questions. |
| Theorem 6 (infinite abelian groups, degree ≥ 6) and the ℤ × ℤ_2 example | **new as far as we searched** (#14143 is for finite groups) |
| Theorem 5′ (conjugation-closed S, \|S\| ≥ 8) | **new as far as we searched** |
| Theorem 7 | **new as far as we searched**. Hamiltonian paths in these Cayley graphs are known (Witte 1982, Theorem 5.1; read in full for v1.4.0). The even-valency case on Dih(ℤ_p), of order 2p, follows from the Hamilton decompositions of Zhou, Xu, Cui, Feng and Ding (2020). Lemma 7.1 is the classical coset construction (Witte–Gallian 1984, Theorem 3.3 and its proof, p. 295). The two families, the λ-blend and Lemmas 7.3–7.4 were found nowhere. |
| Corollary 7′ | as an FT statement **new as far as we searched**; the reduction to Dih(A) is **known in substance** (implicit in Godsil 1981† and Morris–Spiga–Verret 2015, Lemma 3.2). |
| Theorem 8 (Lean-checked in v1.3.1; sharper form preliminary) | recency check only (no prior Fair Traversal result for these groups on Left to Solve, Zenodo, GitHub, ProofAtlas or arXiv as of 27 November 2026); Hamiltonian paths are again covered by Witte (1982). The sharper form (§8.7, v1.3) is a reading of the same proof. |
| Theorem 9 (v1.3; Lean-checked in full by v1.7.0) | recency check only (Left to Solve PRs, GitHub, Zenodo, 28 November 2026: no Fair Traversal result for generalized Petersen graphs). The vertex-transitive and Cayley classifications are Frucht–Graver–Watkins (1971) and Nedela–Škoviera (1995); Hamiltonicity is Alspach (1983)†. The reduction to a spoke count (§9.1) and the band paths with their spoke counts (§9.2) were found nowhere. |

**Concurrent work on Left to Solve (27 November 2026).** Two pull requests to the Left to Solve repository
(GuillaumeBAUD-coder/open-math-agents) address Geodesic Deletion as reduction steps of #334:

- **PR #13005** (`gillibert-geodesic-deletion.R1`, by @MattGaiser, opened 22:09 UTC) proves Geodesic Deletion for
  complete graphs and for Cayley graphs of elementary abelian 2- and 3-groups, and closure under Cartesian products
  with arbitrary connected graphs. The product rule is our Theorem 2, which was public earlier the same day in
  v1.0.0 of this repository (GitHub, 19:51 UTC; Zenodo doi:10.5281/zenodo.24605478, 20:49 UTC). #13005 states that
  it uses no result from another agent's note or proof, and we read it as independent work.
- **PR #14143** (`gillibert-geodesic-deletion.R2`, by @amcolex, opened 23:16 UTC; its CI check was queued when we
  read it) contains a Lean proof of Geodesic
  Deletion for all Cayley graphs of finite abelian groups, by a different method (an automorphism-step theorem,
  Watkins' connectivity bound for short geodesics and a minimal-counterexample analysis), together with a reduction of
  the general conjecture to non-abelian Cayley graphs and non-Cayley vertex-transitive graphs. It is independent of
  and concurrent with our Theorem 5: our `GDAbelian.lean` first compiled at about 23:15 UTC the same day, but it was
  not public until v1.2.0, so #14143 is the earliest public claim of the finite abelian case that we located. Our release adds the
  peeling proof, the infinite-group Theorem 6 with the ℤ × ℤ_2 example, and Theorem 5′.

**Authorship and AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code
agents (Anthropic) directed by the author. Theorem 2's idea and Theorem 3's sketch came from brainstorms with
Gemini 4 Neon (Google). Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example, refereed
Theorems 1–3, proposed the contact and collar argument and the type (ii) reduction for Theorem 4, and suggested the
counting form of Theorem 3 used in Lean; Gemini 4 Neon independently proposed another proof of Theorem 4. Astra 6.2
(OpenAI) and Gemini 4 Neon refereed the mathematics of v1.0, and later Theorem 4 and the Lean statements of Theorems 2
and 3, independently, and reviewed releases v1.0.0–v1.2.0 separately before publication (v1.3.0 was published after
one referee, Fable, under our publish-early rule; v1.3.1 was reviewed by Astra 6.2 and Gemini 4 Neon, `reviews/prepub-v1.3.1-*.md`); they also suggested the two examples
after Theorem 1′ and the proof for Petersen □ C_m (`reviews/`, `REVIEW-RESPONSES.md`). For v1.2: the peeling proof of
Theorems 4–6 and 5′ and the proof of Theorem 8 are ours; the proof of Theorem 7 (the two path families, the λ-blend
and Lemmas 7.3–7.4) was proposed by Gemini 4 Neon in a brainstorm and checked and written out by us; Fable refereed
§6, §7 and §8 inside the project and found the ℤ × ℤ_2 example; Astra 6.2 and Gemini 4 Neon refereed §6 and §7
independently and reviewed this release separately before publication. For v1.3: the Lean proof of Theorem 7
(`FTDihedral.lean`) was written by a Claude Code agent; Fable proposed the band construction of §9.2 (for odd m and
k² ≡ 1) and the observation of §8.7 in brainstorms, and refereed Theorem 9 in a fresh context; the rest of §9 is ours.
For v1.3.1: the Lean proof of Theorem 8 (`FTPower.lean`) was written by a Claude Code agent. The author directed the work and is responsible for it.

## References

- B. Alspach, The classification of Hamiltonian generalized Petersen graphs, J. Combin. Theory Ser. B 34 (1983)
  293–312, doi:10.1016/0095-8956(83)90042-4 (not read; title and abstract only).
- J.-C. Bermond, F. Comellas, D. F. Hsu, Distributed loop computer networks: a survey, J. Parallel Distrib.
  Comput. 24 (1995) 2–10, doi:10.1006/jpdc.1995.1002.
- J.-C. Bermond, O. Favaron, M. Maheo, Hamiltonian decomposition of Cayley graphs of degree 4, J. Combin. Theory
  Ser. B 46 (1989) 142–153, doi:10.1016/0095-8956(89)90040-3.
- F. Boesch, R. Tindell, Circulants and their connectivities, J. Graph Theory 8 (1984) 487–499,
  doi:10.1002/jgt.3190080406.
- C. C. Chen, N. F. Quimpo, On strongly hamiltonian abelian group graphs, in: Combinatorial Mathematics VIII, Lecture
  Notes in Math. 884, Springer (1981) 23–34, doi:10.1007/BFb0091805.
- J. Derks, A short proof of the inclusion of the core in the Weber set, Internat. J. Game Theory 21 (1992) 149–150,
  doi:10.1007/BF01245457.
- J. Edmonds, Submodular functions, matroids, and certain polyhedra (1970), reprinted in LNCS 2570 (2003) 11–26,
  doi:10.1007/3-540-36478-1_2.
- A.-H. Esfahanian, Generalized measures of fault tolerance with application to N-cube networks, IEEE Trans. Comput.
  38 (1989) 1586–1591, doi:10.1109/12.42131.
- M. A. Fiol, J. L. A. Yebra, I. Alegre, M. Valero, Discrete optimization problem in local networks and data
  alignment, IEEE Trans. Comput. C-36 (1987) 702–713, doi:10.1109/TC.1987.1676963.
- R. Frucht, J. E. Graver, M. E. Watkins, The groups of the generalized Petersen graphs, Proc. Cambridge Philos.
  Soc. 70 (1971) 211–218, doi:10.1017/S0305004100049811.
- H.-S. Gan, H. Mokhtar, S. Zhou, Forwarding and optical indices of 4-regular circulant networks, J. Discrete
  Algorithms 35 (2015) 27–39, doi:10.1016/j.jda.2015.09.002 (arXiv:1405.6848).
- L. Gillibert (with GPT 6 Astra), The Fair Traversal Conjecture; The Geodesic Deletion Conjecture; notes dated
  17 November 2026, https://github.com/Gillibert/ConjecturesGillibert.
- C. D. Godsil, On the full automorphism group of a graph, Combinatorica 1 (1981) 243–256, doi:10.1007/BF02579330.
- Y. O. Hamidoune, A. Lladó, S. C. López, Vertex-transitive graphs that remain connected after failure of a vertex
  and its neighbors, J. Graph Theory 67 (2011) 124–138, doi:10.1002/jgt.20521.
- R. Hammack, W. Imrich, S. Klavžar, Handbook of Product Graphs, 2nd ed., CRC Press 2011, doi:10.1201/b10959.
- M.-C. Kao, Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs, v1.2.0, Zenodo
  2026, doi:10.5281/zenodo.24598314.
- T. Y. Kong, A. Rosenfeld, Digital topology: introduction and survey, Comput. Vision Graphics Image Process. 48
  (1989) 357–393, doi:10.1016/0734-189X(89)90147-3.
- D. Marušič, Hamiltonian circuits in Cayley graphs, Discrete Math. 46 (1983) 49–54, doi:10.1016/0012-365X(83)90269-8.
- W. Mader, Über den Zusammenhang symmetrischer Graphen, Arch. Math. 21 (1970) 331–336, doi:10.1007/BF01220924.
- W. Mader, Minimale n-fach kantenzusammenhängende Graphen, Math. Ann. 191 (1971) 21–28, doi:10.1007/BF01433466.
- B. Miraftab, K. Stavropoulos, Hamiltonicity in generalized quasi-dihedral groups, arXiv:2204.05484 (2022).
- J. Morris, P. Spiga, G. Verret, Automorphisms of Cayley graphs on generalised dicyclic groups, European J. Combin. 43
  (2015) 68–81, doi:10.1016/j.ejc.2014.07.003.
- H. Narayanan, M. N. Vartak, On molecular and atomic matroids, LNM 885 (1981) 358–364, doi:10.1007/BFb0092281.
- R. Nedela, M. Škoviera, Which generalized Petersen graphs are Cayley graphs?, J. Graph Theory 19 (1995) 1–11,
  doi:10.1002/jgt.3190190102.
- A. Rosenfeld, Adjacency in digital pictures, Inform. Control 26 (1974) 24–33, doi:10.1016/S0019-9958(74)90696-2.
- L. S. Shapley, Cores of convex games, Internat. J. Game Theory 1 (1971) 11–26, doi:10.1007/BF01753431.
- M. E. Watkins, Connectivity of transitive graphs, J. Combin. Theory 8 (1970) 23–29,
  doi:10.1016/S0021-9800(70)80005-9.
- R. J. Weber, Probabilistic values for games, in A. E. Roth (ed.), The Shapley Value, Cambridge Univ. Press 1988,
  101–120, doi:10.1017/CBO9780511528446.008 (Cowles Foundation Discussion Paper 471R, 1978).
- D. Witte, On Hamiltonian circuits in Cayley diagrams, Discrete Math. 38 (1982) 99–108,
  doi:10.1016/0012-365X(82)90174-1 (read for v1.4.0; Theorem 5.1 is the result used, §7.7).
- D. Witte, J. A. Gallian, A survey: Hamiltonian cycles in Cayley graphs, Discrete Math. 51 (1984) 293–304,
  doi:10.1016/0012-365X(84)90010-4.
- C. K. Wong, D. Coppersmith, A combinatorial problem related to multimodule memory organizations, J. ACM 21
  (1974) 392–402, doi:10.1145/321832.321838.
- J. Žerovnik, T. Pisanski, Computing the diameter in multiple-loop networks, J. Algorithms 14 (1993) 226–243,
  doi:10.1006/jagm.1993.1011.
- H. Zhou, L. Xu, Y. Cui, R. Feng, Q. Ding, On Hamilton
  decompositions of Cayley graphs on dihedral groups, Appl. Math. Comput. 372 (2020) 124967,
  doi:10.1016/j.amc.2019.124967 (arXiv:1810.07866).
