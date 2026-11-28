# Proof for a ≡ 1 (mod 16), a ≥ 17 (no exclusions)

Write a = 16c+1 with c ≥ 1. This was derived by hand, with no computer check on my side. The seven positions C, A, B, p, E₁, q, E₂ of §3 were each cross-checked against x(i,j) = i+jk by multiplying by 8.

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m. D is a fundamental domain: a difference (d,e) of two cells has |d| ≤ a−1 and |e| ≤ a+7, so d²+e² < 3m, and a lattice vector u(a,8)+v(−8,a) has norm m(u²+v²). Hence u²+v² ≤ 2. The vectors ±(a,8) and ±(a+8,8−a) have |d| ≥ a, ±(a−8,a+8) has |e| > a+7, and ±(−8,a) would need column i−8 to be tall with i ≤ −1.

Rows 1,…,a−1 are full. Rows a,…,a+7 are short (i = −8,…,−1).

Adding (−8,a) gives (0,j) ≡ (−8,a+j) and (2,j) ≡ (−6,a+j). So in D:

- R = row 0 ∪ {(−1,3), (−1,4), (−8,a+2), (−8,a+3), (−6,a−2), (−6,a−1)};
- p = (−8,a−3), q = (−8,a−1).

## 2. σ (inner pairing)

Above the top of a short column i lies (i+8,0); above the top of a tall column i lies (i+8−a,0). The inner chains are the single cells of row 0 and the three vertical pairs of patch cells. Each patch pair occupies rows (odd, even), so every gap is even and σ is:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall), except the six rungs that meet a patch cell.
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9.
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7.
- **(σ4)** (−1,2) ~ (−1,5); (−8,a+1) ~ (−8,a+4); (−6,a−3) ~ (−6,a).

In tall columns (σ1) includes (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6), apart from the (σ4) replacements.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−8) if j ≥ 8, and to (−8,a+j) if j ≤ 7. Also x = 0 is (−8,a). Since a ≡ 1 (mod 8), the row order is, for s = 0,…,7 in turn: (a+s)*, a+s−8, a+s−16, …, s+1; then row 0 (stars mark short rows).

For s = 0,…,7 and n = 1,…,2c:

- X(a+s) = 8s + 2cs·a
- X(a+s−8n) = 8(s+1) + (2cs+n−1)a

Check: X(0) = 64+16c·a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+8. Write a full row as j = 8w+r with 1 ≤ r ≤ 8 and 0 ≤ w ≤ 2c−1; then n = 2c−w. Hence:

- short rows: x ≡ i (mod 2);
- full rows: x ≡ i+w (mod 2).

Positions of the patch cells and ends:

| cell | x | parity |
|---|---|---|
| (−8,a+2) | C = 16+4ca | even |
| (−1,3), (−8,a+3) | A, A+1 with A = 23+6ca | A odd |
| (−1,4) | B = 31+8ca | odd |
| p = (−8,a−3) | 40+(10c+1)a | odd |
| (−6,a−2) | E₁ = 50+(12c+1)a | odd |
| q = (−8,a−1) | 56+(14c+1)a | odd |
| (−6,a−1) | E₂ = q+2 | odd |

So C < A < B < p < E₁ < q < E₂ < m−a.

## 4. τ (rim pairing)

The rim runs are {C}, {A,A+1}, {B}, {E₁}, {E₂} and row 0. The through-run pairs are (C−1,C+1), (A−1,A+2), (B−1,B+1), (E₁−1,E₁+1), (q+1,q+3) and (m−a−1,0). None of these cells is p or q.

The blocks are [1,C−2], [C+2,A−2], [A+3,B−2], [B+2,p−1], [p+1,E₁−2], [E₁+2,q−1], [E₂+2,m−a−2]. All have even size, and their first elements are odd, even, even, odd, even, odd, odd. Therefore:

> **Normal rule:** odd x pairs with the next turn cell, even x with the previous. It holds on [1,C−2], [B+2,p−1], [E₁+2,q−1], [E₂+2,m−a−2]. On [C+2,B−2] and [p+1,E₁−2] the rule is **reversed**.

Call a full row **P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **P0** if i is even, so (−a,j) exits left. A normal row is P1 for w even and P0 for w odd; a reversed row is the opposite.

Reading off the segments in rim order:

