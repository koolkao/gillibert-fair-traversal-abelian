Search scripts that produced `../gp_open_certs_lt400.json` (run from a copy of the development tree; `certify.py`
imports the Proposition 9.4/9.5 builders from `../gp_fable_family.py` and `../gp_family2.py`, paths as in development:
adjust the two `open(...)` paths if you rerun). Order of methods: Prop 9.4, Prop 9.5, the one-rim-run scheme
(`rimrun.py`, from the Fable brainstorm `reviews/gp-general-fable-brainstorm.md`, §2), spoke-first depth-first search
(`hs.py`), and a deeper randomized search (`deep.py`). The certificates do not depend on these scripts: they are checked
independently by `../verify_certs.py` and, for m < 150, in Lean (`FTGPCert.lean`).

Note: `certify.py` reads the Proposition 9.5 rule from the development path `../fam2/fam2_rule.py`; in this repository
the same rule is `../gp_family2.py`. GP(97, 22) was found by `deep.py` (k_used = 75).
