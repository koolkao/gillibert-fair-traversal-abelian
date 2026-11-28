# Proof for a ≡ 5 (mod 16), a ≥ 21 (a = 5 excluded)

Write a = 16c+5 with c ≥ 1. All coordinates (i,j) are taken in the domain D below. This was derived by hand; I ran no computer check.

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m. D is a fundamental domain because no two cells differ by a nonzero lattice vector:

- Lattice vectors have squared norm m(u²+v²), while differences (d,e) in D have |d| ≤ a−1 and |e| ≤ a+7, so squared norm ≤ 2a²+12a+50 < 4m.
- That leaves ±(a,8), ±(a+8,8−a) (excluded by |d| < a), ±(a−8,a+8) (excluded by |e| ≤ a+7), and ±(−8,a).
- For (−8,a): the upper cell (i−8,j+a) has row ≥ a, so its column is tall, i−8 ≥ −8, forcing i ≥ 0, which is impossible.

Rows 1,…,a−1 are full (a cells). Rows a,…,a+7 are short (i = −8,…,−1). R = row 0. The ends are p = (−2,2) and q = x(1,1) = (1,1)+(−8,a) = (−7,a+1).

## 2. σ (inner pairing)

The inner chains are the single cells (i,0). Below (i,0) is the top cell of another column; above is (i,1). Each column keeps rows 2,…,top−1, an even number (a−3 or a+5), so σ is well defined:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall). In particular, for i ≥ −8: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6).
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9.
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−8) if j ≥ 8, and to (−8,j+a) if j ≤ 7. Also x = 0 is (−8,a). Since a ≡ 5 (mod 8), the rows come in eight groups t = 0,…,7. Group t is the short row a+s_t, with s_t = 5t mod 8, followed by the full rows a+s_t−8n for n = 1,…,N_t:

| t | short row | full rows (descending) | lowest row r_t | N_t | F_t (full rows before group t) |
|---|---|---|---|---|---|
| 0 | a | a−8,…,5 | 5 | 2c | 0 |
| 1 | a+5 | a−3,…,2 | 2 | 2c+1 | 2c |
| 2 | a+2 | a−6,…,7 | 7 | 2c | 4c+1 |
| 3 | a+7 | a−1,…,4 | 4 | 2c+1 | 6c+1 |
| 4 | a+4 | a−4,…,1 | 1 | 2c+1 | 8c+2 |
| 5 | a+1 | a−7,…,6 | 6 | 2c | 10c+3 |
| 6 | a+6 | a−2,…,3 | 3 | 2c+1 | 12c+3 |
| 7 | a+3 | a−5,…,8, then row 0 | 8 | 2c | 14c+4 |

The N_t use a = 16c+5; this is where a mod 16 enters. The X(j) formulas are:

- X(a+s_t) = 8t + F_t·a, and a short-row cell has x = X+i+8.
- X(a+s_t−8n) = 8(t+1) + (F_t+n−1)a, and a full-row cell has x = X+i+a.

Check: row 0 is n = 2c+1 in group 7, so X(0) = 64+(16c+4)a = 64+(a−1)a = m−a.

Parities (a is odd):

- short rows: x ≡ F_t+i (mod 2);
- full rows: x ≡ F_t+n+i (mod 2). Writing the row as r_t+8w (0 ≤ w ≤ N_t−1), n = N_t−w, so x ≡ F_{t+1}−w+i, with F_8 = 16c+4.

The parities of F_0,…,F_8 are even, even, odd, odd, even, odd, odd, even, even.

## 4. τ (rim pairing)

The only run is row 0, so x = m−a−1 = (−1,8) is paired with x = 0 = (−8,a). The ends are:

- p = 16+4c·a+(a−2) = 14+(4c+1)a, which is odd (row 2 is n = 2c+1 in group 1).
- q = 40+(10c+3)a+1 = 41+(10c+3)a, which is even.

Check against the definition: 8p ≡ 112+2a²−2a ≡ −16−2a = 8(−2+2k), and 8q ≡ 328+5a²−a ≡ 8−a = 8(1+k), using a² ≡ −64.

Since p < q, the blocks [1,p−1], [p+1,q−1], [q+1,m−a−2] have even sizes and start at odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For p < x < q the rule is reversed. p and q are unpaired.

