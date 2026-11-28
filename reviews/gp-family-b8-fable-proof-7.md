# Proof for a ≡ 7 (mod 16), a ≥ 23 (a = 7 excluded)

Write a = 16c+7 with c ≥ 1. I derived this by hand with no computer check on my side. The case a = 7 (c = 0) is excluded because the domain below needs a ≥ 8; it is covered only by your computation.

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m. D is a fundamental domain:

- Two cells of D differ by (d,j) with |d| < a and |j| ≤ a+7, so its norm is < 5m, and a lattice vector u(a,8)+v(−8,a) of that norm has u²+v² ≤ 4.
- Of those, (a,8) has |d| = a, (a−8,a+8) has j = a+8, (a+8,8−a) has d > a, and (2a,16), (−16,2a) are too large. Only ±(−8,a) survives.
- Cells (i,j) and (i−8,j+a) cannot both lie in D: row j+a ≥ a forces column i−8 ≥ −8, so i ≥ 0.

Rows 1,…,a−1 are full. Rows a,…,a+7 are short (i = −8,…,−1).

R = row 0. The ends are p = (−2,4) and q = x(1,2) = (−7,a+2), since (1,2)+(−8,a) = (−7,a+2).

## 2. σ (inner pairing)

Each inner chain is a single cell (i,0). Between consecutive crossings lie a−1 cells (short column) or a+7 cells (tall column), both even, so σ is well defined:

- **(σ1)** (i,2u) ~ (i,2u+1) for u ≥ 1 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall). In particular, for i ≥ −8: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6).
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9.
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−8) if j ≥ 8, and to (−8,j+a) if j ≤ 7. Also x = 0 is (−8,a). Since a ≡ 7 (mod 8), the row order is (stars mark short rows):

a*, a−8,…,7, (a+7)*, a−1,…,6, (a+6)*, a−2,…,5, (a+5)*, a−3,…,4, (a+4)*, a−4,…,3, (a+3)*, a−5,…,2, (a+2)*, a−6,…,1, (a+1)*, a−7,…,8, 0.

Call these groups s = 0,…,7. Group s opens with the short row a (s = 0) or a+8−s (s ≥ 1), followed by the full rows a−s−8n, where:

- s = 0: n = 1,…,2c;
- 1 ≤ s ≤ 6: n = 0,…,2c;
- s = 7: n = 0,…,2c−1.

Group starts: G_0 = 0 and G_s = 8+2ca+(s−1)(8+(2c+1)a) for s ≥ 1.

- Short row of group s: x = G_s+i+8.
- Full row a−s−8n: x = G_s+8+n′a+i+a, with n′ = n−1 for s = 0 and n′ = n for s ≥ 1.

Check: X(0) = G_7+8+2ca = 64+(16c+6)a = m−a.

Parities: G_0 is even and G_s ≡ s−1 (mod 2). Write a full row as j = 8w+r with 0 ≤ r ≤ 7, so r = 7−s and w = 2c−n. Then:

- full rows: x ≡ i+w+r+1 (mod 2);
- row a: x ≡ i; row a+u for 1 ≤ u ≤ 7: x ≡ i+u+1.

## 4. τ (rim pairing)

The only rim run is row 0, joined to x = m−a−1 = (−1,8) and x = 0 = (−8,a). The other turn cells 1,…,m−a−2, minus p and q, are paired consecutively.

- p = (−2,4) lies in group 3 (n = 2c): x_p = 30+(8c+3)a, odd.
- q = (−7,a+2) lies in group 6: x_q = 49+(12c+5)a, even.
- Check: 8(x_q−x_p) = 152+2a²+2a ≡ 24+2a = 8(3−2k) (mod m), which matches x(1,2)−x(−2,4) = 3−2k.

So p < q, and the blocks [1,p−1], [p+1,q−1], [q+1,m−a−2] have even sizes with first elements odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For p < x < q the rule is reversed. p and q are unpaired.

