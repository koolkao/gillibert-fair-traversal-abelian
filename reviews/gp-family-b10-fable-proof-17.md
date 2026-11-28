# Proof for a ≡ 17 (mod 20), all a ≥ 17 (no exclusions)

Write a = 20c+17, c ≥ 0. I derived this by hand and ran no computer check myself. All coordinates are in the domain D below.

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩. D has columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0).

The count is a(a−10)+10(a+10) = m. Two cells of D differ by (d,j) with |d| < a, |j| ≤ a+9, so the squared norm is < 4m. Lattice norms are m(u²+v²), which leaves ±(a,10), ±(−10,a), ±(a−10,a+10), ±(a+10,10−a). All but (−10,a) violate |d| < a or |j| ≤ a+9. (−10,a) would need a cell in row ≥ a (column ≥ −10) and another 10 columns to its right, which is impossible. So D is a fundamental domain.

Rows 1,…,a−1 are full (a cells). Rows a,…,a+9 are short (i = −10,…,−1).

Rim wrap: (0,j) ≡ (−a,j−10) for j ≥ 10, and (0,j) ≡ (−10,j+a) for j ≤ 9. Hence:

- R = row 0 ∪ {(−1,7), (−1,8)};
- p = (−1,3);
- q = (1,8) ≡ (−9,a+8).

## 2. σ (inner pairing)

Below (i,0) lies (i−10,a−1) for i ≥ −a+10, and (i+a−10,a+9) for i ≤ −a+9. The inner chains are the single cells of row 0 and {(−1,7),(−1,8)}, the latter with neighbours (−1,6), (−1,9). The gaps have a−1, a+9, 6 and a+1 cells, all even, so:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+8 (tall), except not (−1,6),(−1,7) and not (−1,8),(−1,9). In tall columns this gives the rungs (a−1,a), (a+1,a+2), (a+3,a+4), (a+5,a+6), (a+7,a+8).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −11.
- **(σ3)** (−10+s,a+9) ~ (−a+s,1) for s = 0,…,9.
- **(σ4)** (−1,6) ~ (−1,9).

## 3. Rim order and X(j)

x = 0 is (−10,a). Since a ≡ 7 (mod 10), the rim visits ten segments t = 0,…,9. Each is a short row followed by the full rows of one residue class, descending by 10:

| t | short row | full rows | number N_t |
|---|---|---|---|
| 0 | a | a−10,…,7 | 2c+1 |
| 1 | a+7 | a−3,…,4 | 2c+2 |
| 2 | a+4 | a−6,…,1 | 2c+2 |
| 3 | a+1 | a−9,…,8 | 2c+1 |
| 4 | a+8 | a−2,…,5 | 2c+2 |
| 5 | a+5 | a−5,…,2 | 2c+2 |
| 6 | a+2 | a−8,…,9 | 2c+1 |
| 7 | a+9 | a−1,…,6 | 2c+2 |
| 8 | a+6 | a−4,…,3 | 2c+2 |
| 9 | a+3 | a−7,…,10, then row 0 | 2c+1 (+ row 0) |

Let F_t = N_0+…+N_{t−1}: F = 0, 2c+1, 4c+3, 6c+5, 8c+6, 10c+8, 12c+10, 14c+11, 16c+13, 18c+15.

With X(j) the x of the leftmost cell of row j:

- X(short row of segment t) = 10t + F_t·a;
- X(n-th full row of segment t) = 10(t+1) + (F_t+n−1)·a.

Check: X(0) = 100 + (20c+16)a = 100 + (a−1)a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+10.

Write a full row as j = 10w+r, 1 ≤ r ≤ 10, with w = 0,…,2c+1 for r ≤ 6 and w = 0,…,2c for r ≥ 7. Then n = w_max−w+1, and the parities are:

- full rows, r ∈ {1,3,4,6,7,9}: x ≡ w+i+1;
- full rows, r ∈ {2,5,8,10}: x ≡ w+i;
- short rows a, a+2, a+5, a+8: x ≡ i;
- short rows a+1, a+3, a+4, a+6, a+7, a+9: x ≡ i+1.

## 4. τ (rim pairing)

Special positions:

- A = x(−1,7) = 9+(2c+1)a, even; A+1 = (−10,a+7).
- B = x(−1,8) = 39+(8c+6)a, odd; B+1 = (−10,a+8).
- q = B+2, odd.
- p = 89+(18c+15)a, even; p is the last cell of segment 8.

The rim runs are {A}, {B} and row 0. So A−1 ~ A+1, B−1 ~ B+1, (m−a−1) ~ 0. The remaining blocks are [1,A−2], [A+2,B−2], [B+3,p−1], [p+1,m−a−2]. They have even sizes and first elements odd, even, even, odd. Therefore:

> **Normal phase** (x < A and x > p, i.e. segments 0 and 9): x odd pairs with the next turn cell, x even with the previous.
> **Reversed phase** (A < x < p, i.e. segments 1–8): x even pairs with the next, x odd with the previous. Exceptions: B+1 pairs with B−1; q and p are unpaired.

