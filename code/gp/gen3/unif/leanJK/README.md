# leanJK: generator of the Theorem 9.14 modules, families (J) and (K) (v1.18.0)

`FTGPUnifJ8/J10/J14/J16.lean` ((J), a = (2s + 2)b − 3) and `FTGPUnifK8/K10/K14/K16.lean` ((K), a = 2(s + 1)b + 3 > 3),
b = 12n + 8, 12n + 10, 12n + 14, 12n + 16, were generated from block descriptions of the rule path, then edited by hand
in a few lines; `FTGPUnifJ.lean` (generic lemmas, shared) is hand-written. The Lean conclusion does not depend on these scripts.

- `specJ.py`, `specK.py`: the block descriptions. `python3 specJ.py` (J, 90 instances) and `python3 specK.py K<r> <r>`,
  r = 8, 10, 14, 16 (K, s ≥ 1 in its numbering, i.e. a > 3; 72 instances) expand them for every admissible b ≤ 60,
  s ≤ 4, check a Hamiltonian path with ≥ (2m − 1)/3 spokes and compare (up to reversal) with the rule path of `rule.py`.
- `rule.py`: D and ends of (J), (K); path by `code/gp/gen2/ftpath.py` (relative path). `dsl.py`: linear forms, pieces.
- `gen.py` (sympy): the Lean emitter; `Sub(..., ao=)` is the a offset (J 3, K 5; an a = 3 (K) module would need `ao=1`).
- `mkJ.py J8 out.lean`, `mkK.py K8 out.lean`: one module section. `mkcheck.py`, `mkcheckK.py out.lean` (with `inv.py`,
  the k-identification): the `Check.lean` sections "Family (J)/(K) against the #339
  statement" (no imports emitted; `Check.lean` must import the four residue modules).
