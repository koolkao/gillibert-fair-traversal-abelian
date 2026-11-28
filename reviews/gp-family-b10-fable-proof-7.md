# Proof for a ≡ 7 (mod 20), a ≥ 27 (a = 7 excluded)

Write a = 20c+7 with c ≥ 1. The case a = 7 (c = 0) is excluded: the domain below needs a ≥ 10, and a = 7 rests on your computer check. Everything was derived by hand; I ran no computer check.

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0).

The count is a(a−10)+10(a+10) = m.

D is a fundamental domain. Two cells of D differ by (d,j) with |d| ≤ a−1 and |j| ≤ a+9, so the norm is at most 2a²+16a+82 < 4m. Lattice norms are m(u²+v²), so only u²+v² ∈ {1,2} is possible. Of ±(a,10), ±(−10,a), ±(a−10,a+10), ±(a+10,10−a), only ±(−10,a) fits the bounds. That would need a cell in a row ≥ a (so column ≥ −10) and another in a column ≥ 0, which is impossible.

Rows 1,…,a−1 are full. Rows a,…,a+9 are short (i = −10,…,−1). R = row 0, p = (−2,2), q = (−1,1).

## 2. σ (inner pairing)

Each R cell (i,0) is a single-cell chain. Its neighbours are (i,1) and, below it, (i−10,a−1) if i ≥ −a+10, or (i+a−10,a+9) if i ≤ −a+9. The remaining gaps are rows 2..a−2 (short columns) and 2..a+8 (tall columns), both of even size. Hence:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+8 (tall). In particular, for i ≥ −10: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6), (i,a+7)~(i,a+8).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −11.
- **(σ3)** (−10+s,a+9) ~ (−a+s,1) for s = 0,…,9.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−10) if j ≥ 10, and to (−10,j+a) if j ≤ 9. Also x = 0 is (−10,a). Since a ≡ 7 (mod 10), the row order is (stars mark short rows):

a*, a−10,…,7, (a+7)*, a−3,…,4, (a+4)*, a−6,…,1, (a+1)*, a−9,…,8, (a+8)*, a−2,…,5, (a+5)*, a−5,…,2, (a+2)*, a−8,…,9, (a+9)*, a−1,…,6, (a+6)*, a−4,…,3, (a+3)*, a−7,…,10, 0.

For t = 0,…,9 put s_t = 7t mod 10 and e_t = ⌊7t/10⌋, so (e_t) = 0,0,1,2,2,3,4,4,5,6. The short row a+s_t is followed by N_t full rows a+s_t−10n, where N_t = 2c for t ∈ {0,3,6} and N_t = 2c+1 otherwise. Then, for n = 1,…,N_t:

- X(a+s_t) = 10t + (2ct+e_t)a
- X(a+s_t−10n) = 10(t+1) + (2ct+e_t+n−1)a

Check: X(0) = 100+(18c+6+2c)a = 100+(a−1)a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+10. Write a full row as j = 10w+r with 1 ≤ r ≤ 10. Then n = 2c+1−w for r ≤ 6 and n = 2c−w for r ≥ 7 (for r = 10, n = 2c−1−w). Working out e_t+n mod 2:

- full rows with r ∈ {1,2,3,7,8,9,10}: x ≡ i+w (mod 2);
- full rows with r ∈ {4,5,6}: x ≡ i+w+1;
- short rows a+s: x ≡ i for s ∈ {0,1,2,3,7,8,9}, and x ≡ i+1 for s ∈ {4,5,6}.

## 4. τ (rim pairing)

The only run is row 0, joining m−a−1 = (−1,10) to 0 = (−10,a).

The ends are q = X(1)+a−1 = 29+(6c+2)a (odd) and p = 2q = 58+(12c+4)a (even), so q < p. The blocks [1,q−1], [q+1,p−1], [p+1,m−a−2] have even sizes. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For q < x < p the rule is reversed. p and q are unpaired.

The reversed segment consists of row a+1, all rows ≡ 8 (mod 10), row a+8, all rows ≡ 5 (mod 10), row a+5, rows ≡ 2 (mod 10) with j ≥ 12, and row 2 for i ≤ −3.

Types of rows:

- **P1** (full): pairs (i,i+1) with i odd, i.e. (−a,−a+1),…,(−3,−2); (−1,j) exits right.
- **P0** (full): (−a,j) exits left; pairs (i,i+1) with i even, up to (−2,−1).
- **S1** (short): (−10) exits left; pairs (−9,−8),(−7,−6),(−5,−4),(−3,−2); (−1) exits right.
- **S0** (short): pairs (−10,−9),…,(−2,−1).

| row | type |
|---|---|
| 10w+r, r ∈ {1,3,5,7,9,10} | P1 if w even, P0 if w odd |
| 10w+r, r ∈ {4,6,8}; r = 2 with w ≥ 1 | P0 if w even, P1 if w odd |
| row 2 | (−a,2) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −4; p unpaired; (−1,2) exits right |
| row 1 | P1, but q = (−1,1) is unpaired |
| a, a+2, a+3, a+5, a+7, a+9 | S1 |
| a+1, a+4, a+6, a+8 | S0 |

The rows r ∈ {5,8}, r = 2 (w ≥ 1) and a+1, a+5, a+8 are the reversed ones; the table already includes the flip.

Exits:

- (−1,j) exits right to (−a,j−10) for j ≥ 11 (including short rows), and to (−10,a+j) for 1 ≤ j ≤ 9.
- (−1,10) ~ (−10,a), across row 0.
- (−a,j) exits left to (−1,j+10).

These are consistent. The S1 rows send (−1,a+s) to rows a−10, a−8, a−7, a−5, a−3, a−1, all of type P0. Their cells (−10,a+s) receive from rows 10, 2, 3, 5, 7, 9, whose (−1) cells exit right.

## 5. Strips

Define the 2×a strips, with σ equal to the vertical rungs (σ1):

- S_{w,r} = rows (10w+r, 10w+r+1) for r ∈ {2,4,6,8}; 0 ≤ w ≤ 2c if r ∈ {2,4}, and 0 ≤ w ≤ 2c−1 if r ∈ {6,8};
- T_w = rows (10w+10, 10w+11), 0 ≤ w ≤ 2c−1.

All these rows are ≤ a−2. By the table the two rows of each strip have opposite type:

- S_{w,r}: lower P0 and upper P1 for w even; the opposite for w odd.
- T_w: lower P1 and upper P0 for w even; the opposite for w odd.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row).

*Proof.* From the right exit the walk alternates rung, step left in the other row. It uses the pairs (−2,−1), (−4,−3), … of the P0 row and (−3,−2), (−5,−4), … of the P1 row. It arrives at odd columns in the P1 row. Since a is odd, it reaches (−a, P1 row) and ends on a rung at (−a, P0 row). ∎

**Modified strip S_{0,2}′** (rows 2,3, columns −a,…,−2): p σ (−2,3) τ (−3,3) σ (−3,2) τ (−4,2) σ (−4,3) … ending at (−a,2), which exits left. This is the same argument on a−1 columns. The cells (−1,2), (−1,3) are left over.

**Block lemma.** Take ten tall columns with a row of type S1 and a row with pairs (−10,−9),…,(−2,−1), joined by rungs in all ten columns. The walk from (−1, S1 row) passes through all 20 cells and ends, after a rung, at (−10, S1 row). The proof is the same zigzag.

**Linking.** Use (−a,j) ~ (−1,j+10). For w even the left exit of S_{w,r} is its lower row, and it goes to the lower-right of S_{w+1,r}, which is a right exit. For w odd it is upper-left to upper-right. For T_w: w even gives upper-left to upper-right, w odd gives lower-left to lower-right.

This gives five strands:

- **𝒫**: p, S_{0,2}′, S_{1,2}, …, S_{2c,2}, ending at (−a,a−5), whose τ-partner is (−1,a+5).
- **𝒬₄**: (−1,5), S_{0,4}, …, S_{2c,4}, ending at (−a,a−3) ~ (−1,a+7). Its start has τ-partner (−10,a+5).
- **𝒬₆**: (−1,7), S_{0,6}, …, S_{2c−1,6}, ending at (−a,a−10) ~ (−1,a). Its start has τ-partner (−10,a+7).
- **𝒬₈**: (−1,9), S_{0,8}, …, S_{2c−1,8}, ending at (−a,a−8) ~ (−1,a+2). Its start has τ-partner (−10,a+9).
- **𝒯**: (−1,10), T_0, …, T_{2c−1}, ending at (−a,a−7) ~ (−1,a+3). Its start has τ-partner (−10,a).