Each single-cell run flips the phase, and so does each end.

Call a full row **P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **P0** if i is even, so (−a,j) exits left. Call a short row **E** if its pairs are (−9,−8),(−7,−6),(−5,−4),(−3,−2) with −10 exiting left and −1 exiting right, and **I** if its pairs are (−10,−9),…,(−2,−1). Combining phase and parity:

| row | type |
|---|---|
| 10w+r, r ∈ {1,3,4,6,9,10} | P1 if w even, P0 if w odd |
| 10w+r, r ∈ {2,5,7,8} | P0 if w even, P1 if w odd |
| a, a+1, a+4, a+6, a+7, a+9 | E |
| a+2, a+3, a+5 | I |
| a+8 | (−10,a+8) ~ (−2,8); q unpaired; pairs (−8,−7),(−6,−5),(−4,−3),(−2,−1) |

Modifications in full rows:

- row 7: (−2,7) ~ (−10,a+7) instead of (−1,7);
- row 8: (−2,8) ~ (−10,a+8);
- row 3: p = (−1,3) unpaired.

Exits:

- (−a,j) ~ (−1,j+10) for P0 rows.
- (−1,j) ~ (−a,j−10) for P1 rows with j ≥ 11.
- (−1,10) ~ (−10,a), across row 0.
- (−1,s) ~ (−10,a+s) for s = 1, 4, 6, 9.
- Right exits of E rows: (−1,a) ~ (−a,a−10), (−1,a+1) ~ (−a,a−9), (−1,a+4) ~ (−a,a−6), (−1,a+6) ~ (−a,a−4), (−1,a+7) ~ (−a,a−3), (−1,a+9) ~ (−a,a−1).

The target rows are P0 in each case: w = 2c for r ∈ {7,8}, and w = 2c+1 for r ∈ {1,3,4,6}.

## 5. Strips

Define the 2×a strips, whose σ is the vertical rungs:

- A_w = rows (10w+2, 10w+3), 0 ≤ w ≤ 2c+1;
- B_w = rows (10w+4, 10w+5), 0 ≤ w ≤ 2c+1;
- C_w = rows (10w+6, 10w+7), 0 ≤ w ≤ 2c;
- D_w = rows (10w+8, 10w+9), 0 ≤ w ≤ 2c;
- E_w = rows (10w+10, 10w+11), 0 ≤ w ≤ 2c.

Together with rows 1 and a−1 these are all the full rows. By the table the two rows of every strip have opposite types.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row).

*Proof.* From the right exit the walk alternates rung, step left in the other row, rung, and so on. P1 pairs have i odd and P0 pairs have i even, so every step exists. Since a is odd it ends on a rung in column −a in the P0 row. ∎

Orientations:

- A_w, D_w: w even, upper-right to lower-left; w odd, lower-right to upper-left.
- B_w, C_w, E_w: w even, lower-right to upper-left; w odd, upper-right to lower-left.

A_0 is unmodified except that its right exit cell is p, which is the upper-right cell, as required.

**Modified strips** (columns −a,…,−2, an even number, same argument):

- **C_0′**: (−2,7) σ (−2,6) τ (−3,6) σ (−3,7) τ (−4,7) … (−a+1,6) τ (−a,6) σ (−a,7), which exits left.
- **D_0′**: (−2,8) σ (−2,9) τ (−3,9) σ (−3,8) τ (−4,8) … (−a+1,9) τ (−a,9) σ (−a,8), which exits left.

**Linking.** The left exit (−a,j) of X_w is τ-paired with (−1,j+10). That cell lies in the same position in X_{w+1}, where the types are swapped, so it is the right exit of X_{w+1}. This gives five strands:

| strand | start | strips | end | τ-partner of end |
|---|---|---|---|---|
| 𝒜 | p | A_0,…,A_{2c+1} | (−a,a−4) | (−1,a+6) |
| ℬ | (−1,4), τ-partner (−10,a+4) | B_0,…,B_{2c+1} | (−a,a−3) | (−1,a+7) |
| 𝒞 | (−2,7), τ-partner (−10,a+7) | C_0′,C_1,…,C_{2c} | (−a,a−10) | (−1,a) |
| 𝒟 | (−2,8), τ-partner (−10,a+8) | D_0′,D_1,…,D_{2c} | (−a,a−9) | (−1,a+1) |
| ℰ | (−1,10), τ-partner (−10,a) | E_0,…,E_{2c} | (−a,a−6) | (−1,a+4) |

For c = 0 the strands 𝒞, 𝒟, ℰ are single strips and the formulas still hold, since a−10 = 7 and a−9 = 8.

**Leftover cells:** row 1; row a−1; the 100 short-row cells (including q); (−1,6); (−1,9).

Count: strands 2a(2c+2)·2 + 2·(2(a−1)+4ac) + 2a(2c+1) = a(20c+10)+4a−4 = a²−3a−4. Adding a+a+100+2 gives a²−a+98 = m−a−2 = |T|.

