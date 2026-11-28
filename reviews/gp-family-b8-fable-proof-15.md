# Proof for a ≡ 15 (mod 16) (no exclusions)

Write a = 16c+15 with c ≥ 0. All coordinates (i,j) are in the domain D below. This was derived by hand, with no computer check on my side.

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m, and x(i,j) = i+jk is a surjection Z² → Z_m killing Λ, so Z²/Λ ≅ Z_m. D has columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m. Two cells of D differ by (d,e) with |d| ≤ a−1 and |e| ≤ a+7, so d²+e² < 4m. Lattice norms are m(u²+v²), so the only candidates are ±(−8,a) and ±(a−8,a+8), because ±(a,8) and ±(a+8,8−a) have |d| ≥ a. The first would need a row ≥ a in a column i−8 ≤ −9, and the second a row ≥ a+8. Neither exists, so D is a fundamental domain.

Rows 1,…,a−1 are full. Rows a,…,a+7 are short (i = −8,…,−1).

Since (0,j) ≡ (−8,a+j) for j ≤ 7 and (1,1) ≡ (−7,a+1), in D:

- R = row 0 ∪ {(−1,3), (−1,4), (−8,a+4), (−8,a+5)};
- p = (−8,a+7), q = (−7,a+1).

## 2. σ (inner pairing)

The inner chains are the single cells (i,0), {(−1,3),(−1,4)} and {(−8,a+4),(−8,a+5)}. Every gap of turn cells has even size, so σ is well defined:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall). Exceptions: in column −1 not u = 1, 2; in column −8 not 2u = a+3, a+5. In particular for tall columns: (i,a−1)~(i,a), (i,a+1)~(i,a+2), and for i ≥ −7 also (i,a+3)~(i,a+4), (i,a+5)~(i,a+6).
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9, through (i+8,0).
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7, through (−a+s,0). For s = 0 this is p ~ (−a,1).
- **(σ4)** (−1,2) ~ (−1,5).
- **(σ5)** (−8,a+3) ~ (−8,a+6).

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−8) if j ≥ 8, and to (−8,a+j) if j ≤ 7. Also x = 0 is (−8,a). Since a ≡ 7 (mod 8), the row order is (stars mark short rows):

a*, a−8,…,7, (a+7)*, a−1,…,6, (a+6)*, a−2,…,5, (a+5)*, a−3,…,4, (a+4)*, a−4,…,3, (a+3)*, a−5,…,2, (a+2)*, a−6,…,1, (a+1)*, a−7,…,8, 0.

Call these groups g = 0,…,7, with short row h_0 = a and h_g = a+8−g for g ≥ 1. Group g has N_g full rows h_g−8n (n = 1,…,N_g), where N_0 = N_7 = 2c+1 and N_g = 2c+2 otherwise. Let X(j) be the x of the first cell of row j, and S_g = X(h_g):

- S_0 = 0, and S_g = 8g + ((2c+2)g−1)a for g ≥ 1;
- X(h_g−8n) = S_g + 8 + (n−1)a.

Check: X(0) = S_7+8+(2c+1)a = 64+(16c+14)a = m−a.

A full-row cell has x = X(j)+i+a, and a short-row cell has x = X(j)+i+8. S_g is odd for g ≥ 1. Writing j = 8w+r with 0 ≤ r ≤ 7 gives n = 2c+1−w in group 0 and n = 2c+2−w otherwise. Hence, uniformly for all rows j ≥ 1 of D:

> x ≡ i + ⌊j/8⌋ + 1 (mod 2).

So x ≡ i in row a, and x ≡ i+1 in rows a+1,…,a+7.

## 4. τ (rim pairing)

Special positions:

- p = S_1 (odd);
- (−8,a+5) = S_3;
- (−1,4) = S_4−1 and (−8,a+4) = S_4;
- (−1,3) = S_5−1;
- q = S_7+1 (even).

The rim runs are {S_3}, {S_4−1, S_4}, {S_5−1} and row 0. The blocks of freely paired cells are [1,p−1], [p+1,S_3−2], [S_3+2,S_4−3], [S_4+2,S_5−3], [S_5+1,S_7], [S_7+2,m−a−2]. They have even sizes, and their first elements are odd, even, odd, odd, even, odd. The run-neighbour pairs are (S_3−1,S_3+1), (S_4−2,S_4+1), (S_5−2,S_5), (m−a−1,0). Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For p < x < S_3 and for S_5 ≤ x ≤ S_7 the rule is reversed. p and q are unpaired.

