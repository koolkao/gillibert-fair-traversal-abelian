# Proof for a ≡ 9 (mod 20), a ≥ 29 (a = 9 excluded)

Write a = 20c+9 with c ≥ 1. I derived this by hand with no computer check on my side. The case a = 9 is excluded because the domain below needs a ≥ 10; it rests on your computer check.

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0).

The count is a(a−10)+10(a+10) = m. D is a fundamental domain: lattice norms are m(u²+v²), and a difference of two cells of D is (d,e) with |d| < a, 0 ≤ e ≤ a+9, so its norm is < 2a²+18a+81 < 4m. The lattice vectors of norm m or 2m with e ≥ 0 are (a,10), (−10,a), (a−10,a+10), (−a−10,a−10). All are excluded by |d| < a or e ≤ a+9 except (−10,a), which would need an upper cell in a tall column i ≥ −10 and a lower cell in column i+10 ≥ 0.

Rows 1,…,a−1 are full. Rows a,…,a+9 are short (i = −10,…,−1). R is row 0, and the turn cells are rows 1,…,a+9, so |T| = m−a.

Ends: p = (−2,6), and q = (1,2) ≡ (−9,a+2) (add (−10,a)).

## 2. σ (inner pairing)

Every inner chain is a single cell (i,0). Its neighbours are (i,1) and the top of the column below it. The gaps have a−3 or a+7 cells, both even, so:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+8 (tall). In particular, for i ≥ −10: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6), (i,a+7)~(i,a+8).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −11.
- **(σ3)** (i,a+9) ~ (i+10−a,1) for −10 ≤ i ≤ −1.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−10) if j ≥ 10, and to (−10,j+a) if j ≤ 9. Also x = 0 is (−10,a). Since a ≡ 9 (mod 10), the row order is (stars mark short rows):

a*, a−10,…,9, (a+9)*, a−1,…,8, (a+8)*, a−2,…,7, …, (a+2)*, a−8,…,1, (a+1)*, a−9,…,10, 0.

Group 0 is row a followed by 2c full rows. Group t (1 ≤ t ≤ 8) is row a+10−t followed by the 2c+1 full rows ≡ 9−t (mod 10). Group 9 is row a+1 followed by rows 20c,…,10, then row 0. With S_t = 10t + (2c+(t−1)(2c+1))a for 1 ≤ t ≤ 9:

- X(a) = 0 and X(a−10n) = 10+(n−1)a for 1 ≤ n ≤ 2c;
- X(a+10−t) = S_t and X(a+10−t−10n) = S_t+10+(n−1)a.

Check: X(0) = S_9+10+2ca = 100+(20c+8)a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+10. Since S_t ≡ t−1 (mod 2), writing a full row as j = 10w+r with 0 ≤ r ≤ 9:

- full rows: x ≡ i+w+r+1 (mod 2);
- row a: x ≡ i; row a+s for 1 ≤ s ≤ 9: x ≡ i+s+1.

Ends:

- p = X(6)−2+a = 38+(8c+3)a, which is odd. Check: 10p = 380+(4a−6)a ≡ −20−6a.
- q = S_8+1 = 81+(16c+7)a, which is even. Check: 10q = 810+(8a−2)a ≡ 10−2a.
- p < q.

## 4. τ (rim pairing)

The only run is row 0. It joins its neighbours x = m−a−1 = (−1,10) and x = 0 = (−10,a). The blocks [1,p−1], [p+1,q−1], [q+1,m−a−2] have even sizes, and their first elements are odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For p < x < q the rule is reversed. p and q are unpaired.

The reversed segment consists of (−1,6), all of groups 4–7 (rows a+6, a+5, a+4, a+3 and all full rows with r ∈ {2,3,4,5}), and (−10,a+2).

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left. Call a short row **type E** if its pairs are (−9,−8),(−7,−6),(−5,−4),(−3,−2) and both −10 and −1 exit. Call it **type C** if its pairs are (−10,−9),…,(−2,−1).

