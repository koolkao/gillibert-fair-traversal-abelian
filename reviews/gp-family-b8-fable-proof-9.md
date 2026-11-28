# Proof for a ≡ 9 (mod 16), a ≥ 25 (a = 9 excluded)

Write a = 16c+9 with c ≥ 1. I derived this by hand, following the b = 6 template; I ran no computer check. The case a = 9 is excluded because p falls in a different place in the domain (see §7).

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m. No two cells of D are congruent:

- A difference (d,e) has |d| < a and |e| ≤ a+7, so d²+e² < 2a²+14a+49 < 4m.
- A lattice vector u(a,8)+v(−8,a) has norm m(u²+v²), so u²+v² ≤ 3.
- (±1,0) gives |d| = a, and (±1,±1) gives |d| = a+8 or |e| = a+8. Both are impossible.
- (0,±1) gives cells (i,j) and (i−8,j+a), which needs column i−8 tall, i.e. i ≥ 0. Impossible.

So D is a fundamental domain.

Rows 1,…,a−1 are full. Rows a,…,a+7 are short (i = −8,…,−1).

In D:

- R = row 0.
- q = x(1,0) = (−7,a), since (1,0)+(−8,a) = (−7,a). Likewise x = 0 is (−8,a).
- p = x(−2,−1) = (−10,a−1), a short column because a ≥ 25.

The turn cells number |T| = m−a.

## 2. σ (inner pairing)

The inner cycle moves up a column. The top of a short column goes to (i+8,0), and the top of a tall column to (i+8−a,0). Every R-chain is a single cell (i,0). The gaps between them are rows 1..a−1 or 1..a+7 of one column, both of even size. Hence:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall). In particular, for i ≥ −8: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6).
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9.
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7.

There are no exceptions. Row 1 is covered once: columns −a+8..−1 by (σ2) and −a..−a+7 by (σ3).

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−8) if j ≥ 8, and to (−8,j+a) if j ≤ 7. Since a ≡ 1 (mod 8), the row order from x = 0 is (stars mark short rows):

a*, a−8,…,1, (a+1)*, a−7,…,2, …, (a+s)*, a+s−8,…,s+1, …, (a+7)*, a−1,…,8, 0.

Each group s has one short row and 2c+1 full rows. For s = 0,…,7 and n = 1,…,2c+1:

- X(a+s) = 8s + (2c+1)s·a
- X(a+s−8n) = 8(s+1) + ((2c+1)s+n−1)a

Check: X(0) (s = 7, n = 2c+2) = 64+8(2c+1)a = 64+(a−1)a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+8. Write a full row as j = 8w+r with 1 ≤ r ≤ 8 and 0 ≤ w ≤ 2c; then s = r−1 and n = 2c+1−w. Hence:

- short row a+s: x ≡ i+s (mod 2);
- full row 8w+r: x ≡ i+r+w (mod 2).

## 4. τ (rim pairing)

The only rim run is row 0. Its neighbours are m−a−1 = (−1,8) and 0 = (−8,a), so (−1,8) ~ (−8,a).

The ends are q = 1 and p = X(a−1)−10+a = 54+(14c+8)a, which is even. Check: 8p ≡ 432+7a²+a ≡ a−16 = 8(−2−k) (mod m).

The remaining turn cells form blocks [2,p−1] and [p+1,m−a−2]. Both have even size; the first begins even and the second odd. Therefore:

> For x > p (and for the pair m−a−1, 0), a turn cell with x odd is paired with the next cell and one with x even with the previous. For 1 < x < p the rule is reversed. p and q are unpaired.

p lies in row a−1, the second row of group s = 7. So the reversed segment is: row a for i ≥ −6, all full rows with r ≤ 7, rows a+1,…,a+7, and row a−1 for i ≤ −11. The normal part is: rows 8w+8 with w ≤ 2c−1, and row a−1 for i ≥ −9.

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left. Note −a is odd.

