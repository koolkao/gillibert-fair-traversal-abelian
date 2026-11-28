# Proof for a ≡ 19 (mod 20), all a ≥ 19 (no exclusions)

Write a = 20c+19 with c ≥ 0. This was derived by hand; I ran no computer check.

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0).

The count is a(a−10)+10(a+10) = m. Two cells of D differ by (d,j) with |d| < a and |j| ≤ a+9. Lattice vectors have norm² m(u²+v²), so the only candidates are ±(−10,a). Those would need a cell in row ≥ a of column i−10 ≥ −10 with i ≤ −1, which is impossible. So D is a fundamental domain.

Rows 1,…,a−1 are full. Rows a,…,a+9 are short (i = −10,…,−1).

Since (0,j) ≡ (−10,a+j) for 0 ≤ j ≤ 9 and (−2,−1) ≡ (−12,a−1):

- R = row 0 ∪ {(−1,3), (−1,4), (−10,a), (−10,a+1), (−10,a+4), (−10,a+5)}
- p = (−12,a−1), q = (−10,a+7)

## 2. σ (inner pairing)

Each row-0 cell is a single chain. The other chains are {(−1,3),(−1,4)}, {(−10,a),(−10,a+1)} and {(−10,a+4),(−10,a+5)}. All gaps are even (a−3, a+7, a+3, 0, 2), so σ is:

- **(σ1)** Rungs (i,2u) ~ (i,2u+1) for 2u ≥ 2, with 2u+1 ≤ a−2 in short columns and ≤ a+8 in tall columns. Since a is odd, the tall columns have rungs (a−1,a), (a+1,a+2), (a+3,a+4), (a+5,a+6), (a+7,a+8). Exceptions: in column −1 there are no rungs (2,3), (4,5); in column −10 there are no rungs (a−1,a), (a+1,a+2), (a+3,a+4), (a+5,a+6).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −11.
- **(σ3)** (−10+s,a+9) ~ (−a+s,1) for s = 0,…,9.
- **(σ4)** (−10,a−1) ~ (−10,a+2).
- **(σ5)** (−1,2) ~ (−1,5).
- **(σ6)** (−10,a+3) ~ (−10,a+6).

In particular q = (−10,a+7) ~ (−10,a+8) is an ordinary rung.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−10) if j ≥ 10, and to (−10,a+j) if j ≤ 9. Also x = 0 is (−10,a). Since a ≡ 9 (mod 10), the rim consists of ten groups, t = 0,…,9:

- Group 0: short row a, then full rows a−10, a−20, …, 9 (2c+1 rows).
- Group t ≥ 1: short row a+10−t, then full rows a−t, a−t−10, …, 9−t (2c+2 rows). Group 9 ends with row 0.

With S_0 = 0 and S_t = 10t + (2c+1+(t−1)(2c+2))·a for t ≥ 1:

- X(a) = 0 and X(a−10n) = 10+(n−1)a for n = 1,…,2c+1.
- X(a+10−t) = S_t and X(a−t−10(n−1)) = S_t+10+(n−1)a for n = 1,…,2c+2.

Check: X(0) = S_9+10+(2c+1)a = 100+(20c+18)a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+10. Every S_t with t ≥ 1 is odd. Write a full row as j = 10w+r with 0 ≤ r ≤ 9. Then:

- full rows: x ≡ i+w+1 (mod 2);
- row a: x ≡ i;
- rows a+1,…,a+9: x ≡ i+1.

## 4. τ (rim pairing)

The rim runs, each with its two neighbouring turn cells, are:

| run | joined pair |
|---|---|
| row 0 ∪ (−10,a), x = m−a,…,m−1,0 | (−1,10) ~ (−9,a) |
| (−10,a+5), x = S_5 | (−1,5) ~ (−9,a+5) |
| (−1,4),(−10,a+4), x = S_6−1, S_6 | (−2,4) ~ (−9,a+4) |
| (−1,3), x = S_7−1 | (−2,3) ~ (−10,a+3) |
| (−10,a+1), x = S_9 | (−1,1) ~ (−9,a+1) |