Leftover τ-pairs:

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−10,a+1).
- Row a−1 (r = 6, w = 2c+1, P0): (i,i+1) for i even; (−a,a−1) ~ (−1,a+9).
- (−1,6) ~ (−10,a+6) and (−1,9) ~ (−10,a+9).

## 6. The walk from p

"Ladder(u,v) from column α to β" means the alternation of rungs between rows u, v and τ-steps one column at a time.

1. Traverse 𝒜 from p to (−a,a−4); then τ to (−1,a+6).
2. Ladder on rows a+5 (I), a+6 (E) leftwards: (−1,a+6) σ (−1,a+5) τ (−2,a+5) σ (−2,a+6) τ (−3,a+6) σ (−3,a+5) τ … τ (−9,a+6) σ (−9,a+5) τ (−10,a+5) σ (−10,a+6).
3. τ (−1,6) σ (−1,9) τ (−10,a+9) σ (−a,1).
4. For s = 0,2,4,6,8: (−a+s,1) τ (−a+s+1,1) σ (−9+s,a+9) τ (−8+s,a+9) σ (−a+s+2,1). This uses (σ3), the row-1 pairs (−a+s is odd) and the E pairs of row a+9. The last instance is: … (−a+9,1) σ (−1,a+9) τ (−a,a−1) σ (−a+10,1), the final σ by (σ2).
5. For t = 0,1,…,(a−13)/2: (−a+10+2t,1) τ (−a+11+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+12+2t,1). This is valid because −a+10+2t is odd and ≤ −3, −a+1+2t is even, and both row-(a−1) columns are ≤ −11, so (σ2) applies. It ends at (−1,1).
6. (−1,1) τ (−10,a+1). Ladder on rows a+1 (E), a+2 (I) rightwards: (−10,a+1) σ (−10,a+2) τ (−9,a+2) σ (−9,a+1) τ (−8,a+1) σ … τ (−1,a+2) σ (−1,a+1). Then τ to (−a,a−9).
7. Traverse 𝒟 backwards to (−2,8); τ (−10,a+8) σ (−10,a+7) τ (−2,7).
8. Traverse 𝒞 forwards to (−a,a−10); τ (−1,a).
9. Ladder on rows a−1 (P0), a (E) leftwards: (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ … τ (−9,a) σ (−9,a−1) τ (−10,a−1) σ (−10,a). Then τ to (−1,10).
10. Traverse ℰ forwards to (−a,a−6); τ (−1,a+4).
11. Ladder on rows a+3 (I), a+4 (E) leftwards: (−1,a+4) σ (−1,a+3) τ (−2,a+3) σ (−2,a+4) τ (−3,a+4) … τ (−10,a+3) σ (−10,a+4). Then τ to (−1,4).
12. Traverse ℬ forwards to (−a,a−3); τ (−1,a+7).
13. (−1,a+7) σ (−1,a+8) τ (−2,a+8) σ (−2,a+7) τ (−3,a+7) σ (−3,a+8) τ (−4,a+8) σ (−4,a+7) τ (−5,a+7) σ (−5,a+8) τ (−6,a+8) σ (−6,a+7) τ (−7,a+7) σ (−7,a+8) τ (−8,a+8) σ (−8,a+7) τ (−9,a+7) σ (−9,a+8) = q. Stop, since q has no τ-partner.

σ and τ alternate throughout: p has only a σ-edge, and each strand begins and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 1, 7, 8, 10, 12.
- Rows a+5, a+6: step 2.
- (−1,6), (−1,9): step 3.
- Row a+9: −10 (step 3), −9,…,−1 (step 4).
- Row 1: −a,…,−a+10 (steps 3–4), −a+11,…,−1 (step 5).
- Row a−1: −a (step 4), −a+1,…,−11 (step 5), −10,…,−1 (step 9).
- Rows a+1, a+2: step 6.
- Row a: step 9.
- Rows a+3, a+4: step 11.
- Row a+7: −10 (step 7), −1,…,−9 (step 13).
- Row a+8: −10 (step 7), −1,…,−8 and q (step 13).

These lists exhaust the leftover cells and all five strands. So the walk visits all |T| = m−a−2 turn cells and ends at q, and the edge set is a single Hamiltonian path.

**Spoke count.** It uses m−a−2 spokes, and m−a−2 ≥ (2m−1)/3 ⟺ a²−3a+95 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 17 (mod 20), a ≥ 17, the construction with R = {m−a,…,m−1} ∪ {x(−1,7), x(−1,8)} and (p,q) = (x(−1,3), x(1,8)) is a Hamiltonian path of GP(a²+100, k) with m−a−2 ≥ (2m−1)/3 spokes.

No small case is excluded. a = 17 (c = 0) is covered by the general argument: the loop in step 5 runs t = 0,1,2, and the only size requirements are a ≥ 13 for (σ2) at i = −a and patch rows 7, 8 being full rows.

**Not proved:** any other residue class of a mod 20. The segment order, the F_t parities, the phase table and the strip families depend on a mod 20, and I did not treat them. I also did not re-derive the general framework (degree-2 claim, path ⟺ alternating walk); I used it as stated.