The reversed segments are: row a+7 after p, rows ≡ 6 (mod 8), row a+6, rows ≡ 5; and row a+3, rows ≡ 2, row a+2, rows ≡ 1, and the cell (−8,a+1).

Call a full row **P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **P0** if its pairs have i even, so (−a,j) exits left.

| row | type |
|---|---|
| 8w+r, r ∈ {0,3,4,7} | P0 if w even, P1 if w odd |
| 8w+r, r ∈ {1,2,5,6} | P1 if w even, P0 if w odd |
| rows 3, 4 | P0 on columns ≤ −2; (−2,3) ~ (−8,a+3); (−2,4) ~ (−7,a+4) |
| a | (−8,a) ~ (−1,8) across row 0; pairs (−7,−6), (−5,−4), (−3,−2); (−1,a) ~ (−a,a−8) |
| a+1 | (−8,a+1) ~ (−1,1); q unpaired; pairs (−6,−5), (−4,−3), (−2,−1) |
| a+2 | (−8,a+2) ~ (−1,2); pairs (−7,−6), (−5,−4), (−3,−2); (−1,a+2) ~ (−a,a−6) |
| a+3 | (−8,a+3) ~ (−2,3); pairs (−7,−6), (−5,−4), (−3,−2); (−1,a+3) ~ (−a,a−5) |
| a+4 | (−7,a+4) ~ (−2,4); pairs (−6,−5), (−4,−3), (−2,−1) |
| a+5 | (−7,a+5) ~ (−1,5); pairs (−6,−5), (−4,−3), (−2,−1) |
| a+6 | (−8,a+6) ~ (−1,6); pairs (−7,−6), (−5,−4), (−3,−2); (−1,a+6) ~ (−a,a−2) |
| a+7 | p unpaired; pairs (−7,−6), (−5,−4), (−3,−2); (−1,a+7) ~ (−a,a−1) |

General exits: (−a,j) exits left to (−1,j+8), and (−1,j) exits right to (−a,j−8) for j ≥ 9.

Top rows: a−1 and a−2 have r = 6, 5 with w = 2c+1 odd, so they are P0. Row a−8 has r = 7 with w = 2c, so it is P0. Row 1 is P1.

## 5. Strips

Define the 2×a strips, with σ equal to the vertical rungs by (σ1) and rows of opposite type by the table:

- E_w = rows (8w, 8w+1), 1 ≤ w ≤ 2c+1;
- A_w = rows (8w+2, 8w+3), 0 ≤ w ≤ 2c+1;
- B_w = rows (8w+4, 8w+5), 0 ≤ w ≤ 2c+1;
- C_w = rows (8w+6, 8w+7), 0 ≤ w ≤ 2c.

The top rows used are a−6, a−4, a−2, a−8, all ≤ a−2.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, running from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row).

*Proof.* From the right exit the walk alternates rung, step left in the other row, rung, step left. The P1 row supplies the steps (i,i+1) with i odd and the P0 row those with i even. Since a is odd, it ends on a rung in column −a in the P0 row. ∎

Directions:

- A_w and C_w: lower-right to upper-left for w even; upper-right to lower-left for w odd.
- B_w and E_w: upper-right to lower-left for w even; lower-right to upper-left for w odd.

**Modified strips** (columns −a,…,−2, same argument):

- **A_0′**: (−2,3) σ (−2,2) τ (−3,2) σ (−3,3) τ (−4,3) … ending at (−a,3), which exits left.
- **B_0′**: (−2,4) σ (−2,5) τ (−3,5) σ (−3,4) τ (−4,4) … ending at (−a,4), which exits left.

Each has 2a−2 cells. C_0 is unmodified, since (−1,6)~(−1,7) is a rung.

**Linking.** Using (−a,j) ~ (−1,j+8), in every family the left exit of strip w is τ-paired with the right exit of strip w+1: the rows agree and the type alternates with w. This gives four strands, each starting and ending with a rung:

- **ℰ**: E_1,…,E_{2c+1}, from (−1,8), whose τ-partner is (−8,a), to (−a,a−6), whose τ-partner is (−1,a+2).
- **𝒜**: A_0′, A_1,…,A_{2c+1}, from (−2,3), partner (−8,a+3), to (−a,a−5), partner (−1,a+3).
- **ℬ**: B_0′, B_1,…,B_{2c+1}, from (−2,4), partner (−7,a+4), to (−a,a−2), partner (−1,a+6).
- **𝒞**: C_0,…,C_{2c}, from (−1,6), partner (−8,a+6), to (−a,a−8), partner (−1,a).