This also covers the pair (m−a−1, 0), since m−a−1 is odd.

The reversed segment consists of (−1,4), row a+4, all rows ≡ 3 (mod 8), row a+3, all rows ≡ 2 (mod 8), and (−8,a+2).

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left.

| row | type |
|---|---|
| 8w+r, r ∈ {0,4,6} (except row 4) | P1 if w odd, P0 if w even |
| 8w+r, r ∈ {1,5,7} | P1 if w even, P0 if w odd |
| 8w+2 | P1 if w even, P0 if w odd |
| 8w+3 | P1 if w odd, P0 if w even |
| row 4 | (−a,4) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −4; p unpaired; (−1,4) exits right |
| a, a+1, a+4, a+5, a+7 | (−8) exits left; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+3, a+6 | pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+2 | (−8) exits left; q unpaired; pairs (−6,−5), (−4,−3), (−2,−1) |

Exits:

- (−1,j) exits right to (−a,j−8) for j ≥ 9, and to (−8,a+j) for 1 ≤ j ≤ 7.
- (−1,8) ~ (−8,a), across row 0.
- (−a,j) exits left to (−1,j+8).

Each right exit lands on a left-exiting cell: same r with w of opposite parity, and the short-row cases are checked individually against the table.

## 5. Strips

By (σ1), rows 2,…,a−2 = 16c+5 split into 2×a strips whose σ is the vertical rungs:

- S2_w = rows (8w+2, 8w+3), 0 ≤ w ≤ 2c;
- S4_w = rows (8w+4, 8w+5), 0 ≤ w ≤ 2c;
- S6_w = rows (8w+6, 8w+7), 0 ≤ w ≤ 2c−1;
- S0_w = rows (8w, 8w+1), 1 ≤ w ≤ 2c.

That is 8c+2 = (a−3)/2 strips. By the table the two rows of every strip have opposite types.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row).

*Proof.* Starting at the right exit, the walk alternates rung, step left in the other row, rung, step left, and so on. The steps are the pairs (i,i+1) with i even in the P0 row and i odd in the P1 row. Since a is odd it ends on a rung in column −a, in the P0 row. ∎

**Modified strip S4_0′** (rows 4,5, columns −a,…,−2): p σ (−2,5) τ (−3,5) σ (−3,4) τ (−4,4) σ (−4,5) τ (−5,5) … ending with (−a,5) σ (−a,4), which exits left. The cells (−1,4) σ (−1,5) are left over.

**Linking.** The left exit (−a,j) of a strip is τ-paired with (−1,j+8), which is the right exit of the next strip of the same family (same r, w+1, so P1). This gives four strands, each starting and ending with a rung:

- **𝒮2**: from (−1,2) through S2_0,…,S2_{2c}, ending at (−a,a−4), whose τ-partner is (−1,a+4). The start (−1,2) has τ-partner (−8,a+2).
- **ℬ**: p, S4_0′, S4_1,…,S4_{2c}, ending at (−a,a−3), whose τ-partner is (−1,a+5).
- **𝒮6**: from (−1,7) through S6_0,…,S6_{2c−1}, ending at (−a,a−8), whose τ-partner is (−1,a). The start has τ-partner (−8,a+7).
- **𝒮0**: from (−1,8) through S0_1,…,S0_{2c}, ending at (−a,a−7), whose τ-partner is (−1,a+1). The start has τ-partner (−8,a).

The end rows follow from the table: a−4 = 8·2c+3, a−3 = 8·2c+4 and a−7 = 8·2c are P0 with w even, and a−8 = 8(2c−1)+7 is P0 with w odd.

**Leftover cells:**

- row 1;
- row a−1;
- the 64 short-row cells;
- (−1,4), (−1,5).

Count: (8c+2)·2a − 2 + a + a + 64 + 2 = a²−a+64 = m−a = |T|.

