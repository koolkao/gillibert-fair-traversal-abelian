# Proof for a ≡ 3 (mod 16), a ≥ 19 (a = 3 excluded)

Write a = 16c+3 with c ≥ 1. I derived this by hand and ran no computer check. The case a = 3 is excluded because the domain below needs a ≥ 9; it rests on your computer check.

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m. D has columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m. D is a fundamental domain:

- Two cells of D differ by (d,j) with |d| ≤ a−1 and |j| ≤ a+7, so the squared norm is at most 2a²+12a+50 < 4m.
- Lattice vectors have squared norm m(u²+v²), so only ±(a,8), ±(−8,a), ±(a−8,a+8), ±(a+8,8−a) could occur.
- The first and last have |d| ≥ a, and the third has |j| = a+8.
- (−8,a) would need a cell (i−8, j+a) in a tall column, forcing i ≥ 0.

Rows 1,…,a−1 are full (a cells). Rows a,…,a+7 are short (i = −8,…,−1).

R is row 0. The ends are p = (0,5) ≡ (−8,a+5) and q = (1,3) ≡ (−7,a+3). There is no patch.

## 2. σ (inner pairing)

Every R-chain is a single cell (i,0). Between consecutive crossing cells the inner cycle runs up one column from row 1 to its top, which is a−1 or a+7 cells (even). Hence:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall). In particular, for i ≥ −8: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6).
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9, through (i+8,0).
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7, through (−a+s,0).

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−8) if j ≥ 8, and to (−8,j+a) if j ≤ 7. Also x = 0 is (−8,a). Since a ≡ 3 (mod 8), the row order is (stars mark short rows):

a*, a−8,…,3, (a+3)*, a−5,…,6, (a+6)*, a−2,…,1, (a+1)*, a−7,…,4, (a+4)*, a−4,…,7, (a+7)*, a−1,…,2, (a+2)*, a−6,…,5, (a+5)*, a−3,…,8, 0.

The t-th short row (t = 0,…,7) is a+s_t with s_t = 3t mod 8. It is followed by the full rows a+s_t−8n for n = 1,…,L_t, where L_t = 2c+1 for t ∈ {2,5} and 2c otherwise. Let N_t = 2ct + ⌊3t/8⌋ be the number of full rows before it, so N = 0, 2c, 4c, 6c+1, 8c+1, 10c+1, 12c+2, 14c+2. Then:

- X(a+s_t) = 8t + N_t·a
- X(a+s_t−8n) = 8(t+1) + (N_t+n−1)a

Check: X(0) = 64+(16c+2)a = 64+a²−a = m−a.

A short-row cell has x = X(j)+i+8; a full-row cell has x = X(j)+i+a. Hence:

- short rows: x ≡ i+N_t (mod 2), so x ≡ i for s ∈ {0,3,6,2,5} and x ≡ i+1 for s ∈ {1,4,7};
- full rows: x ≡ i+N_t+n (mod 2).

## 4. τ (rim pairing)

The only rim run is row 0, which joins x = m−a−1 = (−1,8) to x = 0 = (−8,a).

The ends are q = 9+2ca (odd) and p = 56+(14c+2)a (even). Check: 8q = m+8−3a ≡ 8(1+3k) and 8p = 7m−5a ≡ 8·5k.

The blocks [1,q−1], [q+1,p−1], [p+1,m−a−2] have even sizes, and their first elements are odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For q < x < p the rule is reversed. p and q are unpaired.

The unreversed part consists of row a, the rows ≡ 3 (mod 8), cell (−8,a+3), row a+5 for i ≥ −7, and the rows ≡ 0 (mod 8). Everything else is reversed.

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left.

Write a full row as j = 8w+r with 1 ≤ r ≤ 8. Then n ≡ w (mod 2) for r ∈ {3,4,5,6,7,8} and n ≡ w+1 for r ∈ {1,2}. Combining this with N_t and the phase gives:

