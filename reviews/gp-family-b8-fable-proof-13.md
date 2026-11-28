# Proof for a ≡ 13 (mod 16), all a ≥ 13 (no exclusions)

Write a = 16c+13 with c ≥ 0. This was derived by hand with no computer run; I spot-checked several formulas numerically at a = 13 (m = 233, k = 144).

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m, since x(a,8) = a+8k = 0 and x(−8,a) = −8+ak = −8−8k² = 0. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m. D is a fundamental domain: lattice norms are m(u²+v²), and two cells of D differ by (d,j) with |d| < a, |j| ≤ a+7.

- u²+v² ≥ 4 is too long, since 4m > a²+(a+7)².
- ±(a,8) and ±(a+8,8−a) have |d| ≥ a.
- ±(a−8,a+8) has |j| > a+7.
- ±(−8,a) would need a cell in row ≥ a of a column ≤ −9.

Rows 1,…,a−1 are full. Rows a,…,a+7 are short (i = −8,…,−1).

R is row 0. The ends are p = (−2,5) and q = x(1,2) = (−7,a+2), since (1,2)+(−8,a) = (−7,a+2).

## 2. σ (inner pairing)

Every R-chain is a single cell (i,0): above it is (i,1), below it is the top of another column. The gaps (rows 2..a−2, or 2..a+6) have even size, so:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall). In particular, for i ≥ −8: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6).
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9.
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−8) if j ≥ 8, and to (−8,j+a) if j ≤ 7. Also x = 0 is (−8,a). Since a ≡ 5 (mod 8), the row order is (stars mark short rows):

a*, a−8,…,5, (a+5)*, a−3,…,2, (a+2)*, a−6,…,7, (a+7)*, a−1,…,4, (a+4)*, a−4,…,1, (a+1)*, a−7,…,6, (a+6)*, a−2,…,3, (a+3)*, a−5,…,8, 0.

The groups after a, a+2, a+1, a+3 have 2c+1 full rows; those after a+5, a+7, a+4, a+6 have 2c+2. With N(j) the number of full rows before row j:

| short row | a | a+5 | a+2 | a+7 | a+4 | a+1 | a+6 | a+3 |
|---|---|---|---|---|---|---|---|---|
| X | 0 | 8+(2c+1)a | 16+(4c+3)a | 24+(6c+4)a | 32+(8c+6)a | 40+(10c+8)a | 48+(12c+9)a | 56+(14c+11)a |
| N parity | even | odd | odd | even | even | even | odd | odd |

The n-th full row after short row a+s is j = a+s−8n, with X(j) = X(a+s)+8+(n−1)a. Check: X(0) = 64+(16c+12)a = m−a.

A short-row cell has x = X(j)+i+8; a full-row cell has x = X(j)+i+a. Hence:

- short rows: x ≡ N+i (mod 2);
- full rows: x ≡ N(a+s)+n+i (mod 2).

Write a full row as j = 8w+r with 1 ≤ r ≤ 8. Then n ≡ w for r ∈ {1,2,3,4} and n ≡ w+1 for r ∈ {5,6,7,8}.

## 4. τ (rim pairing)

The only run is row 0, with neighbours m−a−1 = (−1,8) and 0 = (−8,a). So (−1,8) ~ (−8,a).

The ends are p = X(5)+a−2 = 6+(2c+1)a (odd) and q = X(a+2)+1 = 17+(4c+3)a (even), with p < q. The blocks [1,p−1], [p+1,q−1], [q+1,m−a−2] have even sizes, and their first elements are odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next cell in rim order, and one with x even with the previous one. For p < x < q the rule is reversed. p and q are unpaired.

The reversed segment consists of (−1,5), row a+5, all rows ≡ 2 (mod 8), and (−8,a+2).

Call a full row **type P1** if its pairs are (i,i+1) with i odd, −a ≤ i ≤ −3, so (−1,j) exits right. Call it **type P0** if its pairs have i even, −a+1 ≤ i ≤ −2, so (−a,j) exits left. From §3 and the phase rule:

