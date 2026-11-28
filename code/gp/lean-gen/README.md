# Lean generators for the open-case families (v1.10.0, v1.11.0)

Development scripts, kept for provenance; the Lean files they produced are the ones in the repository root.

- v1.10.0, b = 2: `genb2.py` (writes `b2.lean.part`); checkers `b1y.py`, `b2x.py`; identities `b1ids.py`, `b2ids.py`.
- v1.11.0, b = 4, 6, 8, 10: run from this directory (the scripts read `../gen2/ftpath.py` and the rules in
  `../gen2/bfamily.py`; the b = 4 rules are inlined in `famdrv.py`):
  `python3 famdrv.py OUT.lean 8:3 8:5 …` (block inference `infer.py`, Lean text `genfam.py`, post-fixes `patchgen.py`),
  then `fixnames.py OUT.lean`, `split_mods.py` (edit its input directory `G`) and `gencheck.py` (the `family_b*`
  theorems of `Check.lean`, from the driver's log lines).