**Leftover cells:** row 1, row a−1, the 100 short-row cells, and (−1,2), (−1,3).

Count: strands 2a(10c+2)−2 = a(a−3)−2; leftover 2a+102. Total a²−a+100 = m−a = |T|.

Leftover τ-pairs:

- Row 1: (i,i+1) for i odd, −a ≤ i ≤ −3; q unpaired.
- Row a−1 (w = 2c, r = 6, P0): (i,i+1) for i even, −a+1 ≤ i ≤ −2; (−a,a−1) ~ (−1,a+9).
- (−1,2) ~ (−10,a+2) and (−1,3) ~ (−10,a+3).
- Short rows as in the table.

## 6. The walk from p

1. Traverse 𝒫 from p to (−a,a−5); then τ to (−1,a+5).
2. Block rows (a+5, a+6): from (−1,a+5) to (−10,a+5); then τ to (−1,5).
3. Traverse 𝒬₄ from (−1,5) to (−a,a−3); then τ to (−1,a+7).
4. Block rows (a+7, a+8): from (−1,a+7) to (−10,a+7); then τ to (−1,7).
5. Traverse 𝒬₆ from (−1,7) to (−a,a−10); then τ to (−1,a).
6. Block rows (a, a−1) in columns −10,…,−1. Row a−1 is P0, so its pairs there are (−10,−9),…,(−2,−1), and the rungs are (i,a−1)~(i,a). From (−1,a) to (−10,a); then τ to (−1,10).
7. Traverse 𝒯 from (−1,10) to (−a,a−7); then τ to (−1,a+3).
8. Block rows (a+3, a+4): from (−1,a+3) to (−10,a+3); then τ to (−1,3).
9. (−1,3) σ (−1,2) τ (−10,a+2).
10. Block rows (a+2, a+1) traversed backwards: from (−10,a+2) to (−1,a+2); then τ to (−a,a−8).
11. Traverse 𝒬₈ backwards from (−a,a−8) to (−1,9); then τ to (−10,a+9).
12. (−10,a+9) σ (−a,1) τ (−a+1,1) σ (−9,a+9) τ (−8,a+9) σ (−a+2,1) τ (−a+3,1) σ (−7,a+9) τ (−6,a+9) σ (−a+4,1) τ (−a+5,1) σ (−5,a+9) τ (−4,a+9) σ (−a+6,1) τ (−a+7,1) σ (−3,a+9) τ (−2,a+9) σ (−a+8,1) τ (−a+9,1) σ (−1,a+9) τ (−a,a−1) σ (−a+10,1).
   The σ steps are (σ3) with s = 0,…,9 and finally (σ2) with i = −a.
13. For t = 0,1,…,(a−13)/2:
    (−a+10+2t,1) τ (−a+11+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+12+2t,1).
    This is valid because −a+10+2t is odd and ≤ −3, −a+1+2t is even, and both row-(a−1) columns are ≤ −11, so (σ2) applies. The last σ lands on (−1,1) = q, which has no τ-partner. Stop.

σ and τ alternate throughout: every strand and block starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 1, 3, 5, 7, 11.
- Short rows: a+5, a+6 (step 2); a+7, a+8 (step 4); a (step 6); a+3, a+4 (step 8); a+1, a+2 (step 10); a+9 (step 12).
- Row a−1: −10,…,−1 (step 6), −a (step 12), −a+1,…,−11 (step 13).
- Row 1: −a,…,−a+9 (step 12), −a+10,…,−1 (step 13).
- (−1,2), (−1,3): step 9.

The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+101 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 7 (mod 20) with a ≥ 27, the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,2), x(−1,1)) is a Hamiltonian path of GP(a²+100, k) with m−a ≥ (2m−1)/3 spokes. The condition gcd(a,10) = 1 is automatic in this class.

**Not proved here:**

- a = 7. The domain needs a ≥ 10, and c ≥ 1 is used for the type of row a−5. This case rests on your computer verification.
- The other residue classes of a mod 20. The rim order, parities and phase table all change there.