| row | type |
|---|---|
| 8w+r, 1 ≤ r ≤ 7, 0 ≤ w ≤ 2c | P1 if r+w odd, P0 if r+w even |
| 8w+8, 0 ≤ w ≤ 2c−1 | P1 if w even, P0 if w odd |
| row a−1 (= 8·2c+8) | (−a) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −12; p = −10 unpaired; pairs (−9,−8), (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| row a | (−8,a) ~ (−1,8); q = −7 unpaired; pairs (−6,−5), (−4,−3), (−2,−1) |
| a+2, a+4, a+6 | pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+1, a+3, a+5, a+7 | (−8) exits left; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |

Derivation: in the reversed part, x even pairs forward, so pairs start at i ≡ r+w (full) or i ≡ s (short). In the normal part, pairs start at i ≡ r+w+1.

Exits:

- (−1,j) exits right to (−a,j−8) for j ≥ 9, and to (−8,a+j) for 1 ≤ j ≤ 7.
- (−a,j) exits left to (−1,j+8).
- (−8,a+s) exits left to (−1,s) for s ≥ 1.

These are consistent: the type flips between rows j and j−8 in every case, including the rows 8w+8 and row a−1 against row a−9.

## 5. Strips

Define the 2×a strips, with σ equal to the vertical rungs (σ1):

- S^r_w = rows (8w+r, 8w+r+1), r ∈ {2,4,6}, 0 ≤ w ≤ 2c;
- S^8_w = rows (8w+8, 8w+9), 0 ≤ w ≤ 2c−1.

They cover exactly rows 2,…,a−2. Neither p nor q lies in any strip, so none is modified.

The two rows of each strip have opposite types:

- r ∈ {2,4,6}: the lower row is P1 iff w is odd, and the upper row is P1 iff w is even.
- r = 8: the lower row 8w+8 is P1 iff w is even, and the upper row 8(w+1)+1 is P1 iff w is odd.

**Zigzag lemma.** In a strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row).

*Proof.* Starting at the right exit, the walk alternates rung, step left in the other row, rung, step left, and so on. The steps are the pairs (i,i+1) with i even in the P0 row and i odd in the P1 row. Since a is odd, it ends on a rung in column −a, in the P0 row. ∎

Directions:

- S^r_w, r ∈ {2,4,6}: w even runs upper-right to lower-left; w odd runs lower-right to upper-left.
- S^8_w: w even runs lower-right to upper-left; w odd runs upper-right to lower-left.

**Linking.** Using (−a,j) ~ (−1,j+8):

- r ∈ {2,4,6}: for w even, lower-left of S^r_w ~ lower-right of S^r_{w+1}; for w odd, upper-left ~ upper-right.
- r = 8: for w even, upper-left of S^8_w ~ upper-right of S^8_{w+1}; for w odd, lower-left ~ lower-right.

This gives four strands:

| strand | strips | start | end | τ-partner of start | τ-partner of end |
|---|---|---|---|---|---|
| 𝒮² | S²_0,…,S²_{2c} | (−1,3) | (−a,a−7) | (−8,a+3) | (−1,a+1) |
| 𝒮⁴ | S⁴_0,…,S⁴_{2c} | (−1,5) | (−a,a−5) | (−8,a+5) | (−1,a+3) |
| 𝒮⁶ | S⁶_0,…,S⁶_{2c} | (−1,7) | (−a,a−3) | (−8,a+7) | (−1,a+5) |
| 𝒮⁸ | S⁸_0,…,S⁸_{2c−1} | (−1,8) | (−a,a−9) | (−8,a) | (−1,a−1) |

**Leftover cells:** row 1, row a−1, and the 64 short-row cells.

Count: strips (3(2c+1)+2c)·2a = (a−3)a, leftover 2a+64, total a²−a+64 = |T|.

Leftover τ-pairs not in the table:

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−8,a+1).
- (−a,a−1) ~ (−1,a+7).

