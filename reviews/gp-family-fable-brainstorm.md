# Hamiltonian path with ≥ (2m−1)/3 spokes for m = k²+1, k even ≥ 4

**Scope.** I have a construction for the infinite family m = k²+1, k even, k ≥ 4, i.e. (17,4), (37,6), (65,8), (101,10), …, which includes the obstructed cases 17 and 37. I do not have one for all (m,k). It was checked by hand only (no tools): the residue proof below, the full path for k = 4, and the column sets for k = 6.

## Construction

All indices are mod m = k²+1. Put q = k+1 and L = (k−1)(k−2)/2. Define three kinds of blocks, each listed in path order:

- **R_t** (zigzag unit, 2 spokes), with x = k−3+tq: I_x, O_x, O_{x+1}, I_{x+1}.
- **T_j** ("outer, outer, spoke, inner, inner, spoke" unit, 2 spokes): O_{jq−1}, O_{jq}, I_{jq}, I_{jq+k}, I_{jq+2k}, O_{jq+2k}.
- **T′_{k−2}**: the first four vertices of T_{k−2}, namely O_{(k−2)q−1}, O_{(k−2)q}, I_{(k−2)q}, I_{−3}.

The path is

I_{−2}, I_{k−2}, R_1, R_2, …, R_{L−1}, I_{−1}, I_{k−1}, O_{k−1}, T_1, T_3, …, T_{k−3}, O_{−3}, O_{−2}, T_0, T_2, …, T_{k−4}, T′_{k−2}, I_{k−3}, O_{k−3}, O_{k−2}.

The last three vertices together with I_{k−2} near the start make up R_0, cut at the spoke of column k−2.

## Proof sketch

**Edges are valid.** Inside each block this is immediate. The junctions are:

- R_t → R_{t+1}: (x+1)+k = x+q.
- T_j → T_{j+2}: jq+2k+1 = (j+2)q−1.
- I_{−2} → I_{k−2} → I_{2k−2}, and 2k−2 = k−3+q is the first vertex of R_1.
- R_{L−1} → I_{−1}: this needs Lq ≡ 2−k. Indeed Lq = (k²−1)(k−2)/2 ≡ (−2)(k−2)/2 = 2−k.
- I_{−1} → I_{k−1}, spoke to O_{k−1}, then O_k = O_{q−1} starts T_1.
- T_{k−3} → O_{−3}: (k−3)q+2k+1 = k²−2 ≡ −3. Then the outer run O_{−3}, O_{−2}, O_{−1}, O_0 enters T_0.
- T′_{k−2} ends at I_{(k−2)q+k} = I_{k²−2} = I_{−3}, and −3+k = k−3.

**Every vertex is used exactly once.** The O-vertices and the I-vertices used lie over the same columns:

- R-columns: k−3+tq and k−2+tq for 0 ≤ t < L.
- T-columns: jq (0 ≤ j ≤ k−1), jq+2k (0 ≤ j ≤ k−3), jq+k (0 ≤ j ≤ k−2), plus k−1 and −1.

(For example, O_{jq−1} = O_{(j−1)q+k} pairs with I_{(j−1)q+k}, and column −3 = (k−2)q+k.)

Write each column as x = q·y; this is possible because q is a unit, as q(1−k) ≡ 2. Let h = (k²+k+2)/2. Then q·h ≡ k, q² ≡ 2k, q·k ≡ k−1, q·(2k−1) ≡ k−3 and q·(h−k) ≡ 1. The columns become four y-intervals:

| Columns | y-values |
|---|---|
| jq, then k−1, then jq+2k | [0, 2k−2] |
| k−3+tq | [2k−1, 2k−2+L] = [2k−1, h−2] |
| −1, then jq+k | [h−1, h+k−2] |
| k−2+tq | [h+k−1, h+k−2+L] = [h+k−1, k²] |

These intervals partition {0, …, m−1}, so the columns are distinct and number m. Hence the path is Hamiltonian.

## Spoke count

- R_1, …, R_{L−1} give 2 each, and R_0 gives 1 (column k−3).
- T_0, …, T_{k−3} give 2 each, and T′_{k−2} gives 1.
- Column k−1 gives 1.
- Columns −1, −2, −3, k−2 and all columns jq+k give none.

Total: 2(L−1) + 1 + 2(k−2) + 1 + 1 = k² − k − 1.

Since k² − k − 1 − (2m−1)/3 = (k−4)(k+1)/3 ≥ 0, the bound holds for every k ≥ 4, with equality at k = 4. Asymptotically the path uses m − O(√m) spokes.

## Where it comes from

In your lattice picture, q = 1+k is the diagonal direction. The R-blocks form one long all-spoke diagonal zigzag. The cells within distance 2 of the main diagonal {jq} are instead covered by two interleaved 2-step staircases (the T_j with j odd and with j even). The path runs up the zigzag, jumps back through the unspoked column −1 on the inner rim, runs up the odd staircase, returns along the outer run −3, −2, −1, 0, and runs up the even staircase.

## Explicit path for (17, 4)

Here q = 5 and L = 3; the path has 34 vertices and 11 spokes:

I15, I2, I6, O6, O7, I7, I11, O11, O12, I12, I16, I3, O3, O4, O5, I5, I9, I13, O13, O14, O15, O16, O0, I0, I4, I8, O8, O9, O10, I10, I14, I1, O1, O2

Spokes are at columns 6, 7, 11, 12, 3, 5, 13, 0, 8, 10, 1, and 11 = (2·17−1)/3.

## A better sporadic solution for (17, 4)

Outside the uniform family, I also found by hand a Hamiltonian cycle with 14 spokes (unspoked columns 0, 3, 14):

O13, O14, O15, I15, I11, O11, O12, I12, I8, O8, O7, I7, I3, I16, O16, O0, O1, I1, I14, I10, O10, O9, I9, I5, O5, O6, I6, I2, O2, O3, O4, I4, I0, I13 (back to O13)

Deleting any rim edge gives a Hamiltonian path with 14 spokes.