The ends are q = S_3 (odd) and p = S_1+a−2 (even), with p < q.

The blocks are [2,S_5−2], [S_5+2,S_6−3], [S_6+2,S_7−3], [S_7+1,S_9−2], [S_9+2,m−a−2]. Their first elements are even, odd, odd, even, odd, and their sizes are even once p and q are removed from the first. Therefore:

> **Phase E** (x even pairs with the next cell) holds on [2,p−1], [q+1,S_5−2] and [S_7+1,S_9−2]. **Phase O** (x odd pairs with the next cell) holds on [p+1,q−1], [S_5+2,S_6−3], [S_6+2,S_7−3] and [S_9+2,m−a−2].

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left. In phase O a row is P0 for w even and P1 for w odd; in phase E it is the reverse.

| row 10w+r | type |
|---|---|
| r ∈ {1,2,5,6,9} (phase E) | P1 if w even, P0 if w odd |
| r ∈ {0,3,4,7}, and r = 8 with j ≤ a−11 (phase O) | P0 if w even, P1 if w odd |
| row a−1 | (−a) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −14; p unpaired; pairs (−11,−10), (−9,−8), …, (−3,−2); (−1) exits right |
| row 3, row 4 | P0 on i ≤ −3; (−2,·) joined as in the run table |

Exits: (−a,j) ~ (−1,j+10) always; (−1,j) ~ (−a,j−10) for j ≥ 11. The exits (−1,j) for j ≤ 10 are covered by the run table and the short-row table.

| short row | pairs |
|---|---|
| a | (−9)~(−1,10); (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+1 | (−9)~(−1,1); (−8,−7), …, (−2,−1) |
| a+2 | (−10)~(−1,2); (−9,−8), …, (−3,−2); (−1)~(−a,a−8) |
| a+3 | (−10)~(−2,3); (−9,−8), …, (−3,−2); (−1)~(−a,a−7) |
| a+4 | (−9)~(−2,4); (−8,−7), …, (−2,−1) |
| a+5 | (−9)~(−1,5); (−8,−7), …, (−2,−1) |
| a+6 | (−10)~(−1,6); (−9,−8), …, (−3,−2); (−1)~(−a,a−4) |
| a+7 | q unpaired; (−9,−8), …, (−3,−2); (−1)~(−a,a−3) |
| a+8 | (−10,−9), (−8,−7), …, (−2,−1) |
| a+9 | (−10)~(−1,9); (−9,−8), …, (−3,−2); (−1)~(−a,a−1) |

These follow from the phase of each row segment and the parity rules of §3. They are consistent with the neighbouring full rows; for example, rows 8 and 7 are P0 and rows a−2, a−5, a−6, a−9 are P1, so none of them exits toward rows a+8, a+7, a+8, a+5, a+4, a+1 respectively.

## 5. Strips

Define the 2×a strips, with σ equal to the vertical rungs. By the table the two rows of each strip have opposite types:

- A_w = rows (10w+2, 10w+3), 0 ≤ w ≤ 2c+1;
- B_w = rows (10w+4, 10w+5), 0 ≤ w ≤ 2c+1;
- C_w = rows (10w+6, 10w+7), 0 ≤ w ≤ 2c+1;
- D_w = rows (10w+8, 10w+9), 0 ≤ w ≤ 2c;
- F_w = rows (10w, 10w+1), 1 ≤ w ≤ 2c+1.

Together they are rows 2,…,a−2. All are unmodified except A_0 and B_0: the σ exceptions lie in column −1 at rows 2–5 and in column −10 at rows ≥ a−1.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row).

*Proof.* Starting at the right exit, the walk alternates rung, step left in the other row, rung, step left, and so on. The steps are available because the P1 row has pairs (i,i+1) with i odd and the P0 row has pairs with i even. Since a is odd it ends on a rung in column −a, in the P0 row. ∎

