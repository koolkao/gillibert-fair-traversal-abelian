# Proof for a ≡ 13 (mod 20), all a ≥ 13 (no exclusions)

Write a = 20c+13, c ≥ 0. All coordinates (i,j) are in the domain D below. This was derived by hand with no computer run; I only spot-checked the phase table numerically for a = 13 (m = 269, k = 187, p = 69, q = 188).

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0).

The count is a(a−10)+10(a+10) = m. D is a fundamental domain:

- Lattice norms are m(u²+v²), and a difference of two cells of D has norm ≤ (a−1)²+(a+9)² < 4m.
- So up to sign only (a,10), (−10,a), (a−10,a+10), (a+10,10−a) could occur. The first and last have |d| ≥ a.
- (−10,a) would put a cell at row ≥ a in a column ≤ −11, which is short.
- (a−10,a+10) needs a row ≥ a+10.

Rows 1,…,a−1 are full (width a). Rows a,…,a+9 are short (i = −10,…,−1).

R = row 0. The ends are p = (0,9)+(−10,a) = **(−10,a+9)** and q = (1,1)+(−10,a) = **(−9,a+1)**.

## 2. σ (inner pairing)

Every R cell (i,0) is a chain of length one. Its neighbours are (i,1) and the top cell of the column mapping onto it. The remaining cells of a column are rows 2,…,a−2 (short) or 2,…,a+8 (tall), an even number in both cases. Hence:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+8 (tall). In particular, for i ≥ −10: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6), (i,a+7)~(i,a+8).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −11.
- **(σ3)** (−10+s,a+9) ~ (−a+s,1) for s = 0,…,9.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−10) if j ≥ 10, and to (−10,j+a) if j ≤ 9. Also x = 0 is (−10,a). Since a ≡ 3 (mod 10), the row order is (stars mark short rows):

a*, a−10,…,3, (a+3)*, a−7,…,6, (a+6)*, a−4,…,9, (a+9)*, a−1,…,2, (a+2)*, a−8,…,5, (a+5)*, a−5,…,8, (a+8)*, a−2,…,1, (a+1)*, a−9,…,4, (a+4)*, a−6,…,7, (a+7)*, a−3,…,10, 0.

The s-th short row (s = 0,…,9) is a+e_s with e_s = 3s mod 10. It is followed by 2c+1 full rows, except after a+9 (s = 3) and a+8 (s = 6), where there are 2c+2. Let F_s be the number of full rows before it:

| s | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| e_s | 0 | 3 | 6 | 9 | 2 | 5 | 8 | 1 | 4 | 7 |
| F_s | 0 | 2c+1 | 4c+2 | 6c+3 | 8c+5 | 10c+6 | 12c+7 | 14c+9 | 16c+10 | 18c+11 |
| F_s mod 2 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |

With X(j) the x-value of the leftmost cell of row j:

- X(a+e_s) = 10s + F_s·a
- X(a+e_s−10n) = 10(s+1) + (F_s+n−1)a for n ≥ 1

Check: X(0) = 100+(18c+11+2c+1)a = 100+(a−1)a = m−a.

A short-row cell has x = X+i+10, so x ≡ F_s+i (mod 2). A full-row cell has x = X+i+a, so x ≡ F_s+n+i (mod 2).

Write a full row as j = 10w+r with 1 ≤ r ≤ 10. Then r ≡ 3+e_s (mod 10), and n = 2c+1−w for r ∈ {3,…,10}, n = 2c+2−w for r ∈ {1,2}. The range is w = 0,…,2c for r ≥ 3 and w = 0,…,2c+1 for r ∈ {1,2}.

## 4. τ (rim pairing)

The only rim run is row 0. Its neighbours are m−a−1 = (−1,10) and 0 = (−10,a), so **(−1,10) ~ (−10,a)**.

The ends are p = X(a+9) = 30+(6c+3)a, which is odd, and q = X(a+1)+1 = 71+(14c+9)a, which is even, with p < q. The blocks [1,p−1], [p+1,q−1], [q+1,m−a−2] have even sizes and their first elements are odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For p < x < q the rule is reversed. p and q are unpaired.

