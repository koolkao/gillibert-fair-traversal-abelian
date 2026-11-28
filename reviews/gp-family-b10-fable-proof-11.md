# Proof for a ≡ 11 (mod 20): R = row 0, (p, q) = (x(−2,−1), x(1,0))

The claim is proved for every a ≡ 11 (mod 20), a ≥ 11, with no exclusions. Write a = 20c+11, c ≥ 0. The general argument needs c ≥ 1; a = 11 is done by hand in §7. I derived everything by hand and ran no computer check.

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0), since (a−10,a+10) = (a,10)+(−10,a).

The count is a(a−10)+10(a+10) = m.

D is a fundamental domain. Two cells of D differ by (d,j) with |d| ≤ a−1 and |j| ≤ a+9, so d²+j² ≤ 2a²+16a+82 < 4m. A lattice vector u(a,10)+v(−10,a) has norm m(u²+v²), so u²+v² ≤ 2. The candidates are:

- ±(a,10) and ±(a+10,10−a): excluded, since |d| ≥ a.
- ±(a−10,a+10): excluded, since |j| > a+9.
- ±(−10,a): this would need cells (i,j) and (i−10,j+a) with column i−10 tall, so i ≥ 0, which is impossible.

Rows 1,…,a−1 are full. Rows a,…,a+9 are short (i = −10,…,−1).

In D:

- R = row 0.
- x = 0 is (−10,a), so q = (−9,a).
- p = (−2,−1) ≡ (−12,a−1) for c ≥ 1, where column −12 is short.

## 2. σ (inner pairing)

Every inner chain is a single cell (i,0). Between consecutive crossing cells on the inner cycle lie rows 1,…,a−1 of a short column or rows 1,…,a+9 of a tall column, an even number of cells. So σ is well defined:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+8 (tall). In particular, for i ≥ −10: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6), (i,a+7)~(i,a+8).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −11.
- **(σ3)** (i,a+9) ~ (i+10−a,1) for −10 ≤ i ≤ −1.

So (i′,1) has σ-partner (i′−10,a−1) if i′ ≥ −a+10, and (i′+a−10,a+9) if i′ ≤ −a+9.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−10) if j ≥ 10, and to (−10,j+a) if j ≤ 9. From (−1,0) it goes to (−10,a) = 0. Since a ≡ 1 (mod 10), the row order is (stars mark short rows):

a*, a−10,…,1, (a+1)*, a−9,…,2, …, (a+s)*, a+s−10,…,s+1, …, (a+9)*, a−1,…,10, 0.

For s = 0,…,9 and n = 1,…,2c+1:

- X(a+s) = 10s + (2c+1)s·a
- X(a+s−10n) = 10(s+1) + ((2c+1)s+n−1)a

Check: X(0) (s = 9, n = 2c+2) = 100+10(2c+1)a = 100+(a−1)a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+10. Write a full row as j = 10w+r with 1 ≤ r ≤ 10 and 0 ≤ w ≤ 2c; then s = r−1 and n = 2c+1−w. Hence:

- short row a+s: x ≡ i+s (mod 2);
- full row 10w+r: x ≡ i+w+r (mod 2).

## 4. τ (rim pairing)

The only rim run is row 0, so 0 = (−10,a) ~ m−a−1 = (−1,10).

The ends are q = 1 and p = X(a−1)−12+a = 88+(18c+10)a, which is even. The blocks [2,p−1] and [p+1,m−a−2] have even sizes and start at an even and an odd number respectively. Therefore:

> For 2 ≤ x < p, a turn cell with x even is paired with x+1. For p < x ≤ m−a−2, a turn cell with x odd is paired with x+1. p and q are unpaired.

The segment after p is row a−1 for i > −12, followed by all rows 10w+10 with w ≤ 2c−1.

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left.