**Modified strips** (same argument on columns −a,…,−2):

- **A_0′**: (−2,3) σ (−2,2) τ (−3,2) σ (−3,3) τ (−4,3) σ (−4,2) … ending (−a,2) σ (−a,3), which exits left.
- **B_0′**: (−2,4) σ (−2,5) τ (−3,5) σ (−3,4) τ (−4,4) σ (−4,5) … ending (−a,5) σ (−a,4), which exits left.

Each has 2(a−1) cells. The cells (−1,2) and (−1,5) are left over.

**Linking.** The left exit (−a,j) of a strip is τ-paired with (−1,j+10). That cell is the right exit of the next strip of the same family, because the type alternates with w. This gives five strands:

| strand | start (τ-partner) | strips | end (τ-partner) |
|---|---|---|---|
| 𝒜 | (−2,3) (~ (−10,a+3)) | A_0′, A_1, …, A_{2c+1} | (−a,a−7) (~ (−1,a+3)) |
| ℬ | (−2,4) (~ (−9,a+4)) | B_0′, B_1, …, B_{2c+1} | (−a,a−4) (~ (−1,a+6)) |
| 𝒞 | (−1,6) (~ (−10,a+6)) | C_0, …, C_{2c+1} | (−a,a−3) (~ (−1,a+7)) |
| 𝒟 | (−1,9) (~ (−10,a+9)) | D_0, …, D_{2c} | (−a,a−11) (~ (−1,a−1)) |
| ℱ | (−1,10) (~ (−9,a)) | F_1, …, F_{2c+1} | (−a,a−8) (~ (−1,a+2)) |

The ends are the P0 rows of the top strips: w = 2c+1 is odd, so r = 2, 5, 6, 1 respectively; for 𝒟, w = 2c is even, so r = 8. For c = 0 the formulas still hold: 𝒟 = D_0 and ℱ = F_1.

**Leftover cells:** row 1, row a−1, the 96 short-row turn cells, (−1,2) and (−1,5).

Count: strands hold 2·[2(a−1)+(2c+1)2a] + (2c+2)2a + 2(2c+1)2a = a(a−3)−4. Adding 2a+98 gives a²−a+94 = m−a−6 = |T|.

## 6. The walk from p

1. For t = 0,1,…,(a−15)/2, starting with p σ (−2,1):
   (−2−2t,1) τ (−3−2t,1) σ (−13−2t,a−1) τ (−14−2t,a−1) σ (−4−2t,1).
   This is valid because −3−2t is odd, −14−2t is even and ≥ −a+1, and (σ2) applies. It ends at (−a+11,1). Then (−a+11,1) τ (−a+10,1) σ (−a,a−1) τ (−1,a+9).