| row | type |
|---|---|
| 8w+r, r ∈ {1,3,4,7,8} | P1 if w even, P0 if w odd |
| 8w+r, r ∈ {2,5,6} | P0 if w even, P1 if w odd |
| a, a+1, a+4, a+7 | (−8) exits left; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+2, a+6 | pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+3 | (−8) exits left; q = (−7) unpaired; pairs (−6,−5), (−4,−3), (−2,−1) |
| a+5 | p = (−8) unpaired; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |

Here w = 0,…,2c for r ∈ {1,2} and w = 0,…,2c−1 otherwise.

Sample derivations:

- r = 3: t = 0, x ≡ i+w, unreversed, so i pairs with the next cell iff i ≡ w+1; this is P1 iff w is even.
- r = 6: t = 1, x ≡ i+w, reversed; P1 iff w is odd.
- r = 2: t = 5, N odd, n ≡ w+1, so x ≡ i+w, reversed; P1 iff w is odd.

Exits:

- (−a,j) exits left to (−1,j+8).
- (−1,j) exits right to (−a,j−8) for j ≥ 9, and to (−8,a+j) for j ≤ 7.
- (−1,8) ~ (−8,a), across row 0.

The short-row exits used below are:

- (−8,a)~(−1,8), (−1,a)~(−a,a−8)
- (−8,a+3)~(−1,3)
- (−8,a+1)~(−1,1), (−1,a+1)~(−a,a−7)
- (−8,a+4)~(−1,4), (−1,a+4)~(−a,a−4)
- (−8,a+7)~(−1,7), (−1,a+7)~(−a,a−1)
- (−1,a+5)~(−a,a−3)

## 5. Strips

By (σ1) the rungs join rows (2u,2u+1) for 2 ≤ 2u and 2u+1 ≤ a−2 = 16c+1, in all columns. Define the 2×a strips, for 0 ≤ w ≤ 2c−1:

- A_w = rows (8w+2, 8w+3)
- B_w = rows (8w+4, 8w+5)
- C_w = rows (8w+6, 8w+7)
- E_w = rows (8w+8, 8w+9)

By the table the two rows of each strip have opposite types. For E_w, row 8w+8 has r = 8 with index w, and row 8(w+1)+1 has r = 1 with index w+1. No strip is modified, because p and q lie in short rows.

**Zigzag lemma.** In each strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs between the right exit cell (column −1, P1 row) and the left exit cell (column −a, P0 row).

*Proof.* Start at the right exit. The walk alternates rung, step left in the other row, rung, step left, and so on. The steps are legal because the P0 row pairs (i,i+1) with i even and the P1 row with i odd. After a rungs (a odd) it sits in column −a of the P0 row. ∎

Orientations:

- A_w and C_w, w even: upper-right to lower-left. For w odd: lower-right to upper-left.
- B_w and E_w, w even: lower-right to upper-left. For w odd: upper-right to lower-left.

**Linking.** Using (−a,j) ~ (−1,j+8), the left exit of each strip is τ-paired with the right exit of the next strip of the same letter; the orientations alternate exactly as needed. This gives four strands:

- **𝒜**: from (−1,3) through A_0,…,A_{2c−1} to (−a,a−8). τ-partners: (−8,a+3) at the start, (−1,a) at the end.
- **ℬ**: from (−1,4) to (−a,a−7). τ-partners: (−8,a+4) and (−1,a+1).
- **𝒞**: from (−1,7) to (−a,a−4). τ-partners: (−8,a+7) and (−1,a+4).
- **ℰ**: from (−1,8) to (−a,a−3). τ-partners: (−8,a) and (−1,a+5).

**Leftover cells:** row 1, row a−1, and the 64 short-row cells.

Count: 8c·2a + 2a + 64 = (a−3)a + 2a + 64 = m−a = |T|.

Leftover τ-pairs:

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−8,a+1).
- Row a−1 (r = 2, w = 2c, P0): (i,i+1) for i even, −a+1 ≤ i ≤ −2; (−a,a−1) ~ (−1,a+7).

## 6. The walk from p