| row 8w+r | type |
|---|---|
| r ∈ {1,2,4}, 0 ≤ w ≤ 2c+1; r ∈ {7,8}, 0 ≤ w ≤ 2c | P1 if w even, P0 if w odd |
| r = 3, 0 ≤ w ≤ 2c+1; r ∈ {5,6}, 0 ≤ w ≤ 2c | P0 if w even, P1 if w odd |
| row 5 | (−a,5) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −4; p unpaired; (−1,5) exits right |
| a, a+1, a+4, a+5, a+7 | (−8) exits left; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+3, a+6 | pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+2 | (−8) exits left; q = (−7) unpaired; pairs (−6,−5), (−4,−3), (−2,−1) |

For r = 2 the reversal and the odd N(a+5) cancel.

Exits:

- (−1,j) exits right to (−a,j−8) for j ≥ 9, and to (−8,a+j) for j ∈ {1,2,4,5,7}.
- (−1,8) ~ (−8,a), across row 0.
- (−a,j) exits left to (−1,j+8).

These are consistent at the top: rows a−8, a−7, a−4, a−3, a−1 are P0 and rows a−6, a−5, a−2 are P1, matching which short rows have a right exit.

## 5. Strips

Define the 2×a strips, with σ equal to the vertical rungs (σ1):

- A_w = rows (8w+2, 8w+3), 0 ≤ w ≤ 2c+1;
- B_w = rows (8w+4, 8w+5), 0 ≤ w ≤ 2c;
- C_w = rows (8w+6, 8w+7), 0 ≤ w ≤ 2c;
- E_w = rows (8w+8, 8w+9), 0 ≤ w ≤ 2c.

They cover rows 2,…,a−2. By the table the two rows of every strip have opposite type (for E_w, row 8w+9 is r = 1 with index w+1).

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (−1, P1 row) to the left exit cell (−a, P0 row).

*Proof.* Starting at the right exit, the walk alternates rung, step left in the other row, rung, step left, using P0 pairs (i,i+1) with i even and P1 pairs with i odd. Since a is odd, it arrives at (−a, P1 row) by τ and ends with a rung at (−a, P0 row). ∎

Orientations:

- A_w, B_w, E_w, w even: lower-right to upper-left. For w odd: upper-right to lower-left.
- C_w, w even: upper-right to lower-left. For w odd: lower-right to upper-left.

**Modified strip B_0′** (rows 4,5, columns −a,…,−2): p σ (−2,4) τ (−3,4) σ (−3,5) τ (−4,5) σ (−4,4) … ending with a rung at (−a,5), which exits left. This is the same argument on the surviving columns; (−1,4) and (−1,5) are left over.

**Linking.** Using (−a,j) ~ (−1,j+8): in each family the left exit of strip w is τ-paired with the right exit of strip w+1. For even w the upper-left (lower-left for C) meets the upper-right (lower-right for C) of strip w+1, which is where an odd strip has its right exit; for odd w likewise with upper and lower swapped.

This gives four strands, each starting and ending with a rung:

- **𝒜**: (−1,2), A_0, …, A_{2c+1}, ending at (−a,a−3). The τ-partners of its two endpoints are (−8,a+2) and (−1,a+5).
- **ℬ**: p, B_0′, B_1, …, B_{2c}, ending at (−a,a−8), whose τ-partner is (−1,a).
- **𝒞**: (−1,7), C_0, …, C_{2c}, ending at (−a,a−7). The τ-partners are (−8,a+7) and (−1,a+1).
- **ℰ**: (−1,8), E_0, …, E_{2c}, ending at (−a,a−4). The τ-partners are (−8,a) and (−1,a+4).

For c = 0 the formulas still hold (ℬ = B_0′, and so on).

**Leftover cells:** row 1, row a−1, the 64 short-row cells, (−1,4), (−1,5).

Count: (2c+2)2a + 3(2c+1)2a − 2 + 2a + 64 + 2 = (a−3)a + 2a + 64 = m−a = |T|.

Leftover τ-pairs (beyond the short-row table):

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−8,a+1).
- Row a−1 (P0): (i,i+1) for i even; (−a,a−1) ~ (−1,a+7).
- (−1,4) ~ (−8,a+4) and (−1,5) ~ (−8,a+5).