| row | type |
|---|---|
| 10w+r, r ∈ {1,2,4,7,9} | P1 if w even, P0 if w odd |
| 10w+r, r ∈ {0,3,5,8}; r = 6 with w ≥ 1 | P1 if w odd, P0 if w even |
| row 6 | (−a,6) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −4; p unpaired; (−1,6) exits right |
| a, a+1, a+4, a+6, a+7, a+9 | E |
| a+3, a+5, a+8 | C |
| a+2 | (−10,a+2) exits left; q unpaired; pairs (−8,−7),(−6,−5),(−4,−3),(−2,−1) |

Exits:

- (−1,j) exits right to (−a,j−10) for j ≥ 11, and to (−10,a+j) for 1 ≤ j ≤ 9.
- (−1,10) ~ (−10,a), across row 0.
- (−a,j) exits left to (−1,j+10).
- (−1,a+s) exits right to (−a,a+s−10).

The types match across every exit. For example, the top rows 20c+r of type P0 are r = 0,3,5,6,8, leading to the E rows a+1, a+4, a+6, a+7, a+9, and row a−10 (P0) leads to row a.

## 5. Strips

For r ∈ {0,2,4,6,8} let S_{r,w} = rows (10w+r, 10w+r+1). All are 2×a strips whose σ is the vertical rungs, since the rows lie in 2,…,a−2. Ranges: w = 1,…,2c for r = 0; w = 0,…,2c for r = 2,4,6; w = 0,…,2c−1 for r = 8. By the table the two rows always have opposite types.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, in the P1 row) to the left exit cell (column −a, in the P0 row).

*Proof.* From the right exit the walk alternates rung, step left in the other row, rung, step left, and so on. The P1 row steps from even to odd columns and the P0 row from odd to even. Since a is odd it ends on a rung in column −a, in the P0 row. ∎

Directions:

- r ∈ {2,4}: lower-right to upper-left for w even; upper-right to lower-left for w odd.
- r ∈ {0,6,8}: lower-right to upper-left for w odd; upper-right to lower-left for w even.

**Modified strip S′_{6,0}** (rows 6,7, columns −a,…,−2): p σ (−2,7) τ (−3,7) σ (−3,6) τ (−4,6) σ (−4,7) τ (−5,7) … ending with (−a,7) σ (−a,6), which exits left to (−1,16). The cells (−1,6), (−1,7) are left out; (−1,6) σ (−1,7).

**Linking.** (−a,j) ~ (−1,j+10) joins the left exit of S_{r,w} to the right exit of S_{r,w+1}, which is in the same position (upper or lower) because directions alternate in w. This gives five strands:

| strand | strips | start (τ-partner) | end (τ-partner) |
|---|---|---|---|
| 𝒮₀ | S_{0,1},…,S_{0,2c} | (−1,10) (~ (−10,a)) | (−a,a−9) (~ (−1,a+1)) |
| 𝒮₂ | S_{2,0},…,S_{2,2c} | (−1,2) (~ (−10,a+2)) | (−a,a−6) (~ (−1,a+4)) |
| 𝒮₄ | S_{4,0},…,S_{4,2c} | (−1,4) (~ (−10,a+4)) | (−a,a−4) (~ (−1,a+6)) |
| 𝒮₆ | S′_{6,0}, S_{6,1},…,S_{6,2c} | p | (−a,a−3) (~ (−1,a+7)) |
| 𝒮₈ | S_{8,0},…,S_{8,2c−1} | (−1,9) (~ (−10,a+9)) | (−a,a−10) (~ (−1,a)) |

**Leftover cells:** row 1, row a−1, the 100 short-row cells, and (−1,6), (−1,7).

Count: the strands hold (10c+3)·2a−2 = a²−3a−2 cells, and a²−3a−2+2a+100+2 = m−a = |T|.

Leftover τ-pairs:

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−10,a+1).
- Row a−1 (P0): (i,i+1) for i even, −a+1 ≤ i ≤ −2; (−a,a−1) ~ (−1,a+9).
- (−1,6) ~ (−10,a+6) and (−1,7) ~ (−10,a+7).

## 6. The walk from p

**Ladder.** Take a rung-joined pair of short rows where one is type C and the other type E. Enter at column −1 of the E row by τ. The walk then goes σ, τ (in C), σ, τ (in E), … through columns −1, −2, …, −10, covers all 20 cells, and ends at column −10 of the E row. The reverse also holds. The C pairs are (even,odd) and the E pairs are (odd,even), and 10 is even.