Leftover τ-pairs:

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−8,a+1).
- Row a−1 (r = 6, w = 2c, P0): (i,i+1) for i even, −a+1 ≤ i ≤ −2; (−a,a−1) ~ (−1,a+7).
- (−1,4) ~ (−8,a+4) and (−1,5) ~ (−8,a+5).

## 6. The walk from p

1. Traverse ℬ from p to (−a,a−3); then τ to (−1,a+5).
2. (−1,a+5) σ (−1,a+6) τ (−2,a+6) σ (−2,a+5) τ (−3,a+5) σ (−3,a+6) τ (−4,a+6) σ (−4,a+5) τ (−5,a+5) σ (−5,a+6) τ (−6,a+6) σ (−6,a+5) τ (−7,a+5) σ (−7,a+6) τ (−8,a+6) σ (−8,a+5) τ (−1,5) σ (−1,4) τ (−8,a+4) σ (−8,a+3).
3. τ (−7,a+3) σ (−7,a+4) τ (−6,a+4) σ (−6,a+3) τ (−5,a+3) σ (−5,a+4) τ (−4,a+4) σ (−4,a+3) τ (−3,a+3) σ (−3,a+4) τ (−2,a+4) σ (−2,a+3) τ (−1,a+3) σ (−1,a+4) τ (−a,a−4).
4. Traverse 𝒮2 backwards from (−a,a−4) to (−1,2); then τ (−8,a+2) σ (−8,a+1) τ (−1,1).
5. For t = 0,1,…,(a−11)/2:
   (−1−2t,1) σ (−9−2t,a−1) τ (−10−2t,a−1) σ (−2−2t,1) τ (−3−2t,1).
   This is valid because both row-(a−1) columns are ≤ −9 and ≥ −a+1, so (σ2) applies; −10−2t is even; and −3−2t is odd and ≥ −a+8. It ends at (−a+8,1).
6. (−a+8,1) σ (−a,a−1) τ (−1,a+7) σ (−a+7,1) τ (−a+6,1) σ (−2,a+7) τ (−3,a+7) σ (−a+5,1) τ (−a+4,1) σ (−4,a+7) τ (−5,a+7) σ (−a+3,1) τ (−a+2,1) σ (−6,a+7) τ (−7,a+7) σ (−a+1,1) τ (−a,1) σ (−8,a+7) τ (−1,7).
7. Traverse 𝒮6 forwards from (−1,7) to (−a,a−8); then τ (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−7,a) σ (−7,a−1) τ (−8,a−1) σ (−8,a) τ (−1,8).
8. Traverse 𝒮0 forwards from (−1,8) to (−a,a−7); then τ (−1,a+1) σ (−1,a+2) τ (−2,a+2) σ (−2,a+1) τ (−3,a+1) σ (−3,a+2) τ (−4,a+2) σ (−4,a+1) τ (−5,a+1) σ (−5,a+2) τ (−6,a+2) σ (−6,a+1) τ (−7,a+1) σ (−7,a+2) = q. Stop, since q has no τ-partner.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 1, 4, 7, 8.
- Rows a+5 and a+6: step 2.
- Rows a+3 and a+4: (−8,·) in step 2, the rest in step 3.
- (−1,4), (−1,5): step 2.
- Rows a+1 and a+2: −8 (step 4), −7,…,−1 (step 8).
- Row a+7: step 6.
- Row a: step 7.
- Row a−1: −a+1,…,−9 (step 5), −a (step 6), −8,…,−1 (step 7).
- Row 1: −1,…,−a+8 (steps 4–5), −a+7,…,−a (step 6).

The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+65 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 7 (mod 16) with a ≥ 23, the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,4), x(1,2)) is a Hamiltonian path of GP(a²+64, k) with m−a ≥ (2m−1)/3 spokes.

**Not proved here:**

- a = 7, where the domain degenerates (no short columns, and D is not a fundamental domain by the argument above). It rests on your computer check.
- The other odd residue classes of a mod 16. There the rim order of rows, the X(j) parities, the positions of p and q and the phase table all change, and I did not treat them.