## 6. The walk from p

1. Traverse ℬ from p to (−a,a−8); then τ to (−1,a).
2. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−7,a) σ (−7,a−1) τ (−8,a−1) σ (−8,a) τ (−1,8).
3. Traverse ℰ from (−1,8) to (−a,a−4); then τ to (−1,a+4).
4. (−1,a+4) σ (−1,a+3) τ (−2,a+3) σ (−2,a+4) τ (−3,a+4) σ (−3,a+3) τ (−4,a+3) σ (−4,a+4) τ (−5,a+4) σ (−5,a+3) τ (−6,a+3) σ (−6,a+4) τ (−7,a+4) σ (−7,a+3) τ (−8,a+3) σ (−8,a+4) τ (−1,4).
5. (−1,4) σ (−1,5) τ (−8,a+5) σ (−8,a+6) τ (−7,a+6) σ (−7,a+5) τ (−6,a+5) σ (−6,a+6) τ (−5,a+6) σ (−5,a+5) τ (−4,a+5) σ (−4,a+6) τ (−3,a+6) σ (−3,a+5) τ (−2,a+5) σ (−2,a+6) τ (−1,a+6) σ (−1,a+5) τ (−a,a−3).
6. Traverse 𝒜 backwards from (−a,a−3) to (−1,2); then τ to (−8,a+2).
7. (−8,a+2) σ (−8,a+1) τ (−1,1).
8. For t = 0,1,…,(a−11)/2:
   (−1−2t,1) σ (−9−2t,a−1) τ (−10−2t,a−1) σ (−2−2t,1) τ (−3−2t,1).
   This is valid because the row-1 columns are ≥ −a+8 and the row-(a−1) columns are ≤ −9, so (σ2) applies; −10−2t is even and ≥ −a+1; −3−2t is odd and ≥ −a+8. It ends at (−a+8,1).
9. (−a+8,1) σ (−a,a−1) τ (−1,a+7) σ (−a+7,1) τ (−a+6,1) σ (−2,a+7) τ (−3,a+7) σ (−a+5,1) τ (−a+4,1) σ (−4,a+7) τ (−5,a+7) σ (−a+3,1) τ (−a+2,1) σ (−6,a+7) τ (−7,a+7) σ (−a+1,1) τ (−a,1) σ (−8,a+7) τ (−1,7).
10. Traverse 𝒞 from (−1,7) to (−a,a−7); then τ to (−1,a+1).
11. (−1,a+1) σ (−1,a+2) τ (−2,a+2) σ (−2,a+1) τ (−3,a+1) σ (−3,a+2) τ (−4,a+2) σ (−4,a+1) τ (−5,a+1) σ (−5,a+2) τ (−6,a+2) σ (−6,a+1) τ (−7,a+1) σ (−7,a+2) = q. Stop, since q has no τ-partner.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 1, 3, 6, 10.
- Row a, and row a−1 for i ≥ −8: step 2.
- Rows a+3 and a+4: step 4.
- (−1,4), (−1,5), rows a+5 and a+6: step 5.
- Rows a+1 and a+2: column −8 (step 7), columns −7,…,−1 (step 11).
- Row 1: −a+9,…,−1 (step 8), −a,…,−a+8 (steps 8–9).
- Row a−1 for i ≤ −9: −a+1,…,−9 (step 8), −a (step 9).
- Row a+7: step 9.

The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+65 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 13 (mod 16) (a = 13, 29, 45, …), with m = a²+64 and k = −a·8⁻¹ mod m, the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,5), x(1,2)) is a single Hamiltonian path of GP(m,k) with m−a ≥ (2m−1)/3 spokes. No small case is excluded: step 8 needs a ≥ 11, and a = 13 (c = 0) is covered by the general argument.

**Not proved:** the other residue classes of a mod 16. There the rim order of rows, the group lengths, the N parities and the phase table all change, and I did not treat them. I also took as given your statement that the edge set has degree 2 everywhere except O_p, O_q; the parity check in §4 is the only part of it I re-derived.