The reversed segment is (−1,2), all of groups 2, 3, 4, and (−8,a+1).

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left. A row is P1 iff F_{t+1}−w is even (normal phase) or odd (reversed phase). Writing j = 8w+r with 1 ≤ r ≤ 8:

| row | type |
|---|---|
| 8w+r, r ∈ {1,3,5,7,8} | P1 if w even, P0 if w odd |
| 8w+r, r ∈ {4,6}; r = 2 with w ≥ 1 | P0 if w even, P1 if w odd |
| row 2 | (−a,2) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −4; p unpaired; (−1,2) exits right |
| a, a+5, a+2, a+7, a+3 | (−8) exits left; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+4, a+6 | pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+1 | (−8) exits left; q = (−7) unpaired; pairs (−6,−5), (−4,−3), (−2,−1) |

Exits:

- (−1,j) exits right to (−a,j−8) for j ≥ 9, and to (−8,a+j) for 1 ≤ j ≤ 7.
- (−1,8) ~ (−8,a), across row 0.
- (−a,j) exits left to (−1,j+8).

Consistency: rows 1, 2, 3, 5, 7, 8 have right exits, matching the left exits of rows a+1, a+2, a+3, a+5, a+7, a. Rows a−8, a−3, a−6, a−1, a−5 are P0, matching the right exits of rows a, a+5, a+2, a+7, a+3.

## 5. Strips

Rows 8w+1,…,8w+7 alternate in type, row 8w+8 has the type of 8w+7, and row 8w+9 the opposite. So each of these 2×a strips has rows of opposite type and σ equal to the vertical rungs (σ1):

- A_w = rows (8w+2, 8w+3), 0 ≤ w ≤ 2c;
- B_w = rows (8w+4, 8w+5), 0 ≤ w ≤ 2c−1;
- C_w = rows (8w+6, 8w+7), 0 ≤ w ≤ 2c−1;
- E_w = rows (8w+8, 8w+9), 0 ≤ w ≤ 2c−1.

These are rows 2,…,a−2.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row).

*Proof.* From the right exit the walk alternates rung, step left in the other row, rung, step left, and so on. The P0 row has pairs (−2,−1), (−4,−3), … and the P1 row has (−3,−2), (−5,−4), …. Since a is odd, it reaches column −a in the P1 row and ends with a rung to (−a, P0 row). ∎

Orientations:

- A_w, B_w, C_w, w even: upper-right to lower-left. For w odd: lower-right to upper-left.
- E_w, w even: lower-right to upper-left. For w odd: upper-right to lower-left.

**Modified strip A_0′** (rows 2,3, columns −a,…,−2): p σ (−2,3) τ (−3,3) σ (−3,2) τ (−4,2) σ (−4,3) … ending with a rung at (−a,2), which exits left. This is the same argument on the surviving columns. It leaves the rung (−1,2) σ (−1,3).

**Linking.** Using (−a,j) ~ (−1,j+8), the left exit of each strip is τ-paired with the right exit of the next strip of the same letter:

- A, B, C: for even w, lower-left of strip w ~ lower-right of strip w+1; for odd w, upper-left ~ upper-right.
- E: for even w, upper-left ~ upper-right; for odd w, lower-left ~ lower-right.

This gives four strands:

- **𝒜**: p, A_0′, A_1, …, A_{2c}, ending at (−a,a−3), whose τ-partner is (−1,a+5).
- **ℬ**: (−1,5), B_0, …, B_{2c−1}, ending at (−a,a−8), whose τ-partner is (−1,a). Its start has τ-partner (−8,a+5).
- **𝒞**: (−1,7), C_0, …, C_{2c−1}, ending at (−a,a−6), whose τ-partner is (−1,a+2). Its start has τ-partner (−8,a+7).
- **ℰ**: (−1,8), E_0, …, E_{2c−1}, ending at (−a,a−5), whose τ-partner is (−1,a+3). Its start has τ-partner (−8,a).

**Leftover cells:** row 1, row a−1, the 64 short-row cells, and (−1,2), (−1,3).

Count: (8c+1)·2a−2 + 2a+64+2 = (a−3)a+2a+64 = m−a = |T|.