| row | type |
|---|---|
| 10w+r, 1 ≤ r ≤ 9 | P1 if w+r odd, P0 if w+r even |
| 10w+10, w ≤ 2c−1 | P1 if w even, P0 if w odd |
| row a−1 (w = 2c, r = 10) | (−a) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −14; p = (−12) unpaired; pairs (i,i+1) for i odd, −11 ≤ i ≤ −3; (−1) exits right |
| a+s, s odd | (−10) exits left; pairs (−9,−8), (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+s, s even, s ≥ 2 | pairs (−10,−9), (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| row a | (−10,a) ~ (−1,10); q = (−9,a) unpaired; pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |

Exits:

- (−1,j) ~ (−a,j−10) for exiting rows with j ≥ 11. This includes (−1,a+s) ~ (−a,a+s−10) for s odd.
- (−1,j) ~ (−10,a+j) for j ≤ 9 odd.
- (−1,10) ~ (−10,a).

These are consistent: the row following 10w+r in rim order is 10(w−1)+r, of opposite type. Row s+1 is P1 iff s is even, and is followed by row a+s+1. Row a+s is followed by row 20c+s+1, which is P0 iff s is odd.

## 5. Strips

By (σ1), rows 2,…,a−2 split into 2×a strips whose σ is the vertical rungs. No strip is modified.

- T_{w,r} = rows (10w+r, 10w+r+1), r ∈ {2,4,6,8}, 0 ≤ w ≤ 2c. The lower row is P1 iff w is odd, the upper iff w is even.
- U_w = rows (10w+10, 10w+11), 0 ≤ w ≤ 2c−1. The lower row is P1 iff w is even, the upper iff w is odd.

That is 4(2c+1)+2c = (a−3)/2 strips, and in each the two rows have opposite types.

**Zigzag lemma.** In a strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs between the right exit cell (column −1, P1 row) and the left exit cell (column −a, P0 row).

*Proof.* From the right exit: rung to the P0 row, τ-step left via (−2,−1), rung, τ-step left in the P1 row via (−3,−2), and so on. The walk reaches each odd column in the P1 row. Since a is odd, it ends with the rung in column −a, in the P0 row. ∎

So:

- T_{w,r}: w even runs upper-right to lower-left; w odd runs lower-right to upper-left.
- U_w: w even runs lower-right to upper-left; w odd runs upper-right to lower-left.

**Linking.** Using (−a,j) ~ (−1,j+10):

- T, w even: lower-left of T_{w,r} ~ lower-right of T_{w+1,r}. For w odd: upper-left ~ upper-right.
- U, w even: upper-left of U_w ~ upper-right of U_{w+1}. For w odd: lower-left ~ lower-right.

This gives five strands, each starting and ending with a rung:

- **𝒯_r** (r = 2,4,6,8): T_{0,r},…,T_{2c,r}, from (−1,r+1) to (−a,a+r−11). The τ-partner of the start is (−10,a+r+1); the τ-partner of the end is (−1,a+r−1).
- **𝒰**: U_0,…,U_{2c−1}, from (−1,10) to (−a,a−11). The τ-partner of the start is (−10,a); the τ-partner of the end is (−1,a−1).

**Leftover cells:** row 1, row a−1, and the 100 short-row cells. Count: 2a·(a−3)/2 + 2a + 100 = m−a = |T|.

Row 1 is P1: pairs (i,i+1) for i odd, −a ≤ i ≤ −3; and (−1,1) ~ (−10,a+1).

**Short block lemma.** For s ∈ {1,3,5,7}, the walk from (−1,a+s) is

(−1,a+s) σ (−1,a+s+1) τ (−2,a+s+1) σ (−2,a+s) τ (−3,a+s) σ (−3,a+s+1) τ … σ (−10,a+s).

It covers all 20 cells of rows a+s and a+s+1; then τ goes to (−1,s). This is the zigzag argument with 10 columns.

## 6. The walk from p (c ≥ 1)

1. For t = 0,1,…,(a−13)/2:
   (−12−2t,a−1) σ (−2−2t,1) τ (−3−2t,1) σ (−13−2t,a−1), followed by τ to (−14−2t,a−1) when t < (a−13)/2.
   This is valid because the row-1 columns are ≥ −a+10, so (σ2) applies; −3−2t is odd; and −14−2t is even and ≥ −a+1. It ends at (−a,a−1); then τ to (−1,a+9).
2. (−1,a+9) σ (−a+9,1) τ (−a+8,1) σ (−2,a+9) τ (−3,a+9) σ (−a+7,1) τ (−a+6,1) σ (−4,a+9) τ (−5,a+9) σ (−a+5,1) τ (−a+4,1) σ (−6,a+9) τ (−7,a+9) σ (−a+3,1) τ (−a+2,1) σ (−8,a+9) τ (−9,a+9) σ (−a+1,1) τ (−a,1) σ (−10,a+9) τ (−1,9).
3. Traverse 𝒯_8 from (−1,9) to (−a,a−3); τ to (−1,a+7); short block s = 7, ending at (−10,a+7); τ to (−1,7).
4. Traverse 𝒯_6 to (−a,a−5); τ to (−1,a+5); short block s = 5; τ to (−1,5).
5. Traverse 𝒯_4 to (−a,a−7); τ to (−1,a+3); short block s = 3; τ to (−1,3).
6. Traverse 𝒯_2 to (−a,a−9); τ to (−1,a+1); short block s = 1, ending at (−10,a+1); τ to (−1,1).
7. (−1,1) σ (−11,a−1) τ (−10,a−1) σ (−10,a) τ (−1,10).
8. Traverse 𝒰 from (−1,10) to (−a,a−11); τ to (−1,a−1).
9. (−1,a−1) σ (−1,a) τ (−2,a) σ (−2,a−1) τ (−3,a−1) σ (−3,a) τ (−4,a) σ (−4,a−1) τ (−5,a−1) σ (−5,a) τ (−6,a) σ (−6,a−1) τ (−7,a−1) σ (−7,a) τ (−8,a) σ (−8,a−1) τ (−9,a−1) σ (−9,a) = q. Stop.

σ and τ alternate throughout: every strand and short block starts and ends with a σ-rung and is entered and left by τ.

**Coverage.**

- Strands: steps 3, 4, 5, 6, 8.
- Rows a+1,…,a+8: steps 3–6.
- Row a+9: step 2.
- Row 1: −a+10,…,−2 (step 1), −a,…,−a+9 (step 2), −1 (step 6/7).
- Row a−1: −a,…,−12 (step 1), −11 and −10 (step 7), −9,…,−1 (step 9).
- Row a: −10 (step 7), −9,…,−1 (step 9).

The walk visits all m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

## 7. The case a = 11 (c = 0, m = 221, k = 21)

Here column −12 does not exist, and p = (−12,10)+(a,10) = (−1,20), with x = 198. Sections 1–5 hold with these changes:

- 𝒰 is empty.
- Row 10 lies entirely after p and is P1: pairs (−11,−10),…,(−3,−2), and (−1,10) ~ (−10,11).
- Row 20: (−10,20) ~ (−1,9); pairs (−9,−8),…,(−3,−2); p = (−1,20) unpaired.
- (−11,10) ~ (−1,1) by (σ2); (i,20) ~ (i−1,1) by (σ3).

The walk:

1. p = (−1,20) σ (−2,1) τ (−3,1) σ (−2,20) τ (−3,20) σ (−4,1) τ (−5,1) σ (−4,20) τ (−5,20) σ (−6,1) τ (−7,1) σ (−6,20) τ (−7,20) σ (−8,1) τ (−9,1) σ (−8,20) τ (−9,20) σ (−10,1) τ (−11,1) σ (−10,20) τ (−1,9).
2. Steps 3–6 of §6 verbatim, with 𝒯_r = T_{0,r}, ending at (−1,1).
3. (−1,1) σ (−11,10) τ (−10,10) σ (−10,11) τ (−1,10) σ (−1,11) τ (−2,11) σ (−2,10) τ (−3,10) σ (−3,11) τ (−4,11) σ (−4,10) τ (−5,10) σ (−5,11) τ (−6,11) σ (−6,10) τ (−7,10) σ (−7,11) τ (−8,11) σ (−8,10) τ (−9,10) σ (−9,11) = q.

Coverage: rows 1 and 20 in step 1 (plus (−1,1) in step 2); rows 2–9 and 12–19 in step 2; rows 10 and 11 in step 3. All 210 turn cells are visited.

**Spoke count.** The path uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+101 ≥ 0, which always holds. ∎

## 8. What is and is not proved

**Proved:** for every a ≡ 11 (mod 20), a ≥ 11, with m = a²+100 and 10k ≡ −a, the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,−1), x(1,0)) is a Hamiltonian path of GP(m,k) with m−a ≥ (2m−1)/3 spokes. No small case is excluded: a ≥ 31 is covered by §§1–6 and a = 11 by §7.

**Taken from your statement, not re-proved:** that the edge set has all degrees 2 except at O_p and O_q, and that being a Hamiltonian path is equivalent to the alternating σ/τ walk from p visiting every turn cell and stopping at q.

**Not proved:** the other residue classes of a mod 20 (1, 3, 7, 9, 13, 17, 19). There the rim order of rows, the X(j) parities, the phase table and the positions of p and q all change, and I did not treat them.