1. Traverse 𝒮₆ from p to (−a,a−3); then τ to (−1,a+7).
2. Ladder on rows a+7 (E), a+8 (C): (−1,a+7) σ (−1,a+8) τ (−2,a+8) σ (−2,a+7) τ (−3,a+7) σ (−3,a+8) … τ (−10,a+8) σ (−10,a+7). Then τ (−1,7) σ (−1,6) τ (−10,a+6). Then the reverse ladder on rows a+6 (E), a+5 (C): (−10,a+6) σ (−10,a+5) τ (−9,a+5) σ (−9,a+6) τ (−8,a+6) … τ (−1,a+5) σ (−1,a+6). Then τ (−a,a−4).
3. Traverse 𝒮₄ backwards from (−a,a−4) to (−1,4); then τ to (−10,a+4).
4. Reverse ladder on rows a+4 (E), a+3 (C): (−10,a+4) σ (−10,a+3) τ (−9,a+3) σ (−9,a+4) τ (−8,a+4) … τ (−1,a+3) σ (−1,a+4). Then τ (−a,a−6).
5. Traverse 𝒮₂ backwards from (−a,a−6) to (−1,2); then τ (−10,a+2) σ (−10,a+1) τ (−1,1).
6. For t = 0,1,…,(a−13)/2:
   (−1−2t,1) σ (−11−2t,a−1) τ (−12−2t,a−1) σ (−2−2t,1) τ (−3−2t,1).
   This is valid because −12−2t is even and ≥ −a+1, both row-(a−1) columns are ≤ −11 so (σ2) applies, and −3−2t is odd. It ends at (−a+10,1).
7. (−a+10,1) σ (−a,a−1) τ (−1,a+9) σ (−a+9,1) τ (−a+8,1) σ (−2,a+9) τ (−3,a+9) σ (−a+7,1) τ (−a+6,1) σ (−4,a+9) τ (−5,a+9) σ (−a+5,1) τ (−a+4,1) σ (−6,a+9) τ (−7,a+9) σ (−a+3,1) τ (−a+2,1) σ (−8,a+9) τ (−9,a+9) σ (−a+1,1) τ (−a,1) σ (−10,a+9) τ (−1,9).
8. Traverse 𝒮₈ from (−1,9) to (−a,a−10); then τ to (−1,a).
9. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−7,a) σ (−7,a−1) τ (−8,a−1) σ (−8,a) τ (−9,a) σ (−9,a−1) τ (−10,a−1) σ (−10,a) τ (−1,10).
10. Traverse 𝒮₀ from (−1,10) to (−a,a−9); then τ to (−1,a+1).
11. (−1,a+1) σ (−1,a+2) τ (−2,a+2) σ (−2,a+1) τ (−3,a+1) σ (−3,a+2) τ (−4,a+2) σ (−4,a+1) τ (−5,a+1) σ (−5,a+2) τ (−6,a+2) σ (−6,a+1) τ (−7,a+1) σ (−7,a+2) τ (−8,a+2) σ (−8,a+1) τ (−9,a+1) σ (−9,a+2) = q. Stop.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 1, 3, 5, 8, 10.
- Rows a+5,…,a+8 and (−1,6), (−1,7): step 2.
- Rows a+3 and a+4: step 4.
- Rows a+1 and a+2: column −10 (step 5), columns −9,…,−1 (step 11).
- Row a+9: step 7.
- Row a: step 9.
- Row 1: columns −a+10,…,−1 (step 6), −a,…,−a+9 (step 7).
- Row a−1: columns −a+1,…,−11 (step 6), −a (step 7), −10,…,−1 (step 9).

The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+101 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved** (given the stated reduction to the alternating σ/τ walk): for every a ≡ 9 (mod 20) with a ≥ 29, the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,6), x(1,2)) is a Hamiltonian path of GP(a²+100, k) with m−a ≥ (2m−1)/3 spokes.

**Not proved here:**

- a = 9. The domain needs a ≥ 10 (there are no short columns otherwise), so this case rests on the computer check alone.
- The other residue classes of a mod 20. There the rim order of rows, the parities and the phase table all change, and I did not treat them.