Leftover τ-pairs:

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−8,a+1).
- Row a−1 (w = 2c, r = 4, P0): (i,i+1) for i even, −a+1 ≤ i ≤ −2; (−a,a−1) ~ (−1,a+7).
- (−1,2) ~ (−8,a+2) and (−1,3) ~ (−8,a+3).

## 6. The walk from p

1. Traverse 𝒜 from p to (−a,a−3); then τ to (−1,a+5).
2. (−1,a+5) σ (−1,a+6) τ (−2,a+6) σ (−2,a+5) τ (−3,a+5) σ (−3,a+6) τ (−4,a+6) σ (−4,a+5) τ (−5,a+5) σ (−5,a+6) τ (−6,a+6) σ (−6,a+5) τ (−7,a+5) σ (−7,a+6) τ (−8,a+6) σ (−8,a+5) τ (−1,5).
3. Traverse ℬ from (−1,5) to (−a,a−8); then τ to (−1,a).
4. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−7,a) σ (−7,a−1) τ (−8,a−1) σ (−8,a) τ (−1,8).
5. Traverse ℰ from (−1,8) to (−a,a−5); then τ to (−1,a+3).
6. (−1,a+3) σ (−1,a+4) τ (−2,a+4) σ (−2,a+3) τ (−3,a+3) σ (−3,a+4) τ (−4,a+4) σ (−4,a+3) τ (−5,a+3) σ (−5,a+4) τ (−6,a+4) σ (−6,a+3) τ (−7,a+3) σ (−7,a+4) τ (−8,a+4) σ (−8,a+3) τ (−1,3) σ (−1,2) τ (−8,a+2) σ (−8,a+1) τ (−1,1).
7. For t = 0,1,…,(a−11)/2:
   (−1−2t,1) σ (−9−2t,a−1) τ (−10−2t,a−1) σ (−2−2t,1) τ (−3−2t,1).
   This is valid because both row-(a−1) columns are ≤ −9, so (σ2) applies; −10−2t is even and ≥ −a+1; and −3−2t is odd and ≥ −a+8. It ends at (−a+8,1).
8. (−a+8,1) σ (−a,a−1) τ (−1,a+7) σ (−a+7,1) τ (−a+6,1) σ (−2,a+7) τ (−3,a+7) σ (−a+5,1) τ (−a+4,1) σ (−4,a+7) τ (−5,a+7) σ (−a+3,1) τ (−a+2,1) σ (−6,a+7) τ (−7,a+7) σ (−a+1,1) τ (−a,1) σ (−8,a+7) τ (−1,7).
9. Traverse 𝒞 from (−1,7) to (−a,a−6); then τ to (−1,a+2).
10. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−5,a+2) σ (−5,a+1) τ (−6,a+1) σ (−6,a+2) τ (−7,a+2) σ (−7,a+1) = q. Stop, since q has no τ-partner.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ, and p starts with σ.

**Coverage.**

- Strands: steps 1, 3, 5, 9.
- Rows a+5 and a+6: step 2.
- Row a, and row a−1 columns −8,…,−1: step 4.
- Rows a+3 and a+4, (−1,3), (−1,2), (−8,a+2), (−8,a+1): step 6.
- Row 1: columns −a+8,…,−1 (step 7), −a,…,−a+7 (step 8).
- Row a−1: columns −a+1,…,−9 (step 7), −a (step 8).
- Row a+7: step 8.
- Rows a+1 and a+2, columns −7,…,−1: step 10.

That is a + a + 64 + 2 leftover cells plus the four strands, which is all |T| = m−a turn cells, each once. The walk ends at q, so there are no extra cycles and the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+65 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 5 (mod 16) with a ≥ 21 (c ≥ 1), the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,2), x(1,1)) is a Hamiltonian path of GP(a²+64, k) with m−a ≥ (2m−1)/3 spokes. For c = 1 nothing degenerates: every strand has at least two strips, and the loop in step 7 runs for t = 0,…,5.

**Not proved here:**

- **a = 5.** The domain needs a ≥ 8 (there are no short columns and (σ2) is empty), so the argument does not apply. This case rests on your computer check.
- **Other residues of a mod 16.** The row order in §3 uses a ≡ 5 (mod 8), and the N_t, F_t parities and type table use a ≡ 5 (mod 16). For a ≡ 13 (mod 16) the parities change, and I did not treat that class or any other.
