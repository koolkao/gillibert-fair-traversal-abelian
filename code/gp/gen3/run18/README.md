# run18: the rule searches of v1.17.0 (b = 18, 20, 22; row-only and unit rules)

Build the searchers with `cc -O2 -o anneal3 anneal3.c` (likewise `anneal2`, `anneal3e`); the scripts expect `../anneal`
(gen3/anneal.c, the evaluator) and `../unif/ends` (unif/ends.c) to be built too. Run the shell scripts from this
directory; `merge.py` (and `../checkrules.py`) from `code/gp/gen3`.

- `anneal2.c`: `anneal.c` plus horizontal dominoes h(i, j) = {x(i, j), x(i + 1, j)}.
- `anneal3.c`: `anneal2.c` plus *units* U(e, t) = {v(e, t), v(−1 − e, t + 1)} and their mirrors {v(−1 − e, t), v(e, t + 1)},
  e ∈ {0, 1, 2} (the shape of the (C)/(D) units of Theorem 9.12); env `UP` = percentage of insertions that are units.
  It found the b = 18 classes 7, 25, 31, the b = 20 classes 9, 37 and the b = 22 classes 3, 5, 7, 9, 31.
- `anneal3e.c`: `anneal3.c` with the unit offset range as a parameter (env `UE`, e ∈ [0, UE)).
- `retry2.sh`, `retry3.sh`: one `anneal2`/`anneal3` run for one class; hits go to `found2_b<b>.txt`/`found3_b<b>.txt`.
- `persist.sh`: repeat `retry3.sh` with new seeds until a class is found. `run_b3.sh`: `anneal3` on every class of b.
- `units2dom.py`: convert `anneal3` hits (units) into vertical dominoes, the `rules_b<b>.txt` format.
- `merge.py b` (working directory `code/gp/gen3`): replace the `NONE` lines of `rules_b<b>.txt` by the first converted
  hit of each class in `run18/found3_b<b>.txt`. For b = 18 class 7 that first hit (a0 = 43) is not the released rule:
  replace the `c=7` line of `rules_b18.txt` by `python3 run18/units2dom.py run18/found3_b18_a7.txt` (the rule annealed
  with a = 7 in the instance set) before running the Lean generator.
- `found3_b18.txt`, `found3_b20.txt`, `found3_b22.txt`: the unit hits; `found3_b18_a7.txt`: class 7 of b = 18 re-annealed
  with a = 7 in the instance set (the first rule gave a negative block-count coefficient at shift 0 in the Lean generator).
- `check18.out`, `check18b.out`: `../checkrules.py 18 401`: 12 classes, 133 instances, 0 failures.
- `empty1.sh b c`: can the row alone (D = ∅) be completed by two ends for class c of b? `empty.out`: all classes, ends in |i| ≤ 3, |j| ≤ b + 4,
  even 6 ≤ b ≤ 40 (the source of the interpretation of Theorem 9.13 in NOTE §9.4).
- `sweep3.sh b AMAX`: C-evaluation of the row-only rules (E), (F) for every a ≤ AMAX; `sweep3_4_100_601.txt`: every
  b ≤ 100, a ≤ 601 (b = 4 is outside the theorem and fails).
- `sweepr.sh b class E AMAX`: the same for a given class and ends; `jobsGH.txt` lists the (T1), (T2) jobs, `sweepGH_601.txt`
  the results (every admissible b ≤ 100, a ≤ 601, 0 failures).
- `sweepU.sh`, `sweepK.sh`: the domino families (J) (a ≡ 2b − 3) and (K) (a ≡ 3 mod 2b) of Theorem 9.14 (computer check before the proof);
  results `pat/sweepU2_601.txt` (J), `pat/sweepK_601.txt`, `pat/sweepK8_601.txt` (K; b ≡ 8 (mod 12): a = 3 fails, s ≥ 1 only).
- `found3_b24.txt` (added in v1.18.0): `anneal3` hits for b = 24, 14 of the 16 classes (none for 41, 43); a partial
  search, not converted to `rules_b24.txt` and not checked by `../checkrules.py`.