The reversed segment consists of row a+9 for i ≥ −9, all rows ≡ 2 (mod 10), row a+2, all rows ≡ 5, row a+5, all rows ≡ 8, row a+8, all rows ≡ 1, and the cell (−10,a+1).

Call a full row **P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **P0** if its pairs have i even, so (−a,j) exits left. A row is P1 iff F_s+n is even in normal phase, and iff F_s+n is odd in reversed phase. Evaluating for each r:

| row | type |
|---|---|
| 10w+r, r ∈ {1,2,4,6,8,10} | P1 if w even, P0 if w odd |
| 10w+r, r ∈ {3,5,7,9} | P0 if w even, P1 if w odd |
| a, a+2, a+4, a+6, a+8 ("open") | (−10) exits left; pairs (−9,−8), (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+3, a+5, a+7 ("closed") | pairs (−10,−9), (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+9 | p unpaired; pairs (−9,−8), (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+1 | (−10) exits left; q unpaired; pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |

For example, r = 2 has s = 3, F odd, n ≡ w and is reversed, so it is P1 iff w is even. r = 3 has s = 0, F even, n ≡ w+1 and is normal, so it is P1 iff w is odd. The other eight cases are the same computation.

Exits:

- (−1,j) exits right to (−a,j−10) for j ≥ 11, and to (−10,a+j) for 1 ≤ j ≤ 9.
- (−a,j) exits left to (−1,j+10) for 1 ≤ j ≤ a−1.
- (−10,a+e) exits left to (−1,e) for e ≥ 1.

## 5. Strips

For w = 0,…,2c define five families of 2×a strips, with σ equal to the vertical rungs by (σ1):

- A_w = rows (10w+2, 10w+3)
- B_w = rows (10w+4, 10w+5)
- C_w = rows (10w+6, 10w+7)
- D_w = rows (10w+8, 10w+9)
- E_w = rows (10w+10, 10w+11)

The top row used is 20c+11 = a−2, so all rungs are valid. By the table, the lower row of every strip is P1 iff w is even, and the upper row has the opposite type. This includes E_w, whose upper row is 10(w+1)+1.

**Zigzag lemma.** In each strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row). For w even it goes lower-right to upper-left; for w odd, upper-right to lower-left.

*Proof.* Starting at the right exit, the walk alternates rung, τ-step left in the other row, rung, τ-step left, and so on. The P0 row pairs (i,i+1) with i even and the P1 row with i odd, so each step moves one column left. Since a is odd, it reaches column −a in the P1 row and ends with a rung to (−a, P0 row). ∎

No strip is modified, because there is no patch and both ends lie in short rows.

**Linking.** Using (−a,j) ~ (−1,j+10): for w even, the upper-left of X_w is paired with the upper-right of X_{w+1}; for w odd, lower-left with lower-right. In both cases that is the right exit of X_{w+1}. So each family is one strand X_0, X_1, …, X_{2c}, starting and ending with a rung:

| strand | start | τ-partner of start | end | τ-partner of end |
|---|---|---|---|---|
| 𝒜 | (−1,2) | (−10,a+2) | (−a,a−10) | (−1,a) |
| ℬ | (−1,4) | (−10,a+4) | (−a,a−8) | (−1,a+2) |
| 𝒞 | (−1,6) | (−10,a+6) | (−a,a−6) | (−1,a+4) |
| 𝒟 | (−1,8) | (−10,a+8) | (−a,a−4) | (−1,a+6) |
| ℰ | (−1,10) | (−10,a) | (−a,a−2) | (−1,a+8) |

For c = 0 each strand is a single strip and the formulas still hold.

**Leftover cells:** row 1, row a−1, and the 100 short-row cells. Count: 5(2c+1)·2a + 2a + 100 = a(a−3)+2a+100 = m−a = |T|.

Leftover τ-pairs outside the short rows:

- Row 1 (w = 0, P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−10,a+1).
- Row a−1 (r = 2, w = 2c+1, P0): (i,i+1) for i even, −a+1 ≤ i ≤ −2; (−a,a−1) ~ (−1,a+9).

## 6. The walk from p

1. p = (−10,a+9) σ (−a,1) τ (−a+1,1) σ (−9,a+9) τ (−8,a+9) σ (−a+2,1) τ (−a+3,1) σ (−7,a+9) τ (−6,a+9) σ (−a+4,1) τ (−a+5,1) σ (−5,a+9) τ (−4,a+9) σ (−a+6,1) τ (−a+7,1) σ (−3,a+9) τ (−2,a+9) σ (−a+8,1) τ (−a+9,1) σ (−1,a+9) τ (−a,a−1) σ (−a+10,1).
   The σ steps are (σ3), and the last is (σ2) with i = −a ≤ −11.
2. For t = 0,1,…,(a−13)/2:
   (−a+10+2t,1) τ (−a+11+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+12+2t,1).
   This is valid because −a+10+2t is odd and ≤ −3, −a+1+2t is even, and both row-(a−1) columns are ≤ −11, so (σ2) applies. It ends at (−1,1).
3. (−1,1) τ (−10,a+1) σ (−10,a+2) τ (−1,2).
4. Traverse 𝒜 from (−1,2) to (−a,a−10); then τ to (−1,a).
5. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−7,a) σ (−7,a−1) τ (−8,a−1) σ (−8,a) τ (−9,a) σ (−9,a−1) τ (−10,a−1) σ (−10,a) τ (−1,10).
6. Traverse ℰ from (−1,10) to (−a,a−2); then τ to (−1,a+8).
7. **Short zigzag Z(a+7,a+8).** Row a+7 is closed and row a+8 is open:
   (−1,a+8) σ (−1,a+7) τ (−2,a+7) σ (−2,a+8) τ (−3,a+8) σ (−3,a+7) τ (−4,a+7) σ (−4,a+8) τ (−5,a+8) σ (−5,a+7) τ (−6,a+7) σ (−6,a+8) τ (−7,a+8) σ (−7,a+7) τ (−8,a+7) σ (−8,a+8) τ (−9,a+8) σ (−9,a+7) τ (−10,a+7) σ (−10,a+8) τ (−1,8).
8. Traverse 𝒟 from (−1,8) to (−a,a−4); then τ to (−1,a+6).
9. Z(a+5,a+6): the walk of step 7 with rows a+5 (closed) and a+6 (open), from (−1,a+6) to (−10,a+6); then τ to (−1,6).
10. Traverse 𝒞 from (−1,6) to (−a,a−6); then τ to (−1,a+4).
11. Z(a+3,a+4): the same with rows a+3 (closed) and a+4 (open), from (−1,a+4) to (−10,a+4); then τ to (−1,4).
12. Traverse ℬ from (−1,4) to (−a,a−8); then τ to (−1,a+2).
13. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−5,a+2) σ (−5,a+1) τ (−6,a+1) σ (−6,a+2) τ (−7,a+2) σ (−7,a+1) τ (−8,a+1) σ (−8,a+2) τ (−9,a+2) σ (−9,a+1) = q. Stop, since q has no τ-partner.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands 𝒜, ℰ, 𝒟, 𝒞, ℬ: steps 4, 6, 8, 10, 12.
- Row 1: −a,…,−a+9 (step 1), −a+10,…,−1 (steps 1–2).
- Row a−1: −a (step 1), −a+1,…,−11 (step 2), −10,…,−1 (step 5).
- Row a+9: step 1.
- Row a: step 5.
- Rows a+7 and a+8: step 7. Rows a+5 and a+6: step 9. Rows a+3 and a+4: step 11.
- Rows a+1 and a+2: column −10 (step 3), columns −9,…,−1 (step 13).

The walk therefore visits all m−a turn cells once each and ends at q, so the edge set is a single Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+101 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 13 (mod 20), a ≥ 13, the construction with R = {m−a,…,m−1} and (p,q) = (x(0,9), x(1,1)) is a Hamiltonian path of GP(a²+100, k) with m−a ≥ (2m−1)/3 spokes. No small case is excluded: the argument needs only a ≥ 11 (so that short columns exist and step 1 fits), and a = 13 (c = 0) is covered, with step 2 reducing to t = 0 and each strand to one strip.

**Not proved:** any other residue class of a mod 20. There the rim order of rows, the F_s parities, the phase table and the positions of p and q all change, and I did not treat them.