2. (−1,a+9) σ (−a+9,1) τ (−a+8,1) σ (−2,a+9) τ (−3,a+9) σ (−a+7,1) τ (−a+6,1) σ (−4,a+9) τ (−5,a+9) σ (−a+5,1) τ (−a+4,1) σ (−6,a+9) τ (−7,a+9) σ (−a+3,1) τ (−a+2,1) σ (−8,a+9) τ (−9,a+9) σ (−a+1,1) τ (−a,1) σ (−10,a+9) τ (−1,9).
3. Traverse 𝒟 from (−1,9) to (−a,a−11); then τ to (−1,a−1).
4. (−1,a−1) σ (−1,a) τ (−2,a) σ (−2,a−1) τ (−3,a−1) σ (−3,a) τ (−4,a) σ (−4,a−1) τ (−5,a−1) σ (−5,a) τ (−6,a) σ (−6,a−1) τ (−7,a−1) σ (−7,a) τ (−8,a) σ (−8,a−1) τ (−9,a−1) σ (−9,a) τ (−1,10).
5. Traverse ℱ from (−1,10) to (−a,a−8); then τ to (−1,a+2).
6. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−5,a+2) σ (−5,a+1) τ (−6,a+1) σ (−6,a+2) τ (−7,a+2) σ (−7,a+1) τ (−8,a+1) σ (−8,a+2) τ (−9,a+2) σ (−9,a+1) τ (−1,1).
7. (−1,1) σ (−11,a−1) τ (−10,a−1) σ (−10,a+2) τ (−1,2) σ (−1,5) τ (−9,a+5).
8. (−9,a+5) σ (−9,a+6) τ (−8,a+6) σ (−8,a+5) τ (−7,a+5) σ (−7,a+6) τ (−6,a+6) σ (−6,a+5) τ (−5,a+5) σ (−5,a+6) τ (−4,a+6) σ (−4,a+5) τ (−3,a+5) σ (−3,a+6) τ (−2,a+6) σ (−2,a+5) τ (−1,a+5) σ (−1,a+6) τ (−a,a−4).
9. Traverse ℬ backwards from (−a,a−4) to (−2,4); then τ to (−9,a+4).
10. (−9,a+4) σ (−9,a+3) τ (−8,a+3) σ (−8,a+4) τ (−7,a+4) σ (−7,a+3) τ (−6,a+3) σ (−6,a+4) τ (−5,a+4) σ (−5,a+3) τ (−4,a+3) σ (−4,a+4) τ (−3,a+4) σ (−3,a+3) τ (−2,a+3) σ (−2,a+4) τ (−1,a+4) σ (−1,a+3) τ (−a,a−7).
11. Traverse 𝒜 backwards from (−a,a−7) to (−2,3); then τ (−10,a+3) σ (−10,a+6) τ (−1,6).
12. Traverse 𝒞 from (−1,6) to (−a,a−3); then τ to (−1,a+7).
13. (−1,a+7) σ (−1,a+8) τ (−2,a+8) σ (−2,a+7) τ (−3,a+7) σ (−3,a+8) τ (−4,a+8) σ (−4,a+7) τ (−5,a+7) σ (−5,a+8) τ (−6,a+8) σ (−6,a+7) τ (−7,a+7) σ (−7,a+8) τ (−8,a+8) σ (−8,a+7) τ (−9,a+7) σ (−9,a+8) τ (−10,a+8) σ (−10,a+7) = q. Stop.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 3, 5, 9, 11, 12.
- Row 1: −a+10,…,−2 (step 1), −a,…,−a+9 (step 2), −1 (step 6/7).
- Row a−1: p and −a,…,−13 (step 1), −9,…,−1 (step 4), −11, −10 (step 7).
- Row a+9: step 2. Row a (nine cells): step 4.
- Rows a+1 and a+2: step 6, plus (−10,a+2) in step 7.
- Rows a+5 and a+6: step 8, plus (−10,a+6) in step 11.
- Rows a+3 and a+4: step 10, plus (−10,a+3) in step 11.
- Rows a+7 and a+8: step 13.
- (−1,2), (−1,5): step 7.

The walk visits all |T| turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a−6 spokes, and m−a−6 ≥ (2m−1)/3 ⟺ a²−3a+83 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 19 (mod 20), a ≥ 19, the construction with R = {m−a,…,m−1} ∪ {x(−1,3), x(−1,4), x(0,0), x(0,1), x(0,4), x(0,5)} and (p,q) = (x(−2,−1), x(0,7)) is a Hamiltonian path of GP(a²+100, k) with m−a−6 ≥ (2m−1)/3 spokes. No small case is excluded: a = 19 (c = 0) is covered by the general argument, where step 1 runs t = 0,1,2, 𝒟 = D_0 and ℱ = F_1.

**Not proved:** the other residue classes of a mod 20 (1, 3, 7, 9, 11, 13, 17). There the rim order of rows, the X(j) parities, the phase table and the patch all change, and I did not treat them.