1. p = (−8,a+5) σ (−8,a+6) τ (−7,a+6) σ (−7,a+5) τ (−6,a+5) σ (−6,a+6) τ (−5,a+6) σ (−5,a+5) τ (−4,a+5) σ (−4,a+6) τ (−3,a+6) σ (−3,a+5) τ (−2,a+5) σ (−2,a+6) τ (−1,a+6) σ (−1,a+5) τ (−a,a−3).
2. Traverse ℰ backwards from (−a,a−3) to (−1,8); then τ to (−8,a).
3. (−8,a) σ (−8,a−1) τ (−7,a−1) σ (−7,a) τ (−6,a) σ (−6,a−1) τ (−5,a−1) σ (−5,a) τ (−4,a) σ (−4,a−1) τ (−3,a−1) σ (−3,a) τ (−2,a) σ (−2,a−1) τ (−1,a−1) σ (−1,a) τ (−a,a−8).
4. Traverse 𝒜 backwards from (−a,a−8) to (−1,3); then τ (−8,a+3) σ (−8,a+4) τ (−1,4).
5. Traverse ℬ forwards from (−1,4) to (−a,a−7); then τ to (−1,a+1).
6. (−1,a+1) σ (−1,a+2) τ (−2,a+2) σ (−2,a+1) τ (−3,a+1) σ (−3,a+2) τ (−4,a+2) σ (−4,a+1) τ (−5,a+1) σ (−5,a+2) τ (−6,a+2) σ (−6,a+1) τ (−7,a+1) σ (−7,a+2) τ (−8,a+2) σ (−8,a+1) τ (−1,1).
7. For t = 0,1,…,(a−11)/2:
   (−1−2t,1) σ (−9−2t,a−1) τ (−10−2t,a−1) σ (−2−2t,1) τ (−3−2t,1).
   This is valid because −9−2t is odd, −10−2t ≥ −a+1, both row-(a−1) columns are ≤ −9 so (σ2) applies, and −3−2t is odd. It ends at (−a+8,1).
8. (−a+8,1) σ (−a,a−1) τ (−1,a+7) σ (−a+7,1) τ (−a+6,1) σ (−2,a+7) τ (−3,a+7) σ (−a+5,1) τ (−a+4,1) σ (−4,a+7) τ (−5,a+7) σ (−a+3,1) τ (−a+2,1) σ (−6,a+7) τ (−7,a+7) σ (−a+1,1) τ (−a,1) σ (−8,a+7) τ (−1,7).
9. Traverse 𝒞 forwards from (−1,7) to (−a,a−4); then τ to (−1,a+4).
10. (−1,a+4) σ (−1,a+3) τ (−2,a+3) σ (−2,a+4) τ (−3,a+4) σ (−3,a+3) τ (−4,a+3) σ (−4,a+4) τ (−5,a+4) σ (−5,a+3) τ (−6,a+3) σ (−6,a+4) τ (−7,a+4) σ (−7,a+3) = q. Stop.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: ℰ (step 2), 𝒜 (step 4), ℬ (step 5), 𝒞 (step 9).
- Rows a+5 and a+6: step 1.
- Row a: step 3.
- Rows a+1 and a+2: step 6.
- Rows a+3 and a+4: column −8 (step 4), columns −7,…,−1 (step 10).
- Row a+7: step 8.
- Row a−1: −8,…,−1 (step 3), −9,…,−a+1 (step 7), −a (step 8).
- Row 1: −1,…,−a+9 (step 7), −a+8,…,−a (step 8).

The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+65 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 3 (mod 16) with a ≥ 19, the construction with R = {m−a,…,m−1} and (p,q) = (x(0,5), x(1,3)) is a Hamiltonian path of GP(a²+64, k) with m−a ≥ (2m−1)/3 spokes. The argument is uniform in c ≥ 1; a = 19 needs no special treatment.

**Not proved here:**

- a = 3. The domain needs a ≥ 9, so this case rests solely on your computer verification.
- The other residue classes of a mod 16. The rim order of rows, the N_t parities and the type table all change there.
- The statement that the construction gives degree 2 everywhere except at O_p and O_q, and that being a Hamiltonian path is equivalent to the alternating walk covering all turn cells. I took both from your problem statement.
