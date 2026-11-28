# Proof for a ≡ 3 (mod 20), a ≥ 23 (a = 3 excluded)

Write a = 20c+3 with c ≥ 1. This was derived by hand with no computer check on my side. All coordinates (i,j) lie in the domain D below.

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0), since (a−10,a+10) ∈ Λ.

The count is a(a−10)+10(a+10) = m.

D is a fundamental domain. A lattice vector u(a,10)+v(−10,a) has squared norm m(u²+v²). A difference of two cells of D is (d,j) with |d| < a and, without loss of generality, 0 ≤ j ≤ a+9, so its squared norm is below 2a²+18a+81.

- u²+v² ≥ 4 is impossible, as 4m exceeds that bound.
- u²+v² = 2 gives (±(a−10), ±(a+10)) and (±(a+10), ∓(a−10)); these have |j| = a+10 or |d| > a.
- u²+v² = 1 leaves only (−10,a), using a > 10.
- j = 0 forces d ≡ 0 (mod m).

If (i′,j′) = (i,j)+(−10,a), then j′ ≥ a makes column i′ tall, so i′ ≥ −10 and i ≥ 0, a contradiction. Hence the m cells are pairwise incongruent.

Rows 1,…,a−1 are full. Rows a,…,a+9 are short (i = −10,…,−1).

R is row 0. The ends are p = (−1,3) and q = (0,6) ≡ (−10,a+6).

## 2. σ (inner pairing)

Every inner chain of R is a single cell (i,0). Its neighbours are (i,1) and the top cell of another column. Between them each column has a−3 or a+7 remaining cells, both even. So:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+8 (tall). In particular, for i ≥ −10: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6), (i,a+7)~(i,a+8).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −11.
- **(σ3)** (−10+s,a+9) ~ (−a+s,1) for s = 0,…,9.

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−10) if j ≥ 10, and to (−10,j+a) if j ≤ 9. Also x = 0 is (−10,a). Since a ≡ 3 (mod 10), the short rows occur in the order a+s_t with s_t = 3t mod 10, that is s = 0,3,6,9,2,5,8,1,4,7. Short row a+s is followed by the full rows a+s−10n, n = 1,…,N_s, where N_s = 2c for s ≤ 6 and N_s = 2c+1 for s ∈ {7,8,9}. The latter end in rows 0, 1, 2.

Let X(j) be the x-value of the first cell of row j. With e_t = 0 (t ≤ 3), 1 (4 ≤ t ≤ 6), 2 (t ≥ 7):

- X(a+s_t) = 10t + (2ct+e_t)a
- X(a+s−10n) = X(a+s) + 10 + (n−1)a

Check: X(0) = 90+(18c+2)a+10+2ca = 100+(a−1)a = m−a.

A short-row cell has x = X(j)+i+10; a full-row cell has x = X(j)+i+a. Hence:

- X(a+s) is even for s ∈ {0,3,6,9,1,4,7} and odd for s ∈ {2,5,8}.
- Short rows: x ≡ X(a+s)+i (mod 2).
- Full rows: x ≡ X(a+s)+n+i (mod 2).

## 4. τ (rim pairing)

The only rim run is row 0, so (−1,10) ~ (−10,a), i.e. x = m−a−1 ~ x = 0. The remaining block is 1,…,m−a−2.

The ends are p = X(3)+a−1 = 9+2ca (odd) and q = X(a+6) = 20+4ca (even), with p < q. The sub-blocks [1,p−1], [p+1,q−1], [q+1,m−a−2] have even sizes and begin at odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For p < x < q the rule is reversed. p and q are unpaired.

The reversed segment is exactly row a+3 and all rows ≡ 6 (mod 10). These are whole rows, because p ends row 3 and q begins row a+6.

Call a full row **P1** if its pairs are (i,i+1) with i odd, −a ≤ i ≤ −3, and (−1,j) exits right. Call it **P0** if its pairs have i even, −a+1 ≤ i ≤ −2, and (−a,j) exits left. Write j = 10w+r with 1 ≤ r ≤ 10; then n ≡ w for r ∈ {3,…,9} and n ≡ w+1 for r ∈ {1,2,10}. The parity formulas give:

| r | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| type for w even | P1 | P0 | P1 | P1 | P0 | P0 | P1 | P0 | P1 | P1 |

For w odd the types are reversed. The full rows are w = 0,…,2c−1 with all r, plus rows a−2 (w = 2c, r = 1, P1) and a−1 (w = 2c, r = 2, P0). Row 3 is P1 except that (−1,3) = p is unpaired.

Short rows:

| row | pairs |
|---|---|
| a+2, a+3, a+5, a+8 | (−10,−9), (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a, a+1, a+4, a+6, a+7, a+9 | (−9,−8), (−7,−6), (−5,−4), (−3,−2); (−1) exits right; (−10) exits left |

Exits:

- (−a,j) ~ (−1,j+10) for every P0 row j, including j ≥ a−10 where the target row is short.
- (−10,a+s) ~ (−1,s) for s = 1,4,7,9.
- (−10,a) ~ (−1,10), across row 0.
- (−10,a+6) = q has no partner.

These are consistent with the table: rows 1, 4, 7, 9, 10 are P1, and rows a−10, a−9, a−6, a−4, a−3, a−1 are P0.

## 5. Strips

For w = 0,…,2c−1 define the 2×a strips, whose σ is the vertical rungs by (σ1):

- A_w = rows (10w+2, 10w+3)
- B_w = rows (10w+4, 10w+5)
- C_w = rows (10w+6, 10w+7)
- E_w = rows (10w+8, 10w+9)
- F_w = rows (10w+10, 10w+11)

These cover rows 2,…,a−2. By the table the two rows of each strip have opposite types. For F_w, row 10w+11 has r = 1 with w+1 of opposite parity.

**Zigzag lemma.** In a strip the σ/τ walk from the right exit cell (column −1, P1 row) is one path through all 2a cells. It alternates rung, step left, rung, step left, and ends with a rung at the left exit cell (column −a, P0 row).

*Proof.* In an odd column the walk arrives in the P1 row and the rung takes it to the P0 row, whose pair (i−1,i) has i−1 even. In an even column it arrives in the P0 row and the rung takes it to the P1 row, whose pair (i−1,i) has i−1 odd. Since −a is odd, the walk ends in the P0 row. ∎

The lemma applies unchanged to A_0, where the start (−1,3) = p merely lacks a τ-partner.

**Linking.** The left exit (−a,j) of a strip is τ-paired with (−1,j+10), the right exit of the next strip of the same letter. This gives five strands, each with 4ac cells:

| strand | start (right exit) | τ-partner of start | end (left exit of w = 2c−1) | τ-partner of end |
|---|---|---|---|---|
| 𝒜 | p = (−1,3) | none | (−a,a−10) | (−1,a) |
| ℬ | (−1,4) | (−10,a+4) | (−a,a−9) | (−1,a+1) |
| 𝒞 | (−1,7) | (−10,a+7) | (−a,a−6) | (−1,a+4) |
| ℰ | (−1,9) | (−10,a+9) | (−a,a−4) | (−1,a+6) |
| ℱ | (−1,10) | (−10,a) | (−a,a−3) | (−1,a+7) |

**Leftover cells:** row 1, row a−1, and the 100 short-row cells. Count: 20ac+2a+100 = (a−3)a+2a+100 = m−a = |T|.

## 6. The walk from p

1. Traverse 𝒜 from p to (−a,a−10); then τ to (−1,a).
2. Zigzag in rows a, a−1 over columns −1,…,−10: (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) … τ (−10,a−1) σ (−10,a). In odd columns the rung goes a → a−1, in even columns a−1 → a. Then τ to (−1,10).
3. Traverse ℱ to (−a,a−3); then τ to (−1,a+7).
4. Zigzag in rows a+7, a+8: (−1,a+7) σ (−1,a+8) τ (−2,a+8) σ (−2,a+7) τ (−3,a+7) … τ (−10,a+8) σ (−10,a+7). Then τ to (−1,7).
5. Traverse 𝒞 to (−a,a−6); then τ to (−1,a+4).
6. Zigzag in rows a+4, a+3: (−1,a+4) σ (−1,a+3) τ (−2,a+3) σ (−2,a+4) τ (−3,a+4) … τ (−10,a+3) σ (−10,a+4). Then τ to (−1,4).
7. Traverse ℬ to (−a,a−9); then τ to (−1,a+1).
8. Zigzag in rows a+1, a+2: (−1,a+1) σ (−1,a+2) τ (−2,a+2) σ (−2,a+1) τ (−3,a+1) … τ (−10,a+2) σ (−10,a+1). Then τ to (−1,1).
9. For t = 0,1,…,(a−13)/2:
   (−1−2t,1) σ (−11−2t,a−1) τ (−12−2t,a−1) σ (−2−2t,1) τ (−3−2t,1).
   This is valid because −11−2t ≥ −a+2 so (σ2) applies, −12−2t is even and ≥ −a+1, and −3−2t is odd and ≥ −a+10. It ends at (−a+10,1).
10. (−a+10,1) σ (−a,a−1) τ (−1,a+9) σ (−a+9,1) τ (−a+8,1) σ (−2,a+9) τ (−3,a+9) σ (−a+7,1) τ (−a+6,1) σ (−4,a+9) τ (−5,a+9) σ (−a+5,1) τ (−a+4,1) σ (−6,a+9) τ (−7,a+9) σ (−a+3,1) τ (−a+2,1) σ (−8,a+9) τ (−9,a+9) σ (−a+1,1) τ (−a,1) σ (−10,a+9) τ (−1,9). The σ steps are (σ2) with i = −a, then (σ3) with s = 9,8,…,0.
11. Traverse ℰ to (−a,a−4); then τ to (−1,a+6).
12. Zigzag in rows a+6, a+5: (−1,a+6) σ (−1,a+5) τ (−2,a+5) σ (−2,a+6) τ (−3,a+6) … τ (−10,a+5) σ (−10,a+6) = q. Stop.

In each short zigzag, the row with pairs (−2,−1),… is used for the steps out of odd columns and the row with pairs (−3,−2),… for the steps out of even columns. In step 2 the first role is played by row a−1, whose P0 pairs restricted to columns −10,…,−1 are (−10,−9),…,(−2,−1).

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 1, 3, 5, 7, 11.
- Row a: step 2.
- Rows a+7, a+8: step 4.
- Rows a+3, a+4: step 6.
- Rows a+1, a+2: step 8.
- Rows a+5, a+6: step 12.
- Row a+9: −1,…,−10, all in step 10.
- Row a−1: −1,…,−10 (step 2), −11,…,−a+1 (step 9), −a (step 10).
- Row 1: −1,…,−a+10 (step 9), −a+9,…,−a (step 10).

The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+101 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 3 (mod 20) with a ≥ 23, the construction with R = {m−a,…,m−1} and (p,q) = (x(−1,3), x(0,6)) is a single Hamiltonian path of GP(a²+100, k) with m−a ≥ (2m−1)/3 spokes.

**Not proved here:**

- a = 3. The domain needs a > 10, so this case rests on the stated computer check.
- The other residue classes of a mod 20. There the rim order of rows, the X(j) parities and the type table all change, and I did not treat them.