## 6. The walk from p

1. For t = 0,1,…,(a−13)/2:
   (−10−2t,a−1) σ (−2−2t,1) τ (−3−2t,1) σ (−11−2t,a−1) τ (−12−2t,a−1).
   This is valid because the row-(a−1) columns are ≤ −9, so (σ2) applies; −3−2t is odd and ≥ −a+10; −12−2t is even with −a+1 ≤ −12−2t ≤ −12. It starts at p and ends at (−a+1,a−1).
2. (−a+1,a−1) σ (−a+9,1) τ (−a+8,1) σ (−a,a−1) τ (−1,a+7).
3. (−1,a+7) σ (−a+7,1) τ (−a+6,1) σ (−2,a+7) τ (−3,a+7) σ (−a+5,1) τ (−a+4,1) σ (−4,a+7) τ (−5,a+7) σ (−a+3,1) τ (−a+2,1) σ (−6,a+7) τ (−7,a+7) σ (−a+1,1) τ (−a,1) σ (−8,a+7) τ (−1,7).
   This uses (σ3) and the row-1 pairs (−a+2e,−a+2e+1).
4. Traverse 𝒮⁶ from (−1,7) to (−a,a−3); then τ to (−1,a+5).
5. **Snake(a+5).** For h ∈ {a+1,a+3,a+5} define Snake(h):
   (−1,h) σ (−1,h+1) τ (−2,h+1) σ (−2,h) τ (−3,h) σ (−3,h+1) τ (−4,h+1) σ (−4,h) τ (−5,h) σ (−5,h+1) τ (−6,h+1) σ (−6,h) τ (−7,h) σ (−7,h+1) τ (−8,h+1) σ (−8,h).
   It covers rows h and h+1 completely. Then τ to (−1,h−a), here (−1,5).
6. Traverse 𝒮⁴ to (−a,a−5); τ to (−1,a+3); Snake(a+3); τ to (−1,3).
7. Traverse 𝒮² to (−a,a−7); τ to (−1,a+1); Snake(a+1); τ to (−1,1).
8. (−1,1) σ (−9,a−1) τ (−8,a−1) σ (−8,a) τ (−1,8).
9. Traverse 𝒮⁸ from (−1,8) to (−a,a−9); then τ to (−1,a−1).
10. (−1,a−1) σ (−1,a) τ (−2,a) σ (−2,a−1) τ (−3,a−1) σ (−3,a) τ (−4,a) σ (−4,a−1) τ (−5,a−1) σ (−5,a) τ (−6,a) σ (−6,a−1) τ (−7,a−1) σ (−7,a) = q. Stop.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 4, 6, 7, 9.
- Rows a+1,…,a+6: the three snakes.
- Row a+7: −1 (step 2), −2,…,−8 (step 3).
- Row a: −8 (step 8), −1,…,−7 (step 10).
- Row 1: −2,…,−a+10 (step 1), −a+9, −a+8 (step 2), −a+7,…,−a (step 3), −1 (step 8).
- Row a−1: −10,…,−a+1 (steps 1–2), −a (step 2), −9, −8 (step 8), −1,…,−7 (step 10).

No cell repeats. The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+65 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 9 (mod 16) with a ≥ 25, the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,−1), x(1,0)) is a single Hamiltonian path of GP(a²+64, k) with m−a ≥ (2m−1)/3 spokes. The proof takes as given the reduction in the statement: degrees are 2 except at O_p and O_q, and the edge set is a Hamiltonian path iff the alternating walk covers all turn cells.

**Not proved here:**

- **a = 9 (c = 0).** There p = x(−2,−1) is not (−10,a−1), since column −10 does not exist; it is (−1,a+7). The τ-table and the walk change, and I rely on your computer check for this single value.
- **Other residues of a mod 16 (1, 3, 5, 7, 11, 13, 15).** The rim order, the parities and the phase table all differ, and I did not treat them.