| row | τ |
|---|---|
| r ∈ {1,2,5,7,8} (rows ≤ a−8 for r = 7, 8) | normal: P1 if w even, P0 if w odd |
| r ∈ {3,4,6} (rows ≤ a−11 for r = 6) | reversed: P0 if w even, P1 if w odd |
| row 2 | P1, but (−1,2) ~ (−7,a+2) |
| row 3 | P0 on i ≤ −3; (−2,3) ~ (−7,a+3) |
| row 4 | P0 on i ≤ −3; (−2,4) ~ (−8,a+4) |
| row a−3 | (−a) exits left; pairs (i,i+1), i even, −a+1 ≤ i ≤ −10; p unpaired; (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| row a−2 | pairs (i,i+1), i odd, −a ≤ i ≤ −9; (−7)~(−5); (−4,−3), (−2,−1) |
| row a−1 | (−a) exits left; pairs (i,i+1), i even, −a+1 ≤ i ≤ −10; q unpaired; (−7)~(−5); (−4,−3), (−2,−1) |
| rows a, a+1, a+5, a+7 | (−8) exits left; (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| rows a+2, a+3 | (−7) paired as in rows 2, 3 above; (−6,−5), (−4,−3), (−2,−1) |
| row a+4 | (−8,a+4) ~ (−2,4); (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| row a+6 | (−8,−7), (−6,−5), (−4,−3), (−2,−1) |

Exits:

- (−1,j) exits right to (−a,j−8) for j ≥ 9, and to (−8,a+j) for j ≤ 7.
- (−1,8) ~ (−8,a), across row 0.
- (−a,j) exits left to (−1,j+8).

## 5. Strips

Define the 2×a strips, each with rows of opposite type and σ equal to the vertical rungs:

- A_w = rows (8w+2, 8w+3), 0 ≤ w ≤ 2c−1;
- B_w = rows (8w+4, 8w+5), 0 ≤ w ≤ 2c−1;
- C_w = rows (8w+6, 8w+7), 0 ≤ w ≤ 2c−2;
- D_w = rows (8w+8, 8w+9), 0 ≤ w ≤ 2c−2.

In D_w the two rows are both normal but have w of opposite parity, so they are still of opposite type.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, in the P1 row) to the left exit cell (column −a, in the P0 row).

*Proof.* From the right exit the walk alternates rung, step left in the other row, rung, step left. The row parities make each step a τ-pair. Since a is odd it ends on a rung in column −a, in the P0 row. ∎

Directions:

- A_w and D_w: lower-right to upper-left for w even; upper-right to lower-left for w odd.
- B_w and C_w: upper-right to lower-left for w even; lower-right to upper-left for w odd.

**Modified strips** (same argument on the surviving columns):

- **A_0′** (rows 2,3, columns −a,…,−2): (−2,3) σ (−2,2) τ (−3,2) σ (−3,3) τ (−4,3) … ending at (−a,3), which exits left.
- **B_0′** (rows 4,5, columns −a,…,−2): (−2,4) σ (−2,5) τ (−3,5) σ (−3,4) τ (−4,4) … ending at (−a,4), which exits left.
- **P′** (rows a−3,a−2, columns −a,…,−8): p σ (−8,a−2) τ (−9,a−2) σ (−9,a−3) τ (−10,a−3) σ (−10,a−2) … ending at (−a,a−3), which exits left to (−1,a+5).
- **C′** (13 cells): (−1,a−3) σ (−1,a−2) τ (−2,a−2) σ (−2,a−3) τ (−3,a−3) σ (−3,a−2) τ (−4,a−2) σ (−4,a−3) τ (−5,a−3) σ (−5,a−2) τ (−7,a−2) σ (−7,a−3) τ (−6,a−3), whose σ-partner is (−6,a).

**Linking.** Using (−a,j) ~ (−1,j+8), the end of each strip is τ-paired with the start of the next strip of the same letter (the left end's row is 8 below the next strip's right-exit row in every parity case). This gives five strands:

- **𝒜**: (−2,3), A_0′, A_1, …, A_{2c−1}, ending at (−a,a−7), whose τ-partner is (−1,a+1). Its start has τ-partner (−7,a+3).
- **ℬ**: (−2,4), B_0′, B_1, …, B_{2c−1}, ending at (−a,a−4), whose τ-partner is (−1,a+4). Its start has τ-partner (−8,a+4).
- **𝒞**: (−1,7), C_0, …, C_{2c−2}, ending at (−a,a−11), then τ to (−1,a−3), then C′, ending at (−6,a−3), whose σ-partner is (−6,a). Its start has τ-partner (−8,a+7).
- **𝒟**: (−1,8), D_0, …, D_{2c−2}, ending at (−a,a−8), whose τ-partner is (−1,a). Its start has τ-partner (−8,a).
- **𝒫**: P′ from p, ending at (−a,a−3), whose τ-partner is (−1,a+5).

For c = 1 these are A_0′A_1, B_0′B_1, C_0C′, D_0 and P′, and the formulas still hold.

**Leftover cells:**

- row 1 (a cells);
- row a−1 without (−6,a−1) (a−1 cells, including q);
- the 62 short-row turn cells;
- (−1,2) and (−1,5).

Count: (4ac−2)+(4ac−2)+(4ac−2a+13)+(4ac−2a)+(2a−14) + (2a+63) = 16ac+58 = a²−a+58 = m−a−6 = |T|.

Row 1 is P1, with (−1,1) ~ (−8,a+1). Its σ-partners are (i−8,a−1) for i ≥ −a+8, by (σ2), and (i+a−8,a+7) for i ≤ −a+7, by (σ3).

## 6. The walk from p

1. Traverse 𝒫 from p to (−a,a−3); then τ to (−1,a+5).
2. (−1,a+5) σ (−1,a+6) τ (−2,a+6) σ (−2,a+5) τ (−3,a+5) σ (−3,a+6) τ (−4,a+6) σ (−4,a+5) τ (−5,a+5) σ (−5,a+6) τ (−6,a+6) σ (−6,a+5) τ (−7,a+5) σ (−7,a+6) τ (−8,a+6) σ (−8,a+5) τ (−1,5) σ (−1,2) τ (−7,a+2) σ (−7,a+1) τ (−6,a+1) σ (−6,a+2) τ (−5,a+2) σ (−5,a+1) τ (−4,a+1) σ (−4,a+2) τ (−3,a+2) σ (−3,a+1) τ (−2,a+1) σ (−2,a+2) τ (−1,a+2) σ (−1,a+1) τ (−a,a−7).
3. Traverse 𝒜 backwards from (−a,a−7) to (−2,3); then τ to (−7,a+3).
4. (−7,a+3) σ (−7,a+4) τ (−6,a+4) σ (−6,a+3) τ (−5,a+3) σ (−5,a+4) τ (−4,a+4) σ (−4,a+3) τ (−3,a+3) σ (−3,a+4) τ (−2,a+4) σ (−2,a+3) τ (−1,a+3) σ (−1,a+4) τ (−a,a−4).
5. Traverse ℬ backwards from (−a,a−4) to (−2,4); then τ to (−8,a+4).
6. (−8,a+4) σ (−8,a+1) τ (−1,1) σ (−9,a−1). Then for t = 0,1,…,(a−11)/2:
   (−9−2t,a−1) τ (−10−2t,a−1) σ (−2−2t,1) τ (−3−2t,1) σ (−11−2t,a−1).
   This is valid because −10−2t is even and ≥ −a+1, −3−2t is odd and ≥ −a+8, and both row-(a−1) columns are ≤ −9, so (σ2) applies. It ends at (−a,a−1).
7. (−a,a−1) τ (−1,a+7) σ (−a+7,1) τ (−a+6,1) σ (−2,a+7) τ (−3,a+7) σ (−a+5,1) τ (−a+4,1) σ (−4,a+7) τ (−5,a+7) σ (−a+3,1) τ (−a+2,1) σ (−6,a+7) τ (−7,a+7) σ (−a+1,1) τ (−a,1) σ (−8,a+7) τ (−1,7).
8. Traverse 𝒞 forwards from (−1,7) to (−6,a−3); then σ to (−6,a).
9. (−6,a) τ (−7,a) σ (−7,a−1) τ (−5,a−1) σ (−5,a) τ (−4,a) σ (−4,a−1) τ (−3,a−1) σ (−3,a) τ (−2,a) σ (−2,a−1) τ (−1,a−1) σ (−1,a) τ (−a,a−8).
10. Traverse 𝒟 backwards from (−a,a−8) to (−1,8); then τ (−8,a) σ (−8,a−1) = q. Stop: q has no τ-partner.

σ and τ alternate throughout. Each strand begins and ends with a σ-step and is entered and left by τ, except that 𝒞 is left by its final σ to (−6,a), after which step 9 starts with τ.

**Coverage.**

- Strands: steps 1, 3, 5, 8, 10.
- Rows a+5 and a+6, and (−1,5), (−1,2): step 2.
- Rows a+1 and a+2: columns −7,…,−1 in step 2; (−8,a+1) in step 6.
- Rows a+3 and a+4: columns −7,…,−1 in step 4; (−8,a+4) in step 6.
- Row a+7: step 7.
- Row a: −7,…,−1 (step 9), −8 (step 10).
- Row a−1: −a,…,−9 (step 6), −7 and −5,…,−1 (step 9), q (step 10).
- Row 1: −a+8,…,−1 (step 6), −a,…,−a+7 (step 7).

The walk therefore visits all |T| = m−a−6 turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a−6 spokes, and m−a−6 ≥ (2m−1)/3 ⟺ a²−3a+47 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 1 (mod 16) with a ≥ 17, the construction with R = {m−a,…,m−1} ∪ {x(−1,3), x(−1,4), x(0,2), x(0,3), x(2,−2), x(2,−1)} and (p,q) = (x(0,−3), x(0,−1)) is a Hamiltonian path of GP(a²+64, k) with m−a−6 ≥ (2m−1)/3 spokes. No small case is excluded: a = 17 (c = 1) is covered by the general argument, and a = 1 lies outside the claim. The argument uses a ≥ 11 (step 6 and P′) and that rows 2–5 are disjoint from rows a−3,…,a−1; both hold for a ≥ 17.

**Not proved:** any other residue class of a mod 16 (3, 5, 7, 9, 11, 13, 15). There the rim order of rows, the X(j) parities, the phase table and the patches all change, and I did not treat them.