All of this holds for c = 0.

**Leftover cells:** row 1, row a−1, the 62 short-row turn cells, (−1,2) and (−1,5).

Count: strands (8c+6)·2a − 4 = a²−3a−4, leftover 2a+64, total a²−a+60 = m−a−4 = |T|.

Leftover τ-pairs outside the table:

- Row 1: (i,i+1) for i odd ≤ −3; (−1,1) ~ (−8,a+1).
- Row a−1: (i,i+1) for i even; (−a,a−1) ~ (−1,a+7).
- (−1,2) ~ (−8,a+2) and (−1,5) ~ (−7,a+5).

## 6. The walk from p

1. p σ (−a,1) τ (−a+1,1) σ (−7,a+7) τ (−6,a+7) σ (−a+2,1) τ (−a+3,1) σ (−5,a+7) τ (−4,a+7) σ (−a+4,1) τ (−a+5,1) σ (−3,a+7) τ (−2,a+7) σ (−a+6,1) τ (−a+7,1) σ (−1,a+7) τ (−a,a−1) σ (−a+8,1).
2. For t = 0,1,…,(a−11)/2:
   (−a+8+2t,1) τ (−a+9+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+10+2t,1).
   This is valid because −a+8+2t is odd and ≤ −3, −a+1+2t is even, and both row-(a−1) columns are ≤ −9, so (σ2) applies. It ends at (−1,1).
3. (−1,1) τ (−8,a+1) σ (−8,a+2) τ (−1,2) σ (−1,5) τ (−7,a+5) σ (−7,a+6) τ (−6,a+6) σ (−6,a+5) τ (−5,a+5) σ (−5,a+6) τ (−4,a+6) σ (−4,a+5) τ (−3,a+5) σ (−3,a+6) τ (−2,a+6) σ (−2,a+5) τ (−1,a+5) σ (−1,a+6) τ (−a,a−2).
4. Traverse ℬ backwards to (−2,4); then τ to (−7,a+4).
5. (−7,a+4) σ (−7,a+3) τ (−6,a+3) σ (−6,a+4) τ (−5,a+4) σ (−5,a+3) τ (−4,a+3) σ (−4,a+4) τ (−3,a+4) σ (−3,a+3) τ (−2,a+3) σ (−2,a+4) τ (−1,a+4) σ (−1,a+3) τ (−a,a−5).
6. Traverse 𝒜 backwards to (−2,3); then τ (−8,a+3) σ (−8,a+6) τ (−1,6).
7. Traverse 𝒞 forwards to (−a,a−8); then τ to (−1,a).
8. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−7,a) σ (−7,a−1) τ (−8,a−1) σ (−8,a) τ (−1,8).
9. Traverse ℰ forwards to (−a,a−6); then τ to (−1,a+2).
10. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−5,a+2) σ (−5,a+1) τ (−6,a+1) σ (−6,a+2) τ (−7,a+2) σ (−7,a+1) = q. Stop.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 4, 6, 7, 9.
- Row 1: −a,…,−a+7 (step 1), −a+8,…,−1 (step 2).
- Row a−1: −a (step 1), −a+1,…,−9 (step 2), −8,…,−1 (step 8).
- Row a: step 8.
- Rows a+1 and a+2: column −8 (step 3), columns −7,…,−1 (step 10).
- Rows a+3 and a+4: columns −7,…,−1 (step 5), and (−8,a+3) (step 6).
- Rows a+5 and a+6: columns −7,…,−1 (step 3), and (−8,a+6) (step 6).
- Row a+7: step 1.
- (−1,2) and (−1,5): step 3.

The walk therefore visits all |T| turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a−4 spokes, and m−a−4 ≥ (2m−1)/3 ⟺ a²−3a+53 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 15 (mod 16), the construction with R = {m−a,…,m−1} ∪ {x(−1,3), x(−1,4), x(0,4), x(0,5)} and (p,q) = (x(0,7), x(1,1)) is a Hamiltonian path of GP(a²+64, k) with m−a−4 ≥ (2m−1)/3 spokes. No small case is excluded: the smallest member a = 15 (c = 0) is covered by the general argument, which only needs a ≥ 11 in step 2.

**Not proved:** the other odd residue classes of a mod 16. There the rim order of rows, the X(j) parities, the phase table and the patch all change, and I did not treat them.
