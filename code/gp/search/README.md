Search scripts that produced `../gp_open_certs_lt400.json` (run from a copy of the development tree; `certify.py`
imports the Proposition 9.4/9.5 builders from `../gp_fable_family.py` and `../gp_family2.py`, paths as in development:
adjust the two `open(...)` paths if you rerun). Order of methods: Prop 9.4, Prop 9.5, the one-rim-run scheme
(`rimrun.py`, from the Fable brainstorm `reviews/gp-general-fable-brainstorm.md`, §2), spoke-first depth-first search
(`hs.py`), and a deeper randomized search (`deep.py`). The certificates do not depend on these scripts: they are checked
independently by `../verify_certs.py` and, for m < 150, in Lean (`FTGPCert.lean`).

Note: `certify.py` reads the Proposition 9.5 rule from the development path `../fam2/fam2_rule.py`; in this repository
the same rule is `../gp_family2.py`. GP(97, 22) was found by `deep.py` (k_used = 75).

v1.8.3: the 16 pairs left uncertified in v1.8.0–v1.8.2 were found by the two-rim-run search `multirun.c`
(`cc -O2 -o multirun multirun.c`; `./multirun a b T [v]` lists configurations with two rim runs of total length T, for
m = a² + b², k = −a/b; `sweep1.sh m k a b` tries odd T and calls `emit.py`, which rebuilds the path (same rules as `ftpath.py`), checks it and
writes the certificate). `fixed.c` tests one given crossing set. The C code only proposes configurations; every
certificate is rebuilt and checked in Python and again by `../verify_certs.py`.

v1.8.5: `ocaml/` holds the OCaml searches (`ocamlopt -O3 -o x x.ml`): `shiftsearch.ml` (row split in two, one piece
shifted), `extrasearch.ml`, `rectsearch.ml`, `stairsearch.ml` (row 0 plus one small patch at every cell), `twopatch.ml`
(two patches). They found the Proposition 9.8 patches; `../gp_family5.py` checks the resulting rules independently.
